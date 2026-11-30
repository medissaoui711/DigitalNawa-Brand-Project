#!/usr/bin/env node
/**
 * DN-BI-09 — Deterministic CSS export from canonical brand tokens.
 * Uses Node.js built-ins only. Candidate font choices are intentionally not emitted.
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const sourcePath = path.join(here, 'design-tokens.json');
const outputPath = path.join(here, 'design-tokens.css');

function fail(message) {
  console.error('[DN-TOKENS] FAIL:', message);
  process.exitCode = 1;
}

function resolveReference(root, reference) {
  const match = /^\{primitive\.(color|spacing|radius)\.([A-Za-z0-9_-]+)\}$/.exec(reference);
  if (!match) throw new Error('Unsupported token reference: ' + reference);
  const value = root.primitive?.[match[1]]?.[match[2]];
  if (value === undefined) throw new Error('Unresolved token reference: ' + reference);
  return value;
}

function validate(tokens) {
  if (!tokens || tokens.name !== 'DigitalNawat Design Tokens') throw new Error('Unexpected token document name.');
  for (const key of ['color', 'spacing', 'radius']) {
    const group = tokens.primitive?.[key];
    if (!group || typeof group !== 'object' || Array.isArray(group) || !Object.keys(group).length) {
      throw new Error('Missing or empty primitive.' + key);
    }
  }
  for (const [name, value] of Object.entries(tokens.primitive.color)) {
    if (typeof value !== 'string' || !/^#[0-9A-Fa-f]{6}$/.test(value)) throw new Error('Invalid color: ' + name);
  }
  for (const groupName of ['spacing', 'radius']) {
    for (const [name, value] of Object.entries(tokens.primitive[groupName])) {
      if (typeof value !== 'number' || !Number.isFinite(value) || value < 0) throw new Error('Invalid ' + groupName + ' token: ' + name);
    }
  }
  for (const [name, reference] of Object.entries(tokens.semantic?.color ?? {})) {
    if (typeof reference !== 'string') throw new Error('Invalid semantic color reference: ' + name);
    resolveReference(tokens, reference);
  }
  if (tokens.semantic?.direction?.arabic !== 'rtl' || tokens.semantic?.direction?.english !== 'ltr') {
    throw new Error('Expected Arabic RTL and English LTR direction tokens.');
  }
}

function kebab(value) {
  return value.replace(/([a-z0-9])([A-Z])/g, '$1-$2').toLowerCase();
}

function render(tokens) {
  const lines = [':root {'];
  for (const [name, value] of Object.entries(tokens.primitive.color)) {
    lines.push('  --dn-color-' + kebab(name) + ': ' + value + ';');
  }
  const aliases = {
    textPrimary: 'text-primary',
    textSecondary: 'text-secondary',
    backgroundPrimary: 'background-primary',
    brandPrimary: 'brand-primary',
    brandAccent: 'brand-accent'
  };
  for (const [name, cssName] of Object.entries(aliases)) {
    const reference = tokens.semantic.color[name];
    if (reference) {
      const resolved = resolveReference(tokens, reference);
      const primitiveName = /^\{primitive\.color\.([A-Za-z0-9_-]+)\}$/.exec(reference)?.[1];
      lines.push('  --dn-color-' + cssName + ': ' + (primitiveName ? 'var(--dn-color-' + kebab(primitiveName) + ')' : resolved) + ';');
    }
  }
  const spacing = Object.entries(tokens.primitive.spacing).filter(([key]) => key !== '0');
  lines.push('  ' + spacing.map(([key, value]) => '--dn-space-' + key + ': ' + value + 'px;').join(' '));
  const radii = Object.entries(tokens.primitive.radius).filter(([key]) => key !== 'none');
  lines.push('  ' + radii.map(([key, value]) => '--dn-radius-' + kebab(key) + ': ' + value + 'px;').join(' '));
  lines.push('}');
  lines.push('[lang="ar"] { direction: ' + tokens.semantic.direction.arabic + '; }');
  lines.push('[lang="en"] { direction: ' + tokens.semantic.direction.english + '; }');
  return lines.join('\n') + '\n';
}

try {
  const tokens = JSON.parse(fs.readFileSync(sourcePath, 'utf8'));
  validate(tokens);
  const css = render(tokens);
  if (process.argv.includes('--check')) {
    const current = fs.readFileSync(outputPath, 'utf8');
    if (current !== css) throw new Error('CSS export is stale. Run the generator without --check.');
    console.log('[DN-TOKENS] PASS: CSS export matches canonical token source.');
  } else {
    fs.writeFileSync(outputPath, css, 'utf8');
    console.log('[DN-TOKENS] PASS: generated ' + path.basename(outputPath));
  }
} catch (error) {
  fail(error.message);
}

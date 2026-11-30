#!/usr/bin/env node
/**
 * DN-BI-09 — Deterministic CSS export from canonical brand tokens.
 * Uses Node.js built-ins only. Owner-approved, bundled font assets are emitted from the canonical token source.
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
  const fontAssets = tokens.fontAssets;
  if (fontAssets?.basePath !== '../10-Fonts' || !fontAssets.families) throw new Error('Missing canonical local font asset map.');
  const expected = {
    arabic: { family: 'IBM Plex Sans Arabic', weights: ['400', '500', '600', '700'] },
    english: { family: 'Inter', weights: ['400', '500', '600', '700'] },
    technical: { family: 'JetBrains Mono', weights: ['400', '500', '700'] }
  };
  for (const [key, spec] of Object.entries(expected)) {
    const approved = tokens.primitive.typography?.[key];
    const asset = fontAssets.families[key];
    if (approved?.candidate !== spec.family || approved?.approvalStatus !== 'approved') throw new Error('Font family is not owner-approved: ' + key);
    if (asset?.family !== spec.family) throw new Error('Font asset family mismatch: ' + key);
    const weights = asset.weights ?? {};
    if (JSON.stringify(Object.keys(weights).sort()) !== JSON.stringify([...spec.weights].sort())) throw new Error('Font weight map mismatch: ' + key);
    for (const file of Object.values(weights)) {
      const parts = file.split('/');
      if (parts.length !== 2 || !/^[A-Za-z0-9-]+$/.test(parts[0]) || !/^[A-Za-z0-9-]+\.woff2$/.test(parts[1])) throw new Error('Unsafe font asset path: ' + file);
    }
  }
}

function kebab(value) {
  return value.replace(/([a-z0-9])([A-Z])/g, '$1-$2').toLowerCase();
}

function render(tokens) {
  const lines = [];
  for (const key of ['arabic', 'english', 'technical']) {
    const family = tokens.fontAssets.families[key];
    for (const [weight, file] of Object.entries(family.weights).sort(([a], [b]) => Number(a) - Number(b))) {
      lines.push('@font-face {');
      lines.push('  font-family: "' + family.family + '";');
      lines.push('  src: url("' + tokens.fontAssets.basePath + '/' + file + '") format("woff2");');
      lines.push('  font-style: normal;');
      lines.push('  font-weight: ' + weight + ';');
      lines.push('  font-display: swap;');
      lines.push('}');
    }
  }
  lines.push(':root {');
  lines.push('  --dn-font-ar: "IBM Plex Sans Arabic", "Noto Sans Arabic", Tahoma, sans-serif;');
  lines.push('  --dn-font-en: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;');
  lines.push('  --dn-font-technical: "JetBrains Mono", ui-monospace, "SFMono-Regular", Consolas, monospace;');
  for (const [name, value] of Object.entries(tokens.primitive.color)) lines.push('  --dn-color-' + kebab(name) + ': ' + value + ';');
  const aliases = { textPrimary: 'text-primary', textSecondary: 'text-secondary', backgroundPrimary: 'background-primary', brandPrimary: 'brand-primary', brandAccent: 'brand-accent' };
  for (const [name, cssName] of Object.entries(aliases)) {
    const reference = tokens.semantic.color[name];
    if (reference) {
      const resolved = resolveReference(tokens, reference);
      const primitiveName = reference.startsWith('{primitive.color.') ? reference.slice(17, -1) : null;
      lines.push('  --dn-color-' + cssName + ': ' + (primitiveName ? 'var(--dn-color-' + kebab(primitiveName) + ')' : resolved) + ';');
    }
  }
  const spacing = Object.entries(tokens.primitive.spacing).filter(([key]) => key !== '0');
  lines.push('  ' + spacing.map(([key, value]) => '--dn-space-' + key + ': ' + value + 'px;').join(' '));
  const radii = Object.entries(tokens.primitive.radius).filter(([key]) => key !== 'none');
  lines.push('  ' + radii.map(([key, value]) => '--dn-radius-' + kebab(key) + ': ' + value + 'px;').join(' '));
  lines.push('}');
  lines.push(':lang(ar) { direction: rtl; font-family: var(--dn-font-ar); font-synthesis: none; }');
  lines.push(':lang(en), :lang(fr) { direction: ltr; font-family: var(--dn-font-en); font-synthesis: none; }');
  lines.push('code, pre, .dn-technical { direction: ltr; unicode-bidi: isolate; font-family: var(--dn-font-technical); font-synthesis: none; font-variant-ligatures: none; font-feature-settings: "liga" 0, "calt" 0; }');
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

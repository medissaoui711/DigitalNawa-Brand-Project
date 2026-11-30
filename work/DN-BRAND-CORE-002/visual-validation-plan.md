# DN-BRAND-CORE-002 — Visual Validation & Owner Decision Plan

**Status:** REVIEW-READY — OWNER DECISIONS PENDING  
**Branch baseline:** `main` at `752d7a31b6d09743c024fea36577c5f907e717ec`  
**Scope:** review-only; four new files. No production assets or existing files are changed.

## Objective

Provide one auditable owner-review surface for the unresolved logo, typography, semantic-color and visual-validation decisions. The package records options and evidence without making owner decisions on the owner's behalf.

## Work packages

### 1. DN-LOGO-DECISION
- Review the bilingual Arabic-primary and English-primary horizontal candidates, English horizontal candidate, and standalone DN symbol.
- Keep every candidate provisional.
- Obtain explicit owner selection for primary lockup, language hierarchy, compact symbol and export variants.
- Resolve the conflict between the 0.25 × symbol-height clear-space token and the separate 19 SVG-unit candidate rule. Specify measurement units, reference geometry and scope before adoption.
- Do not modify Master SVG or production logo assets.

### 2. DN-TYPE-DECISION
- Compare IBM Plex Sans Arabic with Cairo; Inter for English; JetBrains Mono for technical text.
- Reconcile the H2/H3 candidate scale discrepancy (28/22px versus 30/24px) through rendered specimens, not by silently choosing one source.
- Verify font availability, Arabic shaping/marks, glyph coverage, fallback, French accents, weights, licensing and redistribution/embedding terms.
- All font choices remain provisional until owner approval and QA.

### 3. DN-COLOR-ACCESSIBILITY
- Preserve the five approved primitive palette values exactly.
- Review semantic roles separately from primitive values.
- Recompute actual foreground/background pairs using WCAG relative luminance.
- Do not use Warm Gray, Teal or Orange as normal-size text on Warm Ivory based on the currently calculated ratios.
- Define focus, control and status colors as separate decisions; test adjacent-color contrast and actual component states.
- Do not silently change palette values to solve contrast failures.

### 4. DN-VISUAL-QA
- Validate Arabic RTL, English LTR and French LTR, including mixed-direction strings and punctuation.
- Validate logo use on light/dark surfaces and at compact/navigation/presentation sizes.
- Capture attributable browser evidence at agreed viewports, plus keyboard/focus evidence.
- Persist screenshot paths, dimensions, timestamps and SHA-256 values when a supported capture route is available.
- Current repository evidence does not establish a reliable persisted screenshot route; do not claim rendered visual QA until evidence exists.

## Acceptance checks for this review package

- [ ] Only the four approved new paths exist under `work/DN-BRAND-CORE-002/`.
- [ ] Decision JSON parses and all source paths point to existing repository paths.
- [ ] All referenced logo candidate SVGs exist and parse as XML.
- [ ] Review HTML has four logo previews and Arabic/English/French direction samples.
- [ ] HTML local asset paths resolve from its repository location.
- [ ] Contrast ratios are independently recomputed and documented with thresholds.
- [ ] All candidate states remain PROVISIONAL / OWNER DECISION REQUIRED.
- [ ] No Master SVG, production asset, canonical token, manifest or pre-existing file is changed.
- [ ] No production release or integration is authorized by this package.

## Owner approval record

The board may be used to record preferences for discussion. Its local browser selections do not write to GitHub and do not constitute formal approval. Final decisions must be explicitly confirmed in the project conversation and recorded in the governance register under a separately approved scope.

## Release status

The existing production release gate remains **NEEDS MORE EVIDENCE — NOT RELEASE APPROVED**. Static package checks do not replace visual, RTL, accessibility, print/export and owner-acceptance evidence.

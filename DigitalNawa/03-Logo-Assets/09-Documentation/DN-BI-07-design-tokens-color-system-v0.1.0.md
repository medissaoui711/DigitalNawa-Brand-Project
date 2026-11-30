# DN-BI-07 — Design Tokens & Color System v0.1.0

**Status:** Draft — palette values already approved; semantic mappings and usage rules are proposals  
**Source:** Approved DigitalNawat palette and existing contrast documentation

## 1. Purpose
Document the existing approved palette and propose semantic roles, safe usage guidance, and a token structure. This document does not change the five approved color values.

## 2. Approved primitive palette
| Token | Value | Proposed role |
|---|---|---|
| warmIvory | #FEF3C7 | Light surface/background |
| warmGray | #78716C | Secondary neutral; restricted for normal-size text on Warm Ivory |
| mutedTeal | #0EA5A4 | Brand symbol/accent |
| darkBrown | #1C1917 | Primary dark text and dark surfaces |
| warmOrange | #EA5808 | Brand symbol/accent |

## 3. Proposed semantic mapping
| Semantic token | Primitive reference | Proposed use |
|---|---|---|
| textPrimary | darkBrown | Primary text |
| textSecondary | warmGray | Secondary text, after contrast validation |
| surfacePrimary | warmIvory | Light surface |
| surfaceInverse | darkBrown | Dark surface |
| brandPrimary | mutedTeal | Brand accent, controls/graphics; contrast validation required |
| brandAccent | warmOrange | Brand accent, graphics/highlight; contrast validation required |
| onSurfacePrimary | darkBrown | Text on warmIvory |
| onSurfaceInverse | warmIvory | Text on darkBrown |

Semantic mappings are proposed and not separately approved.

## 4. Contrast guidance
Existing project documentation records these contrast ratios on Warm Ivory:
- Dark Brown: 15.71:1 — AA pass for normal text.
- Warm Gray: 4.31:1 — below AA 4.5:1 for normal text; use cautiously and test.
- Muted Teal: 2.7:1 — fails normal-text AA.
- Warm Orange: 3.20:1 — fails normal-text AA.

These values are inherited from the repository's prior calculation and are not an independent revalidation in this task. Verify all final pairings before release.

## 5. Usage guardrails
- Preserve the approved palette values; do not invent replacement brand colors in this draft.
- Do not use Teal or Orange as normal-size text on Warm Ivory without an approved contrast-safe pairing.
- Do not use Warm Gray as normal-size text on Warm Ivory without validation; prefer Dark Brown for primary copy.
- Avoid color as the sole indicator of status or meaning.
- Keep the palette restrained: backgrounds and primary text should dominate; Teal and Orange serve as accents.
- Check contrast for hover, focus, disabled, border, and interactive states separately.

## 6. Non-color tokens
Spacing and radius values in existing exports remain untouched in this task. They should be reconciled into a governed token system in a subsequent review rather than duplicated or silently changed.

## 7. Acceptance gates
- All five approved palette values match source decisions.
- Semantic tokens are clearly marked proposed.
- Contrast checks cover actual text and component pairings, including focus states.
- Light and dark context use are tested.
- No existing manifests or integrity-checked files are modified by this draft.

## 8. Decision
The primitive palette remains approved. Semantic roles, contrast usage rules, and token mappings in this document remain proposed pending owner review and visual validation.

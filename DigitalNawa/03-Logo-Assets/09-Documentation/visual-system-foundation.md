# DigitalNawat visual system foundation

Status: draft — DigitalNawat name update applied; font families/weights are owner-approved and bundled; logo geometry and type scale remain provisional. The logo symbol concept and palette are approved in the supplied project instructions. No reference image is present; the SVG is a geometric reconstruction from the written concept, not an exact trace. Wordmark typography remains provisional.

## Approved palette

| Name | Hex | Intended role |
|---|---|---|
| Warm Ivory | #FEF3C7 | Light background |
| Warm Gray | #78716C | Secondary text |
| Muted Teal | #0EA5A4 | DN monogram D |
| Dark Brown | #1C1917 | Primary text and dark monochrome |
| Warm Orange | #EA5808 | DN monogram N and rising pixels |

## Approved typography families (2026-11-30)

- Arabic: **IBM Plex Sans Arabic**, weights 400, 500, 600, 700.
- English and French: **Inter**, weights 400, 500, 600, 700.
- Technical: **JetBrains Mono**, weights 400, 500, 700.
- These family and weight selections are owner-approved. The type scale remains provisional; code-font ligature behavior remains pending QA.
- Official upstream project pages identify the fonts as SIL Open Font License 1.1 projects. Redistribution must retain the applicable copyright and license notices. All 11 WOFF2 files, three OFL notices and immutable upstream commit references are bundled; SHA-256 values are recorded in FONT-ASSET-MANIFEST.json.
- Canonical generated design-tokens.css now declares all 11 local WOFF2 faces with font-display: swap. This is source-level integration only: WOFF2 decoding, actual browser loading, IBM Plex Sans Arabic shaping, font embedding, outline conversion and cross-platform rendering remain unverified. SVG wordmarks still use live text.

## Construction and usage

The symbol geometry is authored separately from the wordmark. Preserve its proportions; maintain clear space of at least one quarter of the symbol height; do not skew or clip it. Light versions use Dark Brown wordmarks on transparent/light backgrounds; dark versions use Warm Ivory. Monochrome files use a single ink. The social preview uses Warm Ivory.

## Layout, spacing, iconography

Spacing tokens: 4, 8, 12, 16, 24, 32, 48, 64 px. Radius tokens: 0, 4, 8, 16, 999 px. Use geometric square pixel accents only as part of the logo motif.

## RTL/LTR

English wordmark is LTR. Arabic wordmark is RTL and reads “ديجيتال نواة”. Keep icon and wordmark as separate groups; do not mirror the DN symbol when changing direction.

## Contrast check (WCAG 2.x relative luminance calculation)

Text-sized combinations checked: Dark Brown on Warm Ivory = 15.71:1 (AA pass); Warm Gray on Warm Ivory = 4.31:1 (AA fail for normal text, use for large text only); Muted Teal on Warm Ivory = 2.7:1 (AA fail); Warm Orange on Warm Ivory = 3.20:1 (AA fail). Teal and Orange are symbol/accent colors and are not approved here for normal text on Warm Ivory. Contrast ratios are calculated from the listed sRGB hex values; validate actual UI combinations before release.

## Actual document font use

The 12-page DesignCraft publication uses the app's bundled Source Serif 4 for editorial text. DesignCraft `font.list` reported `source=bundled`, `fsType=0`, and `restrictedLicence=false`. This is document typesetting only; it does not approve Source Serif 4 as a DigitalNawat brand typeface. The SVG wordmark candidate stacks remain provisional, and their font licensing has not been independently checked. The DigitalNawat brand package now bundles IBM Plex Sans Arabic, Inter and JetBrains Mono WOFF2 assets with OFL notices; this does not imply validated font embedding in exported documents.

## Bilingual primary lockup candidate

The current primary logo release candidate uses an English-first bilingual horizontal composition: “DigitalNawat” first, followed by “ديجيتال نواة”. The DN symbol remains unchanged and is never mirrored for RTL. The approved tagline “Build. Innovate. Teach.” is kept as a separate supporting lockup rather than forced into the primary bilingual mark.

- Candidate minimum width: 420 px. Below this width, use the standalone DN symbol rather than shrinking the bilingual wordmark further.
- Preserve at least 0.25 × symbol height as clear space. The revised Arabic wordmark position leaves a right-side safety margin in the 1120 × 270 candidate viewBox.
- These sizing/layout values are implementation candidates pending owner review and target-platform rendering tests; they do not approve the font family or logo geometry for production.

# DN-BI-06 — Typography System v0.1.0

**Status:** Draft for owner review — not approved  
**Scope:** Brand-level typography specification proposal  
**Source:** Project typography review, 2026-11-30

## 1. Purpose
Define a restrained bilingual Arabic/English and technical typography system for DigitalNawat across digital interfaces, presentations, documents, and social assets. This specification is a proposal and does not override approved decisions or existing assets.

## 2. Proposed font families
| Role | Candidate | Status |
|---|---|---|
| Arabic UI and editorial | IBM Plex Sans Arabic | Candidate |
| Latin UI and editorial | Inter | Candidate |
| Technical/code | JetBrains Mono | Candidate |

Cairo remains an alternate Arabic candidate for comparative testing, not a selected fallback or approval.

## 3. Proposed weights
- 400 Regular — body copy
- 500 Medium — labels and moderate emphasis
- 600 SemiBold — subheadings, buttons, compact emphasis
- 700 Bold — major headings

Use only weights actually required by a design. Avoid synthetic bold when a real font weight is available.

## 4. Proposed type scale (CSS px)
| Token | Size | Intended use |
|---|---:|---|
| display | 48 | Large campaign/brand headline |
| h1 | 36 | Page title |
| h2 | 30 | Primary section |
| h3 | 24 | Subsection |
| h4 | 20 | Card or module heading |
| body-lg | 18 | Lead text |
| body | 16 | Default body |
| body-sm | 14 | Supporting text |
| caption | 12 | Metadata and captions |

Responsive scaling and smaller mobile display sizes must be tested before production use.

## 5. Proposed line-height ratios
| Role | Ratio |
|---|---:|
| display / h1 | 1.20 |
| h2 / h3 / h4 | 1.30 |
| body | 1.65 |
| body-sm | 1.50 |
| code | 1.60 |

Arabic rendering may require adjustments based on shaping, diacritics, and actual sample text.

## 6. Direction and mixed-language handling
- Set Arabic content containers to RTL and Latin content containers to LTR.
- Use logical CSS properties (inline-start/end) rather than hard-coded left/right where practical.
- Isolate technical strings, URLs, identifiers, and inline English phrases in mixed Arabic copy.
- Do not mirror the DN symbol when switching text direction.
- Validate punctuation, numbers, parentheses, and code fragments in mixed RTL/LTR samples.

## 7. Usage rules
- Use the Arabic font for Arabic text and the Latin font for Latin text, subject to rendering tests.
- Use JetBrains Mono for code, technical identifiers, and data-like strings only.
- Avoid long paragraphs in bold.
- Avoid body text below 12px in core brand applications.
- Establish hierarchy through size, weight, line height, and spacing; do not depend on color alone.
- Test the scale on mobile and desktop before production.

## 8. Licensing and delivery
Before distribution or bundling, record exact font version, source, license file, and embedding/redistribution conditions. Prefer WOFF2 for web delivery when available; load only necessary weights and use a suitable fallback stack. `font-display: swap` is a proposed web-loading strategy, subject to implementation review.

## 9. Acceptance tests (pending)
- Arabic shaping, joins, and diacritics render correctly.
- Latin text, numerals, and punctuation render correctly.
- Mixed RTL/LTR text, URLs, parentheses, and technical identifiers are stable.
- Hierarchy is distinguishable and readable on mobile.
- Font files, versions, and licensing evidence are recorded.
- Actual product/browser rendering is tested before final approval.

## 10. Decision
All font families, weights, size values, and line-height values in this document remain **proposed**. Owner approval is required before this specification is considered adopted.

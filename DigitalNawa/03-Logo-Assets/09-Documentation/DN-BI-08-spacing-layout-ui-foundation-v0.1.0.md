# DN-BI-08 — Spacing, Layout & UI Foundation v0.1.0

**Status:** Draft for owner review  
**Branch:** main  
**Scope:** Reconcile and document existing spacing/radius primitives; propose layout usage guidance.  
**Change policy:** This document is additive. Existing token exports and CSS are not modified.

## 1. Repository inspection findings

The following values were observed in the existing files:
- `DigitalNawat/03-Logo-Assets/06-Exports/design-tokens.json`
- `DigitalNawat/03-Logo-Assets/06-Exports/design-tokens.css`

### Existing spacing scale (px)
| Token | Value |
|---|---:|
| 0 | 0 |
| 1 | 4 |
| 2 | 8 |
| 3 | 12 |
| 4 | 16 |
| 5 | 24 |
| 6 | 32 |
| 7 | 48 |
| 8 | 64 |

### Existing radius scale (px)
| Token | Value |
|---|---:|
| none | 0 |
| sm | 4 |
| md | 8 |
| lg | 16 |
| pill | 999 |

**Evidence status:** These values are present in repository files. Their presence does not establish owner approval or prove consistent usage across all applications.

## 2. Proposed spacing roles

| Role | Suggested token | Suggested use |
|---|---|---|
| Tight | space-1 / space-2 | Icon gaps, compact controls |
| Compact | space-3 / space-4 | Form fields, component internals |
| Default | space-4 / space-5 | Cards and standard content groups |
| Section | space-6 / space-7 | Section separation |
| Large | space-8 | Major layout separation |

These are usage recommendations, not new primitive values.

## 3. Proposed radius roles

- none: square geometry where required.
- sm: subtle control or small element rounding.
- md: standard buttons and form controls.
- lg: cards and larger surfaces.
- pill: fully rounded chips or pill controls.

Use radius consistently by component role; avoid arbitrary one-off values unless documented as an exception.

## 4. Layout and grid guidance (proposal)

- Prefer a responsive 4-column mobile, 8-column tablet, and 12-column desktop grid as a starting point; validate against actual content and breakpoints before adoption.
- Use a consistent content container and avoid full-width text measures on large screens.
- Prefer CSS logical properties such as `margin-inline`, `padding-inline`, and `inset-inline` for RTL/LTR compatibility.
- Use spacing tokens for layout gaps and padding rather than unrelated hard-coded values.
- Do not assume the same grid applies to every product or motion composition.

## 5. Component guidance (proposal)

Existing token file references:
- Button radius: md
- Button inline padding: space-4
- Button block padding: space-2
- Card radius: lg
- Card padding: space-5

These are existing draft component mappings, not verified component implementations.

## 6. Constraints and non-goals

- Do not change approved brand colors.
- Do not modify existing `design-tokens.json` or `design-tokens.css` in this task.
- Do not overwrite or regenerate manifests, checksums, or validation fixtures.
- Do not claim the grid or responsive breakpoints are approved standards.
- Do not create a second primitive spacing/radius scale.

## 7. Acceptance criteria

- Existing primitive values are documented accurately.
- Proposed usage guidance is distinguished from approved decisions.
- RTL/LTR compatibility is addressed through logical layout properties.
- No duplicate primitive token source is introduced.
- Existing exports remain unchanged.
- Actual component and responsive layout QA is performed before production approval.

## 8. Decision required

Owner review is required to approve or revise the proposed usage roles and grid guidance. The existing spacing and radius values remain documented as repository-observed values until their approval status is explicitly confirmed.

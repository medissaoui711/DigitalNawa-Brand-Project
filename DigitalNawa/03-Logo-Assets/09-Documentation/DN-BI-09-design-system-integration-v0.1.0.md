# DN-BI-09 — Design System Integration v0.1.0

**Status:** Integration assessment and proposal — pending owner approval  
**Branch inspected:** main  
**Execution scope:** Read-only inspection plus this additive document. No existing token, CSS, motion, manifest, schema, validator, or asset file was modified.

## 1. Executive finding

The repository currently contains overlapping token representations with different scopes and approval states. They must not be merged mechanically. The integration strategy is to establish one governed brand-level token source, generate derived exports from it, and keep motion-specific implementation parameters in the motion workstream while consuming shared brand tokens.

## 2. Inspected sources

| Source | Observed role | Important status |
|---|---|---|
| `03-Logo-Assets/06-Exports/design-tokens.json` | Existing brand token document | `status: draft`; Arabic font candidates include Cairo and IBM Plex Sans Arabic |
| `03-Logo-Assets/06-Exports/design-tokens.css` | Existing CSS token export | Contains approved palette values, semantic aliases, spacing and radius values; no typography declarations |
| `03-Logo-Assets/06-Exports/typography-tokens-v0.1.0.json` | DN-BI-06 proposal | Draft; IBM Plex Sans Arabic / Inter / JetBrains Mono are candidates |
| `03-Logo-Assets/06-Exports/color-semantic-tokens-v0.1.0.json` | DN-BI-07 proposal | Primitive colors marked approved; semantic mappings remain candidates |
| `03-Logo-Assets/08-Manifest/asset-manifest.json` | Asset integrity inventory | Includes existing design-tokens.json and design-tokens.css with SHA-256 entries; does not currently list the new DN-BI draft token files |
| `03-Logo-Assets/08-Manifest/asset-manifest.schema.json` | Manifest schema | Existing schema and manifest must remain paired |
| `03-Logo-Assets/07-Validation/structural/validate-manifest.js` | Structural and integrity validator | Security-sensitive validator; do not alter as part of token reconciliation |
| `04-Motion-Identity/brand-tokens.json` | Motion workstream token data | Separate workstream; per-value status/provenance; includes motion-only values and candidate typography |
| `04-Motion-Identity/README.md` | Motion governance | Explicitly says conflicts must be recorded, not silently normalized; token file is proposed for motion implementation after validation and owner acceptance |

## 3. Confirmed integration conflicts / gaps

1. **Arabic font candidate ordering differs:** existing design tokens list Cairo and IBM Plex Sans Arabic; DN-BI-06 proposes IBM Plex Sans Arabic as the primary candidate and Cairo as alternate. Neither is approved.
2. **Token shape differs:** the existing base JSON uses plain primitive values and string references; DN-BI-06 and DN-BI-07 use metadata objects with status fields. They are not schema-compatible without a deliberate transformation.
3. **Semantic color names differ:** existing base tokens use `backgroundPrimary`; DN-BI-07 uses `surfacePrimary` and adds inverse/on-surface roles. Do not treat these as equivalent without a mapping decision.
4. **CSS is incomplete relative to proposals:** current CSS exports colors, spacing, radius, and language direction, but not typography, font weights, type scale, or line-height.
5. **Motion token overlap is intentional but needs an interface:** motion tokens repeat shared palette and typography candidates alongside motion-only values. The motion workstream README already requires provenance and conflict handling.
6. **Manifest integrity is sensitive:** the current manifest records SHA-256 values for the existing base JSON and CSS. Editing either requires recalculating and validating hashes, reviewing manifest/schema compatibility, and running the full validator. No such change was made.
7. **Drafts are not approvals:** the new DN-BI-06/07/08 documents and token exports remain pending owner review. Presence in main does not confer approval.

## 4. Proposed authority model

Subject to owner approval:

- **Brand decisions:** the approved decision register remains authoritative for approved values and constraints.
- **Brand token source:** one versioned, schema-validated brand-level token document under `03-Logo-Assets/06-Exports/` becomes the canonical machine-readable source after reconciliation and approval.
- **Generated exports:** CSS and other platform exports are generated from the canonical source; they are not edited independently.
- **Documentation:** DN-BI-06/07/08 explain intent, usage, and acceptance criteria; they do not independently override the canonical token values.
- **Motion workstream:** `04-Motion-Identity/brand-tokens.json` remains scoped to motion-specific parameters. Shared brand values should be imported/generated from the canonical brand token source in a later approved implementation, not manually forked.
- **Manifest:** asset manifest and SHA-256 inventory are updated only after the corresponding source/export changes are approved, generated, tested, and verified.

## 5. Recommended integration sequence

### Gate A — Owner decisions
1. Review and approve or revise DN-BI-06 typography candidates and values.
2. Review DN-BI-07 semantic color roles and usage constraints.
3. Review DN-BI-08 layout/grid guidance and existing spacing/radius values.
4. Decide the canonical token schema and whether the existing `design-tokens.json` is migrated in place or superseded by a versioned canonical file.

### Gate B — Controlled implementation (not performed)
1. Define and validate a JSON Schema for the canonical token source.
2. Reconcile existing primitive values without changing approved brand colors.
3. Add approved typography tokens only after explicit approval.
4. Define stable semantic aliases and backward-compatible mappings where justified.
5. Generate CSS deterministically from the canonical source.
6. Add automated checks for schema validity, reference resolution, duplicate token IDs, output determinism, and palette parity.
7. Update manifest hashes only for changed/new manifest-tracked assets.
8. Run the existing structural validator and relevant tests; capture raw stdout, stderr, and exit code.
9. Verify generated CSS and JSON are in sync and record commit evidence.

### Gate C — Adoption
1. Update consumers only after generated exports pass validation.
2. Migrate motion consumers to shared tokens without moving motion-only values into the brand token layer.
3. Preserve old token names through a documented compatibility window if existing consumers depend on them.

## 6. Non-goals for this revision

- No font is approved by this document.
- No existing color, spacing, radius, or motion value is changed.
- No existing JSON/CSS, manifest, schema, validator, or SVG is modified.
- No consumer application is migrated.
- No claim of visual QA, schema validation, deterministic generation, or runtime compatibility is made.

## 7. Acceptance criteria for DN-BI-09 implementation

- One canonical brand token source is explicitly selected and versioned.
- All tokens carry provenance and an approval state.
- Approved primitive palette values remain byte-for-byte identical.
- Typography and semantic color candidates remain candidates until owner approval.
- CSS exports are reproducibly generated from canonical data.
- All token references resolve; no duplicate or orphaned semantic tokens.
- Manifest hashes match actual tracked files.
- Existing validator passes with captured raw evidence.
- Motion-only values remain isolated from brand-level tokens.
- Consumers are migrated only after compatibility and regression tests pass.

## 8. Current result

**Assessment:** PASS — repository inspection and conflict identification completed.  
**Implementation:** NOT STARTED — owner decisions and canonical schema approval are required.  
**Files modified in this revision:** this document only.

## 9. Decision required

The owner must approve the authority model and select the canonical token migration approach before implementation. Until then, existing files remain unchanged and their current draft/candidate statuses remain in force.

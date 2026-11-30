# DigitalNawat Font Assets

Bundled owner-approved WOFF2 web fonts, upstream SIL Open Font License notices, a local typography specimen and a pinned source manifest.

## Families and weights
- IBM Plex Sans Arabic: 400, 500, 600, 700.
- Inter: 400, 500, 600, 700.
- JetBrains Mono: 400, 500, 700.

## Review
Open `typography-specimen.html` with the folder structure preserved. CSS loads local WOFF2 assets. JetBrains Mono ligatures are disabled in the specimen pending visual review. Production approval requires WOFF2 decoding, SHA-256, Arabic shaping, French glyph coverage, browser/device rendering and embedding checks.

The canonical `06-Exports/design-tokens.json` maps approved families/weights to these local files. `generate-design-tokens.mjs` emits the 11 `@font-face` declarations into `06-Exports/design-tokens.css` with `font-display: swap`. Arabic/English/French language selectors and isolated LTR technical runs are included. Runtime font loading and visual QA remain pending.

See `FONT-ASSET-MANIFEST.json` for immutable upstream commits, Git blob identifiers and SHA-256 hashes. Git blob IDs are not SHA-256 hashes.

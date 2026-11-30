# Production Release Gate

**Overall gate: NEEDS MORE EVIDENCE — NOT RELEASE APPROVED.**

| Gate | Result | Decision evidence |
|---|---|---|
| Candidate integrity | NEEDS MORE EVIDENCE | Current WP07/WP08 active manifests and available inventories reconcile. The asset manifest now records refreshed SHA-256 values for canonical design-tokens.json, generated design-tokens.css, visual-system-foundation.md and the font manifest, plus SHA-256 values for all 11 WOFF2 files and three OFL notices. WP02 has no historical checksum inventory; other packages are candidate-only and should be checked at the intended release baseline. |
| Design-system consistency | NEEDS MORE EVIDENCE | Five-color palette retained; font families/weights owner-approved on 2026-11-30. Font binaries, upstream pins and SHA-256 provenance are verified; FontTools/Brotli decoded all 11 WOFF2 files; Chromium, Firefox and WebKit each loaded all 11 faces and responsive overflow checks passed. Human visual shaping review and Android/iOS rendering remain pending. Type scale, logo, functional colors, component and collateral decisions remain open. |
| Visual/responsive verification | NEEDS MORE EVIDENCE | Chromium, Firefox and WebKit screenshots captured at 360/768/1280 CSS px; automated horizontal-overflow checks PASS in all three engines. Manual visual inspection, Android/iOS, Office and keyboard/focus evidence remain pending. |
| Arabic shaping/RTL verification | NEEDS MORE EVIDENCE | Page-2 PDF glyph defect observed; candidate HTML/DOCX shaping is not visually verified. |
| Accessibility verification | NEEDS MORE EVIDENCE | Static checks/spot contrast only; three approved palette text pairs fail AA normal text in the earlier report; focus and actual pairings unverified. |
| Print/export verification | NEEDS MORE EVIDENCE | Print specifications are incomplete; WP08 slide SVG/PNG exports absent; PDF font embedding/export route unverified. |
| Owner decisions/acceptance | NEEDS MORE EVIDENCE | Font family/weight decision recorded; logo/clear space/scale/functional colors/print/contact/export scope and final acceptance remain open. |

## Typography decision update — 2026-11-30

- **OWNER-APPROVED:** IBM Plex Sans Arabic 400/500/600/700; Inter 400/500/600/700 for English and French; JetBrains Mono 400/500/700.
- **LICENSE REVIEW:** Official upstream projects identify the typefaces under SIL OFL 1.1. The license notices must accompany redistributed font software.
- **SOURCE INTEGRATION COMPLETE; RUNTIME QA PENDING:** 11 WOFF2 binaries and three OFL notices are bundled; upstream commits and SHA-256 values are pinned/verified; canonical generated CSS declares all 11 local font faces. WOFF2 decoding, Arabic shaping with the selected binary, French specimen rendering, ligature policy and cross-platform rendering are not tested.
- Existing H2/H3 scale conflict remains unresolved. Family approval does not approve the scale or production embedding.

The typography decision closes owner selection, and the subsequent source-integration update closes canonical font-face generation. It does not close runtime font loading, shaping, visual QA or the overall production gate.

## Release decision

Do not approve the brand package for production release from this audit. Source-level font integration is complete, but runtime rendering and the remaining release gates are still open. The brand PDF page-2 missing-glyph boxes are a confirmed defect, but previous evidence classified it as **High**, not **Critical**; this audit preserves that severity. Overall remains `NEEDS MORE EVIDENCE` rather than asserting an unsupported critical classification. Passing static package checks does not satisfy visual, RTL, accessibility, print, or owner-acceptance gates.

## Minimum closure sequence

1. Close remaining authoritative brand decisions: final logo geometry/lockup, clear-space, semantic colors and the required print/contact/export scope. Font families and weights are already owner-approved.
2. Use a supported, authorized DesignCraft export workflow to repair and visually verify Arabic glyph shaping on the PDF and its source.
3. Obtain attributable browser and Office screenshots at required viewports/pages, including Arabic bidi/shaping and focus/keyboard review.
4. Resolve WP08 partial assets and agree whether SVG/PNG slide exports remain required; produce them only with a verified renderer.
5. Complete actual foreground/background and focus adjacency/accessibility review; fill print requirements where print use is intended.
6. Recompute release-baseline hashes, review candidate integrity, then obtain explicit owner acceptance and separate production integration authorization.


## Font asset package update — 2026-11-30

The initial package-bundling checkpoint closed the missing-binary and missing-license-notice inventory items. At that checkpoint SHA-256 and canonical integration remained pending; these were subsequently completed at source level in the integration update below. WOFF2 decoding, shaping, browser/device rendering, print embedding and final logo acceptance remain pending. Overall gate remains **NEEDS MORE EVIDENCE — NOT RELEASE APPROVED**.


## Canonical typography integration update — 2026-11-30

- **PASS — CANONICAL SOURCE:** design-tokens.json records the approved families, weights and exact local font asset paths; design-tokens.schema.json enforces the family-specific weight maps.
- **PASS — GENERATOR SOURCE:** generate-design-tokens.mjs validates owner approval and local font asset mappings, then emits @font-face declarations with font-display: swap.
- **PASS — GENERATED CSS SOURCE:** design-tokens.css contains 11 local WOFF2 font-face declarations, language family selectors for Arabic/English/French, and a conservative no-synthetic-weight rule.
- **PASS — BINARY SHA-256:** all 11 hashes were computed from the committed WOFF2 bytes and stored in FONT-ASSET-MANIFEST.json.
- **NOT RUN:** repository generator execution, WOFF2 decoding, browser font loading, Arabic shaping/diacritic placement, French glyph rendering, visual specimen review, PDF embedding and cross-platform parity.
- **Decision:** source-level integration is complete; production release remains **NEEDS MORE EVIDENCE — NOT RELEASE APPROVED**.


## Typography runtime QA automation — 2026-11-30

- **ADDED:** isolated FontTools/Brotli + Playwright/Chromium runner at `qa/typography/run_qa.py`.
- **ADDED:** GitHub Actions workflow `.github/workflows/typography-runtime-qa.yml` triggered by relevant font/token changes and manually dispatchable.
- **TEST SCOPE:** decode all 11 WOFF2 assets; verify core OpenType tables and Arabic combining-mark/French accented-character cmap coverage; load all 11 family/weight faces in Chromium; verify computed family/direction; check horizontal overflow and capture screenshots at 360/768/1280 CSS px.
- **STATUS:** workflow is committed, but no workflow run has yet been returned by GitHub. All runtime checks remain **PENDING FIRST SUCCESSFUL RUN**; this automation addition does not change the overall release verdict.


## Typography runtime QA result — 2026-11-30

- **PASS — WOFF2 DECODING:** FontTools 4.69.1 + Brotli 1.2.1 decoded all 11 files and verified required OpenType tables.
- **PASS — SAMPLE GLYPH COVERAGE:** Arabic sample letters/combining marks, French accented letters and technical sample characters were present in the selected font cmaps.
- **PASS — CHROMIUM FONT LOADING:** Chromium, Firefox and WebKit each loaded all 11 family/weight faces through the specimen CSS.
- **PASS — DIRECTION/RESPONSIVE AUTOMATION:** computed Arabic RTL and French LTR passed; no horizontal overflow at 360, 768 or 1280 CSS px in all three desktop engines.
- **EVIDENCE:** GitHub Actions run 46481562332 (job 142069968433), conclusion SUCCESS. Initial Chromium artifact 15407921632 was superseded by multi-engine artifact 15407418075, containing nine screenshots (three engines × three viewports) and typography-runtime-qa.json; ZIP SHA-256 digest: 2d6c57696d767928efca02e2e6860b27f28e3f4ecb9ad2b7e89429f4fe9943e0.
- **LIMITATION:** automated glyph coverage and browser font loading do not replace human review of Arabic joining, mark placement, bidi punctuation, visual hierarchy and clipping. Firefox/Safari, Android/iOS, Office/PDF embedding and final logo approval remain open.
- **OVERALL:** NEEDS MORE EVIDENCE — NOT RELEASE APPROVED.


## Cross-engine typography QA expansion — 2026-11-30

- **ADDED:** the same automated specimen checks now run on Chromium, Firefox and WebKit, each at 360/768/1280 CSS px, with browser-specific screenshot evidence.
- **PENDING:** this extension requires a fresh successful CI run before Firefox/WebKit can be marked PASS. Android/iOS, PDF/Office, and human visual inspection remain separate acceptance items.


## Multi-engine typography QA result — 2026-11-30

- **PASS — ALL THREE DESKTOP ENGINES:** Chromium, Firefox and WebKit each loaded all 11 approved family/weight faces (33 successful face-load checks total).
- **PASS — RESPONSIVE:** no horizontal overflow at 360, 768 or 1280 CSS px in each engine (9 viewport checks).
- **PASS — DIRECTION:** computed Arabic RTL and French LTR rules passed in each engine.
- **PASS — FONT FILES:** all 11 WOFF2 files decoded; required OpenType tables and sample Arabic combining-mark/French accented-character cmap coverage passed.
- **EVIDENCE:** GitHub Actions run 46482412819, job 142072967378, conclusion SUCCESS. Artifact 15407418075 includes nine screenshots and JSON report; ZIP SHA-256 digest: 2d6c57696d767928efca02e2e6860b27f28e3f4ecb9ad2b7e89429f4fe9943e0.
- **REMAINING:** human visual inspection of the nine screenshots; Android/iOS; PDF/Office embedding; keyboard/focus; final logo geometry and owner release acceptance.
- **OVERALL:** NEEDS MORE EVIDENCE — NOT RELEASE APPROVED.


## Latest typography runtime evidence — 2026-11-30 (supersedes earlier pending-run notes)

- **PASS — CURRENT HEAD RUN:** GitHub Actions run `46482798910`, job `142074321743`, conclusion `SUCCESS`, tested commit `45df6a589ec9cd5621d77de9e45d3fc6ace23321`.
- **PASS — WOFF2 / GLYPH SAMPLE:** all 11 WOFF2 files decoded; required OpenType tables and the selected Arabic/French/technical sample cmap checks passed with zero missing codepoints.
- **PASS — THREE DESKTOP ENGINES:** Chromium, Firefox and WebKit each loaded all 11 family/weight faces (33 successful font-face checks).
- **PASS — DIRECTION / RESPONSIVE:** Arabic RTL and French LTR computed-direction checks passed; no horizontal overflow at 360, 768 or 1280 CSS px in any engine (9 viewport checks).
- **EVIDENCE ARTIFACT:** `digitalnawat-typography-runtime-qa`, artifact ID `15408198143`; ZIP SHA-256 `48e77722abcf56025991cdc8fdf57993ea24713cdaa63815d2fa7b119ebc105d`. Contains nine engine/viewport screenshots and `typography-runtime-qa.json`.
- **PRELIMINARY VISUAL OBSERVATION:** the nine screenshots were retrieved and reviewed as a contact sheet and at full-size 360/1280 samples. No obvious clipping or horizontal overflow was visible; Arabic text appears connected in the specimen. This is an AI-assisted preliminary observation, not attributable native-speaker proof of joining quality, mark placement, or mixed bidi punctuation.
- **STILL OPEN:** native-speaker/owner visual acceptance; Android/iOS; PDF/Office font embedding; keyboard/focus and accessibility adjacency; final logo source geometry and lockup; final production acceptance.
- **OVERALL:** `NEEDS MORE EVIDENCE — NOT RELEASE APPROVED`. This run supersedes the earlier note that the latest-head workflow was still in progress; it does not close the remaining release gates.


## PDF font-embedding runtime evidence — 2026-11-30

- **PASS — CI RUN:** GitHub Actions run `46484055118`, job `142078745939`, conclusion `SUCCESS`, tested commit `b5cd5fdaae6f39cec5eb87cbbecf8c2f991e77ae`.
- **PASS — PDF FIXTURE:** Chromium exported a two-page A4 typography specimen PDF. The QA runner inspected PDF page font resources with pypdf and confirmed embedded font programs for all three required families: IBM Plex Sans Arabic, Inter, and JetBrains Mono. Embedded font subsets were observed through PDF FontFile2 resources.
- **PASS — COMBINED RUNTIME:** all 11 WOFF2 assets decoded; 33/33 browser font-face checks passed across Chromium, Firefox and WebKit; 9/9 viewport overflow checks passed at 360/768/1280 CSS px; RTL/LTR computed-direction checks passed.
- **EVIDENCE ARTIFACT:** artifact ID `15409511089`, ZIP SHA-256 `20bbf7a501d971d92c8a43ae5fc9bc8df8985e4b490076e64088586ff7fd1b7e`. It contains the PDF fixture, machine-readable JSON report and nine browser screenshots.
- **SCOPE LIMIT:** this proves font embedding only in the controlled Chromium-generated specimen. It does not prove that the original DesignCraft identity PDF is fixed, nor validate PDF/Office export behavior in other authoring applications.
- **REMAINING:** original DesignCraft PDF root-cause isolation and correction; native-speaker/owner visual acceptance; Android/iOS; Office export; keyboard/focus and accessibility review; final logo geometry fidelity and lockup.
- **OVERALL:** `NEEDS MORE EVIDENCE — NOT RELEASE APPROVED`. PDF specimen font embedding is now PASS; the original PDF and remaining release gates are still open.


## Additional PDF render and text-extraction inspection — 2026-11-30

- **OBSERVED — RENDER:** the two-page CI specimen PDF was independently rasterized with Poppler `pdftoppm`; page 1 was visually inspected at 150 DPI. Arabic headline/body and all four weight samples appeared connected and legible; diacritics in the vocalized sample were visible. No obvious clipping was observed in the Arabic block. This is a preliminary visual check of the specimen only.
- **OBSERVED — TEXT EXTRACTION:** pypdf recovered Arabic text and returned zero U+FFFD replacement characters, but the extracted vocalized sample contained two U+0000 NUL characters in diacritic sequences. This is recorded as a PDF text-mapping/extraction advisory; it does not by itself prove a visible rendering defect. The controlled PDF therefore passes font embedding while extraction fidelity remains qualified.
- **NOT VERIFIED:** native-reader parity, copy/paste fidelity in Adobe Acrobat/Preview, actual DesignCraft PDF behavior, and Arabic text extraction in Office/other export pipelines.


## Latest typography runtime QA confirmation — 2026-11-30

- **PASS — LATEST MAIN HEAD:** GitHub Actions run `46485203352`, job conclusion `SUCCESS`, tested commit `451740ec4f2e1cd0e20b60bfd6b13863e8c0f5d3`; the inspected `main` ref points to the same commit.
- **PASS — ARTIFACT INTEGRITY:** artifact `15408188653`; downloaded ZIP SHA-256 independently recomputed as `a8c7b77168c229522fda3fc34cb9a61a52f2e6516d345bc3763f187caa05d05b`, matching the GitHub artifact digest.
- **PASS — RUNTIME:** all 11 WOFF2 files decoded; Arabic/French/technical sample cmap coverage passed; 33/33 font-face loads passed across Chromium, Firefox and WebKit; computed RTL/LTR and 9/9 viewport overflow checks passed at 360/768/1280 CSS px.
- **PASS — PDF SPECIMEN EMBEDDING:** Chromium-generated two-page A4 specimen contains embedded font programs for IBM Plex Sans Arabic, Inter and JetBrains Mono.
- **EXTRACTION ADVISORY:** machine-readable JSON reports 194 recovered Arabic characters, 0 U+FFFD replacement characters and 2 U+0000 NUL characters; extraction status is `PASS_WITH_EXTRACTION_ADVISORY`. This is not evidence by itself of a visible rendering defect.
- **SCOPE LIMIT:** this is controlled specimen evidence only. It does not repair or validate the original DesignCraft PDF, establish Acrobat/Preview copy-paste fidelity, prove Android/iOS or Office parity, or replace native-speaker visual review.
- **OVERALL GATE:** remains **NEEDS MORE EVIDENCE — NOT RELEASE APPROVED**. Logo source-geometry fidelity, native-speaker/owner acceptance, accessibility/focus, mobile rendering, original PDF remediation and final owner release acceptance remain open.

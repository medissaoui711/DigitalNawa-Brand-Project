# DN-BRAND-CORE-001 — Brand Core Review Kit

**Status:** REVIEW-READY — OWNER DECISIONS PENDING  
**Branch:** `main`  
**Scope:** Additive review artifacts only. No production logo, token, font, manifest, or guideline source was changed.

## Purpose

Provide one compact review surface for reconciling the existing DigitalNawa visual identity candidates before changing production-facing assets.

## Files

- `brand-core-review.html` — local visual comparison board for four logo candidates, typography candidates, the approved core palette, and Arabic/English/French direction samples.
- `brand-core-decision-matrix.json` — machine-readable record of existing approved values, candidate references, known limitations, and owner decisions still required.
- `README.md` — this guide.

## Open locally

Open `brand-core-review.html` in a modern browser from a local checkout of the repository. Keep the repository folder structure intact: the review page references existing candidate SVG and CSS files by relative path. No server, network font request, or build tool is required.

The candidate fonts are not bundled. The browser may use fallback fonts if the named families are unavailable. The page is a comparison aid, not proof of font rendering fidelity or cross-platform Arabic shaping.

## Review boundaries

1. The five approved palette values are immutable in this task.
2. Every logo composition and typography family shown remains provisional until the owner explicitly approves it.
3. The review subset is selected from the existing 65-logo candidate index; no candidate files were deleted or changed.
4. The transparent full-color logo candidates are shown on both light and dark preview surfaces. This does not certify contrast or replace review of reverse-color variants.
5. The original visual reference for the reconstructed symbol was not available in the inspected evidence; exact fidelity remains NOT VERIFIED.
6. No production asset, canonical token, manifest, validator, or existing guideline was modified.

## Acceptance checks

Run from the repository root:

```bash
python3 - <<'PY'
import json
from pathlib import Path
from html.parser import HTMLParser

root = Path('.')
kit = root / 'work/DN-BRAND-CORE-001'
matrix = json.loads((kit / 'brand-core-decision-matrix.json').read_text(encoding='utf-8'))
html = (kit / 'brand-core-review.html').read_text(encoding='utf-8')

class RefParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('src', 'href') and value and not value.startswith(('http:', 'https:', '#', 'data:')):
                self.refs.append(value)

parser = RefParser()
parser.feed(html)
missing = [ref for ref in parser.refs if not (kit / ref).resolve().exists()]
assert matrix['id'] == 'DN-BRAND-CORE-001'
assert len(matrix['logoReview']['reviewSubset']) == 4
assert all(item['status'].startswith('PROVISIONAL') for item in matrix['logoReview']['reviewSubset'])
assert 'lang="fr"' in html and 'lang="ar"' in html and 'lang="en"' in html
assert not missing, f'Missing local references: {missing}'
assert matrix['firstImplementationAcceptance']['productionAssetsModified'] is False
print('PASS: JSON valid; four provisional logo references; AR/EN/FR samples present; all local references resolve.')
print(f'RESOLVED_REFERENCES={len(parser.refs)}')
PY
```

## Next owner decisions

1. Select the primary logo composition and compact mark direction.
2. Decide the primary Arabic font after rendered shaping and licensing checks.
3. Resolve logo clear-space and minimum-size rules.
4. Approve semantic color roles only after reproducible WCAG calculations.
5. Confirm Arabic RTL and English/French LTR as the baseline language contract.

**No production integration is authorized by this review kit.** After owner decisions, the next scoped implementation can update the relevant approved source assets and run their existing validators.

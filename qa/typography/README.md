# DigitalNawat Typography Runtime QA

This isolated QA harness validates bundled font binaries and the local HTML/CSS specimen without changing product runtime dependencies.

## Local execution

Requirements: Python 3.10+, FontTools, Brotli, Playwright, and Chromium, Firefox and WebKit.

    python -m pip install fonttools brotli playwright
    python -m playwright install chromium firefox webkit
    python qa/typography/run_qa.py

The runner decodes all 11 WOFF2 files, checks required OpenType tables and sample character coverage (Arabic combining marks and French accented letters), then serves the specimen over localhost. Chromium, Firefox and WebKit each load all 11 family/weight faces, verify computed font-family and RTL/LTR direction, and check horizontal overflow at 360, 768 and 1280 CSS pixels.

Screenshots and typography-runtime-qa.json are written to artifacts/typography/ with browser-specific filenames.

A successful browser-engine run is not evidence of Android/iOS device parity, PDF embedding, manual visual acceptance or final logo approval.

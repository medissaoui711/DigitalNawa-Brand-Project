# DigitalNawat Typography Runtime QA

This isolated QA harness validates bundled font binaries and the local HTML/CSS specimen without changing product runtime dependencies.

## Local execution

Requirements: Python 3.10+, FontTools, Brotli, Playwright, and Chromium.

    python -m pip install fonttools brotli playwright
    python -m playwright install chromium
    python qa/typography/run_qa.py

The runner decodes all 11 WOFF2 files, checks required OpenType tables and sample character coverage (Arabic combining marks and French accented letters), serves the specimen over localhost, verifies all 11 font faces load in Chromium, checks computed font-family and RTL/LTR direction, and checks horizontal overflow at 360, 768, and 1280 CSS pixels.

Screenshots and typography-runtime-qa.json are written to artifacts/typography/.

GitHub Actions runs this test for relevant pushes and pull requests. A successful Chromium run is not evidence of Firefox/Safari, Android/iOS, PDF embedding, or final logo approval.

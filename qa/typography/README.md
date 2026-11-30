# DigitalNawat Typography Runtime QA

This isolated QA harness validates bundled font binaries and the local HTML/CSS specimen without changing product runtime dependencies.

## Local execution

Requirements: Python 3.10+, FontTools, Brotli, pypdf, Playwright, and Chromium, Firefox and WebKit.

    python -m pip install fonttools brotli playwright pypdf
    python -m playwright install chromium firefox webkit
    python qa/typography/run_qa.py

The runner decodes all 11 WOFF2 files, checks required OpenType tables and sample character coverage (Arabic combining marks and French accented letters), then serves the specimen over localhost. Chromium, Firefox and WebKit each load all 11 family/weight faces, verify computed font-family and RTL/LTR direction, and check horizontal overflow at 360, 768 and 1280 CSS pixels.

Chromium also exports `typography-specimen.pdf`; pypdf inspects its page resources and requires embedded font programs for IBM Plex Sans Arabic, Inter and JetBrains Mono. It also records Arabic text extraction diagnostics (Arabic codepoint recovery, replacement characters and NUL characters) so visual rendering and text-mapping fidelity are not conflated. Screenshots, the PDF fixture and typography-runtime-qa.json are written to artifacts/typography/. The PDF is a controlled font-embedding test fixture, not a replacement for the DesignCraft brand identity PDF.

A successful run verifies PDF font embedding only for this Chromium-generated specimen. It does not repair or validate the existing DesignCraft PDF, prove Android/iOS parity, replace native-speaker visual acceptance, or approve the final logo.

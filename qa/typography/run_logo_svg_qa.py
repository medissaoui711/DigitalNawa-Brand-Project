#!/usr/bin/env python3
"""Render the five DigitalNawat bilingual SVG candidates with the exact bundled WOFF2 fonts."""
from __future__ import annotations
import json, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "DigitalNawa/03-Logo-Assets"
FONT = ASSETS / "10-Fonts"
OUT = ROOT / "artifacts/logo-svg-runtime"
CANDIDATES = [
    ("master-full-color", "02-Master/digitalnawat-horizontal-bi-en-master.candidate.svg"),
    ("light", "03-Variants/light/digitalnawat-horizontal-bi-en-light.candidate.svg"),
    ("dark-reverse", "03-Variants/dark/digitalnawat-horizontal-bi-en-dark-reverse.candidate.svg"),
    ("monochrome-dark", "03-Variants/monochrome/digitalnawat-horizontal-bi-en-monochrome-dark.candidate.svg"),
    ("monochrome-light", "03-Variants/monochrome/digitalnawat-horizontal-bi-en-monochrome-light.candidate.svg"),
]
WIDTHS = (1120, 420, 320)
FONTS = [
    ("Inter", 400, "DigitalNawa/03-Logo-Assets/10-Fonts/Inter/Inter-Regular.woff2"),
    ("Inter", 500, "DigitalNawa/03-Logo-Assets/10-Fonts/Inter/Inter-Medium.woff2"),
    ("Inter", 600, "DigitalNawa/03-Logo-Assets/10-Fonts/Inter/Inter-SemiBold.woff2"),
    ("Inter", 700, "DigitalNawa/03-Logo-Assets/10-Fonts/Inter/Inter-Bold.woff2"),
    ("IBM Plex Sans Arabic", 400, "DigitalNawa/03-Logo-Assets/10-Fonts/IBM-Plex-Sans-Arabic/IBMPlexSansArabic-Regular.woff2"),
    ("IBM Plex Sans Arabic", 500, "DigitalNawa/03-Logo-Assets/10-Fonts/IBM-Plex-Sans-Arabic/IBMPlexSansArabic-Medium.woff2"),
    ("IBM Plex Sans Arabic", 600, "DigitalNawa/03-Logo-Assets/10-Fonts/IBM-Plex-Sans-Arabic/IBMPlexSansArabic-SemiBold.woff2"),
    ("IBM Plex Sans Arabic", 700, "DigitalNawa/03-Logo-Assets/10-Fonts/IBM-Plex-Sans-Arabic/IBMPlexSansArabic-Bold.woff2"),
]
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args): pass

def main():
    for _, rel in CANDIDATES:
        if not (ASSETS / rel).is_file(): raise RuntimeError(f"Missing candidate SVG: {rel}")
    for _, _, rel in FONTS:
        if not (ASSETS / rel).is_file(): raise RuntimeError(f"Missing approved font binary: {rel}")
    OUT.mkdir(parents=True, exist_ok=True)
    handler = lambda *a, **kw: QuietHandler(*a, directory=str(ROOT), **kw)
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    faces = "\n".join(
        f'''@font-face {{ font-family: "{family}"; src: url("/{rel}") format("woff2"); font-weight: {weight}; font-style: normal; font-display: block; }}'''
        for family, weight, rel in FONTS
    )
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    {faces}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; padding: 24px; background: #e7e5e4; font-family: Inter, sans-serif; }}
    .candidate {{ margin: 0 0 28px; padding: 16px; background: white; }}
    .candidate.dark {{ background: #1c1917; }}
    .label {{ margin: 0 0 10px; font: 600 14px Inter, sans-serif; color: #78716c; }}
    .stage {{ width: 100%; }}
    .stage svg {{ display:block; width:100%; height:auto; }}
    </style></head><body><main id="root"></main><script>
    const candidates = {json.dumps([{"id": i, "path": f"/DigitalNawa/03-Logo-Assets/{p}"} for i,p in CANDIDATES])};
    (async () => {{
      for (const c of candidates) {{
        const response = await fetch(c.path);
        if (!response.ok) throw new Error("SVG fetch failed: " + c.path + " " + response.status);
        const markup = await response.text();
        const section = document.createElement("section");
        section.className = "candidate " + (c.id === "dark-reverse" || c.id === "monochrome-light" ? "dark" : "");
        section.innerHTML = '<p class="label">' + c.id + '</p><div class="stage">' + markup + '</div>';
        document.querySelector("#root").append(section);
      }}
      document.documentElement.dataset.ready = "true";
    }})().catch(e => {{ document.documentElement.dataset.error = String(e); throw e; }});
    </script></body></html>"""
    page_file = OUT / "render-harness.html"
    page_file.write_text(html, encoding="utf-8")
    url = base + "/" + str(page_file.relative_to(ROOT)).replace("\\", "/")
    report = {"project":"DigitalNawat","status":"PASS","sourceRef":None,"candidates":[],"browsers":[],"widths":list(WIDTHS)}
    try:
      with sync_playwright() as pw:
        for engine_name in ("chromium","firefox","webkit"):
          browser = getattr(pw, engine_name).launch()
          page = browser.new_page()
          response = page.goto(url, wait_until="networkidle")
          if response is None or not response.ok: raise RuntimeError(f"{engine_name}: harness load failed")
          page.wait_for_function("document.documentElement.dataset.ready === 'true'")
          for family, weight, _ in FONTS:
            check = page.evaluate("""async ({family,weight}) => {
              const sample = family === 'Inter' ? 'DigitalNawat' : 'ديجيتال نواة';
              const faces = await document.fonts.load(weight + ' 42px "' + family + '"', sample);
              return {loaded: document.fonts.check(weight + ' 42px "' + family + '"', sample), count: faces.length};
            }""", {"family":family,"weight":weight})
            if not check["loaded"] or check["count"] < 1:
              raise RuntimeError(f"{engine_name}: approved font face failed {family} {weight}: {check}")
          engine_result={"engine":engine_name,"version":browser.version,"fontFaceChecks":len(FONTS),"renders":[]}
          for width in WIDTHS:
            page.set_viewport_size({"width":width,"height":1200})
            page.wait_for_timeout(200)
            results=page.evaluate("""() => [...document.querySelectorAll('.candidate')].map(section => {
              const svg=section.querySelector('svg');
              const texts=[...svg.querySelectorAll('text')].map(el => {
                const style=getComputedStyle(el), box=el.getBBox();
                return {text:el.textContent.trim(),fontFamily:style.fontFamily,fontWeight:style.fontWeight,direction:style.direction,
                  x:box.x,y:box.y,width:box.width,height:box.height};
              });
              return {id:section.querySelector('.label').textContent,svgWidth:svg.getBoundingClientRect().width,
                svgHeight:svg.getBoundingClientRect().height,texts};
            })""")
            if len(results) != len(CANDIDATES): raise RuntimeError(f"{engine_name}/{width}: candidate count mismatch")
            for item in results:
              if len(item["texts"]) != 2 or any(not t["text"] or t["width"] <= 0 or t["height"] <= 0 for t in item["texts"]):
                raise RuntimeError(f"{engine_name}/{width}: invalid text geometry: {item}")
              if "Inter" not in item["texts"][0]["fontFamily"] or "IBM Plex Sans Arabic" not in item["texts"][1]["fontFamily"]:
                raise RuntimeError(f"{engine_name}/{width}: SVG font-family declarations changed: {item}")
            screenshot=OUT / f"logo-svg-{engine_name}-{width}.png"
            page.screenshot(path=str(screenshot),full_page=True)
            engine_result["renders"].append({"width":width,"candidateCount":len(results),"items":results,
              "screenshot":str(screenshot.relative_to(ROOT))})
          report["browsers"].append(engine_result)
          browser.close()
    finally:
      server.shutdown(); server.server_close()
    report["status"]="PASS"
    (OUT/"logo-svg-runtime-qa.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":"PASS","engines":[x["engine"] for x in report["browsers"]],
      "renders":sum(len(x["renders"]) for x in report["browsers"]),
      "candidateRenderings":sum(len(r["items"]) for x in report["browsers"] for r in x["renders"]),
      "fontFaceChecks":sum(x["fontFaceChecks"] for x in report["browsers"])}))
if __name__ == "__main__":
    try: main()
    except Exception as exc:
      print(f"[LOGO-SVG-RUNTIME-QA] FAIL: {exc}",file=sys.stderr); raise SystemExit(1)

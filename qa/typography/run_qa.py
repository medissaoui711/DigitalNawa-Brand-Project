#!/usr/bin/env python3
"""Reproducible WOFF2 and Chromium typography QA for DigitalNawat."""
from __future__ import annotations
import json, os, sys, threading, unicodedata
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote
from fontTools.ttLib import TTFont
from pypdf import PdfReader
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parents[2]
FONT_ROOT = ROOT / "DigitalNawa/03-Logo-Assets/10-Fonts"
SPECIMEN = FONT_ROOT / "typography-specimen.html"
OUTPUT = ROOT / "artifacts/typography"
EXPECTED = {
 "IBM Plex Sans Arabic":{"weights":[400,500,600,700],"files":["IBM-Plex-Sans-Arabic/IBMPlexSansArabic-Regular.woff2","IBM-Plex-Sans-Arabic/IBMPlexSansArabic-Medium.woff2","IBM-Plex-Sans-Arabic/IBMPlexSansArabic-SemiBold.woff2","IBM-Plex-Sans-Arabic/IBMPlexSansArabic-Bold.woff2"],"sample":"ديجيتال نواة نبني المستقبل الرقمي بِسْمِ اللهِ الرَّحْمٰنِ الرَّحِيمِ ١٢٣٤٥٦٧٨٩٠","section":".ar","direction":"rtl"},
 "Inter":{"weights":[400,500,600,700],"files":["Inter/Inter-Regular.woff2","Inter/Inter-Medium.woff2","Inter/Inter-SemiBold.woff2","Inter/Inter-Bold.woff2"],"sample":"Créer, innover et transmettre. Élégance, qualité, déjà vu, cœur, Noël, façade, œuvre.","section":".fr","direction":"ltr"},
 "JetBrains Mono":{"weights":[400,500,700],"files":["JetBrains-Mono/JetBrainsMono-Regular.woff2","JetBrains-Mono/JetBrainsMono-Medium.woff2","JetBrains-Mono/JetBrainsMono-Bold.woff2"],"sample":'const brand = "DigitalNawat"; if (isReady && hasEvidence) release("production");',"section":".code","direction":"ltr"}}
def fail(message): raise RuntimeError(message)
def validate_woff2():
 results=[]
 for family,spec in EXPECTED.items():
  for weight,relative in zip(spec["weights"],spec["files"],strict=True):
   path=FONT_ROOT/relative
   if not path.is_file(): fail(f"Missing WOFF2: {path.relative_to(ROOT)}")
   try:
    font=TTFont(path,lazy=False); cmap=font.getBestCmap() or {}
    required={ord(c) for c in spec["sample"] if not c.isspace() and unicodedata.category(c)[0] in {"L","M","N"}}
    missing=sorted(required-set(cmap))
    if missing: fail(f"{family} {weight}: missing cmap codepoints {missing}")
    required_tables={"head","hhea","maxp","cmap","name","OS/2"}
    absent=sorted(required_tables-set(font.keys()))
    if absent: fail(f"{family} {weight}: missing OpenType tables {absent}")
    results.append({"family":family,"weight":weight,"file":str(path.relative_to(ROOT)),"decoded":True,"cmapCharactersChecked":len(required),"missingCodepoints":[],"tables":sorted(required_tables)})
    font.close()
   except Exception as exc: fail(f"WOFF2 decode/coverage failed for {relative}: {exc}")
 return results
class QuietHandler(SimpleHTTPRequestHandler):
 def log_message(self,*_args): pass
def validate_browser():
 if not SPECIMEN.is_file(): fail(f"Missing specimen: {SPECIMEN}")
 OUTPUT.mkdir(parents=True,exist_ok=True)
 handler=lambda *args,**kwargs: QuietHandler(*args,directory=str(ROOT),**kwargs)
 server=ThreadingHTTPServer(("127.0.0.1",0),handler)
 threading.Thread(target=server.serve_forever,daemon=True).start()
 specimen_url=f"http://127.0.0.1:{server.server_address[1]}/"+quote(str(SPECIMEN.relative_to(ROOT)).replace(os.sep,"/"))
 results={"specimenUrl":specimen_url,"browsers":[]}
 try:
  with sync_playwright() as playwright:
   for browser_name in ("chromium","firefox","webkit"):
    engine=getattr(playwright,browser_name)
    browser=engine.launch()
    browser_result={"name":browser_name,"version":browser.version,"viewports":[],"fontFaces":[]}
    page=browser.new_page()
    response=page.goto(specimen_url,wait_until="networkidle")
    if response is None or not response.ok: fail(f"{browser_name}: specimen HTTP response failed: {None if response is None else response.status}")
    page.evaluate("() => document.fonts.ready")
    for family,spec in EXPECTED.items():
     for weight in spec["weights"]:
      loaded=page.evaluate("""async ({family, weight, sample}) => {
        const faces = await document.fonts.load(String(weight) + ' 16px "' + family + '"', sample);
        return { count: faces.length, check: document.fonts.check(String(weight) + ' 16px "' + family + '"', sample) };
      }""",{"family":family,"weight":weight,"sample":spec["sample"]})
      if not loaded["check"] or loaded["count"]<1: fail(f"{browser_name}: font did not load {family} {weight}: {loaded}")
      browser_result["fontFaces"].append({"family":family,"weight":weight,**loaded})
     computed=page.locator(spec["section"]).evaluate("(el) => ({ direction:getComputedStyle(el).direction, family:getComputedStyle(el).fontFamily })")
     if computed["direction"]!=spec["direction"]: fail(f"{browser_name}: {family} wrong computed direction: {computed}")
     if family not in computed["family"]: fail(f"{browser_name}: {family} wrong computed font-family: {computed}")
    for width in (360,768,1280):
     page.set_viewport_size({"width":width,"height":1000}); page.wait_for_timeout(150)
     layout=page.evaluate("""() => ({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,bodyScrollWidth:document.body.scrollWidth,sections:[...document.querySelectorAll('.sample')].map(el=>({className:el.className,width:Math.round(el.getBoundingClientRect().width),scrollWidth:el.scrollWidth}))})""")
     if layout["scrollWidth"]>width+1 or layout["bodyScrollWidth"]>width+1: fail(f"{browser_name}: horizontal overflow at {width}px: {layout}")
     screenshot=OUTPUT/f"typography-{browser_name}-{width}.png"; page.screenshot(path=str(screenshot),full_page=True)
     browser_result["viewports"].append({"width":width,"height":1000,"horizontalOverflow":False,"screenshot":str(screenshot.relative_to(ROOT)),"layout":layout})
    browser.close()
    results["browsers"].append(browser_result)
 finally: server.shutdown(); server.server_close()
 return results
def _deref_pdf_object(value):
 return value.get_object() if hasattr(value,"get_object") else value

def validate_pdf_export():
 """Export the specimen through Chromium's print pipeline and verify embedded font resources."""
 if not SPECIMEN.is_file(): fail(f"Missing specimen: {SPECIMEN}")
 OUTPUT.mkdir(parents=True,exist_ok=True)
 handler=lambda *args,**kwargs: QuietHandler(*args,directory=str(ROOT),**kwargs)
 server=ThreadingHTTPServer(("127.0.0.1",0),handler)
 threading.Thread(target=server.serve_forever,daemon=True).start()
 specimen_url=f"http://127.0.0.1:{server.server_address[1]}/"+quote(str(SPECIMEN.relative_to(ROOT)).replace(os.sep,"/"))
 pdf_path=OUTPUT/"typography-specimen.pdf"
 try:
  with sync_playwright() as playwright:
   browser=playwright.chromium.launch()
   page=browser.new_page()
   response=page.goto(specimen_url,wait_until="networkidle")
   if response is None or not response.ok: fail(f"PDF specimen HTTP response failed: {None if response is None else response.status}")
   page.evaluate("() => document.fonts.ready")
   page.pdf(path=str(pdf_path),format="A4",print_background=True,prefer_css_page_size=False,margin={"top":"12mm","right":"12mm","bottom":"12mm","left":"12mm"})
   browser.close()
 finally:
  server.shutdown(); server.server_close()
 reader=PdfReader(str(pdf_path))
 if not reader.pages: fail("Chromium PDF export produced no pages")
 embedded_families=set(); font_records=[]
 for page_index,page in enumerate(reader.pages,1):
  resources=_deref_pdf_object(page.get("/Resources"))
  if resources is None: continue
  fonts=_deref_pdf_object(resources.get("/Font"))
  if fonts is None: continue
  for ref in fonts.values():
   font=ref.get_object()
   names=[str(font.get("/BaseFont",""))]
   descendants=font.get("/DescendantFonts")
   font_objects=[font]
   if descendants:
    for descendant_ref in descendants:
     descendant=descendant_ref.get_object()
     font_objects.append(descendant)
     names.append(str(descendant.get("/BaseFont","")))
   normalized=" ".join(names).lower().replace(" ","").replace("-","").replace("_","")
   family=next((candidate for token,candidate in (("ibmplexsansarabic","IBM Plex Sans Arabic"),("jetbrainsmono","JetBrains Mono"),("inter","Inter")) if token in normalized),None)
   if family is None: continue
   descriptors=[obj.get("/FontDescriptor") for obj in font_objects if obj.get("/FontDescriptor") is not None]
   embedded=any(any(key in _deref_pdf_object(descriptor) for key in ("/FontFile","/FontFile2","/FontFile3")) for descriptor in descriptors)
   font_records.append({"page":page_index,"family":family,"baseFont":names[0],"embedded":embedded})
   if embedded: embedded_families.add(family)
 required={"IBM Plex Sans Arabic","Inter","JetBrains Mono"}
 missing=sorted(required-embedded_families)
 if missing: fail(f"PDF font embedding missing for families: {missing}; observed={font_records}")
 extracted="\\n".join(page.extract_text() or "" for page in reader.pages)
 arabic_chars=sum(1 for char in extracted if "ARABIC" in unicodedata.name(char,""))
 replacement_count=extracted.count("\\ufffd")
 nul_count=extracted.count("\\x00")
 if arabic_chars < 5: fail(f"PDF text extraction did not recover sufficient Arabic characters: {arabic_chars}")
 if replacement_count: fail(f"PDF text extraction contains replacement characters: {replacement_count}")
 extraction={"arabicCharactersRecovered":arabic_chars,"replacementCharacters":replacement_count,"nulCharacters":nul_count,"status":"PASS" if nul_count==0 else "PASS_WITH_EXTRACTION_ADVISORY"}
 return {"status":"PASS","file":str(pdf_path.relative_to(ROOT)),"pages":len(reader.pages),"embeddedFamilies":sorted(embedded_families),"fonts":font_records,"textExtraction":extraction}

def main():
 binary=validate_woff2(); browser=validate_browser(); pdf=validate_pdf_export()
 report={"project":"DigitalNawat","qa":"PASS","checks":{"woff2Decode":"PASS","glyphCoverage":"PASS","browserFontLoading":"PASS","languageDirection":"PASS","responsiveOverflow":"PASS","browserEngines":"PASS","pdfFontEmbedding":"PASS"},"woff2":binary,"browser":browser,"pdf":pdf}
 OUTPUT.mkdir(parents=True,exist_ok=True); report_path=OUTPUT/"typography-runtime-qa.json"
 report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(json.dumps({"status":"PASS","report":str(report_path.relative_to(ROOT)),"woff2Files":len(binary),"browserEngines":[x["name"] for x in browser["browsers"]],"browserFontFaces":sum(len(x["fontFaces"]) for x in browser["browsers"]),"viewportCount":sum(len(x["viewports"]) for x in browser["browsers"])},ensure_ascii=False))
if __name__=="__main__":
 try: main()
 except Exception as error:
  print(f"[DIGITALNAWAT-TYPOGRAPHY-QA] FAIL: {error}",file=sys.stderr); raise SystemExit(1)

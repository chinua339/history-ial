import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from pypdf import PdfWriter, PdfReader

src = Path(sys.argv[1])
out = Path(sys.argv[2])
boards = [("Main.dc.html", 3300, 1400), ("Links.dc.html", 2240, 1720),
          ("Players.dc.html", 1440, 2120), ("Questions.dc.html", 1840, 1900)]
tmp = out.parent / "_map_parts"
tmp.mkdir(exist_ok=True)
parts = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, w, h in boards:
        page = b.new_page(viewport={"width": w, "height": h})
        page.goto((src / name).as_uri(), wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        over = page.evaluate("""() => { const r = document.querySelector('x-dc > div') || document.body.firstElementChild;
          const bad = []; document.querySelectorAll('div,p,span').forEach(e => { if (e.scrollHeight > e.clientHeight + 2 && getComputedStyle(e).height.endsWith('px') && e.style.height) bad.push(e.textContent.trim().slice(0,50)); });
          return {scrollH: document.documentElement.scrollHeight, bad}; }""")
        print(name, over)
        page.screenshot(path=str(tmp / (name + ".png")))
        f = tmp / (name + ".pdf")
        page.pdf(path=str(f), width=f"{w}px", height=f"{h}px", print_background=True,
                 margin={"top": "0", "bottom": "0", "left": "0", "right": "0"}, page_ranges="1")
        parts.append(f)
    b.close()
wr = PdfWriter()
for f in parts:
    for pg in PdfReader(str(f)).pages:
        wr.add_page(pg)
wr.add_metadata({"/Title": "Britain 1964-90 context map"})
with open(out, "wb") as fh:
    wr.write(fh)
print("pages", len(PdfReader(str(out)).pages))

# usage: python3 render.py chapter.html chapter.pdf
# Editorial History renderer: A4, wide outer margin for glosses, cream page including margins.
from playwright.sync_api import sync_playwright
import sys, os
src, out = sys.argv[1], sys.argv[2]
run_l = os.environ.get("RUN_L", "Britain 1964–90 · A teaching course")
run_r = os.environ.get("RUN_R", "Chapter 1 · The Britain Wilson inherited")
st = "font-family:Helvetica,Arial,sans-serif;font-size:7.2pt;letter-spacing:.06em;color:#6b6255;width:100%;padding:0 22mm;display:flex;justify-content:space-between;text-transform:uppercase"
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto("file://" + os.path.abspath(src)); pg.wait_for_timeout(600)
    head = f'<div style="{st}"><span>{run_l}</span><span>{run_r}</span></div>'
    foot = f'<div style="{st}"><span></span><span style="color:#ef233c;font-weight:600;letter-spacing:0"><span class="pageNumber"></span></span></div>'
    pg.pdf(path=out, format="A4", print_background=True, display_header_footer=True,
           header_template=head, footer_template=foot,
           margin={"top": "20mm", "bottom": "18mm", "left": "0mm", "right": "0mm"},
           outline=True, tagged=True)
    b.close()
from pypdf import PdfReader, PdfWriter, PageObject
from pypdf.generic import DecodedStreamObject, NameObject
r = PdfReader(out); w = PdfWriter()
for p in r.pages:
    W, H = float(p.mediabox.width), float(p.mediabox.height)
    bg = PageObject.create_blank_page(width=W, height=H)
    s = DecodedStreamObject(); s.set_data(f"1 0.973 0.918 rg 0 0 {W} {H} re f".encode())
    bg[NameObject('/Contents')] = w._add_object(s)
    bg.merge_page(p); w.add_page(bg)
w.add_metadata({"/Title": "" + os.environ.get("PDF_TITLE","Britain 1964-90") + ""})
with open(out, 'wb') as fh: w.write(fh)
print(len(r.pages))

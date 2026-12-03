from playwright.sync_api import sync_playwright
import sys, os
src, out, title = sys.argv[1], sys.argv[2], sys.argv[3]
right = os.environ.get("HDR_RIGHT", "EDEXCEL IAL HISTORY · WHI02/1C RUSSIA")
left_f = os.environ.get("FTR_LEFT", "THEME 1 / READ · EXPLAIN · ARGUE")
st = "font-family:DejaVu Sans;font-size:7.5pt;color:#625747;width:100%;padding:0 17mm;display:flex;justify-content:space-between"
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto("file://" + os.path.abspath(src)); pg.wait_for_timeout(400)
    head = f'<div style="{st}"><span>{title}</span><span>{right}</span></div>'
    foot = f'<div style="{st}"><span>{left_f}</span><span style="background:{os.environ.get("ACCENT","#e4572e")};color:#fff;border-radius:3px;padding:1px 6px"><span class="pageNumber"></span></span></div>'
    pg.pdf(path=out, format="A4", print_background=True, display_header_footer=True, header_template=head, footer_template=foot,
           margin={"top":"16mm","bottom":"18mm","left":"17mm","right":"17mm"}, outline=True, tagged=True)
    b.close()
# Underlay a warm-cream page so margins are not white (user: no blue/white designs)
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
from pypdf.generic import DecodedStreamObject, NameObject, DictionaryObject
r = PdfReader(out); w = PdfWriter()
for p in r.pages:
    W, H = float(p.mediabox.width), float(p.mediabox.height)
    bg = PageObject.create_blank_page(width=W, height=H)
    s = DecodedStreamObject(); s.set_data(f"0.984 0.953 0.894 rg 0 0 {W} {H} re f".encode())
    bg[NameObject('/Contents')] = w._add_object(s)
    bg.merge_page(p)
    w.add_page(bg)
w.add_metadata(r.metadata or {})
for o in r.outline or []: pass
with open(out, 'wb') as fh: w.write(fh)

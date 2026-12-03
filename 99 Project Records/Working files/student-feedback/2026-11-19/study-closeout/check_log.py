from pathlib import Path
import json
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')
root = Path.cwd()
work = Path(__file__).parent
sys.path.insert(0, str(root / '99 Project Records/Working files/student-feedback/2026-11-09/runtime-deps'))
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image, ImageDraw, ImageChops

log = root / '05 Shared Guides and Study Log/03 Study Session Log'
current_path = log / 'History Study Session Log.pdf'
before_path = work / 'before' / current_path.relative_to(root)
current = PdfReader(current_path)
old = PdfReader(before_path)
assert len(current.pages) == 26 and len(old.pages) == 24
def norm(s):
    return re.sub(r'Updated (18|19) November 2026', '', s).strip()
for i in range(1, 24):
    assert norm(current.pages[i].extract_text()) == norm(old.pages[i].extract_text()), f'Historical page {i+1} changed'
new_text = '\n'.join(p.extract_text() for p in current.pages[24:])
for expected in ['2 hours of independent study', 'Friday 20 November 2026', 'A divided society', 'Callaghan paragraph']:
    assert re.sub(r'\s+', '', expected).lower() in re.sub(r'\s+', '', new_text).lower(), expected
assert '32 h 50 min' in re.sub(r'\s+', ' ', current.pages[0].extract_text())

out = work / 'pages'
out.mkdir(exist_ok=True)
pdf = pdfium.PdfDocument(str(current_path))
old_pdf = pdfium.PdfDocument(str(before_path))
images = []
unchanged_renders = []
for i in range(len(pdf)):
    page = pdf[i]
    im = page.render(scale=1.25).to_pil().convert('RGB')
    im.save(out / f'page-{i+1:02d}.png')
    images.append(im)
    if 1 <= i < 24:
        old_im = old_pdf[i].render(scale=1.25).to_pil().convert('RGB')
        box = (0, 48, im.width, im.height-48)
        assert im.size == old_im.size
        same = ImageChops.difference(im.crop(box), old_im.crop(box)).getbbox() is None
        unchanged_renders.append({'page': i+1, 'body_pixels_identical': same})
for start in range(0, len(images), 6):
    batch = images[start:start+6]
    sheet = Image.new('RGB', (1110, 1090), '#fff8ea')
    draw = ImageDraw.Draw(sheet)
    for j, im in enumerate(batch):
        thumb = im.copy()
        thumb.thumbnail((350, 505))
        x = 10 + (j % 3)*370
        y = 25 + (j // 3)*545
        sheet.paste(thumb, (x,y))
        draw.text((x,y-18), f'Page {start+j+1}', fill='#111111')
    sheet.save(work / f'contact-{start//6+1}.png')

data = json.loads((log / 'sessions.json').read_text(encoding='utf-8'))
assert len([s for s in data['sessions'] if s['date']=='2026-11-19']) == 1
previous = json.loads((work / 'before' / (log / 'sessions.json').relative_to(root)).read_text(encoding='utf-8'))
assert data['sessions'][:-1] == previous['sessions']
report = json.loads((work / 'verification.json').read_text(encoding='utf-8'))
report.update({'pdf_pending': False, 'pdf_pages': len(pdf), 'all_pages_rendered': True,
               'historical_pages_2_to_24_text_unchanged': True,
               'historical_body_render_comparison': unchanged_renders,
               'visual_review': 'Rendered; visual inspection of contact sheets and changed pages pending.'})
(work / 'verification.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'pages':len(pdf),'historical_pages_text_identical':23,
                  'historical_page_bodies_pixel_identical':sum(x['body_pixels_identical'] for x in unchanged_renders),
                  'new_pages':[25,26],'contact_sheets':5}))

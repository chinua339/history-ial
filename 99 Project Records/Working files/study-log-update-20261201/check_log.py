from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
WORK = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(ROOT / '99 Project Records/Working files/student-feedback/2026-11-09/runtime-deps'))
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image, ImageDraw, ImageChops

path = ROOT / '05 Shared Guides and Study Log/03 Study Session Log/History Study Session Log.pdf'
old_path = WORK / 'before' / path.relative_to(ROOT)
current = PdfReader(path)
old = PdfReader(old_path)
assert len(current.pages) == 27
def clean(text):
    return re.sub(r'\s+', ' ', re.sub(r'Updated (19 November|1 December) 2026', '', text)).strip()
for i in range(1, 24):
    assert clean(current.pages[i].extract_text()) == clean(old.pages[i].extract_text()), f'Unexpected change on page {i+1}'
first = clean(current.pages[0].extract_text())
last = clean(current.pages[-1].extract_text())
for expected in ['39 h 20 min', '27 h 20 min', 'Tutor: 12 h', '23–29 November: 0 independent; 4 tutor hours']:
    assert expected in first, expected
for expected in ['Monday 23 November', 'Tuesday 24 November', 'Thursday 26 November', '4 h', '0 h', '39 h 20 min', 'Chapter 08']:
    assert expected in last, expected

pages_dir = WORK / 'pages'
pages_dir.mkdir(exist_ok=True)
pdf = pdfium.PdfDocument(str(path))
old_pdf = pdfium.PdfDocument(str(old_path))
images = []
unchanged = []
for i in range(len(pdf)):
    im = pdf[i].render(scale=1.25).to_pil().convert('RGB')
    im.save(pages_dir / f'page-{i+1:02d}.png')
    images.append(im)
    if 1 <= i < 24:
        old_im = old_pdf[i].render(scale=1.25).to_pil().convert('RGB')
        crop = (0, 48, im.width, im.height - 48)
        unchanged.append(im.size == old_im.size and ImageChops.difference(im.crop(crop), old_im.crop(crop)).getbbox() is None)

for start in range(0, len(images), 6):
    sheet = Image.new('RGB', (1110, 1090), '#fff8ea')
    draw = ImageDraw.Draw(sheet)
    for j, im in enumerate(images[start:start+6]):
        thumb = im.copy()
        thumb.thumbnail((350, 505))
        x, y = 10 + (j % 3)*370, 25 + (j // 3)*545
        sheet.paste(thumb, (x, y))
        draw.text((x, y-18), f'Page {start+j+1}', fill='#111111')
    sheet.save(WORK / f'contact-{start//6+1}.png')

report = json.loads((WORK / 'verification.json').read_text(encoding='utf-8'))
report.update({'pdf_pending': False, 'pdf_pages': len(pdf), 'all_pages_rendered': True,
               'historical_pages_2_to_24_text_unchanged': True,
               'historical_page_bodies_pixel_identical': sum(unchanged),
               'visual_review': 'Contact sheets and updated pages awaiting inspection.'})
(WORK / 'verification.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
print(json.dumps(report))
for i in [0, 24, 25, 26]:
    print(f'PAGE {i+1}: ' + clean(current.pages[i].extract_text())[:450])

from pathlib import Path
import json, shutil, hashlib
from PIL import Image, ImageOps, ImageDraw
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from pypdf import PdfReader
import pypdfium2 as pdfium

ROOT = Path(__file__).resolve().parents[4]
WORK = Path(__file__).parent
SRC = Path('C:/Users/chinu/Downloads/Te bolor and recalie goereds pared staller.pdf')
OUT = ROOT / '01 Unit 1 - Britain 1964-90/03 My Answers and Feedback/2026-11-13 - Labour and Conservative policies 1964-74'
OUT.mkdir(parents=True, exist_ok=True)
original = OUT / '2026-11-13 Britain - Labour and Conservative policies 1964-74 (original scan).pdf'
if not original.exists(): shutil.copy2(SRC, original)
assert hashlib.sha256(original.read_bytes()).digest() == hashlib.sha256(SRC.read_bytes()).digest()
dest = OUT / 'Chinua - History IAL - Labour and Conservative policies 1964-74 - 13 November 2026.pdf'
assert not dest.exists()
images = []
for i in range(1, 9):
    source = WORK / f'essay-1964-74-review/essay-{i}.png'
    img = Image.open(source).convert('RGB')
    jpg = WORK / f'essay-page-{i}.jpg'
    img.save(jpg, quality=92, subsampling=0, optimize=True)
    scale = min(455/img.width, 580/img.height)
    images.append({'page': i, 'path': str(jpg), 'width': img.width, 'height':img.height, 'doc_width':round(img.width*scale,2), 'doc_height':round(img.height*scale,2)})
c = canvas.Canvas(str(dest), pagesize=A4, pageCompression=1)
c.setTitle('Labour and Conservative policies, 1964-74 - Chinua - 13 November 2026')
c.setAuthor('Chinua')
for entry in images:
    w,h = A4
    factor = min((w-24)/entry['width'],(h-24)/entry['height'])
    iw,ih=entry['width']*factor,entry['height']*factor
    c.drawImage(entry['path'],(w-iw)/2,(h-ih)/2,iw,ih)
    c.showPage()
c.save()
assert len(PdfReader(dest).pages)==8
renderdir=WORK/'submission-check'
renderdir.mkdir(exist_ok=True)
pdf=pdfium.PdfDocument(str(dest))
thumbs=[]
for i,page in enumerate(pdf):
    image=page.render(scale=1.5).to_pil().convert('RGB')
    image.save(renderdir/f'page-{i+1}.png')
    image.thumbnail((320,460))
    thumb=Image.new('RGB',(340,490),'#eeeeee')
    thumb.paste(image,((340-image.width)//2,22))
    ImageDraw.Draw(thumb).text((10,5),f'Page {i+1}',fill='black')
    thumbs.append(thumb)
sheet=Image.new('RGB',(1360,980),'white')
for i,thumb in enumerate(thumbs):sheet.paste(thumb,((i%4)*340,(i//4)*490))
sheet.save(renderdir/'all-pages.jpg',quality=92)
manifest={'source':str(SRC),'original_copy':str(original),'email_pdf':str(dest),'pages':8,'bytes':dest.stat().st_size,'images':images}
(WORK/'submission-files.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print(json.dumps(manifest))

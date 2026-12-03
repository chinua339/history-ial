from pathlib import Path
import json, hashlib, sys, re
from pypdf import PdfReader
from PIL import Image, ImageDraw
import pypdfium2 as pdfium

sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parents[4]
WORK=Path(__file__).parent
LOG=ROOT/'05 Shared Guides and Study Log/03 Study Session Log'
current=json.loads((LOG/'sessions.json').read_text(encoding='utf-8'))['sessions']
before=json.loads((WORK/'before-duration-update'/LOG.relative_to(ROOT)/'sessions.json').read_text(encoding='utf-8'))['sessions']
assert current[:3]==before[:3]
assert len(current)==4 and sum(s['estimated_hours'] for s in current)==13
assert current[-1]['independent_hours']==1 and current[-1]['tutor_hours']==1.5
pdf=LOG/'History Study Session Log.pdf'
rd=PdfReader(pdf)
all_text=re.sub(r'\s+', ' ', ' '.join(p.extract_text() or '' for p in rd.pages))
for phrase in ['10 November 2026', '1 hour independent revision', '1.5 hours with the tutor', 'approximately 13 hours', 'Ognev']:
    assert phrase.casefold() in all_text.casefold(), phrase
assert '\ufffd' not in all_text
build=json.loads(pdf.with_suffix('.build.json').read_text(encoding='utf-8'))
for key,path in [('source_sha256',pdf.with_suffix('.html')),('output_sha256',pdf)]:
    assert build[key]==hashlib.sha256(path.read_bytes()).hexdigest()
out=WORK/'render-log-confirmed';out.mkdir(exist_ok=True)
doc=pdfium.PdfDocument(str(pdf));images=[]
for i in range(len(doc)):
    im=doc[i].render(scale=1.25).to_pil().convert('RGB')
    im.save(out/f'page-{i+1:02d}.png')
    im.thumbnail((595,842));images.append(im)
for i in range(0,len(images),3):
    group=images[i:i+3]
    sheet=Image.new('RGB',(595*len(group),872),'#fff8ea');draw=ImageDraw.Draw(sheet)
    for j,im in enumerate(group):
        draw.text((595*j+12,8),f'Page {i+j+1}',fill='#111111');sheet.paste(im,(595*j,30))
    sheet.save(out/f'sheet-{i//3+1:02d}.png')
result={'prior_sessions_preserved':True,'hours_today':2.5,'hours_total':13,'pages':len(rd.pages),'hashes_match':True,'characters_per_page':[len(p.extract_text() or '') for p in rd.pages]}
(WORK/'checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result))

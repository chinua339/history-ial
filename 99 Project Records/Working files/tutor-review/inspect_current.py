from pathlib import Path
import json, hashlib
from pypdf import PdfReader
from PIL import Image, ImageOps, ImageDraw

root=Path.cwd()
out=root/'work/tutor-review'
txt=out/'text'
txt.mkdir(exist_ok=True)
files=list((root/'04 Revision Booklets/Britain').glob('*.pdf'))+list((root/'04 Revision Booklets/Russia').glob('*.pdf'))
files += [root/'05 Recall and Workbooks/Britain Evidence Bank.pdf',root/'05 Recall and Workbooks/Russia Evidence Bank.pdf']
records=[]
for p in files:
    r=PdfReader(p)
    pages=[x.extract_text() or '' for x in r.pages]
    (txt/(p.stem+'.txt')).write_text('\n'.join(f'=== PDF PAGE {i+1} ===\n{x}' for i,x in enumerate(pages)),encoding='utf-8')
    records.append({'file':str(p.relative_to(root)),'pages':len(pages),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(out/'current-materials.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
for course,series in [('Unit 1 Britain','June 2022'),('Unit 1 Britain','June 2024'),('Unit 1 Britain','January 2024'),('Unit 2 Russia','January 2025'),('Unit 2 Russia','June 2025'),('Unit 2 Russia','January 2024'),('Unit 2 Russia','June 2023'),('Unit 2 Russia','January 2019')]:
    for kind in ['Question paper','Mark scheme','Examiner report']:
        p=root/'03 Past Papers'/course/series/(kind+'.pdf')
        r=PdfReader(p)
        (txt/(course+' '+series+' '+kind+'.txt')).write_text('\n'.join(f'=== PDF PAGE {i+1} ===\n'+(page.extract_text() or '') for i,page in enumerate(r.pages)),encoding='utf-8')
for label,nums in [('first',range(1,7)),('last',range(7,11))]:
    canvas=Image.new('RGB',(1020,720*((len(nums)+1)//2)), '#ddd')
    draw=ImageDraw.Draw(canvas)
    for j,n in enumerate(nums):
        im=Image.open(out/f'formatted-{n:02}.png')
        im.thumbnail((490,680))
        x=10+(j%2)*510;y=25+(j//2)*720
        canvas.paste(im,(x,y));draw.text((x,y-19),f'Page {n}',fill='black')
    canvas.save(out/(label+'-pages.jpg'))
print(json.dumps({'current_pdfs':len(records),'pages':sum(x['pages'] for x in records)},indent=2))

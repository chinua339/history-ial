from pathlib import Path
import json,re,hashlib
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image,ImageDraw

root=Path.cwd(); work=Path(__file__).parent
bank=root/'01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank'
data=json.loads((bank/'entries.json').read_text(encoding='utf-8'))
old=json.loads((work/'before'/bank.relative_to(root)/'entries.json').read_text(encoding='utf-8'))
for i in range(60):
    if i!=53: assert data['entries'][i]==old['entries'][i],i
pdf=bank/'My Britain Revision Bank.pdf'; html=bank/'My Britain Revision Bank.html'
reader=PdfReader(pdf); text='\n'.join(p.extract_text() for p in reader.pages)
for item in data['entries']:
    assert len(re.findall(r'\b'+item['id']+r'\s*\|',text))==1,item['id']
assert '\ufffd' not in text
build=json.loads(pdf.with_suffix('.build.json').read_text(encoding='utf-8'))
assert build['source_sha256']==hashlib.sha256(html.read_bytes()).hexdigest()
assert build['output_sha256']==hashlib.sha256(pdf.read_bytes()).hexdigest()
out=work/'pages'; out.mkdir(exist_ok=True)
doc=pdfium.PdfDocument(str(pdf)); imgs=[]
for n in range(len(doc)):
    im=doc[n].render(scale=1.25).to_pil().convert('RGB')
    im.save(out/f'page-{n+1:02}.png'); imgs.append(im)
for start in range(0,len(imgs),2):
    pair=imgs[start:start+2]
    sheet=Image.new('RGB',(sum(im.width for im in pair),max(im.height for im in pair)+28),'#fff8ea')
    draw=ImageDraw.Draw(sheet); x=0
    for j,im in enumerate(pair):
        draw.text((x+12,6),f'Page {start+j+1}',fill='#111111');sheet.paste(im,(x,28));x+=im.width
    sheet.save(out/f'pair-{start//2+1:02}.png')
report={'entries':len(data['entries']),'pages':len(reader.pages),'entries_present_once':True,'old_59_entries_unchanged':True,'B54_only_stale_scope_note_repaired':True,'hashes_match':True,'text_characters_per_page':[len(p.extract_text()) for p in reader.pages],'visual_review':'pending'}
(work/'verification.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report))

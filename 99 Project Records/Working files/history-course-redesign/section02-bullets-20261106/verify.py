from pathlib import Path
from html.parser import HTMLParser
from pypdf import PdfReader
from PIL import Image, ImageChops, ImageDraw
import json, re, unicodedata

d = Path(__file__).parent
stem = '01 - The Britain Wilson inherited'
class Blocks(HTMLParser):
    def __init__(self):
        super().__init__(); self.blocks=[]; self.tag=None; self.buf=[]; self.gloss=None; self.glosses=[]
    def handle_starttag(self,t,a):
        if t=='aside' and 'gloss' in dict(a).get('class','').split(): self.gloss=[]
        if t in ('p','li') and self.tag is None: self.tag=t; self.buf=[]
    def handle_data(self,s):
        if self.tag: self.buf.append(s)
        if self.gloss is not None: self.gloss.append(s)
    def handle_endtag(self,t):
        if t==self.tag: self.blocks.append(''.join(self.buf)); self.tag=None
        if t=='aside' and self.gloss is not None: self.glosses.append(''.join(self.gloss)); self.gloss=None
def normal(s):
    return ''.join(c.lower() for c in unicodedata.normalize('NFKD',s).replace('\u02bc','') if c.isalnum())
p=Blocks();p.feed((d/(stem+'.html')).read_text(encoding='utf-8'))
doc=PdfReader(d/(stem+'.pdf'))
lines=[]
for i,pg in enumerate(doc.pages,1):
    page_lines=pg.extract_text().splitlines()
    if page_lines and page_lines[-1].strip()==str(i): page_lines.pop()
    lines.extend(l for l in page_lines if not l.startswith(('Britain 1964','Chapter 01 - The Britain Wilson inherited')))
full=normal(' '.join(lines))
for gloss in p.glosses:
    key=normal(gloss)
    if full.count(key)==1: full=full.replace(key,'',1)
fail=[b[:130] for b in p.blocks if len(normal(b))>35 and full.count(normal(b))!=1]
imgs=sorted((d/'pages').glob('page-*.png'))
changed=[]
for i,f in enumerate(imgs,1):
    a=Image.open(f).convert('RGB'); b=Image.open(d/'original-pages'/f.name).convert('RGB')
    if a.size!=b.size or ImageChops.difference(a,b).getbbox(): changed.append(i)
for start in range(0,len(imgs),4):
    sheet=Image.new('RGB',(1400,1980),'#d6d1c9'); draw=ImageDraw.Draw(sheet)
    for j,f in enumerate(imgs[start:start+4]):
        im=Image.open(f).convert('RGB'); im.thumbnail((680,960))
        x=(j%2)*700+10;y=(j//2)*990+25
        sheet.paste(im,(x,y));draw.text((x,y-18),f'Page {start+j+1}',fill='black')
    sheet.save(d/'pages'/f'contact-{start//4+1}.jpg')
report={'pages':len(doc.pages),'teaching_blocks':len(p.blocks),'missing_or_duplicated_blocks':fail,'pages_visually_changed':changed,'unchanged_pages_identical_at_1200px':len(imgs)-len(changed)}
(d/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
assert not fail, 'Text retention failed'

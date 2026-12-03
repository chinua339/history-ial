from pathlib import Path
from urllib.parse import unquote, urlparse
from html.parser import HTMLParser
import json, hashlib, re
import pypdfium2 as pdfium
from pypdf import PdfReader
from PIL import Image, ImageOps, ImageDraw
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[4]
WORK=Path(__file__).parent
BANK=ROOT/'01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank'
LOG=ROOT/'05 Shared Guides and Study Log/03 Study Session Log'
results={}
entries=json.loads((BANK/'entries.json').read_text(encoding='utf-8'))['entries']
old_entries=json.loads((WORK/'before'/BANK.relative_to(ROOT)/'entries.json').read_text(encoding='utf-8'))['entries']
assert entries[:36]==old_entries and len(entries)==60
sessions=json.loads((LOG/'sessions.json').read_text(encoding='utf-8'))['sessions']
assert len(sessions)==2 and sum(x['estimated_hours'] for x in sessions)==6.5
assert sessions[1]['chapter_04_studied'] is False
results['data']={'old_36_entries_preserved':True,'total_entries':60,'sessions':2,'total_hours':6.5}

class Links(HTMLParser):
    def __init__(self): super().__init__(); self.links=[]
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k in ('href','src') and v: self.links.append(v)

for label,folder,stem in [('bank',BANK,'My Britain Revision Bank'),('log',LOG,'History Study Session Log')]:
    pdf=folder/(stem+'.pdf'); html=folder/(stem+'.html')
    reader=PdfReader(pdf); text='\n'.join(p.extract_text() for p in reader.pages)
    assert '\ufffd' not in text
    if label=='bank':
        for x in entries: assert len(re.findall(r'\b'+x['id']+r'\s*\|',text))==1, x['id']
    else:
        for value in ['6.5','2.5','8 November','Chapter 04','4%']: assert value in text,value
    m=json.loads(pdf.with_suffix('.build.json').read_text(encoding='utf-8'))
    assert m['source_sha256']==hashlib.sha256(html.read_bytes()).hexdigest()
    assert m['output_sha256']==hashlib.sha256(pdf.read_bytes()).hexdigest()
    links=Links();links.feed(html.read_text(encoding='utf-8'))
    for link in links.links:
        if link.startswith('file:///'):
            path=Path(unquote(urlparse(link).path.lstrip('/')))
            assert path.exists(),path
    renderdir=WORK/('render-'+label);renderdir.mkdir(exist_ok=True)
    doc=pdfium.PdfDocument(str(pdf))
    imgs=[]
    for n in range(len(doc)):
        im=doc[n].render(scale=1.3).to_pil().convert('RGB')
        im.save(renderdir/f'page-{n+1:02d}.png');imgs.append(im)
    for n in range(0,len(imgs),2):
        pair=imgs[n:n+2];w=sum(x.width for x in pair);h=max(x.height for x in pair)+30
        contact=Image.new('RGB',(w,h),'#fff8ea');draw=ImageDraw.Draw(contact);left=0
        for j,im in enumerate(pair):
            draw.text((left+15,8),f'{label} page {n+j+1}',fill='#111111');contact.paste(im,(left,30));left+=im.width
        contact.save(renderdir/f'pair-{n//2+1:02d}.png')
    results[label]={'pages':len(reader.pages),'entries_once':label=='bank','links_resolve':True,'hashes_match':True,'characters_per_page':[len(p.extract_text()) for p in reader.pages]}

with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    page=browser.new_page(viewport={'width':600,'height':900})
    for label,folder,stem in [('bank',BANK,'My Britain Revision Bank'),('log',LOG,'History Study Session Log')]:
        page.goto((folder/(stem+'.html')).as_uri(),wait_until='networkidle')
        page.evaluate('document.fonts.ready')
        sizes=page.evaluate('({width:innerWidth,content:document.documentElement.scrollWidth})')
        assert sizes['content']<=sizes['width'],sizes
        results[label]['fits_600px']=True
    browser.close()
(WORK/'checks.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
print(json.dumps(results))

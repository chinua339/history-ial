from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
import json,re,hashlib,sys
from PIL import Image,ImageDraw
from pypdf import PdfReader
import pypdfium2 as pdfium
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parents[4]; WORK=Path(__file__).parent
BANK=ROOT/'02 Unit 2 - Russia 1917-91/02 Revision Banks/01 My Russia Revision Bank'
LOG=ROOT/'05 Shared Guides and Study Log/03 Study Session Log'
entries=json.loads((BANK/'entries.json').read_text(encoding='utf-8'))['entries']
sessions=json.loads((LOG/'sessions.json').read_text(encoding='utf-8'))['sessions']
before=json.loads((WORK/'before'/LOG.relative_to(ROOT)/'sessions.json').read_text(encoding='utf-8'))['sessions']
assert sessions[:2]==before
assert len(entries)==20 and len(sessions)==3
assert sum(x['estimated_hours'] for x in sessions)==10.5
assert sessions[2]['independent_hours']==2 and sessions[2]['tutor_hours']==1
results={'records':{'prior_sessions_preserved':True,'russia_entries':20,'total_hours':10.5}}
class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[]
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k in ('href','src') and v:self.links.append(v)
for label,folder,stem in [('bank',BANK,'My Russia Revision Bank'),('log',LOG,'History Study Session Log')]:
    pdf=folder/(stem+'.pdf'); html=folder/(stem+'.html')
    rd=PdfReader(pdf);text=re.sub(r'\s+',' ','\n'.join(p.extract_text() for p in rd.pages))
    assert '\ufffd' not in text
    if label=='bank':
        for x in entries:assert len(re.findall(r'\b'+x['id']+r'\s*\|',text))==1,x['id']
    else:
        for value in ['10.5','2 hours independent','1 hour with','transcription did not load']:assert value in text,value
    mf=json.loads(pdf.with_suffix('.build.json').read_text(encoding='utf-8'))
    assert mf['source_sha256']==hashlib.sha256(html.read_bytes()).hexdigest()
    assert mf['output_sha256']==hashlib.sha256(pdf.read_bytes()).hexdigest()
    renderdir=WORK/('render-'+label);renderdir.mkdir(exist_ok=True)
    doc=pdfium.PdfDocument(str(pdf));imgs=[]
    for n in range(len(doc)):
        im=doc[n].render(scale=1.25).to_pil().convert('RGB');im.save(renderdir/f'page-{n+1:02d}.png');imgs.append(im)
    for n in range(0,len(imgs),3):
        group=imgs[n:n+3];thumbs=[]
        for im in group:
            cp=im.copy();cp.thumbnail((595,842));thumbs.append(cp)
        sheet=Image.new('RGB',(595*len(thumbs),872),'#fbf3e4');draw=ImageDraw.Draw(sheet)
        for j,im in enumerate(thumbs):draw.text((595*j+15,8),f'{label} page {n+j+1}',fill='#111111');sheet.paste(im,(595*j,30))
        sheet.save(renderdir/f'sheet-{n//3+1:02d}.png')
    results[label]={'pages':len(rd.pages),'characters_per_page':[len(p.extract_text()) for p in rd.pages],'entries_once':label=='bank','hashes_match':True}
htmls=[BANK/'My Russia Revision Bank.html',LOG/'History Study Session Log.html',ROOT/'00 START HERE.html',ROOT/'02 Unit 2 - Russia 1917-91/00 START HERE.html',ROOT/'02 Unit 2 - Russia 1917-91/99 Reading Views and Course Sources/Russia - Course home.html']
for p in htmls:
    links=Links();links.feed(p.read_text(encoding='utf-8'))
    for link in links.links:
        if link.startswith('file:///'):assert Path(unquote(urlparse(link).path.lstrip('/'))).exists(),link
        elif not urlparse(link).scheme and not link.startswith('#'):assert (p.parent/unquote(link.split('#')[0])).exists(),link
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='msedge',headless=True)
    page=browser.new_page(viewport={'width':600,'height':900})
    for p in htmls[:2]:
        page.goto(p.as_uri(),wait_until='networkidle');page.evaluate('document.fonts.ready')
        sizes=page.evaluate('({width:innerWidth,content:document.documentElement.scrollWidth})')
        assert sizes['content']<=sizes['width'],sizes
    browser.close()
results['navigation']={'links_resolve':True,'bank_and_log_fit_600px':True}
(WORK/'checks.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
print(json.dumps(results))

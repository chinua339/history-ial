from pathlib import Path
import json, hashlib
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image

ROOT=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK=Path(__file__).parent
LOG=ROOT/'05 Shared Guides and Study Log/03 Study Session Log'
sessions=json.loads((LOG/'sessions.json').read_text(encoding='utf-8'))['sessions']
assert len(sessions)==2 and sessions[1]['estimated_hours']==3.5
assert sum(s['estimated_hours'] for s in sessions)==7.5
assert sessions[1]['chapter_05_studied'] and not sessions[1]['chapter_04_studied']
html=LOG/'History Study Session Log.html';pdf=html.with_suffix('.pdf')
m=json.loads(pdf.with_suffix('.build.json').read_text(encoding='utf-8'))
assert m['source_sha256']==hashlib.sha256(html.read_bytes()).hexdigest()
assert m['output_sha256']==hashlib.sha256(pdf.read_bytes()).hexdigest()
pages=PdfReader(pdf).pages
text='\n'.join(p.extract_text() for p in pages)
for required in ['7.5','3.5','Additional hour','46.4','Chapter 04','Selsdon','Hong Kong']:
    assert required.lower() in text.lower(),required
class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k in ('href','src') and v and v.startswith('file:///'):
                assert Path(unquote(urlparse(v).path.lstrip('/'))).exists(),v
Links().feed(html.read_text(encoding='utf-8'))
for path in ['00 START HERE.html','01 Unit 1 - Britain 1964-90/00 START HERE.html','01 Unit 1 - Britain 1964-90/99 Reading Views and Course Sources/Britain - Course home.html']:
    s=(ROOT/path).read_text(encoding='utf-8');assert '3.5 hours' in s,path
doc=pdfium.PdfDocument(str(pdf));ims=[]
for i in range(len(doc)):
    im=doc[i].render(scale=1.3).to_pil().convert('RGB');im.save(WORK/f'page-{i+1}.png');ims.append(im)
for i in range(0,len(ims),2):
    pair=ims[i:i+2];out=Image.new('RGB',(sum(p.width for p in pair),max(p.height for p in pair)), '#fff8ea');x=0
    for im in pair:out.paste(im,(x,0));x+=im.width
    out.save(WORK/f'pair-{i+1}.png')
result={'today_hours':3.5,'total_hours':7.5,'pages':len(doc),'hashes_match':True,'local_links_resolve':True,'navigation_updated':True,'page_text_lengths':[len(p.extract_text()) for p in pages]}
(WORK/'checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result))

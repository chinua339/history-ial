from pathlib import Path
from html.parser import HTMLParser
from pypdf import PdfReader
import argparse,re,unicodedata,json,hashlib
class Blocks(HTMLParser):
 def __init__(self): super().__init__();self.blocks=[];self.tag=None;self.buf=[];self.glosses=[];self.gloss=None
 def handle_starttag(self,t,a):
  if t=='aside' and 'gloss' in dict(a).get('class','').split():self.gloss=[]
  if t in ('p','li') and self.tag is None:self.tag=t;self.buf=[]
 def handle_data(self,s):
  if self.tag:self.buf.append(s)
  if self.gloss is not None:self.gloss.append(s)
 def handle_endtag(self,t):
  if t==self.tag:self.blocks.append(''.join(self.buf));self.tag=None
  if t=='aside' and self.gloss is not None:self.glosses.append(''.join(self.gloss));self.gloss=None
def normal(s):return ''.join(c.lower() for c in unicodedata.normalize('NFKD',s).replace('\u02bc','') if c.isalnum())
ap=argparse.ArgumentParser();ap.add_argument('folder',type=Path);args=ap.parse_args();reports=[]
for pdf in args.folder.glob('*.pdf'):
 html=pdf.with_suffix('.html');p=Blocks();p.feed(html.read_text(encoding='utf-8-sig'));doc=PdfReader(pdf)
 lines=[l for page in doc.pages for l in page.extract_text().splitlines() if not l.startswith(('Britain 1964','Russia 1917')) and l.strip()!='Source questions' and not re.fullmatch(r'Chapter \d{2}(?: - Recall and reasoning)?',l.strip()) and not re.fullmatch(r'\s*\d+\s*',l)]
 full=normal(' '.join(lines));fail=[]
 # PDF extraction may put a floating marginal gloss before a continued paragraph.
 # Remove only the complete, verified-once gloss string before checking main prose.
 for gloss in p.glosses:
  key=normal(gloss)
  if full.count(key)==1:full=full.replace(key,'',1)
 for b in p.blocks:
  key=normal(b)
  if len(key)>35 and full.count(key)!=1:fail.append({'text':b[:170],'count':full.count(key)})
 reports.append({'file':pdf.name,'pages':len(doc.pages),'blocks':len(p.blocks),'failures':fail,'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest()})
(args.folder/'text-retention.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(reports,ensure_ascii=False,indent=2))
if any(r['failures'] for r in reports):raise SystemExit(1)

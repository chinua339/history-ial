from pathlib import Path
from html.parser import HTMLParser
from pypdf import PdfReader
import argparse, re, unicodedata, shutil, json, datetime, hashlib
root=Path(__file__).resolve().parents[2]
ap=argparse.ArgumentParser();ap.add_argument('number',type=int);ap.add_argument('--review',required=True);args=ap.parse_args()
n=f'{args.number:02}';work=root/'work/history-course-redesign'
staged=work/'companion-revisions'/n
html=staged/(n+' - Recall and reasoning.html');pdf=html.with_suffix('.pdf')
body=(work/f'codex-companions/ch{n}-body.html').read_text(encoding='utf-8')
class Blocks(HTMLParser):
    def __init__(self):super().__init__();self.blocks=[];self.tag=None;self.buf=[]
    def handle_starttag(self,tag,attrs):
        if tag in ('p','li') and self.tag is None:self.tag=tag;self.buf=[]
    def handle_data(self,data):
        if self.tag:self.buf.append(data)
    def handle_endtag(self,tag):
        if tag==self.tag:self.blocks.append(''.join(self.buf));self.tag=None
def normal(text):
    text=unicodedata.normalize('NFKD',text).replace('ﬁ','fi').replace('ﬂ','fl').replace('\u02bc','')
    return ''.join(c.lower() for c in text if c.isalnum())
doc=PdfReader(pdf)
lines=[]
for page in doc.pages:
    lines.extend(line for line in page.extract_text().splitlines() if not line.startswith(('Britain 1964','Chapter '+n+' -')) and not re.fullmatch(r'\s*\d+\s*',line))
pdftext=normal(' '.join(lines));parser=Blocks();parser.feed(body)
failures=[]
for block in parser.blocks:
    key=normal(block)
    if len(key)>35 and pdftext.count(key)!=1:failures.append({'text':block[:160],'count':pdftext.count(key)})
report={'paragraphs_and_items':len(parser.blocks),'failures':failures,'pages':len(doc.pages),'source_sha256':hashlib.sha256(html.read_bytes()).hexdigest(),'review':args.review,'review_type':'Independent Codex content and all-page visual review as identified in the review note; Claude follow-up pending usage reset'}
(staged/'revision-review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
if failures:raise RuntimeError(str(failures))
dest=root/'04 Revision Booklets/Britain/Rebuilt teaching course'
backup=work/'previous-releases'/datetime.datetime.now().strftime('%Y%m%d-%H%M%S-companion')
backup.mkdir(parents=True,exist_ok=True)
for ext in ('.html','.pdf','.build.json'):
    p=html.with_suffix(ext)
    if p.exists():
        old=dest/p.name
        if old.exists():shutil.copy2(old,backup/old.name)
        shutil.copy2(p,old)
shutil.copytree(staged/'assets',dest/'assets',dirs_exist_ok=True)
m=work/'course_manifest.json';data=json.loads(m.read_text(encoding='utf-8'));data['chapters'][args.number-1]['companion_pages']=len(doc.pages);data['chapters'][args.number-1]['companion_method']='Complete essay-plan walkthrough v1.2.0'
m.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
print('Published companion',n,'pages',len(doc.pages),'verified blocks',len(parser.blocks))

from pathlib import Path
import json,re,unicodedata,subprocess
from pypdf import PdfReader
from PIL import Image,ImageDraw
P=Path(r'C:\Users\chinu\Documents\Codex\History IAL');W=P/'work/britain-key-bank-2026-11-06';O=P/'05 Recall and Workbooks/Britain - Essential evidence bank';pdf=O/'Britain - Essential evidence bank.pdf'
r=PdfReader(pdf);tx=' '.join(p.extract_text() or '' for p in r.pages)
def norm(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).lower())
n=norm(tx);rows=json.loads((W/'combined-bank.json').read_text(encoding='utf-8'));missing=[]
for x in rows:
 for key in ['term','date','evidence','use','limit']:
  if norm(str(x[key])) not in n:missing.append([x['id'],key,x[key]])
report={'pages':len(r.pages),'packets':len(rows),'missing_fields':missing,'words_approx':len(tx.split()),'page_text_lengths':[len(p.extract_text() or '') for p in r.pages]}
(W/'artifact-qa.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='page_text_lengths'},ensure_ascii=False,indent=2))
imgs=W/'final-pages';imgs.mkdir(exist_ok=True)
pop=Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/native/poppler/Library/bin/pdftoppm.exe'
subprocess.run([str(pop),'-scale-to','1250','-png',str(pdf),str(imgs/'page')],check=True,capture_output=True)
files=sorted(imgs.glob('page-*.png'))
for start in range(0,len(files),4):
 sheet=Image.new('RGB',(1800,2580),'#d6d1c9');d=ImageDraw.Draw(sheet)
 for j,path in enumerate(files[start:start+4]):
  im=Image.open(path).convert('RGB');im.thumbnail((880,1230));x=(j%2)*900+10;y=(j//2)*1290+25;sheet.paste(im,(x,y));d.text((x,y-18),path.stem,fill='black')
 sheet.save(imgs/f'contact-{start//4+1:02d}.jpg')
print('Rendered',len(files),'pages')



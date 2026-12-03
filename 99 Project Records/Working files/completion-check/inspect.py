from pathlib import Path
import hashlib,json,re,tarfile,unicodedata,difflib
import pypdfium2 as pdfium
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[2];W=Path(__file__).resolve().parent
(W/'text').mkdir(exist_ok=True);(W/'visual').mkdir(exist_ok=True)
def read(p):
 d=pdfium.PdfDocument(p);out=[]
 for i in range(len(d)):
  page=d[i];tp=page.get_textpage();out.append(tp.get_text_range());tp.close();page.close()
 d.close();return out
def save(name,pg):
 (W/'text'/name).write_text('\n'.join(f'=== PDF PAGE {i+1} ===\n{t}' for i,t in enumerate(pg)),encoding='utf-8')
files=sorted((R/'04 Revision Booklets/Britain').glob('*.pdf'))+[R/'05 Recall and Workbooks/Britain Evidence Bank.pdf']+sorted((R/'04 Revision Booklets/Russia').glob('*.pdf'))+[R/'05 Recall and Workbooks/Russia Evidence Bank.pdf']
manifest=[];sheets=[]
for no,f in enumerate(files):
 pg=read(f);save(f.stem+'.txt',pg)
 manifest.append({'file':str(f.relative_to(R)),'pages':len(pg),'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
 d=pdfium.PdfDocument(f)
 for start in range(0,len(pg),9):
  stop=min(start+9,len(pg));im=Image.new('RGB',(1350,650*((stop-start+2)//3)),'#c6c3bc');dr=ImageDraw.Draw(im)
  for i in range(start,stop):
   page=d[i];pim=page.render(scale=1).to_pil().convert('RGB');page.close();pim.save(W/'visual'/f'{no:02d}-{i+1:02d}.jpg',quality=85);pim.thumbnail((440,615));c=(i-start)%3;row=(i-start)//3
   im.paste(pim,(c*450+(450-pim.width)//2,row*650+28));dr.text((c*450+10,row*650+8),f'{f.stem[:47]} / p{i+1}',fill='black')
  p=W/'visual'/f'contact-{no:02d}-{start+1:02d}.jpg';im.save(p,quality=88);sheets.append(str(p))
 d.close()
 print(f.name,len(pg),flush=True)
(W/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
(W/'sheets.json').write_text(json.dumps(sheets,indent=2),encoding='utf-8')
for short,p in [('Stewart',R/'02 Textbooks and Reading/Unit 1 Britain/British Political History 1945-90 - Consensus and Conflict - Pearson 2010.pdf'),('Clayton',R/'02 Textbooks and Reading/Unit 1 Britain/Mass Media Popular Culture and Social Change in Britain since 1945 - Pearson 2010.pdf'),('spec',R/'01 Official Specification and Guides/Specification - Issue 6.pdf')]:
 save(short+'.txt',read(p));print(short,'extracted',flush=True)
q={}
for f in sorted((R/'03 Past Papers/Unit 1 Britain').glob('*/Question paper.pdf')):
 pg=read(f);qs={}
 for i,t in enumerate(pg):
  s=re.sub(r'\s+',' ',unicodedata.normalize('NFKC',t))
  for n in range(1,5):
   m=re.search(r'(?:^|\s)'+str(n)+r'\s+(?:[‘“\"])?(.*?)(?=\(Total for Question)',s)
   if m:qs[str(n)]={'page':i+1,'text':m.group(1).strip()}
 q[f.parent.name]={'questions':qs,'pages':[{'page':i+1,'text':t} for i,t in enumerate(pg) if 'Total for Question' in t]}
(W/'britain-questions.json').write_text(json.dumps(q,ensure_ascii=False,indent=2),encoding='utf-8')
for series in ['June 2025','January 2024','June 2024']:
 for kind in ['Mark scheme','Examiner report']:
  p=R/'03 Past Papers/Unit 1 Britain'/series/(kind+'.pdf')
  if p.exists():save('Britain '+series+' '+kind+'.txt',read(p))
for country in ['britain','russia']:
 archive=R/f'work/claude-{country}/claude-{country}-build-kit.tar.gz';target=W/f'{country}-source';target.mkdir(exist_ok=True)
 with tarfile.open(archive) as tar:
  for member in tar.getmembers():
   p=(target/member.name).resolve()
   if member.isfile() and p.is_relative_to(target.resolve()):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(tar.extractfile(member).read())
print('Ready',len(manifest),'PDFs',sum(x['pages'] for x in manifest),'pages',flush=True)

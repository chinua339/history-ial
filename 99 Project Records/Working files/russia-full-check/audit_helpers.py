from pathlib import Path
import re,json,pypdfium2 as pdfium
root=Path(__file__).parent
def pages(path):
 t=path.read_text(encoding='utf-8')
 return [(int(n),s) for n,s in re.findall(r'=== PDF PAGE (\d+)(?:;[^=]+)? ===\s*(.*?)(?==== PDF PAGE |\Z)',t,re.S)]
refs=[]
pattern=re.compile(r'\b(Jan(?:uary)?|Jun(?:e)?|Oct(?:ober)?)\s+(20\d{2})\s*Q\s*(\d)\s*(?:\(?([ab])\)?)?',re.I)
for f in root.glob('Russia*.txt'):
 for p,t in pages(f):
  for m in pattern.finditer(t):
   series={'jan':'January','jun':'June','oct':'October'}[m.group(1)[:3].lower()]+' '+m.group(2)
   q=m.group(3)+(m.group(4) or '')
   refs.append({'file':f.name.replace('.txt','.pdf'),'page':p,'series':series,'q':q,'context':t[max(0,m.start()-90):m.end()+120].replace('\n',' ')})
official=json.loads((root/'official-question-pages.json').read_text(encoding='utf-8'))
for r in refs:
 q=official.get(r['series'],{}).get('questions',{}).get(r['q'])
 r['official_question']=q['text'] if q else ('two-part source question' if r['q']=='1' else 'MISSING')
(root/'reference-occurrences.json').write_text(json.dumps(refs,ensure_ascii=False,indent=2),encoding='utf-8')
for r in refs:
 if r['file']=='Russia Evidence Bank.pdf':print(f"p{r['page']} {r['series']} Q{r['q']} | {r['context']} | {r['official_question']}")
print('Explicit references:',len(refs),'unique:',len(set((r['series'],r['q']) for r in refs)))
for file,pgs in [('soviet-statistics-1967',[241,267]),('un-family-1969',[67])]:
 d=pdfium.PdfDocument(root/'external'/(file+'.pdf'))
 for p in pgs:
  page=d[p-1]; page.render(scale=1.5).to_pil().save(root/'visual'/f'{file}-{p}.png')
  tp=page.get_textpage(); print(file,p,tp.get_text_range()[:5000]);tp.close();page.close()
 d.close()

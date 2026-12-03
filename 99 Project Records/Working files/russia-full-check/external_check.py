from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import urllib.request, pypdfium2 as pdfium, re, json
root=Path(__file__).parent
out=root/'external'; out.mkdir(exist_ok=True)
sources={
 'soviet-statistics-1967':'https://www.marxists.org/history/ussr/overview/sovietunion50years.pdf',
 'juviler-family':'https://carlbeckpapers.pitt.edu/ojs/cbp/article/download/12/11',
 'cia-agriculture':'https://www.cia.gov/readingroom/docs/CIA-RDP79B00457A000600110005-1.pdf',
 'un-family-1969':'https://digitallibrary.un.org/record/4080678/files/E_CN.6_SR.534-545-EN.pdf'
}
def get(pair):
 name,url=pair; p=out/(name+'.pdf')
 try:
  if not p.exists():
   req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
   p.write_bytes(urllib.request.urlopen(req,timeout=40).read())
  doc=pdfium.PdfDocument(p); blocks=[]; hits=[]
  for i in range(len(doc)):
   page=doc[i]; tp=page.get_textpage(); t=tp.get_text_range(); blocks.append(f'=== PDF PAGE {i+1} ===\n{t}')
   if re.search(r'178[.,]1|394[.,]4|1968|one.tenth|1966|9.49',t,re.I):
    for m in re.finditer(r'.{0,150}(?:178[.,]1|394[.,]4|1968|one.tenth|1966|9.49).{0,500}',t,re.I|re.S): hits.append({'page':i+1,'text':m.group(0)})
   tp.close(); page.close()
  doc.close(); (out/(name+'.txt')).write_text('\n'.join(blocks),encoding='utf-8')
  return {'name':name,'url':url,'pages':len(blocks),'hits':hits[:18]}
 except Exception as e:return {'name':name,'error':str(e)}
results=list(ThreadPoolExecutor(4).map(get,sources.items()))
(out/'results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
for x in results: print(json.dumps(x,ensure_ascii=False))

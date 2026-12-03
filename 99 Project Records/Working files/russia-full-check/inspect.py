from pathlib import Path
import re, json, unicodedata
import pypdfium2 as pdfium
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[2]
WORK=Path(__file__).resolve().parent
def norm(s):
    return re.sub(r'\s+',' ',unicodedata.normalize('NFKC',s)).strip()

# Re-read the actual question PDFs; keep their page locations and wording.
questions={}
for f in sorted((ROOT/'03 Past Papers'/'Unit 2 Russia').glob('*/Question paper.pdf')):
    doc=pdfium.PdfDocument(str(f)); pages=[]; qs={}
    for i in range(len(doc)):
        tp=doc[i].get_textpage(); text=tp.get_text_range(); tp.close()
        if 'enquiry into' in text or 'Total for Question' in text:
            pages.append({'page':i+1,'text':text})
            t=norm(text)
            for key,pat in [('1a',r'1\s*\(a\)\s*(.*?\?)'),('1b',r'\(b\s*\)\s*(.*?\?)')]:
                m=re.search(pat,t,re.S)
                if m:qs[key]={'page':i+1,'text':m.group(1)}
            for n in [2,3,4]:
                m=re.search(r'(?:EITHER|OR)\s*'+str(n)+r'\.?\s+(.*?)(?=\(Total for Question)',t,re.S)
                if m:qs[str(n)]={'page':i+1,'text':m.group(1)}
    questions[f.parent.name]={'questions':qs,'pages':pages}
(WORK/'official-question-pages.json').write_text(json.dumps(questions,indent=2,ensure_ascii=False),encoding='utf-8')
print('Official questions:',sum(len(v['questions']) for v in questions.values()),'in',len(questions),'files',flush=True)

# Render every current Russia page, then form bounded contact sheets.
manifest=json.loads((WORK/'reviewed-inputs.json').read_text(encoding='utf-8'))
visual=WORK/'visual';visual.mkdir(exist_ok=True)
sheets=[]
for no,record in enumerate(manifest):
    f=ROOT/record['file'];doc=pdfium.PdfDocument(str(f))
    for start in range(0,len(doc),9):
        stop=min(start+9,len(doc));rows=(stop-start+2)//3
        canvas=Image.new('RGB',(1350,rows*650),'#c6c3bc');draw=ImageDraw.Draw(canvas)
        for i in range(start,stop):
            page=doc[i];im=page.render(scale=1.0).to_pil().convert('RGB')
            im.save(visual/f'{no:02d}-{i+1:02d}.jpg',quality=85)
            im.thumbnail((440,615));col=(i-start)%3;row=(i-start)//3
            canvas.paste(im,(col*450+(450-im.width)//2,row*650+28))
            draw.text((col*450+10,row*650+8),f'{f.stem[:47]} / p{i+1}',fill='black')
        out=visual/f'contact-{no:02d}-{start+1:02d}.jpg';canvas.save(out,quality=88);sheets.append(str(out))
    print(f'{len(doc)} pages rendered: {f.name}',flush=True)
(WORK/'contact-sheets.json').write_text(json.dumps(sheets,indent=2),encoding='utf-8')

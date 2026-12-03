from pathlib import Path
import hashlib,json,re
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image,ImageDraw,ImageChops

root=Path.cwd(); work=Path(__file__).parent
paths={
 'log':root/'05 Shared Guides and Study Log/03 Study Session Log/History Study Session Log.pdf',
 'bank':root/'01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank/My Britain Revision Bank.pdf'}
report={}
for name,pdf in paths.items():
    old=work/'before'/pdf.relative_to(root)
    old_doc=pdfium.PdfDocument(str(old)); doc=pdfium.PdfDocument(str(pdf))
    reader=PdfReader(pdf); before=PdfReader(old)
    text='\n'.join(p.extract_text() or '' for p in reader.pages)
    assert '\ufffd' not in text
    build=json.loads(pdf.with_suffix('.build.json').read_text(encoding='utf-8'))
    assert build['source_sha256']==hashlib.sha256(pdf.with_suffix('.html').read_bytes()).hexdigest()
    assert build['output_sha256']==hashlib.sha256(pdf.read_bytes()).hexdigest()
    if name=='bank':
        data=json.loads((pdf.parent/'entries.json').read_text(encoding='utf-8'))
        original=json.loads((old.parent/'entries.json').read_text(encoding='utf-8'))
        assert len(data['entries'])==111 and data['entries'][:101]==original['entries']
        for e in data['entries']:
            assert len(re.findall(r'\b'+e['id']+r'\s*\|',text))==1,e['id']
    else:
        data=json.loads((pdf.parent/'sessions.json').read_text(encoding='utf-8'))
        original=json.loads((old.parent/'sessions.json').read_text(encoding='utf-8'))
        assert data['sessions'][:-1]==original['sessions']
        assert len([s for s in data['sessions'] if s['date']=='2026-11-18'])==1
        assert round(sum(s['estimated_hours'] for s in data['sessions'])*60)==1850
        assert '30 h 50 min' in ' '.join(text.split())
    out=work/'pages'/name; out.mkdir(parents=True,exist_ok=True)
    changed=[]; identical=[]; images=[]
    for n in range(len(doc)):
        im=doc[n].render(scale=1.25).to_pil().convert('RGB')
        im.save(out/f'page-{n+1:02}.png')
        # Ignore running header/footer: the log's date changes on every page.
        same=False
        if n<len(old_doc):
            old_im=old_doc[n].render(scale=1.25).to_pil().convert('RGB')
            region=(0,45,im.width,im.height-40)
            same=im.size==old_im.size and ImageChops.difference(im.crop(region),old_im.crop(region)).getbbox() is None
        (identical if same else changed).append(n+1)
        if not same: images.append((n+1,im))
    for start in range(0,len(images),2):
        pair=images[start:start+2]
        sheet=Image.new('RGB',(sum(im.width for _,im in pair),max(im.height for _,im in pair)+28),'#fff8ea')
        draw=ImageDraw.Draw(sheet); x=0
        for num,im in pair:
            draw.text((x+12,6),f'{name} page {num}',fill='#111111');sheet.paste(im,(x,28));x+=im.width
        sheet.save(out/f'review-{start//2+1:02}.png')
    report[name]={'pages':len(doc),'previous_pages':len(old_doc),'unchanged_body_pages':identical,'changed_or_new_pages':changed,'hashes_match':True,'prior_records_preserved':True,'visual_review':'pending'}
(work/'verification.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report))

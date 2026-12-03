from pathlib import Path
import hashlib,json,re,sys
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image,ImageDraw,ImageChops
from build_paths import ROOT,FOLDERS
sys.path.insert(0,str(ROOT/'99 Project Records/Working files/student-feedback/2026-11-09/runtime-deps'))
from playwright.sync_api import sync_playwright
WORK=Path(__file__).parent; report={}
norm=lambda s:' '.join(s.translate(str.maketrans({'’':"'",'ʼ':"'",'‘':"'",'ﬁ':'fi','ﬂ':'fl'})).split())
for nation,folder in FOLDERS.items():
    entries=json.loads((folder/'entries.json').read_text(encoding='utf-8'))['entries']
    before=json.loads((WORK/'before'/folder.relative_to(ROOT)/'entries.json').read_text(encoding='utf-8'))['entries']
    permitted='B71' if nation=='Britain' else 'R20'
    for e,old in zip(entries,before):
        if e['id']!=permitted:assert e==old,e['id']
    recall=json.loads((folder/'recall.json').read_text(encoding='utf-8'))
    for kind in ['bank','recall']:
        name=f'My {nation} Revision Bank' if kind=='bank' else f'{nation} - Recall first'
        pdf=folder/(name+'.pdf');reader=PdfReader(pdf);text=norm(' '.join(p.extract_text() or '' for p in reader.pages))
        assert '\ufffd' not in text
        if kind=='bank':
            for e in entries:assert len(re.findall(r'\b'+e['id']+r'\s*\|',text))==1,e['id']
        else:
            for q in recall['prompts']:
                assert norm(q['question']) in text,q['id']
                assert norm(q['answer']) in text,q['id']
        build=json.loads(pdf.with_suffix('.build.json').read_text(encoding='utf-8'))
        assert build['source_sha256']==hashlib.sha256(pdf.with_suffix('.html').read_bytes()).hexdigest()
        assert build['output_sha256']==hashlib.sha256(pdf.read_bytes()).hexdigest()
        oldpath=WORK/'before'/pdf.relative_to(ROOT)
        olddoc=pdfium.PdfDocument(str(oldpath)) if oldpath.exists() else None
        doc=pdfium.PdfDocument(str(pdf));out=WORK/'pages'/f'{nation}-{kind}';out.mkdir(parents=True,exist_ok=True)
        changed=[];identical=[];ims=[]
        for i in range(len(doc)):
            im=doc[i].render(scale=1.2).to_pil().convert('RGB');im.save(out/f'page-{i+1:02}.png')
            same=False
            if olddoc is not None and i<len(olddoc):
                oldim=olddoc[i].render(scale=1.2).to_pil().convert('RGB');r=(0,45,im.width,im.height-40)
                same=im.size==oldim.size and ImageChops.difference(im.crop(r),oldim.crop(r)).getbbox() is None
            (identical if same else changed).append(i+1)
            if not same:ims.append((i+1,im))
        for i in range(0,len(ims),2):
            pair=ims[i:i+2];sheet=Image.new('RGB',(sum(im.width for _,im in pair),max(im.height for _,im in pair)+25),'#fbf3e4');d=ImageDraw.Draw(sheet);x=0
            for number,im in pair:d.text((x+12,4),f'{nation} {kind} p{number}',fill='black');sheet.paste(im,(x,25));x+=im.width
            sheet.save(out/f'review-{i//2+1:02}.png')
        report[f'{nation}-{kind}']={'pages':len(doc),'unchanged_body_pages':identical,'changed_pages_to_review':changed,'text_and_hash_checks':True,'visual_review':'pending'}

with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    for nation,folder in FOLDERS.items():
        for width in [320,390,1100]:
            page=browser.new_page(viewport={'width':width,'height':844})
            page.goto((folder/f'{nation} - Recall first.html').as_uri());page.evaluate('document.fonts.ready')
            assert page.locator('details').count()==39
            assert page.locator('details[open]').count()==0
            page.locator('details summary').first.click();assert page.locator('details[open]').count()==1
            page.locator('#show-all').click();assert page.locator('details[open]').count()==39
            assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'),(nation,width)
            page.locator('#hide-all').click();assert page.locator('details[open]').count()==0
            if width==390:page.screenshot(path=str(WORK/f'{nation}-mobile.png'),full_page=False)
            page.close()
    browser.close()
report['interaction']='39 prompts per subject; tap, show all, hide all checked at 320/390/1100px; no horizontal overflow.'
sessions=json.loads((ROOT/'05 Shared Guides and Study Log/03 Study Session Log/sessions.json').read_text(encoding='utf-8'))['sessions']
assert len(sessions)==12 and round(sum(s['estimated_hours'] for s in sessions)*60)==1850
report['study_record']='Unchanged:12 sessions,1850 minutes; no new hours/mastery inferred.'
(WORK/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report))

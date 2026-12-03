"""Render one revised document, check text, and prepare every page for inspection."""
from pathlib import Path
import argparse, collections, hashlib, json, re, subprocess, sys, unicodedata, shutil
work=Path(__file__).resolve().parent
root=work.parents[2]
sys.path.insert(0,str(work/'vendor'))
from bs4 import BeautifulSoup
from pypdf import PdfReader
from PIL import Image, ImageDraw

def normal(s):
    return ''.join(c.lower() for c in unicodedata.normalize('NFKD',s).replace('\u02bc','').replace('\u02bb','') if c.isalnum())
def soup_of(path): return BeautifulSoup(path.read_text(encoding='utf-8-sig'),'html.parser')
def content(soup,ignore_labels=False):
    soup=BeautifulSoup(str(soup),'html.parser')
    for t in soup(['style','script']):t.decompose()
    if ignore_labels:
        for t in soup.select('[data-added-label]'):t.decompose()
    return normal((soup.body or soup).get_text(' ',strip=True))
def process(path,render=True):
    original=root/'work/history-course-redesign/previous-releases/britain-before-developed-points-20261106/Britain/Rebuilt teaching course'/path.name
    old=soup_of(original);new=soup_of(path)
    a,b=content(old),content(new,True)
    if a!=b:
        import difflib
        changes=[{'old':a[i:j][:180],'new':b[k:l][:180]} for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!='equal']
        raise RuntimeError('Original text changed: '+json.dumps(changes[:8],ensure_ascii=False))
    # Let very long explanations cross a page naturally; shorter bullets stay together.
    modified=False
    for li in new.select('ul.teaching-points > li'):
        classes=li.get('class',[])
        if len(li.get_text(' ',strip=True).split())>110 and 'long-point' not in classes:
            li['class']=classes+['long-point'];modified=True
    if modified:path.write_text(str(new),encoding='utf-8')
    pdf=path.with_suffix('.pdf')
    old_pdf=PdfReader(original.with_suffix('.pdf'))
    old_lines=old_pdf.pages[0].extract_text().splitlines()
    right=old_lines[-2] if len(old_lines)>2 and old_lines[-1].strip()=='1' else 'Chapter '+path.name[:2]
    title=new.title.get_text() if new.title else path.stem
    if render:
        cmd=[sys.executable,str(root/'07 Shared Handover/skills/teach-history-from-first-principles/scripts/render_history.py'),str(path),str(pdf),'--right',right,'--title',title]
        run=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8')
        if run.returncode:raise RuntimeError(run.stderr)
    doc=PdfReader(pdf)
    out=work/'review'/path.stem;out.mkdir(parents=True,exist_ok=True)
    labels=[]
    for i,pg in enumerate(doc.pages,1):
        ls=pg.extract_text().splitlines()
        if ls and ls[-1].strip()==str(i):ls.pop()
        labels.extend(l for l in ls if l!=right and l!='Britain 1964–90 · A teaching course')
    full=normal(' '.join(labels))
    gloss_issues=[]
    for t in new.select('aside.gloss'):
        key=normal(t.get_text(' ',strip=True))
        if full.count(key)==1:full=full.replace(key,'',1)
        else:gloss_issues.append(t.get_text(' ',strip=True)[:100])
    blocks=[t for t in new.select('p,li') if not (t.name=='p' and t.find_parent('li'))]
    counts=collections.Counter(normal(t.get_text(' ',strip=True)) for t in blocks)
    missing=[]
    for key,count in counts.items():
        if len(key)>50 and full.count(key)<count:
            missing.append({'text':next(t.get_text(' ',strip=True)[:180] for t in blocks if normal(t.get_text(' ',strip=True))==key),'expected':count,'found':full.count(key)})
    pdftoppm=shutil.which('pdftoppm')
    if not pdftoppm: raise RuntimeError('pdftoppm missing')
    # Remove only generated page/contact images in this document's own review folder.
    assert out.resolve().is_relative_to((work/'review').resolve())
    for pattern in ('page-*.png','contact-*.jpg'):
        for generated in out.glob(pattern):generated.unlink()
    subprocess.run([pdftoppm,'-scale-to','1400','-png',str(pdf),str(out/'page')],check=True,capture_output=True)
    images=sorted(out.glob('page-*.png'))
    assert len(images)==len(doc.pages), 'Stale page images or incomplete render'
    for start in range(0,len(images),4):
        sheet=Image.new('RGB',(1500,2140),'#d6d1c9');draw=ImageDraw.Draw(sheet)
        for j,p in enumerate(images[start:start+4]):
            im=Image.open(p).convert('RGB');im.thumbnail((730,1030))
            x=(j%2)*750+10;y=(j//2)*1070+25
            sheet.paste(im,(x,y));draw.text((x,y-18),f'{path.name[:2]} {"companion" if "Recall" in path.name else "reading"} page {start+j+1}',fill='black')
        sheet.save(out/f'contact-{start//4+1:02}.jpg')
    report={'file':path.name,'source_text_preserved':True,'pages':len(doc.pages),'previous_pages':len(old_pdf.pages),'blocks':len(blocks),'missing_blocks':missing,'gloss_extraction_issues':gloss_issues,'teaching_bullets':len(new.select('ul.teaching-points > li')),'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'html_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'visual_review':'Pending human/agent image inspection'}
    (out/'checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False))
    return not missing

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('filename');p.add_argument('--no-render',action='store_true');args=p.parse_args()
    f=Path(args.filename)
    if not f.is_absolute():f=work/'candidate'/args.filename
    ok=process(f,not args.no_render)
    raise SystemExit(0 if ok else 2)

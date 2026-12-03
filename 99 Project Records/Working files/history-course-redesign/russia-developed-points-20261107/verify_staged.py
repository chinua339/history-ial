from pathlib import Path
from bs4 import BeautifulSoup
from pypdf import PdfReader
from playwright.sync_api import sync_playwright
from format_helpers import STAGED,WORK,plain,load
import json,hashlib,re
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
results=[]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',headless=True)
    page=browser.new_page(viewport={'width':600,'height':900},device_scale_factor=1)
    for f in sorted(STAGED.glob('*.html')):
        s=BeautifulSoup(f.read_text(encoding='utf-8'),'html.parser');old=load(f.name)
        assert plain(s,True)==plain(old),f.name
        for tag in ['p','a','table','aside','h1','h2','h3']:
            assert len(s.find_all(tag))==len(old.find_all(tag)),(f.name,tag)
        assert [a.get('href') for a in s.find_all('a')]==[a.get('href') for a in old.find_all('a')],f.name
        protected=[]
        for h in s.find_all(['h2','h3']):
            if re.search(r'Model introduction|Weighted conclusion|[Mm]odel answer|[Mm]odel paragraph',h.get_text()):
                nxt=h.find_next_sibling()
                assert nxt and nxt.name=='p',(f.name,h.get_text())
                protected.append(h.get_text())
        pdf=f.with_suffix('.pdf');reader=PdfReader(pdf)
        build=json.loads(f.with_suffix('.build.json').read_text(encoding='utf-8'))
        assert build['source_sha256']==sha(f) and build['output_sha256']==sha(pdf),f.name
        assert len(reader.pages)==build['pages']
        key='guide' if f.name.startswith('Source') else f.name[:2]+('-companion' if 'Recall' in f.name else '-reading')
        assert len(list((WORK/'rendered'/key).glob('page-*.png')))==len(reader.pages)
        page.goto(f.as_uri());page.evaluate('document.fonts.ready')
        size=page.evaluate('({width:innerWidth, scroll:document.documentElement.scrollWidth, body:document.body.scrollWidth})')
        assert max(size['scroll'],size['body'])<=size['width']+1,(f.name,size)
        if key in ('01-reading','guide'):
            page.screenshot(path=str(WORK/f'{key}-600px.png'),full_page=False)
        results.append({'file':f.name,'pdf':pdf.name,'pages':len(reader.pages),'html_sha256':sha(f),'pdf_sha256':sha(pdf),'all_original_text_retained':True,'paragraphs_links_tables_headings_retained':True,'protected_model_sections':protected,'screen_600px':size,'rendered_pages':len(reader.pages),'added_leads':len(s.select('[data-format-lead]'))})
    browser.close()
assert len(results)==19
report={'format_version':'1.4.0','files':results,'total_pages':sum(r['pages'] for r in results),'scope':'Presentation and text retention; not a new historical audit.'}
(WORK/'STAGED-VERIFICATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'files':len(results),'pages':report['total_pages'],'status':'PASS'}))

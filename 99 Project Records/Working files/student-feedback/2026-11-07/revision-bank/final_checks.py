from pathlib import Path
import hashlib
import json
from pypdf import PdfReader
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

ROOT=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK=Path(__file__).parent
bank=ROOT/'05 Recall and Workbooks/My Britain Revision Bank/My Britain Revision Bank.pdf'
log=ROOT/'06 My Answers and Feedback/Study Session Log/History Study Session Log.pdf'
results={}
for path,expected in [(bank,11),(log,3)]:
    reader=PdfReader(path)
    assert len(reader.pages)==expected
    assert all(len(p.extract_text())>200 for p in reader.pages)
    manifest=json.loads(path.with_suffix('.build.json').read_text(encoding='utf-8'))
    assert manifest['source_sha256']==hashlib.sha256(path.with_suffix('.html').read_bytes()).hexdigest()
    assert manifest['output_sha256']==hashlib.sha256(path.read_bytes()).hexdigest()
    results[path.stem]={'pages':expected,'source_matches_pdf':True}
bank_text='\n'.join(p.extract_text() for p in PdfReader(bank).pages)
for n in range(1,37): assert f'B{n:02d} |' in bank_text
results['all_36_entries_in_pdf']=True
changed=[]
for before in sorted((WORK/'render-bank').glob('page-*.png')):
    after=WORK/'render-bank-final'/before.name
    if ImageChops.difference(Image.open(before).convert('RGB'), Image.open(after).convert('RGB')).getbbox():
        changed.append(before.name)
results['bank_render_changed_pages']=changed
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    for doc in [bank.with_suffix('.html'),log.with_suffix('.html')]:
        page=browser.new_page(viewport={'width':600,'height':900})
        page.goto(doc.as_uri(),wait_until='networkidle')
        page.evaluate('document.fonts.ready')
        size=page.evaluate('({width:innerWidth,scroll:document.documentElement.scrollWidth})')
        assert size['scroll']<=size['width'],(str(doc),size)
        results[doc.stem]['600px_no_horizontal_overflow']=True
        page.close()
    browser.close()
(WORK/'final-checks.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print(json.dumps(results,indent=2))

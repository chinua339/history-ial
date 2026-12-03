from pathlib import Path
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
import hashlib, json, re, zipfile
from pypdf import PdfReader
from playwright.sync_api import sync_playwright

w = Path(__file__).resolve().parent; root = w.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
class Links(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.links = []; self.ids = set(); self.feed(text)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        if 'name' in a: self.ids.add(a['name'])
        self.links.extend(a[k] for k in ('href', 'src') if k in a)

issues=[]; local=[]; external=[]; pdfs=[]; css=set(); htmls=[]
for country in ('Britain','Russia'):
    folder=root / f'04 Revision Booklets/{country}/Rebuilt teaching course'
    htmls.extend(folder.glob('*.html'))
    for p in folder.glob('*.pdf'):
        build=json.loads(p.with_suffix('.build.json').read_text(encoding='utf-8'))
        h=p.with_suffix('.html'); n=len(PdfReader(p).pages)
        ok=sha(p)==build['output_sha256'] and sha(h)==build['source_sha256'] and n==build['pages']
        pdfs.append({'file':str(p.relative_to(root)),'pages':n,'sha256':sha(p),'build_match':ok})
        if not ok:issues.append('Build mismatch: '+p.name)
start=root/'00 Start Here/History IAL - Start here.html'; htmls.append(start)
for f in htmls:
    for u in Links(f.read_text(encoding='utf-8-sig')).links:
        split=urlsplit(u)
        if split.scheme not in ('','file') or split.netloc:
            external.append(u);continue
        part=unquote(split.path)
        if split.scheme=='file':
            if re.match(r'^/[A-Za-z]:',part):part=part[1:]
            target=Path(part)
        else:target=(f.parent/part).resolve() if part else f
        ok=target.exists()
        if ok and split.fragment and target.suffix in ('.html','.htm'):
            ok=unquote(split.fragment) in Links(target.read_text(encoding='utf-8-sig')).ids
        local.append({'from':str(f.relative_to(root)),'to':u,'exists':ok})
        if not ok:issues.append('Unresolved: '+f.name+' -> '+u)
        if target.suffix=='.css':css.add(target)
for f in css:
    for u in re.findall(r'url\([\s\"\']*([^\)\"\']+)',f.read_text(encoding='utf-8')):
        if urlsplit(u).scheme:continue
        target=f.parent/unquote(u);ok=target.exists()
        local.append({'from':str(f.relative_to(root)),'to':u,'exists':ok})
        if not ok:issues.append('Missing CSS asset '+u)

b=json.loads((w/'course_manifest.json').read_text(encoding='utf-8'))
r=json.loads((w/'russia_course_manifest.json').read_text(encoding='utf-8'))
assert len(b['chapters'])==16 and all(c['status']=='reviewed' for c in b['chapters'])
assert [c['number'] for c in r['chapters'] if c['status']=='reviewed']==[1,2]
for country,m in [('Britain',b),('Russia',r)]:
    for c in m['chapters']:
        if c['status']!='reviewed':continue
        assert c['companion_method']=='Complete essay-plan walkthrough v1.2.0'
        for key,expected in [('html',c['pages']),('companion',c['companion_pages'])]:
            p=(root/f'04 Revision Booklets/{country}/Rebuilt teaching course'/c[key]).with_suffix('.pdf')
            assert len(PdfReader(p).pages)==expected

installation=json.loads((w/'skill-installation.json').read_text(encoding='utf-8'))
assert installation['version']=='1.2.0'
canonical=Path(installation['canonical'])
with zipfile.ZipFile(w/'teach-history-from-first-principles.zip') as z:
    for rel,expected in installation['hashes'].items():
        assert sha(canonical/rel)==expected
        for mirror in installation['mirrors']:assert sha(Path(mirror)/rel)==expected
        assert hashlib.sha256(z.read('teach-history-from-first-principles/'+rel.replace('\\','/'))).hexdigest()==expected

# Demonstrate that the post-content-review source changes were pagination only.
report=w/'RUSSIA-CH02-INDEPENDENT-REVIEW.md'
note='## Pagination-only finalisation verified by Codex'
changes=[]
for kind,oldhash in [('reading','80c0c44d3659f8cb750d5be2295a46a4619025498321aa90ee1983bc31a31617'),('companion','a10cfafccd333667b13cc38ab60ec692aba1fbfc40695f4f3f979663450c14b2')]:
    p=w/f'codex-russia/ch02-{kind}.html';s=p.read_bytes().decode('utf-8')
    restored=(s.replace('<section class="endnotes wide">','<section class="endnotes wide pb">',1) if kind=='reading' else s.replace('<section class="part pb"><div class="kicker">Authored question','<section class="part"><div class="kicker">Authored question',1))
    assert hashlib.sha256(restored.encode('utf-8')).hexdigest()==oldhash
    changes.append(f'- `{p.name}` final source SHA-256: `{sha(p)}`.')
s=report.read_text(encoding='utf-8')
if note not in s:
    report.write_text(s+'\n\n'+note+'\n\nAfter the independent content PASS, only two CSS class changes were made: sources flow after the reading conclusion; the companion essay section starts on a new page. Reversing those exact class edits reproduces both independently reviewed source hashes byte for byte. No text changed. The final visual report clears the resulting 13 + 10 pages.\n\n'+'\n'.join(changes)+'\n',encoding='utf-8')

shots=w/'checkpoint-previews';shots.mkdir(exist_ok=True)
layout=[]
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    page=browser.new_page()
    targets=[('start',start),('russia',root/'04 Revision Booklets/Russia/Rebuilt teaching course/Russia - Course home.html'),('britain',root/'04 Revision Booklets/Britain/Rebuilt teaching course/Britain - Course home.html')]
    for name,f in targets:
        for width in (1440,480):
            page.set_viewport_size({'width':width,'height':1000});page.goto(f.as_uri());page.evaluate('document.fonts.ready')
            measure=page.evaluate('({width:innerWidth,scroll:document.documentElement.scrollWidth,title:document.title})')
            if measure['scroll']>width:issues.append(f'{name} overflows at {width}')
            layout.append({'page':name,'viewport':width,**measure})
            page.screenshot(path=str(shots/f'{name}-{width}.png'),full_page=False)
    browser.close()

tracked=['AGENTS.md','CLAUDE.md','00 Start Here/History IAL - Start here.html','07 Shared Handover/HANDOVER.md','07 Shared Handover/CURRENT-STATUS.md','07 Shared Handover/HISTORY-REBUILD-COORDINATION.md','work/history-course-redesign/CODEX-TO-CLAUDE.md','work/history-course-redesign/RUSSIA-PRODUCTION-BRIEF.md']
result={'checked_at':datetime.now(timezone.utc).isoformat(),'issues':issues,'html_files':len(htmls),'local_references':len(local),'external_references_not_network_rechecked':len(external),'pdf_files':len(pdfs),'pdf_pages':sum(p['pages'] for p in pdfs),'skill_version':installation['version'],'mirrored_and_zipped_skill_files':len(installation['hashes']),'russia_released':[1,2],'russia_pending':list(range(3,14)),'layout_checks':layout,'entrypoint_hashes':{rel:sha(root/rel) for rel in tracked},'pdf_checks':pdfs,'local_checks':local}
(w/'CHECKPOINT-VERIFICATION.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ('pdf_checks','local_checks','entrypoint_hashes')},ensure_ascii=False,indent=2))
assert not issues

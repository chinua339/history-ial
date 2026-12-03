from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,hashlib,os
from playwright.sync_api import sync_playwright

ROOT=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK=ROOT/'99 Project Records/Working files/folder-organisation-2026-11-07'
plan=json.loads((WORK/'move-plan.json').read_text(encoding='utf-8'))
before=json.loads((WORK/'before-inventory.json').read_text(encoding='utf-8'))
moves=sorted(plan['moves'],key=lambda m:len(m['source']),reverse=True)
def mapped(rel):
    for m in moves:
        if rel==m['source'] or (m['directory'] and rel.startswith(m['source']+'/')):
            return ROOT/(m['destination']+rel[len(m['source']):])
    return ROOT/rel

missing=[]; changed=[]; preserved=0; hash_checked=0
for row in before:
    target=mapped(row['path'])
    if not target.exists(): missing.append(row['path']);continue
    if target.stat().st_size!=row['bytes']:
        changed.append(row['path'])
    if 'sha256' in row:
        digest=hashlib.sha256(target.read_bytes()).hexdigest()
        hash_checked+=1
        if digest!=row['sha256']:
            if target.suffix.lower()!='.html' and row['path'] not in ['AGENTS.md','CLAUDE.md']: raise AssertionError(f'Original study file changed: {target}')
            backup=WORK/'previous-content'/row['path']
            assert backup.exists() and hashlib.sha256(backup.read_bytes()).hexdigest()==row['sha256'],target
    preserved+=1
assert not missing,missing

class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag in ['a','link','img','script']:
            value=attrs.get('href') or attrs.get('src')
            if value:self.links.append(value)
htmls=[ROOT/'00 START HERE.html']
for top in ROOT.iterdir():
    if top.is_dir() and top.name in list(plan['units'].values())+[plan['shared']]:
        htmls.extend(top.rglob('*.html'))
htmls.extend([ROOT/'90 Previous Versions/00 Archive index.html',ROOT/'99 Project Records/00 Project records.html'])
broken=[]; links_checked=0
for file in htmls:
    parser=Links();parser.feed(file.read_text(encoding='utf-8-sig'))
    for ref in parser.links:
        split=urlsplit(ref)
        if split.scheme not in ['','file'] or ref.startswith('#'):continue
        raw=unquote(split.path)
        if split.scheme=='file':
            if len(raw)>2 and raw[0]=='/' and raw[2]==':':raw=raw[1:]
            target=Path(raw)
        else:target=file.parent/raw
        links_checked+=1
        if not target.exists():broken.append({'file':file.relative_to(ROOT).as_posix(),'link':ref})

shots=WORK/'screenshots';shots.mkdir(exist_ok=True)
screen_results=[]
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    for label,file in [('home',ROOT/'00 START HERE.html'),('britain',ROOT/plan['units']['1']/'00 START HERE.html'),('russia',ROOT/plan['units']['2']/'00 START HERE.html'),('usa',ROOT/plan['units']['3']/'00 START HERE.html'),('superpowers',ROOT/plan['units']['4']/'00 START HERE.html'),('shared',ROOT/plan['shared']/'00 START HERE.html')]:
        page=browser.new_page(viewport={'width':1200,'height':900},device_scale_factor=1)
        page.goto(file.as_uri(),wait_until='networkidle')
        page.screenshot(path=str(shots/f'{label}-desktop.png'),full_page=True)
        page.set_viewport_size({'width':390,'height':844})
        size=page.evaluate('({width:innerWidth,scroll:document.documentElement.scrollWidth})')
        screen_results.append({'page':label,'mobile_width':size,'fits':size['scroll']<=size['width']})
        if label=='home':page.screenshot(path=str(shots/'home-mobile.png'),full_page=True)
        page.close()
    browser.close()

report={'files_accounted_for':preserved,'original_files_hashed':hash_checked,'modified_html_preserved_before_edit':True,'missing_original_files':missing,'html_files_checked':len(htmls),'local_links_checked':links_checked,'broken_links':broken,'screen_checks':screen_results,'legacy_path_compatibility':all((ROOT/m['source']).exists() for m in moves)}
(WORK/'verification.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
assert all(r['fits'] for r in screen_results)

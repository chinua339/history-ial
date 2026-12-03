from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote,urlsplit
from playwright.sync_api import sync_playwright
import json
p=Path(r'C:\Users\chinu\Documents\Codex\History IAL');o=p/'05 Recall and Workbooks/Britain - Essential evidence bank';w=p/'work/britain-key-bank-2026-11-06'
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set()
 def handle_starttag(self,t,a):
  a=dict(a)
  if 'href' in a:self.links.append(a['href'])
  if 'id' in a:self.ids.add(a['id'])
bad=[];total=0
for f in o.glob('*.html'):
 parser=Links();parser.feed(f.read_text(encoding='utf-8'))
 for link in parser.links:
  if link.startswith(('http','mailto:')):continue
  u=urlsplit(link);target=(f.parent/unquote(u.path)).resolve() if u.path else f;total+=1
  if not target.exists():bad.append([f.name,link,'missing'])
  elif u.fragment and target.suffix=='.html':
   q=Links();q.feed(target.read_text(encoding='utf-8'))
   if u.fragment not in q.ids:bad.append([f.name,link,'missing fragment'])
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=r'C:\Users\chinu\AppData\Local\ms-playwright\chromium_headless_shell-1248\chrome-headless-shell-win64\chrome-headless-shell.exe',headless=True)
 pg=b.new_page(viewport={'width':600,'height':900});pg.goto((o/'Britain - Essential evidence bank.html').as_uri());pg.evaluate('document.fonts.ready');over=pg.evaluate('({viewport:innerWidth,body:document.body.scrollWidth})');pg.screenshot(path=str(w/'narrow-top.png'));b.close()
report={'checked_links':total,'broken':bad,'narrow_width':over};(w/'link-screen-qa.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))

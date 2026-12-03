from pathlib import Path
from html.parser import HTMLParser
import json, re

class TextParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.text=[]; self.skip=0
    def handle_starttag(self, tag, attrs):
        if tag in ('script','style'): self.skip+=1
        if tag in ('h1','h2','h3','h4'): self.text.append('\n# ')
        elif tag in ('p','li','div','tr'): self.text.append('\n')
    def handle_endtag(self, tag):
        if tag in ('script','style'): self.skip-=1
        if tag in ('p','li','h1','h2','h3','h4','div','tr'): self.text.append('\n')
    def handle_data(self,data):
        if not self.skip: self.text.append(data)

root=Path.cwd()
out=Path(__file__).parent
src=root/'02 Unit 2 - Russia 1917-91'/'99 Reading Views and Course Sources'
for f in sorted(src.glob('*.html')):
    if f.name.startswith('Russia'): continue
    p=TextParser(); p.feed(f.read_text(encoding='utf-8-sig'))
    txt='\n'.join(' '.join(x.split()) for x in ''.join(p.text).splitlines() if x.strip())
    (out/(f.stem+'.txt')).write_text(txt,encoding='utf-8')
    print('\nFILE:',f.stem)
    print('\n'.join(x for x in txt.splitlines() if x.startswith('#')))

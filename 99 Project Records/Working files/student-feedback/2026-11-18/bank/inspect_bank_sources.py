from pathlib import Path
from html.parser import HTMLParser
import importlib.util

class Plain(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts=[]; self.hide=False
    def handle_starttag(self, tag, attrs):
        if tag in ('style','script'): self.hide=True
    def handle_endtag(self, tag):
        if tag in ('style','script'): self.hide=False
        if tag in ('p','li','h1','h2','h3'): self.parts.append('\n')
    def handle_data(self, data):
        if not self.hide: self.parts.append(data)

print({m:bool(importlib.util.find_spec(m)) for m in ['playwright','pypdf','pypdfium2','PIL','reportlab','fitz']})
root=Path.cwd()
course=root/'01 Unit 1 - Britain 1964-90/99 Reading Views and Course Sources'
for glob in ['04 - Private*.html','05 - Britain*.html']:
    for f in course.glob(glob):
        p=Plain(); p.feed(f.read_text(encoding='utf-8'))
        print(f.name); print(''.join(p.parts))

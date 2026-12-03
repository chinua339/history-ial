from pathlib import Path
from pypdf import PdfReader
import re,unicodedata,html,difflib
w=Path(__file__).parent
def norm(s):return ''.join(c.lower() for c in unicodedata.normalize('NFKD',s) if c.isalnum())
s=(w/'codex-companions/ch02-body.html').read_text(encoding='utf-8')
pdf='\n'.join(p.extract_text() for p in PdfReader(w/'companion-revisions/02/02 - Recall and reasoning.pdf').pages)
for needle in ['January 2025','The clearest answer','Leadership perceptions']:
    block=re.search(r'(?:<p[^>]*>|<li>)(?:(?!</(?:p|li)>).)*'+re.escape(needle)+r'.*?</(?:p|li)>',s,re.S).group()
    plain=html.unescape(re.sub('<[^>]+>','',block));key=norm(plain)
    start=pdf.find(needle);actual=pdf[start:start+len(plain)+50]
    print(repr(plain[:400]));print(repr(actual[:400]));print(difflib.SequenceMatcher(None,key,norm(actual)).get_opcodes()[:8])

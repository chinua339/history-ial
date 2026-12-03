from pathlib import Path
import re
w=Path(__file__).parent
for rel in ['codex-drafts/ch14-education.html','codex-companions/ch14-body.html']:
    p=w/rel;s=p.read_text(encoding='utf-8');s=re.sub(r'(\b\d{3}0) s\b',r'\1s',s)
    if 'drafts/' in rel:s=s.replace('<section class="endnotes">','<section class="endnotes wide">')
    p.write_text(s,encoding='utf-8')
p=w/'codex-drafts/ch13-women.html';s=p.read_text(encoding='utf-8');s=s.replace('<section class="endnotes">','<section class="endnotes wide">');p.write_text(s,encoding='utf-8')

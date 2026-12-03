from pathlib import Path
p=Path(__file__).parent/'codex-companions/ch02-body.html'
s=p.read_text(encoding='utf-8-sig')
old='<li><b>Labour’s 1964–66 result.</b>'
new='<li><b>Leadership perceptions in the 1966 campaign.</b> The poll quoted in Ziegler’s biography, reproduced in Stewart p.103, put Wilson at 54% and Heath at 28% for a strong, forceful personality. This directly supports a relative leadership advantage, while remaining evidence of an opinion measure rather than proof of how every respondent voted.</li>'+old
assert s.count(old)==1
s=s.replace(old,new)
p.write_text(s,encoding='utf-8')

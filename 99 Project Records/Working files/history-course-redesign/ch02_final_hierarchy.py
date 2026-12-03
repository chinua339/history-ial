from pathlib import Path
import re
p=Path(__file__).parent/'codex-companions/ch02-body.html'
s=p.read_text(encoding='utf-8')
s=re.sub(r'<h3>Argument (\d): (.*?)</h3>',r'<h2>Possible paragraph \1<br>\2</h2>',s)
s=s.replace('<h3>Optional paragraph 4: the Liberals mattered differently in the two elections</h3>','<h2>Optional paragraph 4<br>The Liberals mattered differently in the two elections</h2>')
s=s.replace('<h3>Weighted conclusion: apply the criterion</h3>','<h2>Weighted conclusion: apply the criterion</h2>')
p.write_text(s,encoding='utf-8')

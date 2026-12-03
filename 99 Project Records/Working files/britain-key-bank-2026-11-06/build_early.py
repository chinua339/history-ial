import json
from pathlib import Path
p=Path(__file__).parent
rows=[]
for f in sorted(p.glob('early-part*.txt')):
 for line in f.read_text(encoding='utf-8-sig').splitlines():
  if not line.strip():continue
  bits=line.split('|')
  assert len(bits)==8,(f,line,len(bits))
  topic,term,date,evidence,use,limit,source,priority=bits
  rows.append(dict(topic=topic,term=term,date=date,evidence=evidence,use=use,limit=limit,source=source,priority=priority))
(p/'early.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
from collections import Counter
print(len(rows),Counter(x['topic'] for x in rows))
print('max words:',max(len((x['evidence']+' '+x['use']+' '+x['limit']).split()) for x in rows))

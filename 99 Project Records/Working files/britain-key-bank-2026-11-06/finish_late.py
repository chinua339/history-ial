import json,re
from pathlib import Path
p=Path(r'C:\Users\chinu\Documents\Codex\History IAL\work\britain-key-bank-2026-11-06')
f=p/'late.json'; rows=json.loads(f.read_text(encoding='utf-8'))
rows.append(dict(topic='3.3',term='Wapping; Rupert Murdoch',date='1986–87',evidence='News International moved production to Wapping in January 1986, using new technology and working arrangements; about 5,500 staff were dismissed. The dispute lasted into February 1987.',use='Compare how technology, replacement labour and distribution weakened established union leverage outside coal.',limit='Not simply resistance to all technology: jobs, bargaining rights and conditions of change were disputed.',source='Rebuilt Britain ch.10 §7; Stewart pp.167–169; London Museum Wapping collection',priority='support'))
for r in rows:
 for k,v in r.items():
  if not isinstance(v,str):continue
  v=re.sub(r'(?<=[A-Za-z])/(?=[A-Za-z])',' / ',v)
  v=re.sub(r'(?<=[a-z])(?=\d{4}\b)',' ',v)
  r[k]=v
fix={
'Recorded-crime trend':'England and Wales recorded about 1.07 million offences in 1964, 1.56 million in 1970, 2.69 million in 1980 and 4.54 million in 1990.',
"Women's higher education":'Women were 37% of Great Britain home full-time and part-time higher-education students in 1979–80, rising to 44% in 1988–89.',
'Female employment trend':'UK employment rate for women aged 16–64: 52.7% in 1971 and 63.3% in 1990, interrupted by the early-1980s recession.',
'Comprehensive pupil share':"Share of England's maintained secondary pupils in comprehensives: 34% in 1971, 56% in 1974, 81% in 1980 and 86% in 1988.",
'HE young-entry participation':'Rounded Great Britain age participation index: 8% in 1964, 14% in 1970, 13% in 1980 and 19% in 1990.',
'Women in public power':'Women MPs: 29 in 1964, 19 in 1979, 41 in 1987 (6.3% of MPs). Thatcher became the first woman prime minister in 1979.',
'Pill and access':'Pill available from 1961; the 1967 Act widened local provision; free England and Wales NHS clinic services began in April 1974, GP provision in July 1975.',
'Community service':'The 1972 Act introduced orders, with pilots from 1973 and availability in all England and Wales probation areas by 1979.'}
for r in rows:
 if r['term'] in fix:r['evidence']=fix[r['term']]
rows.sort(key=lambda x: x['topic'])
f.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
from collections import Counter
print('Entries',len(rows),'core',sum(r['priority']=='core' for r in rows));print(Counter(r['topic'] for r in rows))
print('Mean evidence/use/limit words:',sum(len((' '.join(r[k] for k in ['evidence','use','limit'])).split()) for r in rows)/len(rows))
(p/'late-source-scope.txt').write_text('Source scope: directly read the released chapter HTML/text for chapters 09–16, with targeted rereads of incomplete output, and directly extracted official Specification Issue 6 PDF page 28 (printed 22). Item references preserve the source citations used by those chapters. This is not a fresh full reading or independent factual audit of both textbooks or every linked original document. The material is an efficient recall companion to the current teaching, not a replacement. Numbering follows the official bullet order: 3.1 leadership, 3.2 economy, 3.3 unions, 3.4 wider world. Evidence/use/limit fields separate factual anchors, analytical deployment and safeguards. Counts are coherent learning packets, not independent historical facts or a Pearson-required quota. 124 packets: 14/15/15/16 and 15/14/16/19. Wider culture needs more examples because it spans music, television, satire, sport and moral reaction over three decades. Wapping is a support comparison; 1980s Northern Ireland entries support wider domestic leadership judgement rather than a claim NI was foreign. Originals and existing courses unchanged.',encoding='utf-8')

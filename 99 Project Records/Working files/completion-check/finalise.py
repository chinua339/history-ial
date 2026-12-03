from pathlib import Path
import json, re, shutil, hashlib
from html import escape
from urllib.parse import unquote,urlparse
R=Path(__file__).resolve().parents[2];W=Path(__file__).resolve().parent
M=json.loads((W/'manifest.json').read_text())
name='Britain and Russia - Independent completion review - 2026-11-02.html'
review=R/'07 Shared Handover'/name
start=R/'00 Start Here/History IAL - Start here.html'
backup=W/'Start here - before completion review.html'
if not backup.exists():shutil.copy2(start,backup)
s=start.read_text(encoding='utf-8')
def section(country,n,items):
 files=[x for x in M if country in x['file']]
 out=f'<div class="card" id="{country.lower()}"><h2>{country}: current teaching set</h2><p><b>{n} pages reviewed · {items} bank items · corrections pending.</b> See the <a href="{review.as_uri()}">latest independent review</a> for exact page corrections and remaining coverage repairs. Claude will correct and rebuild the teaching PDFs.</p><ul>'
 for x in files:
  p=R/x['file'];out+=f'<li><a href="{p.as_uri()}">{escape(p.stem)}</a> <span class="small">({x["pages"]} pages)</span></li>'
 out+='</ul>'
 if country=='Russia':out+=f'<p><a href="{(R/"02 Textbooks and Reading/Unit 2 Russia/Russia source map.html").as_uri()}">Russia textbook-to-specification source map</a></p>'
 return out+'<p class="small">Older versions remain in Superseded folders. These are the current study copies, reviewed but not yet signed off as corrected.</p></div>'
s,n=re.subn(r'<div class="card" id="russia">.*?(?=<h2>Your exams</h2>)',section('Russia',141,94)+section('Britain',56,48),s,flags=re.S)
assert n==1
s=s.replace('The complete Russia teaching set has been independently reviewed; corrections are pending.','Both Britain and Russia teaching sets have been independently reviewed; corrections and targeted coverage repairs remain.')
s=s.replace('Both are the planned Pearson source books; detailed Britain coverage checking is next.','Both are the planned Pearson source books. The first full Britain booklet review is complete; the latest report records corrections and targeted gaps.')
start.write_text(s,encoding='utf-8')
handover=R/'07 Shared Handover/HANDOVER.md'
marker='## Codex completion review - 2 November 2026 (after night rebuild)'
entry='''

## Codex completion review - 2 November 2026 (after night rebuild)

Read Claude’s latest update and independently checked the new Britain set and the Russia rebuild. **Both sets are built, but corrections remain; neither is signed off as fully corrected.** Russia: 15 PDFs / 141 pages / 94 bank items. Britain: 7 PDFs / 56 pages / 48 bank items. All 197 authored pages were rendered and visually inspected through page contact sheets; all current text was reviewed. The study PDFs remain unchanged (SHA-256 checks retained).

Full prioritised findings, exact PDF pages and bank IDs, evidence links, all 16 Britain and 12 Russia specification-bullet assessments, the nine Russia source areas, the 48-item Britain bank register, and verification status for all 29 earlier Russia findings:
[Britain and Russia - Independent completion review - 2026-11-02.html](Britain%20and%20Russia%20-%20Independent%20completion%20review%20-%202026-11-02.html).
Structured records: `work/completion-check/completion-findings.json`, `manifest.json`, `britain-questions.json`. These records supplement rather than replace the previous full Russia review.

### Russia — do not close all 29 earlier findings yet
23 specified corrections applied; six only partially applied: **F02, F03, F05, U02, U03, U05**. Current review R01–R06 supplies exact remaining locations. Corrected body text has not consistently propagated to Must know boxes, tables, summaries, recall answers or bank entries:
- Housing annual-versus-five-year error remains in 4.1 p. 3 body; the bank heading/category also needs alignment.
- The disputed two-million political-prisoner release total remains in 1.3, 3.2, the answer guide and Bank C6.
- Party-only candidates remains in 1.2 p. 6; broad 1923–25 Lenin Enrolment wording remains in 1.2 pp. 1–2; the Moscow divorce cohort-rate error remains in 4.2 p. 2; 84% being “rounded” to 86% remains in 4.3 p. 4.
New additions: R07–R11 qualify 1989–90 partially paid childcare leave; 1989 women’s representation (75 Soviet Women’s Committee seats still reserved); resolve cattle recovery contradiction (2.2 p. 4 versus p. 6); distinguish Andropov’s 1983 authorisation from January 1984 implementation and fix Bank 2.3d’s “last serious reform”; source or soften the precise 1990 Marxism-Leninism curriculum claim.
Late-period coverage is better. Still extend the women/family comparison and recall through Gorbachev, balance Bank 4.1f with a positive social-reform example, and teach a short sourced higher-education strand for 1985–91. Do not substitute general school facts for higher education. All nine nominated source areas are present.

### Britain — principal repairs
- B01: Britain 4 p. 4 has 80% comprehensive pupils in 1975; ministerial figure is 68% in England and Wales in January 1975. The bank’s “most by the mid-1970s” is an adequate simpler repair.
- B02: January 2023 Thatcher domestic/world = **Q3**, not Q2 (Britain 3 pp. 6, 9; B3m). January 2023 women = **Q4**, not Q3 (Britain 4 pp. 2, 9; B4c). Preserve the actual domestic-versus-world claim’s direction.
- B03–B05: teach the 1981 Budget’s tax-led tightening; date Rolls-Royce nationalisation to 1971; remove completed electricity sales from the 1980–89 privatisation list and teach enough dated examples to answer the recall task.
- B06–B12: death-penalty scope/Jenkins attribution, crime-series precision, textbook chapter boundaries, timeline distinctions, quotation wording, higher-education definitions and source labels. Exact locations and sources are in the report.
All 16 headline bullets are represented. Targeted depth needed especially for women’s education/employment opportunities in the 1970s–80s, later education and higher education, and an in-period late satire example. Explain selected economic/union mechanisms rather than adding many more dates.

### Assessment, sources and format
Britain: all 18 archived papers / 72 questions checked against current references, including 20 answer-guide pairings. No other wrong series/number pairing identified beyond B02. Russia’s changed reference 4.3c now correctly points to January 2017 Q4; the previous full audit remains the baseline for its 23 papers / 115 parts and essays. Label June 2021 as TAG assessment material everywhere, not a normal sitting. No restricted 2026 papers used.
Technique broadly sound: Britain AO1/AO3 and criteria-based judgement; Russia Q1(a) value-only, Q1(b) weighed evaluation. The live tutor Doc was reopened. Repair incomplete sentence frames and remove the stray Paper 1 “provenance” annotation. **Do not incorrectly reject Britain June 2024 Q1’s law-versus-attitudes route:** the actual examiner report explicitly accepts it as well as comparison with other Labour changes. That preliminary concern was withdrawn before the report.
Preserve continuous-reading teaching and the accepted cream/red/black design. Keep the banks selective; replace/extend existing entries for missing late-period coverage. Correct and synchronise every dependent occurrence, not only prose. Each † claim needs a traceable source, not just the label “standard fact”. The next review should focus on affected passages after rebuilding, not a wholesale redesign.
Start Here now links all 22 current PDFs, shows 141 Russia / 56 Britain pages and the latest review, and retains corrections-pending status. No study PDF or textbook was edited.
'''
if marker not in handover.read_text(encoding='utf-8'):
 with handover.open('a',encoding='utf-8') as f:f.write(entry)
bad=[];count=0
for p in [start,review]:
 for href in re.findall(r'href="([^"]+)"',p.read_text(encoding='utf-8')):
  if href.startswith('file:///'):
   count+=1; target=Path(unquote(urlparse(href).path).lstrip('/'))
   if not target.exists():bad.append(str(target))
for x in M:assert hashlib.sha256((R/x['file']).read_bytes()).hexdigest()==x['sha256']
assert not bad,bad
print(json.dumps({'local_links_checked':count,'broken':bad,'pdfs_unchanged':len(M),'handover_updated':True,'start_updated':True},indent=2))

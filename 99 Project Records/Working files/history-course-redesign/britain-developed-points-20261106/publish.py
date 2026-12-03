"""Publish only the reviewed 32 Britain lesson/companion replacements."""
from pathlib import Path
import hashlib,json,shutil,subprocess,sys
from urllib.parse import unquote,urlsplit
from review_document import soup_of,content
from pypdf import PdfReader
W=Path(__file__).resolve().parent;ROOT=W.parents[2]
LIVE=ROOT/'04 Revision Booklets/Britain';COURSE=LIVE/'Rebuilt teaching course'
ARCH=W.parent/'previous-releases/britain-before-developed-points-20261106'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,s):p.write_text(s,encoding='utf-8')
def amend(p,a,b):
 s=p.read_text(encoding='utf-8-sig');assert a in s,(p,a);write(p,s.replace(a,b))

original=json.loads((W/'original-hashes.json').read_text())
for rel,h in original.items():
 assert digest(LIVE/rel)==h,('Concurrent live change',rel)
 assert digest(ARCH/'Britain'/rel)==h,('Archive mismatch',rel)
reports=[json.loads(p.read_text()) for p in sorted((W/'review').glob('*/checks.json'))]
assert len(reports)==32
for r in reports:
 assert not r['missing_blocks'] and not r['gloss_extraction_issues'],r['file']
 assert 'Pending' not in r['visual_review'],('Visual review unfinished',r['file'])
 p=W/'candidate'/r['file'];old=ARCH/'Britain/Rebuilt teaching course'/r['file']
 assert content(soup_of(old))==content(soup_of(p),True),r['file']
 assert digest(p)==r['html_sha256'] and digest(p.with_suffix('.pdf'))==r['pdf_sha256'],r['file']
 assert len(PdfReader(p.with_suffix('.pdf')).pages)==r['pages']

for r in reports:
 p=W/'candidate'/r['file'];dest=COURSE/p.name
 shutil.copy2(p,dest);shutil.copy2(p.with_suffix('.pdf'),dest.with_suffix('.pdf'))
 b=json.loads(p.with_suffix('.build.json').read_text())
 b.update(source=str(dest),output=str(dest.with_suffix('.pdf')),visual_review=r['visual_review'],reading_format='Explanation and developed bullet points; History method 1.3.0',review_record=str(W/'REVIEW.md'))
 write(dest.with_suffix('.build.json'),json.dumps(b,ensure_ascii=False,indent=2))
 n=p.name[:2];pattern=n+('b TEST*.pdf' if 'Recall and reasoning' in p.name else 'a READ*.pdf')
 mirrors=list((LIVE/'START HERE - Britain in order').glob(pattern));assert len(mirrors)==1,pattern
 shutil.copy2(dest.with_suffix('.pdf'),mirrors[0]);assert digest(mirrors[0])==r['pdf_sha256']
shutil.copy2(W/'candidate/assets/history.css',COURSE/'assets/history.css')

manifest_path=W.parent/'course_manifest.json';m=json.loads(manifest_path.read_text())
byfile={r['file']:r for r in reports}
for c in m['chapters']:
 c['pages']=byfile[c['html']]['pages'];c['companion_pages']=byfile[c['companion']]['pages']
 c['reading_format']='Explanatory prose and developed bullet points (6 November 2026)'
 c['format_review']=str((W/'REVIEW.md').relative_to(ROOT))
rp=sum(c['pages'] for c in m['chapters']);cp=sum(c['companion_pages'] for c in m['chapters']);total=rp+cp
m['status']='All 16 chapters released; explanation and developed bullet points updated 6 November 2026'
m['format_version']='1.3.0';m['reading_pages']=rp;m['companion_pages']=cp
write(manifest_path,json.dumps(m,ensure_ascii=False,indent=2))
home_builder=W.parent/'build_course_home.py'
shutil.copy2(home_builder,ARCH/'records/build_course_home.py')
old='Each chapter explains the people, institutions and terms as they enter the story, then connects events to their causes and consequences.'
new=old+' Sections introduce the explanation in prose, then set out the main ideas in developed bullet points, with connecting explanation kept between them.'
amend(home_builder,old,new)
subprocess.run([sys.executable,str(home_builder)],check=True)
amend(LIVE/'START HERE - Britain in order/README.txt',"Copies of the current Britain PDFs in reading order: read 'a', then close it and do 'b'.", "Copies of the current Britain PDFs in reading order: read a manageable part of 'a', then cover it and explain it freely; use 'b' for recall prompts and essay planning.\nUpdated 6 November 2026: introductory explanation, developed bullet points and connecting prose throughout all 16 chapters and companions.")

notice=(f'## Britain reading-format update — 6 November 2026\n\nAll 16 Britain teaching chapters and all 16 recall/reasoning companions now use introductory explanation with developed bullet points and connecting prose. Full model introductions, paragraphs and conclusions remain prose. All original historical wording, evidence, qualifications, figures and source references are retained; this is a format revision, not a new historical fact audit. The current set is {rp} reading + {cp} companion pages = {total} pages.\n\nThe existing course filenames and the START HERE reading/test copies have been replaced. Previous files are preserved in `work/history-course-redesign/previous-releases/britain-before-developed-points-20261106/`. Review and final-file checks: `work/history-course-redesign/britain-developed-points-20261106/REVIEW.md`. Shared History method is now **1.3.0**. The map, story overview, original textbooks, official papers, Russia and live tutor Google Doc are unchanged. No learner progress is inferred. This supersedes the earlier Britain format/page-count snapshots only.\n\n')
p=ROOT/'07 Shared Handover/HANDOVER.md';s=p.read_text(encoding='utf-8-sig');write(p,s.replace('# Shared handover\n\n','# Shared handover\n\n'+notice,1))
p=ROOT/'07 Shared Handover/CURRENT-STATUS.md';s=p.read_text(encoding='utf-8-sig')
s=s.replace('Saved 2026-11-04 05:34 UTC. This is the controlling checkpoint; dated earlier entries in HANDOVER.md and the coordination log are history, not current production instructions.','Britain format updated 6 November 2026; other course status below remains the saved 2026-11-04 05:34 UTC checkpoint. Earlier dated entries are history, not current production instructions.\n\n'+notice.rstrip())
s=s.replace('278 reading pages + 197 recall/reasoning pages = 475 pages',f'{rp} reading pages + {cp} recall/reasoning pages = {total} pages')
s=s.replace('version **1.2.0**','version **1.3.0**')
s=s.replace('Teach from the beginning with continuous, substantial explanation:', 'Teach from the beginning with substantial, connected explanation; Britain uses introductory prose and developed bullet points:')
write(p,s)
p=ROOT/'AGENTS.md';s=p.read_text(encoding='utf-8-sig')
s=s.replace('## Saved course status — 4 November 2026',notice+'## Saved course status — 4 November 2026',1)
s=s.replace('Shared History skill version 1.2.0 controls the method','Shared History skill version 1.3.0 controls the method (Britain reading format updated 6 November 2026)')
write(p,s)
p=ROOT/'CLAUDE.md';s=p.read_text(encoding='utf-8-sig').replace('version 1.2.0:','version 1.3.0:');write(p,s+'\n'+notice)
p=ROOT/'07 Shared Handover/HISTORY-REBUILD-COORDINATION.md';s=p.read_text(encoding='utf-8-sig');write(p,s.replace('## Active Britain readability revision — Codex, 6 November 2026','## Completed Britain readability revision — Codex, 6 November 2026',1)+'\nRelease completed: '+str(total)+' pages, all 32 PDFs replaced after text-retention and all-page visual checks. Codex agent assignments for this revision are closed; see the revision REVIEW.md.\n')
p=ROOT/'00 Start Here/History IAL - Start here.html'
shutil.copy2(p,ARCH/'records/History IAL - Start here.html')
amend(p,'All 16 chapters with separate recall and full essay-plan companions: 475 pages, checked and released.',f'All 16 chapters with separate recall and full essay-plan companions: {total} pages. Updated 6 November with introductory explanation and developed bullet points; full teaching and evidence retained.')

final={}
for r in reports:
 for ext in ('.html','.pdf','.build.json'):
  p=(COURSE/r['file']).with_suffix(ext);final[str(p.relative_to(ROOT))]=digest(p)
 for p in (LIVE/'START HERE - Britain in order').glob(r['file'][:2]+('b TEST*.pdf' if 'Recall' in r['file'] else 'a READ*.pdf')):final[str(p.relative_to(ROOT))]=digest(p)
for p in [COURSE/'assets/history.css',COURSE/'Britain - Course home.html',manifest_path]:final[str(p.relative_to(ROOT))]=digest(p)
write(W/'release-verification.json',json.dumps({'format_version':'1.3.0','reading_pages':rp,'companion_pages':cp,'total_pages':total,'documents':reports,'final_hashes':final,'original_archive_verified':len(original)},ensure_ascii=False,indent=2))
print(json.dumps({'replaced_pdfs':32,'mirrored_pdfs':32,'reading_pages':rp,'companion_pages':cp,'total':total,'originals_preserved':len(original)}))

from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import unquote,urlparse
from format_helpers import ROOT,WORK,STAGED,BEFORE
import json,hashlib,shutil,zipfile,re
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
BASE=WORK.parent
UNIT=ROOT/'02 Unit 2 - Russia 1917-91'
COURSE=UNIT/'99 Reading Views and Course Sources'
LESSONS=UNIT/'01 Lessons and Practice'
HANDOVER=ROOT/'99 Project Records/Shared Handover'
SKILL=HANDOVER/'skills/teach-history-from-first-principles'
BACKUP=BEFORE.parent
report=json.loads((WORK/'STAGED-VERIFICATION.json').read_text(encoding='utf-8'))
assert len(report['files'])==19 and report['total_pages']==272
reviews='\n'.join((WORK/n).read_text(encoding='utf-8') for n in ('PILOT-REVIEW.md','CROSS-REVIEW-02-05.md','CROSS-REVIEW-06-09.md')).lower()
for r in report['files']:
    assert r['pdf_sha256'] in reviews,('Missing final independent review hash',r['pdf'])
    assert sha(STAGED/r['file'])==r['html_sha256']
    assert sha(STAGED/r['pdf'])==r['pdf_sha256']
def backup(p):
    dest=BACKUP/'additional-records'/p.name
    if not dest.exists():dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
for p in (BASE/'skill-installation.json',BASE/'teach-history-from-first-principles.zip'):
    backup(p)
published=[]
for r in report['files']:
    f=STAGED/r['file'];pdf=f.with_suffix('.pdf')
    for src in (f,pdf):shutil.copy2(src,COURSE/src.name)
    build=json.loads(f.with_suffix('.build.json').read_text(encoding='utf-8'))
    build['staged_source']=build['source'];build['staged_output']=build['output']
    build['source']=str(COURSE/f.name);build['output']=str(COURSE/pdf.name)
    build['format_version']='1.4.0';build['visual_review']=str(WORK/'REVIEW.md')
    (COURSE/f.with_suffix('.build.json').name).write_text(json.dumps(build,ensure_ascii=False,indent=2),encoding='utf-8')
    if f.name.startswith('Source'):
        daily=LESSONS/'00 GUIDE - Source questions - value and weight.pdf'
    elif 'Recall' in f.name:
        daily=LESSONS/(f.name[:2]+'b TEST - Recall and reasoning.pdf')
    else:
        daily=LESSONS/(f.name[:2]+'a READ - '+pdf.name[5:])
    assert daily.exists(),daily
    shutil.copy2(pdf,daily)
    assert sha(COURSE/pdf.name)==sha(daily)==r['pdf_sha256']
    published.append({**r,'course_pdf':str(COURSE/pdf.name),'daily_pdf':str(daily),'matching_copies':True})
shutil.copytree(STAGED/'assets',COURSE/'assets',dirs_exist_ok=True)

# Update the course manifest without changing historical review statuses.
mp=BASE/'russia_course_manifest.json';m=json.loads(mp.read_text(encoding='utf-8'))
lookup={r['file']:r for r in report['files']}
for c in m['chapters']:
    if c['number']>9:continue
    c['pages']=lookup[c['html']]['pages'];c['companion_pages']=lookup[c['companion']]['pages']
    c['format_version']='1.4.0';c['format_updated']='2026-11-07'
    c['pdf_sha256']=lookup[c['html']]['pdf_sha256'];c['companion_pdf_sha256']=lookup[c['companion']]['pdf_sha256']
g=m['source_guide'];g['pages']=lookup[g['html']]['pages'];g['sha256']=lookup[g['html']]['pdf_sha256'];g['format_version']='1.4.0'
m['status']='9 of 13 chapters available, plus source-method guide; chapters 10–13 remain unfinished'
m['previous_checkpoint_at']=m.get('checkpoint_at');m['checkpoint_at']='2026-11-07'
m['format_release']={'date':'2026-11-07','method':'1.4.0','reading_pages':136,'companion_pages':121,'source_guide_pages':15,'total_pages':272,'review':str(WORK/'REVIEW.md'),'scope':'Presentation, preservation and layout; not a new historical audit.'}
mp.write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8')

# Course home retains the exact existing links, with correct page counts.
hp=COURSE/'Russia - Course home.html';s=BeautifulSoup(hp.read_text(encoding='utf-8'),'html.parser')
for a in s.find_all('a',href=True):
    name=Path(unquote(urlparse(a['href']).path)).name
    if name.endswith('.pdf') and name[:-4]+'.html' in lookup:
        a.string=f"PDF · {lookup[name[:-4]+'.html']['pages']} pages"
intro=s.select_one('.intro p.meta')
intro.string='Chapters 01–09 and the source guide are available in the developed-point format, updated 7 November 2026. Chapters 10–13 remain unfinished. Earlier versions are preserved.'
hp.write_text(str(s),encoding='utf-8')
up=UNIT/'00 START HERE.html';s=BeautifulSoup(up.read_text(encoding='utf-8'),'html.parser')
s.select_one('header p.intro').string='Lessons 01–09 and the source guide now use developed points with connected explanation, updated 7 November 2026. Chapters 10–13 remain unfinished.'
up.write_text(str(s),encoding='utf-8')

# Synchronise the shared method and a Russia example; renderer and fonts stay unchanged.
example=BeautifulSoup((STAGED/'01 - From revolution to one-party rule 1917-24.html').read_text(encoding='utf-8'),'html.parser')
for x in example.select('link[rel="stylesheet"]'):x['href']='../assets/history.css'
(SKILL/'examples/russia-developed-points.html').write_text(str(example),encoding='utf-8')
sp=SKILL/'SKILL.md';txt=sp.read_text(encoding='utf-8')
txt=txt.replace('The earlier `examples/britain-opening.html` is preserved as a previous example.','`examples/russia-developed-points.html` is the reviewed Russia adaptation (7 November 2026). The earlier `examples/britain-opening.html` is preserved as a previous example.')
sp.write_text(txt,encoding='utf-8')
bp=SKILL/'references/build-instructions.md';txt=bp.read_text(encoding='utf-8')
txt=txt.replace('## Files and design','## Version 1.4.0 — Russia adaptation, 7 November 2026\n\nUse `examples/russia-developed-points.html` for the Russia-specific combination of context and chronological prose with developed analytical points. Preserve full model answers in prose and the separate value/weight methods. The renderer, fonts, body size and palette are unchanged. The 272-page presentation release covers existing chapters 01–09 and the source guide; chapters 10–13 remain unfinished.\n\n## Files and design',1)
bp.write_text(txt,encoding='utf-8')
ip=BASE/'skill-installation.json';old_install=json.loads(ip.read_text(encoding='utf-8'))
skillfiles=[p for p in SKILL.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
hashes={str(p.relative_to(SKILL)):sha(p) for p in skillfiles}
for mirrorstr in old_install['mirrors']:
    mirror=Path(mirrorstr)
    for rel,oldhash in old_install['hashes'].items():
        assert sha(mirror/rel)==oldhash,('Unexpected mirror change',str(mirror/rel))
    for src in skillfiles:
        dest=mirror/src.relative_to(SKILL);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
    assert all(sha(mirror/rel)==h for rel,h in hashes.items())
ip.write_text(json.dumps({'version':'1.4.0','canonical':str(SKILL),'mirrors':old_install['mirrors'],'verified_files':len(hashes),'hashes':hashes},indent=2),encoding='utf-8')
with zipfile.ZipFile(BASE/'teach-history-from-first-principles.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in skillfiles:z.write(p,Path(SKILL.name)/p.relative_to(SKILL))

entry='''## Russia reading-format update — 7 November 2026

Existing Russia chapters 01–09, all nine recall/reasoning companions and the source-method guide now use developed points chosen for Russia's content, with context, chronology, transitions and synthesis in prose. Full model introductions, paragraphs, conclusions and source answers remain prose. Original wording, evidence, qualifications, figures and references are retained. Value and weight retain their different Paper 2 methods. This is a presentation revision, not a new historical fact audit or evidence of learner progress.

The released set is **136 reading + 121 companion + 15 source-guide pages = 272 pages** in 19 PDFs. All pages were visually reviewed; repaired pages were checked again. Main course files and daily READ/TEST copies match. Use `02 Unit 2 - Russia 1917-91/00 START HERE.html`. Chapters **10–13 remain unfinished**; the old 4 November summary saying only 01–02 existed is superseded for availability.

Previous files: `99 Project Records/Working files/history-course-redesign/previous-releases/russia-before-developed-points-20261107/`. Review and checks: `99 Project Records/Working files/history-course-redesign/russia-developed-points-20261107/REVIEW.md` and `FINAL-VERIFICATION.json`. Shared method **1.4.0** is synchronised to both installed mirrors and ZIP. Britain, original textbooks, official papers and the live tutor Google Doc are unchanged by this task.

'''
for p in (ROOT/'AGENTS.md',ROOT/'CLAUDE.md',HANDOVER/'HANDOVER.md',HANDOVER/'CURRENT-STATUS.md'):
    text=p.read_text(encoding='utf-8');assert '## Russia reading-format update — 7 November 2026' not in text
    p.write_text(entry+text,encoding='utf-8')
cp=HANDOVER/'HISTORY-REBUILD-COORDINATION.md';txt=cp.read_text(encoding='utf-8')
txt=txt.replace('## Active Russia format revision — 7 November 2026','## Completed Russia format revision — 7 November 2026',1)
cp.write_text(entry+txt,encoding='utf-8')

# Validate every local file link in the affected course and navigation.
checked=0;broken=[]
for p in [COURSE/r['file'] for r in report['files']]+[hp,up,ROOT/'00 START HERE.html']:
    s=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
    for x in s.select('a[href],link[href]'):
        href=x.get('href','');u=urlparse(href)
        if u.scheme not in ('','file') or not u.path:continue
        target=Path(unquote(u.path).lstrip('/')) if u.scheme=='file' else p.parent/unquote(u.path)
        checked+=1
        if not target.exists():broken.append({'from':str(p),'target':str(target)})
assert not broken,broken
final={**report,'files':published,'published':True,'local_links_checked':checked,'broken_local_links':broken,'skill_files_synced':len(hashes),'backup':str(BACKUP),'review_scope':'Every rendered page and repaired page rechecked; full original text retained; not a fresh historical audit.'}
(WORK/'FINAL-VERIFICATION.json').write_text(json.dumps(final,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'published_pdfs':len(published),'total_pages':272,'local_links_checked':checked,'mirrors':'matched','backup':str(BACKUP)}))

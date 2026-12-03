from pathlib import Path
import shutil,json,hashlib
ROOT=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK=ROOT/'99 Project Records/Working files/history-course-redesign/russia-developed-points-20261107'
COURSE=ROOT/'02 Unit 2 - Russia 1917-91/99 Reading Views and Course Sources'
LESSONS=ROOT/'02 Unit 2 - Russia 1917-91/01 Lessons and Practice'
BACK=ROOT/'99 Project Records/Working files/history-course-redesign/previous-releases/russia-before-developed-points-20261107'
SKILL=ROOT/'99 Project Records/Shared Handover/skills/teach-history-from-first-principles'
BACK.mkdir(parents=True,exist_ok=True)
for name,source in [('course',COURSE),('lessons',LESSONS),('skill',SKILL)]:
    assert not (BACK/name).exists(),f'Backup already exists: {name}'
    shutil.copytree(source,BACK/name)
for rel in ['AGENTS.md','CLAUDE.md','99 Project Records/Shared Handover/HANDOVER.md','99 Project Records/Shared Handover/CURRENT-STATUS.md','99 Project Records/Shared Handover/HISTORY-REBUILD-COORDINATION.md','99 Project Records/Working files/history-course-redesign/russia_course_manifest.json','00 START HERE.html','02 Unit 2 - Russia 1917-91/00 START HERE.html']:
    dest=BACK/'records'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/rel,dest)
staging=WORK/'staged';staging.mkdir(exist_ok=True)
shutil.copytree(SKILL/'assets',staging/'assets',dirs_exist_ok=True)
for f in COURSE.glob('*.html'):
    if f.name.startswith(tuple(f'{i:02d} - ' for i in range(1,10))) or f.name=='Source questions - value and weight.html':
        shutil.copy2(f,staging/f.name)
note='''## Russia developed-point format — 7 November 2026

Chinua approved adapting the developed-point approach to the existing Russia chapters 01–09, their recall/reasoning companions and the source-method guide. Keep context, chronology, transitions and synthesis in prose. Use developed bullets for genuinely distinct policies, causes, mechanisms, results or analytical steps, with clear lead terms and the full original explanation, evidence and qualifications retained. Read each section and choose its structure deliberately; do not mechanically bullet every paragraph or impose Britain's election-based organisation on Russia. Distinguish party and state institutions and make chronological returns between themes explicit. Retain existing useful lists in companions. Full model introductions, paragraphs, conclusions and source answers remain prose. Question 1(a) value and 1(b) weight keep their different methods. This is a presentation revision of existing content, not a fresh historical audit or authority to mark unfinished chapters 10–13 complete.

'''
file=SKILL/'SKILL.md';text=file.read_text(encoding='utf-8').replace('version: "1.3.0"','version: "1.4.0"')
text=text.replace('## Britain reading-format clarification — 6 November 2026',note+'## Britain reading-format clarification — 6 November 2026')
text=text.replace('Do not extend this formatting commission to Russia or edit original textbooks, official papers or the live tutor document.','The Russia extension approved on 7 November is defined above. Preserve original textbooks, official papers and the live tutor document.')
file.write_text(text,encoding='utf-8')
for name in ['teaching-and-course.md','publishing-and-review.md']:
    f=SKILL/'references'/name;s=f.read_text(encoding='utf-8');pos=s.find('\n\n')+2
    f.write_text(s[:pos]+note+s[pos:],encoding='utf-8')
coord=ROOT/'99 Project Records/Shared Handover/HISTORY-REBUILD-COORDINATION.md'
s=coord.read_text(encoding='utf-8')
entry='''## Active Russia format revision — 7 November 2026

User approved the proposed Russia-specific presentation revision. Codex owns staged changes under `99 Project Records/Working files/history-course-redesign/russia-developed-points-20261107/`, the final Russia release, navigation, manifest and shared method 1.4.0. Root edits Chapter 01 and the source-method guide; separate editors may own staged chapters 02–05 and 06–09. Cross-review is required before publication. Existing files and skill are preserved in `previous-releases/russia-before-developed-points-20261107/`. Existing original text, evidence, qualifications, model prose and sources must survive; no new chapter authorship or fresh whole-course history audit is claimed.

'''
coord.write_text(entry+s,encoding='utf-8')
baseline={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in COURSE.glob('*') if f.is_file()}
(WORK/'baseline.json').write_text(json.dumps(baseline,indent=2),encoding='utf-8')
print(json.dumps({'backup':str(BACK),'staged_html':len(list(staging.glob('*.html'))),'method':'1.4.0'}))

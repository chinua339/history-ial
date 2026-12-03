from pathlib import Path
from urllib.parse import quote,unquote,urlparse
import hashlib,json,shutil,re,os,zipfile
ROOT=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
TASK=Path(__file__).parent
HAND=ROOT/'99 Project Records/Shared Handover'
WORK=ROOT/'99 Project Records/Working files/history-course-redesign'
SKILL=HAND/'skills/teach-history-from-first-principles'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
paths=[ROOT/'AGENTS.md',ROOT/'CLAUDE.md',HAND/'HANDOVER.md',HAND/'CURRENT-STATUS.md',HAND/'HISTORY-REBUILD-COORDINATION.md',WORK/'CODEX-TO-CLAUDE.md',ROOT/'FOLDER GUIDE.md',SKILL/'SKILL.md',WORK/'skill-installation.json',WORK/'teach-history-from-first-principles.zip']
for i,p in enumerate(paths):
    dest=TASK/'before'/f'{i:02d}-{p.name}';dest.parent.mkdir(parents=True,exist_ok=True)
    assert not dest.exists(), 'Run once: original backups already exist.'
    shutil.copy2(p,dest)
old={p:p.read_text(encoding='utf-8') for p in paths if p.suffix=='.md'}

current='''## Current course status — 7 November 2026

Read `99 Project Records/Shared Handover/CURRENT-STATUS.md` for current production status and next steps, and `HANDOVER.md` alongside it for the dated history and learner-session record. Britain: all 16 chapters and companions available, 531 pages. Russia: chapters 01–09 plus the source-method guide available, 272 pages; chapters 10–13 remain unfinished. Shared History method **1.4.0** controls the current approach. The 7 November format release preserved the original content; it was not a fresh historical audit. No learner mastery or background work is implied. Older checkpoints are historical and must not restart already completed chapters.

'''
p=ROOT/'AGENTS.md';t=old[p]
t=re.sub(r'## Saved course status — 4 November 2026\n.*?(?=## Papers and starting point)',current,t,flags=re.S)
t=t.replace('Read 07 Shared Handover/HANDOVER.md first. The current navigation page is 00 Start Here/History IAL - Start here.html.','Read `99 Project Records/Shared Handover/HANDOVER.md` first. The current navigation page is `00 START HERE.html` at the project root.')
t=t.replace('`07 Shared Handover/skills/teach-history-from-first-principles/SKILL.md`','`99 Project Records/Shared Handover/skills/teach-history-from-first-principles/SKILL.md`')
t=t.replace('Read `07 Shared Handover/HISTORY-REBUILD-COORDINATION.md`','Read `99 Project Records/Shared Handover/HISTORY-REBUILD-COORDINATION.md`')
p.write_text(t,encoding='utf-8')

p=ROOT/'CLAUDE.md';t=old[p]
t=t.replace('`07 Shared Handover/HANDOVER.md`','`99 Project Records/Shared Handover/HANDOVER.md`').replace('`07 Shared Handover/CURRENT-STATUS.md`','`99 Project Records/Shared Handover/CURRENT-STATUS.md`')
t=t.replace('Russia chapters 01–02 and the source-method guide are released; chapters 03–13 remain unfinished.','Russia chapters 01–09 and the source-method guide are available; chapters 10–13 remain unfinished. Britain has 531 pages; Russia has 272 pages.')
t=t.replace('Use the canonical shared History skill, version 1.3.0:','Use the canonical shared History skill, version 1.4.0:').replace('`07 Shared Handover/skills/teach-history-from-first-principles/SKILL.md`','`99 Project Records/Shared Handover/skills/teach-history-from-first-principles/SKILL.md`')
t=t.replace("Actual Claude's follow-up on later Codex-authored work remains pending; additional Codex reviews are not Claude reviews.","Consult each dated review for its author and scope. Claude's 5 November Russia work and Codex's 7 November format review are separate records; do not attribute Codex reviews to Claude.")
p.write_text(t,encoding='utf-8')

status='''# Current project status — 7 November 2026

This is the controlling summary for continuing work. Older dated checkpoints in HANDOVER.md are preserved as history and do not override it.

## Available resources

| Course | Available now | Open |
|---|---|---|
| Britain, 1964–90 | All 16 teaching chapters and 16 companions: 323 + 208 = **531 pages** | [Britain start page](../../01%20Unit%201%20-%20Britain%201964-90/00%20START%20HERE.html) |
| Russia, 1917–91 | Chapters 01–09: 136 reading + 121 companion pages, plus the 15-page source guide = **272 pages** | [Russia start page](../../02%20Unit%202%20-%20Russia%201917-91/00%20START%20HERE.html) |
| All four units | Clearly separated folders; current study navigation | [Project start page](../../00%20START%20HERE.html) |

**Russia chapters 10–13 remain unfinished.** Chapters 03–09 already exist and must not be recreated from the obsolete 4 November checkpoint. Chapters 10 and 11 have reading and companion drafts under `99 Project Records/Working files/history-course-redesign/codex-russia/`; their existence is not release approval. The saved 5 November record identifies Chapter 10 companion repairs and an unprocessed Chapter 11 review. Recheck these before continuing. Chapters 12–13 have not been released.

Britain received its developed-point format on 6 November; Russia received its adapted format on 7 November. Context, chronology and synthesis remain prose; distinct causes, policies and analytical steps use fully explained points. Full model introductions, paragraphs, conclusions and source answers remain prose. The format updates preserve wording, evidence and qualifications; they are not new historical audits.

## Instructions and file locations

Read root `AGENTS.md`, then this summary and [the handover](HANDOVER.md). `CLAUDE.md` points Claude to the same instructions. The canonical teaching method is **1.4.0**, at [the shared History instructions](skills/teach-history-from-first-principles/SKILL.md). Its 26 files match both installed mirrors and the portable ZIP. Continue the same explanation, evidence and essay-plan standards; preserve Russia's distinct value/weight source methods.

Canonical records are in `99 Project Records/Shared Handover/`; intermediate files are in `99 Project Records/Working files/`. Britain and Russia editable course sources are in each unit's `99 Reading Views and Course Sources`; daily PDFs are in `01 Lessons and Practice`. Old `07 Shared Handover/`, `work/` and earlier navigation paths remain compatibility links. Do not delete these as duplicates.

Keep teaching from the beginning. Chinua's routine is read → cover → unprompted blurt → feedback → at most three priority repairs → explain back or apply. Ignore spelling when meaning is clear. Reading is not mastery. Essay plans use Point → Explanation → Evidence with question-specific evaluation and a justified conclusion. Do not turn a direct request for an answer into a quiz.

## Latest study record

On 7 November Chinua reported approximately **four hours** of independent Britain study: Chapters 01–02, oral recall and two independent paragraphs. This was an estimated duration, not a measured session. No full-essay mark or mastery score was recorded.

- [My Britain Revision Bank](../../01%20Unit%201%20-%20Britain%201964-90/02%20Revision%20Banks/01%20My%20Britain%20Revision%20Bank/My%20Britain%20Revision%20Bank.html): 36 entries from the session, separate from the whole-course bank.
- [Graphical Study Session Log](../../05%20Shared%20Guides%20and%20Study%20Log/03%20Study%20Session%20Log/History%20Study%20Session%20Log.html): estimated time, activities, outputs and next step.

Next Britain study: brief delayed recall of the currency mechanism, the election comparison and price-policy distinction, then Chapter 03 from the beginning. Preserve original answers and append to the personal bank and log as new sessions occur. Do not infer study from this resource-formatting work.

## Reviews and continuing production

- Current manifests: `99 Project Records/Working files/history-course-redesign/course_manifest.json` and `russia_course_manifest.json`.
- [Britain format review](../Working%20files/history-course-redesign/britain-developed-points-20261106/REVIEW.md).
- [Russia format review](../Working%20files/history-course-redesign/russia-developed-points-20261107/REVIEW.md) and [final checks](../Working%20files/history-course-redesign/russia-developed-points-20261107/FINAL-VERIFICATION.json): all 19 documents, original-text retention, every-page visual review and repaired-page rechecks; 19 matching daily/course PDF pairs.
- Earlier content reviews retain their own authorship and limitations. Additional Codex-agent reviews are not Claude reviews. No claim is made here that a new session has reread all original sources.

The latest Russia format task is complete. No editor is currently assigned further production by this saved handover, and no background continuation is claimed. For further Russia work, read [the current shared handoff](../Working%20files/history-course-redesign/CODEX-TO-CLAUDE.md), the production brief and late-period source checks, then record one owner per file in [coordination](HISTORY-REBUILD-COORDINATION.md). Resume the unfinished Chapter 10/11 drafts after checking their saved repairs; do not restart Chapter 03. Apply method 1.4.0 to any newly completed chapter.

Britain, source textbooks and official PDFs remain preserved. USA/Superpowers production was not extended by this task. Read the live tutor document through the connected service only when relevant; its local link does not provide automatic synchronisation or another assistant's account access.

The superseded full status file is preserved in `99 Project Records/Working files/handover-check-20261107/before/03-CURRENT-STATUS.md`; older dated production details also remain in HANDOVER.md.
'''
(HAND/'CURRENT-STATUS.md').write_text(status,encoding='utf-8')

for name in ('HANDOVER.md','HISTORY-REBUILD-COORDINATION.md'):
    p=HAND/name;t=old[p]
    t=t.replace('## Current checkpoint — 2026-11-04 05:34 UTC','## Historical checkpoint — 2026-11-04 05:34 UTC (superseded)')
    t=t.replace('Read [CURRENT-STATUS.md](CURRENT-STATUS.md) first for the complete saved state and next steps. It supersedes all older production-status and ownership entries below.','The following records the position on 4 November only. Read [CURRENT-STATUS.md](CURRENT-STATUS.md) for the current 7 November state and next steps.')
    t='> Current continuation authority: [CURRENT-STATUS.md](CURRENT-STATUS.md), updated 7 November 2026. Older dated entries below are historical.\n\n'+t
    if name.startswith('HISTORY-'):
        t=re.sub(r'User approved the proposed Russia-specific presentation revision\..*?(?=\n\n# History teaching rebuild)',"The approved Russia revision is complete and published. Root and separate Codex editors prepared chapters 01–09 and the source guide; cross-review and all required final checks are complete. No active chapter assignment remains from this format task. Record new ownership before further production. Previous files are preserved in `99 Project Records/Working files/history-course-redesign/previous-releases/russia-before-developed-points-20261107/`. See the current status for unfinished chapters 10–13 and the format review for exact verification scope.",t,flags=re.S)
    p.write_text(t,encoding='utf-8')

handoff='''# Codex to Claude — current shared handoff, 7 November 2026

Read `AGENTS.md`, `99 Project Records/Shared Handover/CURRENT-STATUS.md` and the canonical History method **1.4.0** first. These override the superseded 4 November handoff, which is preserved in `99 Project Records/Working files/handover-check-20261107/before/05-CODEX-TO-CLAUDE.md`.

Britain's 16 chapters and companions are available in the developed-point format (531 pages). Russia chapters 01–09, their companions and the source guide are available in the adapted format (272 pages). Daily files and editable course sources are inside the corresponding unit folders. Original text and evidence were preserved; these formatting updates were not fresh historical audits. The current manifests and per-chapter reviews control release status.

Russia **10–13 remain unfinished**. Chapter 10 and 11 reading/companion drafts already exist under `codex-russia/`. The saved 5 November record lists pending Chapter 10 companion repairs and an unprocessed Chapter 11 review; inspect those before editing. Chapters 12–13 remain to be completed. Do not recreate Chapters 03–09 or overwrite current files from older draft scripts. Apply the Russia-specific developed-point method, preserving chronological explanation and complete model prose.

Before continuing production, read `RUSSIA-PRODUCTION-BRIEF.md`, `RUSSIA-LATE-PERIOD-SOURCE-CHECK.md` and the saved Chapter 10/11 notes in the handover. Check the actual specification and textbook/source passages for the next content. Record one owner per file in `99 Project Records/Shared Handover/HISTORY-REBUILD-COORDINATION.md`. Publish only after content repairs, exact text retention, rendering, every-page inspection and navigation checks. Preserve sources and older versions.

The 7 November Codex format review is complete. It must not be attributed to Claude; the existing 5 November Claude reviews retain their own authorship and scope. No background work or current app availability is claimed. This is a file handoff, not a message sent to another assistant.

Chinua's latest learning record is an estimated four-hour independent Britain session on Chapters 01–02, with two written paragraphs. The personal revision bank and graphical session log are saved. Next study is delayed recall followed by Britain Chapter 03; no learner mastery is inferred from finished resources.
'''
(WORK/'CODEX-TO-CLAUDE.md').write_text(handoff,encoding='utf-8')

p=SKILL/'SKILL.md';t=old[p]
t=t.replace('The canonical copy of this skill is `07 Shared Handover/skills/teach-history-from-first-principles/`','The canonical copy of this skill is `99 Project Records/Shared Handover/skills/teach-history-from-first-principles/`')
t=t.replace('Current scope is a full Britain rebuild, then Russia, with a small fully taught pilot first.','The Britain rebuild is complete; Russia chapters 01–09 and the source guide are available, while chapters 10–13 remain unfinished. The initial pilot has already been completed; consult the current status before starting new production.')
p.write_text(t,encoding='utf-8')

p=ROOT/'FOLDER GUIDE.md';p.write_text(old[p]+'\nInstructions remain at root `AGENTS.md` and `CLAUDE.md`. The current continuation summary is `99 Project Records/Shared Handover/CURRENT-STATUS.md`, supported by `HANDOVER.md` and the shared teaching instructions in its `skills` folder. Both assistants use the same current method, version 1.4.0.\n',encoding='utf-8')

# Repair moved-folder Markdown links where the original target still exists.
repaired=[]
for p in (HAND/'HANDOVER.md',HAND/'HISTORY-REBUILD-COORDINATION.md'):
    t=p.read_text(encoding='utf-8')
    def repair(m):
        raw=m.group(2);u=urlparse(raw)
        if u.scheme or not u.path:return m.group(0)
        target=p.parent/unquote(u.path)
        if target.exists():return m.group(0)
        fallback=ROOT/unquote(u.path).removeprefix('../')
        if fallback.exists():
            rel=quote(os.path.relpath(fallback,p.parent).replace('\\','/'),safe='/')
            repaired.append({'file':p.name,'old':raw,'new':rel});return '['+m.group(1)+']('+rel+')'
        return m.group(0)
    p.write_text(re.sub(r'\[([^\]]+)\]\(([^)]+)\)',repair,t),encoding='utf-8')

# Verify and synchronise the documentation clarification at the existing method version.
ip=WORK/'skill-installation.json';install=json.loads(ip.read_text(encoding='utf-8'))
for mirror in map(Path,install['mirrors']):
    assert all(sha(mirror/n)==h for n,h in install['hashes'].items()),str(mirror)
skillfiles=[p for p in SKILL.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
hashes={str(p.relative_to(SKILL)):sha(p) for p in skillfiles}
for mirror in map(Path,install['mirrors']):
    for p in skillfiles:
        dest=mirror/p.relative_to(SKILL);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
    assert all(sha(mirror/n)==h for n,h in hashes.items())
install['hashes']=hashes;install['verified_files']=len(hashes)
ip.write_text(json.dumps(install,indent=2),encoding='utf-8')
with zipfile.ZipFile(WORK/'teach-history-from-first-principles.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in skillfiles:z.write(p,Path(SKILL.name)/p.relative_to(SKILL))
checks=[]
for p in (HAND/'CURRENT-STATUS.md',):
    for _,href in re.findall(r'\[([^\]]+)\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
        if urlparse(href).scheme:continue
        target=p.parent/unquote(href);assert target.exists(),str(target);checks.append(str(target.resolve()))
assert (ROOT/'07 Shared Handover/HANDOVER.md').read_bytes()==(HAND/'HANDOVER.md').read_bytes()
assert (ROOT/'work/history-course-redesign/skill-installation.json').read_bytes()==ip.read_bytes()
result={'date':'2026-11-07','status':'PASS','files_updated':[str(p) for p in paths],'current_status_links_checked':len(checks),'moved_links_repaired':repaired,'method_version':'1.4.0','mirrored_files':len(hashes),'compatibility_links_verified':True,'before_versions':str(TASK/'before')}
(TASK/'VERIFICATION.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'status':'PASS','current_status_links':len(checks),'moved_links_fixed':len(repaired),'mirrored_files':len(hashes)}))

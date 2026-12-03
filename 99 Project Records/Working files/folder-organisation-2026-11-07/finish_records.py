from pathlib import Path
import shutil,json

ROOT=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK=ROOT/'99 Project Records/Working files/folder-organisation-2026-11-07'
def preserve(file):
    target=WORK/'previous-content'/file.relative_to(ROOT)
    target.parent.mkdir(parents=True,exist_ok=True)
    if not target.exists():shutil.copy2(file,target)

note='''## Folder organisation — 7 November 2026

The user requested a full folder tidy-up. The current learner entry point is **`00 START HERE.html` at the project root**, with separate `00 START HERE.html` pages inside each unit:

- `01 Unit 1 - Britain 1964-90`
- `02 Unit 2 - Russia 1917-91`
- `03 Unit 3 - USA Civil Rights 1865-2009`
- `04 Unit 4 - Superpower Relations 1943-90`
- `05 Shared Guides and Study Log`
- `90 Previous Versions`
- `99 Project Records`

Each unit uses `01 Lessons and Practice`, `02 Revision Banks`, `03 My Answers and Feedback`, `04 Past Papers and Mark Schemes`, `05 Textbooks and Reading` and `06 Specification and Exemplars`. Britain/Russia retain their editable course files in `99 Reading Views and Course Sources`. Earlier Russia booklets remain under the Russia unit's `90 Earlier Study Materials`.

The canonical shared handover and skill now physically reside in `99 Project Records/Shared Handover/`; working files are in `99 Project Records/Working files/`. Old root paths, including `07 Shared Handover/` and `work/`, remain as hidden compatibility links. Old single-file paths are retained as hard links. Do not delete these thinking they are duplicate copies. Use the visible unit folders for new work and new links. Read `FOLDER GUIDE.md`; the exact relocation map, preservation inventory and verification are in `99 Project Records/Working files/folder-organisation-2026-11-07/`.

**Russia availability found during organisation:** rebuilt reading and companion files for chapters 01–09 are present, with per-chapter manifest entries and Claude review records dated 5 November for the additional chapters. Chapters 10–13 are pending in the manifest. The older summary field and 4 November handover still say only 01–02; this is a stale summary, not evidence that the newer files are absent. The new navigation says **available**, not newly independently audited. This folder task did not re-review the historical content or certify the later chapters. Consult the current files and their specific reviews before further production; do not recreate chapters 03–09 solely from the old summary.

Original textbooks, official PDFs, answers and teaching PDFs were moved without content changes. Existing HTML navigation links were updated, with pre-edit copies preserved. The live tutor Google Doc was not changed.

'''

for file in [ROOT/'AGENTS.md',ROOT/'CLAUDE.md']:
    preserve(file);text=file.read_text(encoding='utf-8')
    if '## Folder organisation — 7 November 2026' not in text:
        pos=text.find('\n\n')+2
        file.write_text(text[:pos]+note+text[pos:],encoding='utf-8')
for file in [ROOT/'99 Project Records/Shared Handover/HANDOVER.md',ROOT/'99 Project Records/Shared Handover/CURRENT-STATUS.md']:
    preserve(file);text=file.read_text(encoding='utf-8')
    if '## Folder organisation — 7 November 2026' not in text:file.write_text(note+text,encoding='utf-8')

# Make the two formats of the same log distinguishable in the shared index.
file=ROOT/'05 Shared Guides and Study Log/00 START HERE.html'
text=file.read_text(encoding='utf-8')
text=text.replace('History%20Study%20Session%20Log.html">History Study Session Log</a>','History%20Study%20Session%20Log.html">History Study Session Log — reading view</a>')
text=text.replace('History%20Study%20Session%20Log.pdf">History Study Session Log</a>','History%20Study%20Session%20Log.pdf">History Study Session Log — PDF</a>')
file.write_text(text,encoding='utf-8')

report=json.loads((WORK/'verification.json').read_text(encoding='utf-8'))
templates=[r for r in report['broken_links'] if '/assets/chapter-template.html' in r['file']]
others=[r for r in report['broken_links'] if r not in templates]
assert not others,others
report['template_only_links']=templates
report['broken_links_in_current_materials']=others
report['visual_review']='Main dashboard, four unit dashboards, shared dashboard and mobile home inspected. No clipping or overlap. Shared log links labelled by format.'
report['preserved_pdf_content']='All originally hashed PDFs and other non-HTML study files matched their original SHA-256.'
(WORK/'verification.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
(WORK/'REVIEW.md').write_text('''# Folder organisation — 7 November 2026

## Completed

Moved the resource-type layout into four clearly named unit folders, plus shared guides/log, previous versions and project records. Each unit has consistent numbered sections, a start page and a session-based official-paper index. Current lessons retain their existing numbered READ/TEST filenames. No historical teaching was rewritten.

Moved 51 file/directory groups; all 8,520 pre-existing files are accounted for. All 634 hashed study files were checked: non-HTML originals are byte-identical, and pre-edit HTML copies are preserved. Current HTML links were adapted to the new locations. Historical build manifests remain the records of their original builds; this relocation is a separate event, not a PDF rebuild.

The old category folders are hidden compatibility paths. Directory junctions and file hard links keep older chat, PDF and script paths working without duplicate PDF data. Never recursively delete those aliases or treat them as disposable duplicates. The visible unit folders are the intended places for future work. There are no deletion commands in the move workflow.

## Verification

- All 8,520 inventoried files present at their mapped destinations.
- 634 hashes checked; original PDFs, source books, official papers, handwritten files and other non-HTML study content unchanged.
- 79 HTML files / 1,171 local links checked. The only five unresolved paths belong to untouched reusable `assets/chapter-template.html` templates, whose stylesheet path expects the template to be copied out of assets when used. No broken links were found in the current learner materials or new navigation pages.
- Six navigation pages fit a 390-pixel viewport. Main, four unit and shared dashboards inspected visually, plus the mobile main dashboard.
- Old paths all still exist; new physical folders are not hidden.

## Status discrepancy recorded

Russia 03–09 reading and companion files, manifest entries and Claude review reports dated 5 November were found. The new navigation correctly lists 01–09 as available and 10–13 as pending. Older checkpoint prose had not been updated. This is a file-availability observation, not a new content audit or mastery claim. The discrepancy and new physical paths are documented at the top of AGENTS, CLAUDE, HANDOVER and CURRENT-STATUS.

## Recoverability and future work

`move-plan.json`, `completed-moves.json` and `before-inventory.json` record the exact original and new paths. Pre-edit instructions and HTML are under `previous-content/`. `apply_layout.ps1` is a one-time migration and deliberately refuses existing destinations. Do not rerun it. Use the visible unit folders and update their start pages when publishing new material. Preserve compatibility paths while earlier documents and publishing scripts still reference them.
''',encoding='utf-8')
print('Instructions, handover and final organisation record saved.')

from pathlib import Path
from hashlib import sha256
import json
import shutil
import zipfile

ROOT = Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK = ROOT / '99 Project Records/Working files/history-teaching-update-20261119'
SHARED = ROOT / '99 Project Records/Shared Handover'
SKILL = SHARED / 'skills/teach-history-from-first-principles'
MIRRORS = [Path(r'C:\Users\chinu') / folder / 'skills/teach-history-from-first-principles'
           for folder in ('.codex', '.agents', '.claude')]
ARCHIVE = ROOT / '99 Project Records/Working files/history-course-redesign/teach-history-from-first-principles.zip'
SOURCE_ZIP = Path(r'C:\Users\chinu\OneDrive\Desktop\learning-tutor-1.0.0-v2.zip')

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def read(path):
    return path.read_text(encoding='utf-8-sig')

def once(text, old, new):
    assert text.count(old) == 1, (old[:100], text.count(old))
    return text.replace(old, new, 1)

edits = {}

skill_path = SKILL / 'SKILL.md'
skill = once(read(skill_path), 'version: "1.4.1"', 'version: "1.4.2"')
skill = once(skill, 'Use for History course rebuilding, new teaching sections and content-blurt feedback; not for Business booklets.',
             'Use for History course rebuilding, new teaching sections, content-blurt feedback, revision and cumulative recall; not for Business booklets.')
skill = once(skill, '- **Essay or source-answer support:**',
             '- **Revise or test Britain/Russia:** use [Cumulative recall and adaptive support](#cumulative-recall-and-adaptive-support--britain-and-russia). Read the existing personal bank and actual study record; do not infer retention from resource availability.\n- **Essay or source-answer support:**')
addition = '''## Cumulative recall and adaptive support — Britain and Russia

**User-authorised update, 19 November 2026; method 1.4.2.** Integrate useful retrieval, spacing and adjustable-support ideas into the existing teaching routine. These rules apply to Britain and Russia and preserve the learner-interaction and source standards above.

- **Match the request.** Explain a direct question directly; provide a requested plan or answer. Keep read -> cover -> blurt for new teaching. Use diagnostic questions when revisiting taught material or resolving a specific uncertainty, not compulsory pre/post tests for every explanation. Honour skip, next, stop and the requested length promptly; do not bargain for another test or require repeated plan approval.
- **Select a small, useful cumulative sample.** At an appropriate study opening, closing or requested revision block, mix unresolved repairs with older taught material from the current subject. Use the existing personal revision bank and its `recall.json` / “Recall first” companion. Cross-subject mixing is optional when requested or consistent with the agreed plan; do not switch away from the chosen subject. Do not treat an available chapter or tutor-supported overview as independently learned.
- **Recall what matters.** Default factual checks to years, key people, events, institutions and usable evidence. Require months or exact dates only when they distinguish events or the question needs them. Where the requested task calls for understanding, add a concise cause, consequence, comparison or judgement prompt. Keep factual-only tests factual when that is the request. Avoid leading wording and answer checklists before an unaided attempt.
- **Keep questions and answers separate.** For free recall, ask and wait for the attempt before giving the answer; provide a hint or answer when requested. For requested mobile multiple choice, use large tap targets, plausible challenging options and immediate correct/incorrect feedback after selection. Explain a missed answer briefly. Recognition in multiple choice, unaided recall and exam application are different evidence; never convert one into a claim about all three.
- **Adjust support from the actual answer.** Give clear explanation or a worked historical example when needed, then reduce hints as the learner demonstrates independence. When appropriate, move from recalling a fact to explaining its significance or using it in a short exam argument. Restore explanation if the learner struggles. Do not assign automatic proficiency levels, presume ability from confidence, or force a writing task into a quick recall request.
- **Repair, then return later.** Correct the exact gap and explain the missing connection. Use a short explanation-back if useful, rather than restarting sound material. Revisit an unresolved point at the next suitable session, then leave a longer gap after successful unaided recall; return sooner when it is missed. Timing is flexible around the learner's plan, not a compulsory 3/7/14/30-day schedule. Immediate repetition after seeing the answer is assisted practice, not evidence of lasting retention.
- **Use the existing records only.** Read `CURRENT-STATUS.md` and `HANDOVER.md` for the stopping point and prior repairs. At a natural checkpoint, record only observed work, significant unresolved repairs and the next useful step in those existing records; keep factual corrections in the current evidence bank and user-confirmed time in the existing session log. Avoid updates after every question. Do not add a separate learner profile, tracking database, review calendar, new scoring fields, automatic reminders, hooks, mastery percentages or levels. Record quiz scores only when an actual learner result is available; generated quizzes and automated checks are not learner performance.

These are teaching choices, not new Edexcel assessment rules or guarantees of improved retention. Supplied textbooks, current lessons, official scope and the exact question/mark scheme still control historical and assessment claims. Preserve Britain's essay method and Russia's separate Q1(a) value and Q1(b) weight methods.

'''
skill = once(skill, '## Collaboration and completion\n', addition + '## Collaboration and completion\n')
edits[skill_path] = skill

ref = SKILL / 'references/teaching-and-course.md'
edits[ref] = once(read(ref), '## Research informing the approach\n',
'''## Teaching sessions and cumulative recall

For Britain and Russia, follow the shared skill's [cumulative recall and adaptive support guidance](../SKILL.md#cumulative-recall-and-adaptive-support--britain-and-russia), added at Chinua's request on 19 November 2026. Select from the already-studied material in the existing personal banks; use delayed recall and fewer hints where helpful without adding compulsory testing, proficiency ratings or a second tracking system. This supplements the read-cover-blurt routine and does not shorten the connected teaching or alter the separate exam methods.

## Research informing the approach
''')

entry_note = '''## Britain and Russia teaching update — 19 November 2026

Chinua authorised incorporating useful parts of the reviewed learning-tutor package into the existing History setup, preserving his preferences and adding no tracking system. Shared method **1.4.2** now controls. Read the “Cumulative recall and adaptive support” section in `99 Project Records/Shared Handover/skills/teach-history-from-first-principles/SKILL.md`.

Use brief cumulative recall from the existing personal banks when it fits the study plan, revisit actual mistakes after a delay, and reduce hints as independent understanding develops. Default factual recall to years, key names and events. Keep direct answers, read-cover-blurt, requested mobile multiple choice, prompt skip/next/stop, answer-specific feedback and distinct Britain/Russia exam methods. No compulsory testing, automatic mastery ratings, separate learner profiles, new tracking fields, hooks or reminders. Continue using the existing handover, evidence banks and session log; a resource or instructions update does not count as study time or learner progress.

Both Codex and Claude use this shared project copy. Read `CURRENT-STATUS.md` in the shared handover for the actual continuation point; older dated instructions below are historical where superseded.

'''
agents = ROOT / 'AGENTS.md'
agents_text = once(read(agents), 'Shared History method **1.4.1**, incorporating the 15 November feedback clarification below, controls the current approach.',
                   'Shared History method **1.4.2**, incorporating the 15 November feedback clarification and 19 November recall update, controls the current approach.')
edits[agents] = entry_note + agents_text
claude = ROOT / 'CLAUDE.md'
edits[claude] = entry_note + once(read(claude), 'Use the canonical shared History skill, version 1.4.1:', 'Use the canonical shared History skill, version 1.4.2:')

record_note = '''## Shared teaching instructions updated — 19 November 2026

At Chinua's request, integrated the useful learning-tutor ideas into the existing Britain/Russia method, now **1.4.2**: brief cumulative recall from the personal banks, delayed return to actual mistakes, and support adjusted to the learner's answers. His direct-answer, skip/next/stop, year-level recall, mobile multiple-choice and read-cover-blurt preferences remain controlling. No second tracking system, compulsory pre/post tests, automatic proficiency ratings, hooks or reminders were introduced.

The canonical skill and teaching reference, root `AGENTS.md` / `CLAUDE.md`, local Codex/agents/Claude copies and existing portable ZIP are synchronised. Claude can read the same instructions from the shared folder; this does not claim that a running Claude chat has reread them or that a remote project upload is synchronised. Update and verification record: `99 Project Records/Working files/history-teaching-update-20261119/REVIEW.md`.

This is an instruction update only. **No new study time, learner result or completed content is recorded.** Britain next: Chapter 07 section 7. Russia: Chapter 03 section 4 remains unfinished. Existing evidence banks, learning records and lesson files are preserved; the dated study closeout remains authoritative.

'''
status = SHARED / 'CURRENT-STATUS.md'
status_text = read(status)
heading, rest = status_text.split('\n', 1)
status_text = heading + '\n\n' + record_note + rest.lstrip('\n')
status_text = once(status_text, 'The canonical teaching method is **1.4.1**', 'The canonical teaching method is **1.4.2**')
status_text = once(status_text, 'Its 26 files match both installed mirrors and the portable ZIP.', 'Its 26 files match all three local skill copies (`.codex`, `.agents`, `.claude`) and the portable ZIP.')
status_text = once(status_text, 'Apply method 1.4.1 to any newly completed chapter.', 'Apply method 1.4.2 to any newly completed chapter.')
edits[status] = status_text
handover = SHARED / 'HANDOVER.md'
first, rest = read(handover).split('\n', 1)
edits[handover] = first + '\n\n' + record_note + rest.lstrip('\n')

folder_guide = ROOT / 'FOLDER GUIDE.md'
edits[folder_guide] = once(read(folder_guide), 'Both assistants use the same current method, version 1.4.0.', 'Both assistants use the same current method, version 1.4.2, including the 19 November Britain/Russia recall guidance. Existing banks, handover and session log remain the only learning records.')

coordination = SHARED / 'HISTORY-REBUILD-COORDINATION.md'
coord_text = read(coordination)
_, rest = coord_text.split('\n', 1)
edits[coordination] = '''> Current continuation authority: [CURRENT-STATUS.md](CURRENT-STATUS.md). Teaching instructions updated 19 November 2026; older dated entries below are historical.

## Shared teaching instructions — completed by Codex, 19 November 2026

Chinua authorised integrating selected learning-tutor ideas for Britain/Russia while preserving preferences and the existing records. Codex updated the canonical teaching method to **1.4.2**, its teaching reference, root entry points and current handovers, then synchronised the three local skill copies and portable ZIP. Follow the new cumulative-recall section; no standalone plugin, tracking system, reminder hook or new learner result was added. See `../Working files/history-teaching-update-20261119/REVIEW.md` for the change and verification record. No chapter production files or ownership assignments were changed. The Russia 10–13 assignment below remains separate.

''' + rest.lstrip('\n')

claude_handoff = ROOT / '99 Project Records/Working files/history-course-redesign/CODEX-TO-CLAUDE.md'
old_handoff = once(read(claude_handoff), '# Codex to Claude — current shared handoff, 7 November 2026', '# Historical handoff — 7 November 2026 (superseded for current instructions and learner state)')
edits[claude_handoff] = '''# Codex to Claude — teaching update, 19 November 2026

Chinua explicitly requested that the useful learning-tutor ideas be incorporated into the existing Britain/Russia setup and made available to Claude. Read root `CLAUDE.md` / `AGENTS.md`, `99 Project Records/Shared Handover/CURRENT-STATUS.md`, then the canonical `skills/teach-history-from-first-principles/SKILL.md` under that shared handover. **Method 1.4.2** controls.

Use its new cumulative-recall guidance with the current personal evidence banks. Preserve direct answers, read-cover-blurt, year-level facts, requested mobile multiple choice and prompt skip/next/stop. Revisit actual mistakes after a delay and adjust hints to observed understanding. Use the existing handover and session log; do not install the original learning-tutor package or create learner profiles, proficiency scores, a review database, hooks or reminders as part of this update.

The project copy, three local skill copies and existing portable ZIP contain the same updated instructions. This is a shared-file handoff, not evidence that another running chat or remote Claude project has loaded them. Current learning state remains Britain Chapter 07 section 7 next; Russia Chapter 03 section 4 unfinished. No study time or new learner performance was recorded. Course-production ownership is in `HISTORY-REBUILD-COORDINATION.md`; it is unchanged by this teaching update.

---

''' + old_handoff

assert not (WORK / 'verification.json').exists(), 'Already applied; inspect existing result before rerunning.'
protected = [ROOT / '05 Shared Guides and Study Log/03 Study Session Log/sessions.json', SOURCE_ZIP]
for unit, subject in [('01 Unit 1 - Britain 1964-90', 'Britain'), ('02 Unit 2 - Russia 1917-91', 'Russia')]:
    bank = ROOT / unit / f'02 Revision Banks/01 My {subject} Revision Bank'
    protected.extend(p for p in bank.rglob('*') if p.is_file())
protected_hashes = {str(p): digest(p) for p in protected}

# Preserve all edited originals and every existing portable/installed copy.
before = WORK / 'before'
for path in edits:
    target = before / 'project' / path.relative_to(ROOT)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, target)
archive_backup = before / 'project' / ARCHIVE.relative_to(ROOT)
archive_backup.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(ARCHIVE, archive_backup)
for mirror in MIRRORS:
    shutil.copytree(mirror, before / 'mirrors' / mirror.parent.parent.name, dirs_exist_ok=False)

for path, text in edits.items():
    with path.open('w', encoding='utf-8', newline='\r\n') as handle:
        handle.write(text)

files = sorted(p for p in SKILL.rglob('*') if p.is_file())
for mirror in MIRRORS:
    for path in files:
        destination = mirror / path.relative_to(SKILL)
        if not destination.exists() or digest(destination) != digest(path):
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, destination)
with zipfile.ZipFile(ARCHIVE, 'w', zipfile.ZIP_DEFLATED) as archive:
    for path in files:
        archive.write(path, (Path(SKILL.name) / path.relative_to(SKILL)).as_posix())

mirror_checks = {}
for mirror in MIRRORS:
    matching = all((mirror / p.relative_to(SKILL)).is_file() and digest(p) == digest(mirror / p.relative_to(SKILL)) for p in files)
    assert matching
    assert len([p for p in mirror.rglob('*') if p.is_file()]) == len(files)
    mirror_checks[str(mirror)] = {'files': len(files), 'all_match': matching}
with zipfile.ZipFile(ARCHIVE) as archive:
    assert len(archive.namelist()) == len(files)
    for path in files:
        name = (Path(SKILL.name) / path.relative_to(SKILL)).as_posix()
        assert archive.read(name) == path.read_bytes(), name
assert all(digest(Path(p)) == h for p, h in protected_hashes.items())

report = {
    'date': '2026-11-19', 'method_version': '1.4.2',
    'modified_project_files': [str(p.relative_to(ROOT)) for p in edits],
    'mirrors': mirror_checks, 'portable_zip_all_files_match': True,
    'canonical_file_count': len(files), 'existing_learning_files_unchanged': True,
    'protected_hashes': protected_hashes, 'source_package_sha256': digest(SOURCE_ZIP),
    'no_plugin_or_hook_installed': True, 'no_new_learning_tracker': True,
    'new_study_time_logged': False, 'new_learner_performance_claimed': False,
    'structural_validator': 'pending', 'content_review': 'pending',
}
(WORK / 'verification.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ('protected_hashes', 'source_package_sha256')}, ensure_ascii=False, indent=2))

"""Close the reviewed 4 November checkpoint without declaring Russia complete."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re, shutil, subprocess, sys
from pypdf import PdfReader

w = Path(__file__).resolve().parent
root = w.parents[1]
handover = root / '07 Shared Handover'
stamp = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
b = json.loads((w / 'course_manifest.json').read_text(encoding='utf-8'))
r = json.loads((w / 'russia_course_manifest.json').read_text(encoding='utf-8'))
assert len(b['chapters']) == 16 and all(c['status'] == 'reviewed' for c in b['chapters'])
assert [c['number'] for c in r['chapters'] if c['status'] == 'reviewed'] == [1, 2]

# Publish the already independently reviewed source-method guide unchanged.
guide = w / 'russia-source-method'
out = root / '04 Revision Booklets/Russia/Rebuilt teaching course'
stem = 'Source questions - value and weight'
checks = json.loads((guide / 'text-retention.json').read_text(encoding='utf-8'))
assert len(checks) == 1 and not checks[0]['failures']
assert checks[0]['pdf_sha256'] == sha(guide / (stem + '.pdf'))
assert checks[0]['pdf_sha256'] == '5cfe4a09513de6ff2f044ae77a9edd5439d61e22dc4fa6cd64743f9642762a1e'
for ext in ('.html', '.pdf', '.build.json'):
    target = out / (stem + ext)
    assert not target.exists() or target.read_bytes() == (guide / target.name).read_bytes()
    shutil.copy2(guide / target.name, target)
shutil.copytree(guide / 'assets', out / 'assets', dirs_exist_ok=True)
r['source_guide'] = {'status': 'reviewed', 'html': stem + '.html', 'pdf': stem + '.pdf', 'pages': 15,
                     'sha256': checks[0]['pdf_sha256'], 'review': 'RUSSIA-SOURCE-METHOD-REVIEW.md; RUSSIA-SOURCE-METHOD-VISUAL-REVIEW.md'}
r['status'] = '2 of 13 chapters released, plus source-method guide; chapters 03–13 remain to be rebuilt'
r['checkpoint_at'] = stamp
(w / 'russia_course_manifest.json').write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding='utf-8')
subprocess.run([sys.executable, str(w / 'build_russia_course_home.py')], check=True)

bp = sum(c['pages'] for c in b['chapters']); bc = sum(c['companion_pages'] for c in b['chapters'])
rp = sum(c.get('pages', 0) for c in r['chapters']); rc = sum(c.get('companion_pages', 0) for c in r['chapters'])
status = f'''# Current project status

Saved {stamp}. This is the controlling checkpoint; dated earlier entries in HANDOVER.md and the coordination log are history, not current production instructions.

## Open the current resources

| Resource | Finished and checked | Current opening page |
|---|---|---|
| Britain, 1964–90 | All 16 chapters; {bp} reading pages + {bc} recall/reasoning pages = {bp+bc} pages | [Britain course home](../04%20Revision%20Booklets/Britain/Rebuilt%20teaching%20course/Britain%20-%20Course%20home.html) |
| Russia, 1917–91 | Chapters 01–02; {rp} reading pages + {rc} recall/reasoning pages | [Russia course home](../04%20Revision%20Booklets/Russia/Rebuilt%20teaching%20course/Russia%20-%20Course%20home.html) |
| Russia source questions | 15-page guide to value and weight, using the actual January 2025 questions, source booklet, mark scheme and substantive report | Linked from the Russia course home |

The released Russia material totals {rp+rc+15} pages. Chapter 01 is 14 + 10 pages; chapter 02 is {r['chapters'][1]['pages']} + {r['chapters'][1]['companion_pages']} pages. **Russia chapters 03–13 are not yet rebuilt.** Preparation notes for chapter 03 are saved; no chapter 03 teaching draft or PDF is being represented as complete.

Start with the new course homes. The opening page labels the older booklets as previous references. Original textbooks, official papers, Claude drafts and superseded teaching versions are preserved. A finished resource is not evidence that Chinua has read, recalled or mastered it.

## Teaching agreement

Use the History-specific shared skill, version **1.2.0**: `skills/teach-history-from-first-principles/SKILL.md`. The project copy is canonical; the Codex and Claude installed copies and portable ZIP are mirrors. Do not use the Business booklet skill or its layout for History.

Teach from the beginning with continuous, substantial explanation: setting, people, institutions, chronology, key terms, aims, causes, consequences, precise evidence and competing interpretations. Britain was studied too long ago to assume retained knowledge. Manageable sections must still make one connected full course.

After teaching: read → cover → free blurt → assess all significant gaps → at most three immediate repairs → apply or return later. Typos and rough wording are fine if the meaning is sound. Distinguish actual errors, important omissions, optional precision and material not yet taught. Move on when understanding is secure; do not repeat for its own sake.

The accepted clearer companions contain precise optional recall checks and a complete authored essay-plan walkthrough: introduction, distinct possible body paragraphs, Point → Explanation → Evidence in the plan, each example explained and linked, evaluation, mini-judgements, a weighted conclusion, the strongest defensible answer and alternative routes. Secondary paragraph exercises are labelled as such. Source questions retain their separate IAL methods. Give a requested plan directly, without turning it into a test.

## Reviews and reproducible files

- Britain: `work/history-course-redesign/course_manifest.json`, `BRITAIN-FULL-COVERAGE-REVIEW.md`, `BRITAIN-FINAL-NAVIGATION-VERSION-CHECK.md` and chapter content/visual reports. Full final-page inspection, text-retention checks and source/teaching reviews are recorded. All 16 specification subtopics are mapped; final identified repairs are closed.
- Russia: `russia_course_manifest.json`, `RUSSIA-CH01-INDEPENDENT-REVIEW.md`, `RUSSIA-CH02-INDEPENDENT-REVIEW.md`, their final visual reports and the two source-method reports. Every released PDF page was inspected; paragraph retention and current-file hashes were verified. These are bounded reviews, not a claim that the unfinished course is cleared.
- Editable Russia sources: `work/history-course-redesign/codex-russia/ch01-*.html` and `ch02-*.html`; guide in `russia-source-method/`. Final staged copies, page images and review metadata are in `russia-release-candidates/01` and `02`.
- Continue with `stage_russia_chapter.py`, `render_review_pages.py`, `check_text_retention.py`, independent content and page review, then `publish_russia_chapter.py`. Do not rerun one-shot repair scripts over already repaired sources. Publishing rebuilds the course home from the manifest.
- See `CHECKPOINT-VERIFICATION.json` for the final saved-file/link/skill consistency audit. This does not repeat the historical reviews.

## Collaboration and next work

Actual Claude collaborated on the early Britain chapters. When its app reported a usage limit resetting at 05:50, Codex continued in separate files and obtained independent reviews from additional Codex agents. **Those reviewers are not Claude.** Claude's later follow-up has not happened at this checkpoint; the stated reset time is an earlier observation, not a fresh availability check.

Latest user instruction was to finish, format, save and update the handover to show where we are. This checkpoint closes the currently authored material. The wider authorised Russia rebuild remains unfinished; no background continuation or whole-commission completion is claimed.

On continuation, read this status, the canonical skill and `work/history-course-redesign/CODEX-TO-CLAUDE.md`. Recheck actual Claude availability and coordinate one owner per file. Codex's finished sources remain in `codex-russia/`; Claude's `claude/` originals are untouched. No editor is assigned an active 03–13 draft at this saved checkpoint. Record ownership before starting; routine approval for the already commissioned course is not required.

Next chapter: Russia 03, government 1953–85. Read `RUSSIA-PRODUCTION-BRIEF.md`, `RUSSIA-FIRST-FOUR-REVIEW-CHECKLIST.md`, `RUSSIA-CH03-PREPARATION.md` and `RUSSIA-LATE-PERIOD-SOURCE-CHECK.md`. These preserve textbook corrections and unresolved exact-source checks. Then continue 04–13, keeping full late-period coverage through 1991. Do not reproduce the old set's gaps or import the UK textbook's exam formats.

Scope remains Issue 6. Textbook printed page +2 gives PDF page for Russia; OCR page filenames use printed page numbers. Consult scans for ambiguous evidence. Neither the archive nor this handover proves a new session has reread every source.

USA/Superpowers teaching production is unchanged; their intended core textbooks are still not supplied. The live tutor document is linked in AGENTS.md and Start Here; no automatic sync or learner progress is invented. Earlier verified local app access and sleep settings are recorded in the history; no broad account safeguards were disabled.
'''

# Preserve the previous entry points before replacing their current summaries.
files = ['AGENTS.md', 'CLAUDE.md', '00 Start Here/History IAL - Start here.html',
         '07 Shared Handover/HANDOVER.md', '07 Shared Handover/HISTORY-REBUILD-COORDINATION.md',
         'work/history-course-redesign/CODEX-TO-CLAUDE.md', 'work/history-course-redesign/RUSSIA-PRODUCTION-BRIEF.md']
backup = w / 'previous-releases' / ('checkpoint-' + datetime.now().strftime('%Y%m%d-%H%M%S'))
for rel in files:
    dest = backup / rel; dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(root / rel, dest)
(handover / 'CURRENT-STATUS.md').write_text(status, encoding='utf-8')

lead = f'''## Current checkpoint — {stamp}

Read [CURRENT-STATUS.md](CURRENT-STATUS.md) first for the complete saved state and next steps. It supersedes all older production-status and ownership entries below.

**Britain is complete:** all 16 chapters, {bp} reading + {bc} companion pages, fully released after independent content and final-page review. **Russia is partly rebuilt:** chapters 01–02 ({rp} reading + {rc} companion pages) and the 15-page source-method guide are finished and released. Chapters 03–13 remain to be authored; chapter 03 preparation is saved.

The new History skill is **1.2.0**, shared by Codex and Claude. The clearer full essay-plan standard is applied throughout the released courses. Current homes are in `04 Revision Booklets/Britain/Rebuilt teaching course/` and `04 Revision Booklets/Russia/Rebuilt teaching course/`. Start Here points to these. Earlier materials are preserved as previous references.

Actual Claude follow-up on later Codex-authored material remains pending. Independent additional Codex reviews are recorded honestly as Codex reviews. No learner mastery or automatic background continuation is claimed. Read the current ownership/continuation instructions before editing; do not use the older pilot-stage assignments below.

---

## Historical record — superseded where the checkpoint differs

The following dated entries are preserved for provenance. Their “current”, “next”, version numbers and unfinished gates describe their own date/time, not the present checkpoint.

'''
for name, heading in [('HANDOVER.md', '# Shared handover'), ('HISTORY-REBUILD-COORDINATION.md', '# History teaching rebuild — coordination')]:
    p = handover / name; old = p.read_text(encoding='utf-8-sig')
    assert '## Current checkpoint —' not in old
    p.write_text(heading + '\n\n' + lead + old, encoding='utf-8')

p = root / 'AGENTS.md'; s = p.read_text(encoding='utf-8-sig')
insert = f'''## Saved course status — 4 November 2026
Read the controlling checkpoint at the top of `07 Shared Handover/HANDOVER.md` and `07 Shared Handover/CURRENT-STATUS.md`. Britain: all 16 chapters released ({bp+bc} pages). Russia: chapters 01–02 plus the source-method guide released ({rp+rc+15} pages); 03–13 remain unfinished. The old teaching sets are previous references. Shared History skill version 1.2.0 controls the method; current manifests and review records control release status. Actual Claude follow-up is pending, distinct from completed additional Codex reviews. No automatic background continuation or learner mastery is claimed.

'''
s = s.replace('## Papers and starting point', insert + '## Papers and starting point', 1)
p.write_text(s, encoding='utf-8')
(root / 'CLAUDE.md').write_text('''# Claude entry point

Read `AGENTS.md`, the current checkpoint at the top of `07 Shared Handover/HANDOVER.md`, and `07 Shared Handover/CURRENT-STATUS.md` before work. Older handover entries are historical.

Britain's 16-chapter rebuild is finished and released. Russia chapters 01–02 and the source-method guide are released; chapters 03–13 remain unfinished. Start from the new course homes, not the old booklets. No learner mastery is implied.

Use the canonical shared History skill, version 1.2.0:
`07 Shared Handover/skills/teach-history-from-first-principles/SKILL.md`.
The local Codex/Claude skill folders and ZIP are verified mirrors. Do not use the Business booklet skill or the rejected old History layout. Content learning and connected understanding come first; the separate companions contain the user's full worked essay-plan standard.

Read `work/history-course-redesign/CODEX-TO-CLAUDE.md` and the current coordination checkpoint before editing. Actual Claude's follow-up on later Codex-authored work remains pending; additional Codex reviews are not Claude reviews. Recheck availability and record the next chapter/file owner before starting. Preserve sources and older versions. Routine approval is not required for the already authorised course; do not imply unattended work is still running after the saved checkpoint.
''', encoding='utf-8')

(w / 'CODEX-TO-CLAUDE.md').write_text(f'''# Codex to Claude — saved handoff

{stamp}. This replaces the old pilot-stage brief; its previous copy is preserved under `previous-releases/checkpoint-*`.

Read `07 Shared Handover/CURRENT-STATUS.md` and the canonical History skill 1.2.0 first. The user asked us to finish and save the current work and make every entry point accurate.

## Completed

- Britain: all 16 chapters, {bp} reading + {bc} full recall/reasoning companion pages. Start at `04 Revision Booklets/Britain/Rebuilt teaching course/Britain - Course home.html`.
- Russia: chapters 01–02, {rp} reading + {rc} companion pages, plus the 15-page guide to genuine January 2025 source questions. Start at `04 Revision Booklets/Russia/Rebuilt teaching course/Russia - Course home.html`.
- Source/teaching reviews, individual final-page checks, text retention and version records are saved. Read their exact scope; no guarantee of error-free content or learner readiness is made.
- All released companions use the user's latest clarification: precise recall; model introduction; distinct paragraph options; specific explained evidence; evaluation; weighted strongest judgement and alternatives. Do not reduce this to generic answer advice.

## Your follow-up and remaining production

Your app last reported a usage reset at 05:50. That availability has not been rechecked at this checkpoint. Codex continued with additional independent Codex reviewers while preserving your original drafts. These reviews must not be attributed to you. Your independent follow-up on later Britain material remains useful and pending.

Russia 03–13 are still to be rebuilt. No 03 teaching draft was created; `RUSSIA-CH03-PREPARATION.md` is source preparation only. Read the production brief, first-four checklist and late-period source check before writing. Existing Codex 01/02 source fragments are in `codex-russia/`, and the source guide is in `russia-source-method/`. Your `claude/` folder is untouched. Record the agreed owner for each next chapter in the coordination file before editing, to prevent duplicate work.

Continue from chapter 03 (government 1953–85), then follow the thirteen-chapter map. Use substantial connected teaching and separate reasoning companions. All specified late-period material must reach 1991. The source method remains WHI02 value/weight, not the UK book's assessment model.

Hand over editable sources, actual sources read, uncertainties and review requests. Publish only after content repair verification, PDF generation, exact text retention, every-page inspection and navigation checks. The source and output hashes are part of the saved record. Do not rerun old one-shot fix scripts or overwrite a newer release from an older draft.

This file is a shared-file handoff, not a claim that a new chat message was delivered to Claude after the cap. No background work is promised after saving.
''', encoding='utf-8')

p = w / 'RUSSIA-PRODUCTION-BRIEF.md'; s = p.read_text(encoding='utf-8-sig')
s = s.replace('## Sources and scope', f'''## Saved production state — {stamp}

Britain is complete. Russia chapters 01–02 and the separate 15-page source-method guide are released after review. Chapters 03–13 remain to be rebuilt; chapter 03 preparation is saved in `RUSSIA-CH03-PREPARATION.md`. The current checkpoint is `07 Shared Handover/CURRENT-STATUS.md`. This is the next-work brief, not a claim that all thirteen chapters exist.

## Sources and scope''', 1)
s = s.replace('Claude owns `work/history-course-redesign/claude/russia/`; Codex owns independent review and published copies.', 'Codex owns the finished 01/02 sources in `work/history-course-redesign/codex-russia/`, the separate source guide and published integration. Claude\'s original `claude/russia/` area remains separate and untouched. At this checkpoint no active 03–13 draft is assigned: record the next owner in the coordination file before authoring. Actual Claude follow-up remains pending; completed additional Codex reviews are not Claude reviews.')
p.write_text(s, encoding='utf-8')

p = root / '00 Start Here/History IAL - Start here.html'; s = p.read_text(encoding='utf-8-sig')
s = s.replace('Shared local workspace · teaching rebuild started 4 November 2026', f'Shared local workspace · saved checkpoint 4 November 2026')
start = s.index('<section id="history-rebuild"'); end = s.index('</section>', start) + len('</section>')
s = s[:start] + f'''<section id="history-rebuild" style="border-left:5px solid #ef233c;padding:10px 24px;margin:28px 0"><h2>Your current teaching courses</h2><p><b>Britain — finished.</b> All 16 chapters with separate recall and full essay-plan companions: {bp+bc} pages, checked and released.</p><p><a href="../04%20Revision%20Booklets/Britain/Rebuilt%20teaching%20course/Britain%20-%20Course%20home.html">Open Britain — lessons in reading order →</a></p><p><b>Russia — first two chapters finished.</b> Foundations and Lenin, then Stalin: {rp+rc} pages of teaching and companions, plus a 15-page source-question guide. Chapters 03–13 are still to be rebuilt.</p><p><a href="../04%20Revision%20Booklets/Russia/Rebuilt%20teaching%20course/Russia%20-%20Course%20home.html">Open Russia — completed lessons and remaining chapters →</a></p><p>Read a manageable section, cover it and explain it freely. We assess understanding, repair important gaps and move on when secure. Typos are fine. The separate companions explain how to build and weigh a full essay answer.</p><p class="small"><a href="../07%20Shared%20Handover/CURRENT-STATUS.md">Current status and continuation record</a> · <a href="../07%20Shared%20Handover/HANDOVER.md">Shared handover</a>. Older booklets below are preserved previous versions.</p></section>''' + s[end:]
s = s.replace('Both Britain and Russia teaching sets have been independently reviewed; corrections and targeted coverage repairs remain.', 'The new Britain course and first two Russia chapters are released; the rest of Russia is still being rebuilt.')
s = s.replace('Russia: earlier set, awaiting the full rebuild', 'Russia: previous teaching set')
s = s.replace('latest independent review</a> for exact page corrections and remaining coverage repairs. Claude will correct and rebuild the teaching PDFs.', '2 November review of this earlier set</a> for its recorded corrections and gaps. Use the new course links above for completed replacements.')
s = s.replace('The first full Britain booklet review is complete; the latest report records corrections and targeted gaps.', 'The full new Britain course has now been rebuilt and checked against these books and the IAL scope; its review records are linked from the current status.')
# Keep preserved reference lists accessible without competing with the current lessons.
s = s.replace('<div class="card" id="russia">', '<details><summary>Previous Russia materials — preserved references</summary><div class="card" id="russia">', 1)
s = s.replace('</div><div class="card" id="britain">', '</div></details><details><summary>Previous Britain materials — preserved references</summary><div class="card" id="britain">', 1)
s = s.replace('</div><h2>Your exams</h2>', '</div></details><h2>Your exams</h2>', 1)
p.write_text(s, encoding='utf-8')
print(json.dumps({'saved_at': stamp, 'britain_pages': bp+bc, 'russia_pages': rp+rc+15, 'russia_remaining': '03–13', 'backup': str(backup)}, ensure_ascii=False))

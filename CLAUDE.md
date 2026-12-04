<<<<<<< Updated upstream
@AGENTS.md
=======
## GitHub sync — required every session (4 December 2026)

This folder is a clone of `chinua339/history-ial` (branch `main`). Chinua does not use git; agents keep it in sync so cloud sessions can carry on when the laptop is off.

- **At the start of every session**, before reading or editing anything, run `git pull --rebase origin main` in the project root.
- **At the end of any session that changed files**, run `git add -A`, commit with a short plain description of what changed, then `git push origin main`.
- Never force-push, never rewrite pushed history, and never resolve a conflict by discarding either side. If a pull or push conflicts, stop and tell Chinua in plain words.
- A Windows scheduled task, "History IAL GitHub sync", runs `99 Project Records/Working files/github-sync/auto-sync.ps1` every 30 minutes and at sign-in as a safety net. Its notes go to `sync-log.txt` in that folder (kept on the laptop only). Check it if anything looks out of step.
## Britain essay marker and cleaner study log — 4 December 2026

At Chinua's request, Claude Code built the **Britain essay marker**, a live page at https://claude.ai/artifact/T6UhCunYxv9m5F3fU8ewQC: all 72 WHI01/1D past-paper questions (16 starred as key), marking of typed or photographed answers against each question's own mark scheme and examiner report, annotated model answers from the Essential evidence bank, saved attempts with score charts, a recurring-mistakes analysis and an export. Source and notes: `99 Project Records/Working files/exam-markers/britain/README.md`. Marks are Claude's estimates, not Pearson marks.

Marked essays are copied every evening by a Claude scheduled task into `01 Unit 1 - Britain 1964-90/03 My Answers and Feedback/Essay marker/` (one Markdown file each: answer, mark and full feedback) and into `05 Shared Guides and Study Log/03 Study Session Log/marker-attempts.json`. Read those files when tutoring or updating the study log.

**The study log is now generated.** Edit `sessions.json` in `05 Shared Guides and Study Log/03 Study Session Log/`, then run `python "99 Project Records/Working files/study-log-cleanup-20261204/build_log.py"` to rebuild the HTML and PDF. Do not hand-edit the HTML. The summary comes first and the full per-session detail sits in the second half; nothing was removed. The previous narrative log is preserved in `study-log-cleanup-20261204/before/`.
## Superpower Relations course built — 4 December 2026

At Chinua's request, Claude Code built the Unit 4 Superpower Relations 1943–90 course (WHI04/1C) in the same format as Britain, Russia and USA: **10 chapters, each with a READ booklet and a recall/reasoning TEST companion, plus a Section A historians' interpretations guide. 264 pages in total.** Daily copies (`00 GUIDE`, `01a`–`10b`) are in `04 Unit 4 - Superpower Relations 1943-90/01 Lessons and Practice`; editable HTML sources, PDFs, build files and `Superpowers - Course home.html` are in that unit's `99 Reading Views and Course Sources`. The browser dashboard's page (`dashboard-pages/superpowers.html`) lists every chapter.

Chapters: 01 From allies to rivals 1941–45; 02 The division of Europe 1945–49; 03 The Cold War goes global 1949–53; 04 Explaining the Cold War, the historians' debate; 05 Peaceful coexistence and the Iron Curtain 1953–64; 06 The bomb, Cuba and the Sino-Soviet split 1953–64; 07 Stalemate 1964–79; 08 Detente 1969–79; 09 Renewed confrontation 1979–85; 10 The end of the Cold War 1985–90. Companions use genuine official questions (Section A for Chapters 01–04, Section B for 05–10).

**No textbook was available.** Sources are the Issue 6 specification, the WHI04/1C papers, mark schemes and examiner reports 2017–25, and David's tutor notes on Google Drive (read only, not edited), plus standard published facts. Estimates are labelled as estimates. Slips in the tutor notes are corrected openly in endnotes and logged in `99 Project Records/Working files/history-course-redesign/SUPERPOWERS-SOURCE-NOTES.md`; the plan is `SUPERPOWERS-PLAN.md` and the build script `build_superpowers_course.py`. These are Claude self-reviews, not subagent, Codex or tutor reviews; pages were visually checked as contact sheets, not page by page at full size. Chinua or David checking Chapters 05–10 against a textbook would be worthwhile.

Companions give every worthwhile correction (the 15 November rule). **Study continuation is unchanged.** No study time, learner progress or mastery is implied.
## USA Civil Rights course built — 4 December 2026

At Chinua's request, Claude Code built the Unit 3 USA Civil Rights 1865–2009 course (WHI03/1D) in the same format as Britain and Russia: **7 chapters, each with a READ booklet and a recall/reasoning TEST companion, plus a Section A source-question guide. 99 reading + 89 companion + 11 guide pages = 199 pages.** Daily copies (`00 GUIDE`, `01a`–`07b`) are in `03 Unit 3 - USA Civil Rights 1865-2009/01 Lessons and Practice`; editable HTML sources, PDFs and build files, plus `USA - Course home.html`, are in that unit's `99 Reading Views and Course Sources`. The browser dashboard's USA page (`dashboard-pages/usa.html`) lists every chapter.

Chapters: 01 Free at last 1865–77; 02 The triumph of Jim Crow 1883–c1900; 03 Roosevelt and race relations 1933–45; 04 The pressure for change 1954–65; 05 Landmark laws and a divided movement 1964–68; 06 Race relations and Obama c2000–09; 07 The five themes 1865–2009 (Section B synthesis). Each companion has a genuine official Section A walkthrough (Chapters 01–06) and complete Section B plans built on official questions (Chapter 01 uses a labelled authored practice question).

Sources: the Issue 6 specification, the topic guide, every 1D paper, mark scheme and examiner report from January 2017 to June 2025, the OCR/Hodder textbook (which ends in 1992), and David's "Chinua Civil Rights" Google Doc. No textbook covers c2000–09, so Chapter 06 relies on mark schemes and standard published figures, flagged in its endnotes as its weakest-sourced chapter. Errors found in the tutor's notes, the textbook and the mark schemes are corrected openly in endnotes and companions, not silently. The review record is `99 Project Records/Working files/history-course-redesign/usa/USA-REVIEW.md`. These are Claude self-reviews, not subagent, Codex or tutor reviews; every page was visually checked as a contact sheet. The build script is `usa/publish_usa.py`, and the plan is `usa/USA-CHAPTER-PLAN.md`.

Companions give every worthwhile correction (the 15 November rule), not a capped number. **Study continuation is unchanged** (Britain Chapter 08 section 1; Russia Chapter 03 section 4). No study time, learner progress or mastery is implied.
## Russia chapters 10–13 completed — 1 December 2026

At Chinua's request ("Yes, finish them"), Claude Code finished and released Russia chapters **10 Culture and the boundaries of expression, 11 Work, housing and security, 12 Women and family and 13 Education and young people**, each with its recall/reasoning companion. **All 13 Russia chapters are now available: 196 reading + 198 companion + 15 source-guide pages = 409 pages.** Daily copies are `10a`–`13b` in `02 Unit 2 - Russia 1917-91/01 Lessons and Practice`; course sources, the course home, the browser dashboard and `russia_course_manifest.json` are updated.

Each chapter had an independent Claude-subagent content review against the textbook, the Issue 6 specification, official papers, mark schemes and examiner reports (`RUSSIA-CH10…13-SUBAGENT-REVIEW.md`). Must-fix and should-fix findings were repaired (`RUSSIA-CH10…13-REVIEW.md`). Text retention passed, and every page was visually inspected. New companion material uses genuine official questions, including source walkthroughs for June 2019 Q1(a) (culture 1985–91), January 2020 Q1(b) (women) and January 2020 Q1(a) (education). These are Claude reviews, not Codex or tutor reviews. Drafts as found and every replaced file are preserved under `99 Project Records/Working files/history-course-redesign/previous-releases/` (`russia-ch10-13-drafts-before-finish-20261201`, `russia-before-ch10-13-release-20261201`); publication record `RUSSIA-10-13-PUBLISH.json`.

Note for chapters 01–09: some older companions still say "no more than three priority repairs at once", which the 15 November feedback clarification supersedes. Those files were not edited by this task. **Study continuation is unchanged** (Britain Chapter 08 section 1; Russia Chapter 03 section 4). No study time, learner progress or mastery is implied.
## Browser-only START HERE — 1 December 2026

Chinua asked to remove the confusing standalone HTML START HERE entries and keep the browser version. The learner entry point is [http://127.0.0.1:8765/study-898bbf4f848558ac20601641dac13fa2/](http://127.0.0.1:8765/study-898bbf4f848558ac20601641dac13fa2/), opened as a **browser target**. `00 START HERE.md` contains the same link. Do not recreate or open START HERE HTML files in the root, unit folders or old `00 Start Here` folder.

The six active dashboard sources now live under `99 Project Records/Working files/start-here-browser-20261107/dashboard-pages/`: `home.html`, `britain.html`, `russia.html`, `usa.html`, `superpowers.html`, and `shared.html`. Edit these internal sources for future dashboard updates. The preserved legacy home hard link lives alongside them as `legacy-home.html`. The reader maps the former HTTP paths to these sources, so saved browser addresses and PDF course links remain valid. Earlier instructions naming visible START HERE HTML files are historical and superseded by this change. The reader launcher, stable address and separate-tab behaviour remain in use.

## Britain and Russia teaching update — 19 November 2026

Chinua authorised incorporating useful parts of the reviewed learning-tutor package into the existing History setup, preserving his preferences and adding no tracking system. Shared method **1.4.2** now controls. Read the “Cumulative recall and adaptive support” section in `99 Project Records/Shared Handover/skills/teach-history-from-first-principles/SKILL.md`.

Use brief cumulative recall from the existing personal banks when it fits the study plan, revisit actual mistakes after a delay, and reduce hints as independent understanding develops. Default factual recall to years, key names and events. Keep direct answers, read-cover-blurt, requested mobile multiple choice, prompt skip/next/stop, answer-specific feedback and distinct Britain/Russia exam methods. No compulsory testing, automatic mastery ratings, separate learner profiles, new tracking fields, hooks or reminders. Continue using the existing handover, evidence banks and session log; a resource or instructions update does not count as study time or learner progress.

Both Codex and Claude use this shared project copy. Read `CURRENT-STATUS.md` in the shared handover for the actual continuation point; older dated instructions below are historical where superseded.

## Russia reading-format update — 7 November 2026

Existing Russia chapters 01–09, all nine recall/reasoning companions and the source-method guide now use developed points chosen for Russia's content, with context, chronology, transitions and synthesis in prose. Full model introductions, paragraphs, conclusions and source answers remain prose. Original wording, evidence, qualifications, figures and references are retained. Value and weight retain their different Paper 2 methods. This is a presentation revision, not a new historical fact audit or evidence of learner progress.

The released set is **136 reading + 121 companion + 15 source-guide pages = 272 pages** in 19 PDFs. All pages were visually reviewed; repaired pages were checked again. Main course files and daily READ/TEST copies match. Use `02 Unit 2 - Russia 1917-91/00 START HERE.html`. Chapters **10–13 remain unfinished**; the old 4 November summary saying only 01–02 existed is superseded for availability.

Previous files: `99 Project Records/Working files/history-course-redesign/previous-releases/russia-before-developed-points-20261107/`. Review and checks: `99 Project Records/Working files/history-course-redesign/russia-developed-points-20261107/REVIEW.md` and `FINAL-VERIFICATION.json`. Shared method **1.4.0** is synchronised to both installed mirrors and ZIP. Britain, original textbooks, official papers and the live tutor Google Doc are unchanged by this task.

# Claude entry point

## Folder organisation — 7 November 2026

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

Read `AGENTS.md`, the current checkpoint at the top of `99 Project Records/Shared Handover/HANDOVER.md`, and `99 Project Records/Shared Handover/CURRENT-STATUS.md` before work. Older handover entries are historical.

Britain's 16-chapter rebuild is finished and released. Russia chapters 01–09 and the source-method guide are available; chapters 10–13 remain unfinished. Britain has 531 pages; Russia has 272 pages. Start from the new course homes, not the old booklets. No learner mastery is implied.

Use the canonical shared History skill, version 1.4.2:
`99 Project Records/Shared Handover/skills/teach-history-from-first-principles/SKILL.md`.
The local Codex/Claude skill folders and ZIP are verified mirrors. Do not use the Business booklet skill or the rejected old History layout. Content learning and connected understanding come first; the separate companions contain the user's full worked essay-plan standard.

Chinua's 15 November feedback clarification supersedes earlier three-repair limits: give the actual number of worthwhile corrections and important omissions, specific to his whole attempt and grounded in the relevant exam criteria. Do not pad, artificially group or withhold feedback to fit a number. Explain exact repairs and their significance; distinguish official requirements from optional advice and do not invent fixed mark penalties or examiner preferences. Follow the full clarification in AGENTS.md and the shared skill.

Read `work/history-course-redesign/CODEX-TO-CLAUDE.md` and the current coordination checkpoint before editing. Consult each dated review for its author and scope. Claude's 5 November Russia work and Codex's 7 November format review are separate records; do not attribute Codex reviews to Claude. Recheck availability and record the next chapter/file owner before starting. Preserve sources and older versions. Routine approval is not required for the already authorised course; do not imply unattended work is still running after the saved checkpoint.

## Britain reading-format update — 6 November 2026

All 16 Britain teaching chapters and all 16 recall/reasoning companions now use introductory explanation with developed bullet points and connecting prose. Full model introductions, paragraphs and conclusions remain prose. All original historical wording, evidence, qualifications, figures and source references are retained; this is a format revision, not a new historical fact audit. The current set is 323 reading + 208 companion pages = 531 pages.

The existing course filenames and the START HERE reading/test copies have been replaced. Previous files are preserved in `work/history-course-redesign/previous-releases/britain-before-developed-points-20261106/`. Review and final-file checks: `work/history-course-redesign/britain-developed-points-20261106/REVIEW.md`. Shared History method is now **1.3.0**. The map, story overview, original textbooks, official papers, Russia and live tutor Google Doc are unchanged. No learner progress is inferred. This supersedes the earlier Britain format/page-count snapshots only.
>>>>>>> Stashed changes

Claude Code: the instructions above (`AGENTS.md`) are shared with Codex and apply in full, including the GitHub sync rule in section 1. Keep project-wide rules in `AGENTS.md`, not here.

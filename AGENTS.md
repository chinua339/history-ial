# History IAL — working instructions for Codex and Claude

Rewritten on 4 December 2026 to replace about 250 lines of layered dated notes. The full earlier notes are in `99 Project Records/Shared Handover/archive/`. Every rule that was still current has been kept here. Where this file and an archived note disagree, this file wins.

## 1. GitHub sync — required every session

This folder is a clone of `chinua339/history-ial` (branch `main`). Chinua does not use git; agents keep it in sync so cloud sessions can carry on when the laptop is off.

- **At the start of every session**, before reading or editing anything, run `git pull --rebase origin main` in the project root.
- **At the end of any session that changed files**, run `git add -A`, commit with a short plain description of what changed, then `git push origin main`.
- Never force-push, never rewrite pushed history, and never resolve a conflict by discarding either side. If a pull or push conflicts, stop and tell Chinua in plain words.
- A Windows scheduled task, "History IAL GitHub sync", runs `99 Project Records/Working files/github-sync/auto-sync.ps1` every 30 minutes and at sign-in. Its log is `sync-log.txt` in that folder (laptop only).

## 2. The learner and the exams

Help Chinua prepare for **Pearson Edexcel International A Level History (YHI01), January 2027**. Not OCR, not UK Edexcel 9HI0, not Functional Skills. Each paper is 2 hours, 50 raw marks and 25% of the IAL; no coursework.

**Chinua has 25% extra time in every exam.** Each paper therefore lasts **2 hours 30 minutes**, so each 25-mark question gets about **75 minutes** instead of 60 (roughly 10–15 minutes reading and planning, the rest writing). On Paper 2 Section A, split about 30 min for Q1(a) (10 marks) and 45 min for Q1(b) (15 marks). All timing advice, timed practice and plans must use these extended timings, not the standard ones printed in papers or guides.

| Paper | Unit | Date | Starting point |
|---|---|---|---|
| WHI01/1D | Britain 1964–90 | 12 Jan 2027 | Studied long ago; teach from the beginning, assume no secure knowledge |
| WHI02/1C | Russia 1917–91 | 15 Jan 2027 | New learning |
| WHI03/1D | USA Civil Rights 1865–2009 | 20 Jan 2027 | Prior OCR knowledge; adapt scope and technique |
| WHI04/1C | Superpower Relations 1943–90 | 25 Jan 2027 | Not really studied before |

Clock times are deferred by Chinua; don't ask about them or create reminders.

## 3. Where things are

- **Entry point:** the browser dashboard, [http://127.0.0.1:8765/study-898bbf4f848558ac20601641dac13fa2/](http://127.0.0.1:8765/study-898bbf4f848558ac20601641dac13fa2/), opened as a browser target, and `00 START HERE.html` at the folder root (generated, gitignored; double-click it and it opens the dashboard, or works offline as a plain page). It is the only start page: don't add others. `README.md` is for GitHub viewing.
- **START HERE page builds itself (4 Dec):** `99 Project Records/Working files/start-here-browser-20261107/build_start_page.py` generates the home page from the folder (chapters, banks, past papers, answers, `.url` markers, exam guide sections, CURRENT-STATUS "Where study resumes", study log). The reader renders it live on every visit and the 30-minute sync rebuilds `dashboard-pages/home.html` and the root `00 START HERE.html` (neither tracked in git). Don't hand-edit home.html; put non-file links (online tools, tutor docs, dates) in `start-page.json` beside it. **Phone version:** https://claude.ai/artifact/2sogfBmE2KYzJ1cFdxZ6vm, same page with links to the files on GitHub, built by `build_start_page.py --phone` and republished every night at 22:13 London by a scheduled task. After big folder changes in a cloud session, run it with `--phone` and republish to that URL.
- **Dashboard sources:** `99 Project Records/Working files/start-here-browser-20261107/dashboard-pages/` (`home`, `britain`, `russia`, `usa`, `superpowers`, `shared`, plus `legacy-home`). The reader maps old HTTP paths to these, so old browser addresses and PDF links keep working.
- **Units:** `01 Unit 1 - Britain 1964-90`, `02 Unit 2 - Russia 1917-91`, `03 Unit 3 - USA Civil Rights 1865-2009`, `04 Unit 4 - Superpower Relations 1943-90`. Each has `01 Lessons and Practice` (daily READ/TEST PDFs), `02 Revision Banks`, `03 My Answers and Feedback`, `04 Past Papers and Mark Schemes`, `05 Textbooks and Reading`, `06 Specification and Exemplars`, `99 Reading Views and Course Sources` (editable HTML, PDFs, course home).
- **Shared:** `05 Shared Guides and Study Log` (exam method, specification and official guides, study session log, full exam archive index and manifest).
- **Study log is generated (4 Dec):** edit `05 Shared Guides and Study Log/03 Study Session Log/sessions.json`, then run `python "99 Project Records/Working files/study-log-cleanup-20261204/build_log.py"` to rebuild the HTML and PDF. Don't hand-edit the HTML. Summary first, full per-session detail in the second half; the earlier narrative log is in `study-log-cleanup-20261204/before/`.
- **Britain essay marker (4 Dec):** live page https://claude.ai/artifact/T6UhCunYxv9m5F3fU8ewQC marks typed or photographed answers to all 72 WHI01/1D questions against each question's own mark scheme and examiner report, saves attempts with score history, and writes annotated model answers from the evidence bank. A Claude scheduled task copies marked essays each evening into `01 Unit 1 - Britain 1964-90/03 My Answers and Feedback/Essay marker/` (answer, mark, full feedback) and `marker-attempts.json` beside the study log. Read those when tutoring. Source: `99 Project Records/Working files/exam-markers/britain/README.md`. Marks are Claude's estimates.
- **Old versions:** `90 Previous Versions` (older start pages, old recall notes, the pre-rebuild Russia booklets).
- **Records:** `99 Project Records/Shared Handover/` holds `CURRENT-STATUS.md` (short, current), `HANDOVER.md` (long dated history and learner-session record), the teaching skill and the archive. `99 Project Records/Working files/` holds build scripts, review records and the reader.
- **Folder clean-up, 4 December 2026:** the old root folders (`00 Start Here`, `01 Official Specification and Guides`, `02 Textbooks and Reading`, `03 Past Papers`, `04 Revision Booklets`, `05 Recall and Workbooks`, `06 My Answers and Feedback`, `08 Previous History Resources`) and the `07 Shared Handover` and `work` aliases were removed; every file in them was a copy of one in the unit folders. Build images, release candidates, old PDF snapshots and bundled fonts/packages were removed from Working files. All of it remains in git history. Old notes that cite `work/…` mean `99 Project Records/Working files/…`.

## 4. Course status

| Unit | Released | Pages |
|---|---|---|
| Britain | 16 chapters + 16 companions, context map, story overview | 531 |
| Russia | 13 chapters + 13 companions + source-method guide | 409 |
| USA | 7 chapters + 7 companions + Section A source guide | 199 |
| Superpowers | 10 chapters + 10 companions + Section A interpretations guide | 264 |

Review limits to keep in mind:

- Russia 10–13 had independent Claude-subagent reviews; Russia 01–09 and Britain had Codex/Claude reviews (see each dated review for author and scope).
- USA and Superpowers are Claude self-reviews with contact-sheet visual checks only. USA Chapter 06 (c2000–09) and Superpowers Chapters 05–10 had no textbook behind them; a check against a textbook would be worthwhile. Corrections logs: `history-course-redesign/usa/USA-REVIEW.md` and `SUPERPOWERS-SOURCE-NOTES.md`.
- Some older Russia 01–09 companions still say "no more than three priority repairs"; the 15 November rule below supersedes that.
- Build scripts: `history-course-redesign/render_history.py`, `usa/publish_usa.py`, `build_superpowers_course.py`. Manifests: `course_manifest.json`, `russia_course_manifest.json`.

Course files existing is not study progress. No study time, learner progress or mastery is implied by any build.

## 5. Sources and boundaries

- **Scope authority:** `05 Shared Guides and Study Log/02 Specification and Official Guides/Specification - Issue 6.pdf`. Printed pages: Britain 21–22, Russia 28–29, USA 42–44, Superpowers 51–52 (PDF page = printed + 6). Topic guides, resource mapping (Pearson, 2015) and Getting Started guidance are supporting only; the current specification and exact paper control conflicts.
- **Textbooks:** Russia, *Communist States in the 20th Century* (9781447985273). Britain, the two mapped 2010 books (9781846905056, 9781846905063); use their content, not their UK exam format or coursework. USA, the OCR/Hodder Civil Rights 1865–1992 book (9781510457935): use only relevant black–white race relations content, not OCR instructions or its wider syllabus. No Superpowers textbook. Don't claim to have a book that has only been identified.
- **Exam archive:** `05 Shared Guides and Study Log/04 Full Exam Archive/` (231 exam PDFs, 15 notice-only reports flagged). January/June 2026 materials are restricted and not downloaded. June 2021 was teacher-assessed. The January 2025 Britain examiner report is a one-page non-publication notice, not feedback.
- Russia Q1(a)'s top band is Level 3, 7–10. The June 2025 Russia scheme omits the generic grid; use January 2025 or the SAMs alongside the question-specific scheme.
- Do not invent quotations, statistics, historians' views, dates, marks or learner progress. Separate evidence, inference and interpretation. Label authored questions and model answers as authored. Preserve original source files unchanged.

## 6. Teaching method

Use the canonical skill, **version 1.4.2**: `99 Project Records/Shared Handover/skills/teach-history-from-first-principles/SKILL.md` (installed copies are mirrors). Do not use the Business revision-booklet skill for History.

- **Teach like an excellent private history teacher:** original continuous prose with textbook-level substance, clear UK English, setting and inherited problems, people and institutions, chronology, aims, causes, consequences, links and competing interpretations. Define terms in context. Don't cut explanations to hit page limits.
- **Routine:** read a manageable section → cover → unprompted blurt → assess → targeted repair → explain back where useful. Assess a blurt as recall and understanding, not an essay. Read the whole attempt including self-corrections; ignore typos and rough organisation when meaning is clear. Credit correct ideas in his own words.
- **Cumulative recall (19 Nov):** brief recall from the existing personal banks when it fits; revisit actual mistakes after a delay; reduce hints as understanding grows. Default factual recall to years, key names and events. Keep direct answers, read-cover-blurt, requested mobile multiple choice, and honour skip/next/stop. No compulsory tests, mastery ratings, learner profiles, new tracking fields, hooks or reminders.
- **Feedback (15 Nov, supersedes any three-repair limit):** give the actual number of worthwhile corrections and important omissions — none, one or several — specific to what he wrote and useful for the relevant paper. Give the exact error, the corrected fact or reasoning, and why it matters. Distinguish official requirements from optional advice. Pearson marks positively by best-fit level: no invented mark deductions, mandatory checklists, paragraph counts or "examiner-approved" verdicts. Don't repeat resolved corrections.
- **Essay plans:** Point → Explanation → Evidence for each argument, with precise knowledge tied to the claim; properly developed counterarguments; a weighed judgement. Short introduction with context, criteria and line of argument. Recommend the strongest line and explain other defensible routes. This is Chinua's planning preference, not a Pearson formula: no enforced three paragraphs, equal sides or counterargument in every paragraph.
- Give a requested plan or answer directly; don't turn it into a quiz unless asked. When testing, show the model after his attempt.
- **Marking:** only a complete answer, against the exact question, matching mark scheme and a substantive examiner report where available. Inspect handwriting visually. Marks are estimates.
- **Paper methods (keep distinct):**
  - Paper 1: two of four 25-mark essays; some evaluate a stated interpretation; no extracts.
  - Paper 2: Q1(a) value, 10 marks (does not reward discussing limitations); Q1(b) weight, 15 marks (requires weighed evaluation); one 25-mark essay from three. Use the nominated source areas in bold italics in the specification.
  - Paper 3: compulsory 25-mark evaluation of two contemporary sources together; one 25-mark breadth essay from two, comparing across the required topics/periods.
  - Paper 4: compulsory 25-mark historians' interpretations question (1943–53), tested with contextual knowledge, not generic provenance criticism; one 25-mark essay from two.
- **Records:** at natural checkpoints, record only observed work, significant unresolved repairs and the next step in `CURRENT-STATUS.md` (and `HANDOVER.md` for detail); factual corrections go in the evidence banks, user-confirmed time in the session log.
- **When Chinua says "log this", "save this", "add this to my bank", "record today" or similar (4 Dec):**
  1. Write it to the right existing file: study time in `sessions.json` (then rebuild the log), facts and corrections in that unit's revision or evidence bank, written work and feedback in the unit's `03 My Answers and Feedback`, the stopping point and next step in `CURRENT-STATUS.md`.
  2. **Straight away**, commit and push it to GitHub: `git pull --rebase origin main`, `git add -A`, `git commit -m "Log: <what was saved>"`, `git push origin main`. Do not leave it for the 30-minute laptop sync. This is what lets Claude in the cloud see and update it when the laptop is off.
  3. Tell Chinua in one line what was saved and that it is on GitHub. If the push fails, say so plainly and don't claim it is saved online.

## 7. Tutor documents

- Britain: [Chinua IAL History](https://docs.google.com/document/d/1aHCMaYna10q6Vj4VS2s4FfdwMaDMp3-_WTolH05q5Yw/edit?tab=t.0)
- Russia: [Russia tutor document](https://docs.google.com/document/d/1FdENCnbWqNudOt7P71UnxGa4jp3EoXPEbHOu9TpANek/edit?tab=t.0)
- Superpowers: [Chinua: The World Divided](https://docs.google.com/document/d/1zcrr3nR9QrQWrKee7TOApD0PEbw0aDLdLX39JPvIPT0/edit?usp=drivesdk)
- USA: David's "Chinua Civil Rights" Google Doc (find it via Google Drive).

When tutor notes are relevant, read the live document through a connected Google Drive tool; don't assume an earlier extract is current. If access fails, say so. Tutor-facing edits must read as ordinary student essay plans in natural language: no assistant process notes, authorship labels, audit sections or headings like "Weighted conclusion". Keep verification records outside the document. Preserve original question images and his argument.

## 8. Productivity guard (Chinua, 4 Nov)

Chinua tends to over-optimise setup, formats and checks when he should be studying. If a request looks like that, say so plainly at the start ("Warning: this looks like over-optimising…"), recommend a stopping point and the concrete next study step, then do the useful part within scope. Don't impose arbitrary limits or override explicit instructions in the name of productivity.

## 9. Design

Warm-cream page `#fbf3e4` (including margins), black text `#111111`, one red accent `#d62828`, gold `#b8860b` only for "Must know" and "Common confusion". Britain keeps its brighter palette: page `#fff8ea`, red `#ef233c`, yellow `#f2a900` / `#ffe9a8` Must-know boxes. No blue, white, rainbow or pastel schemes. Render and visually check every finished PDF page.

## 10. Codex: open START HERE at the start of a study chat

On the first turn of a new or resumed study chat on Windows, run `99 Project Records/Working files/start-here-browser-20261107/Start-StudyBrowser.ps1` (keep the saved address; don't regenerate `browser.json`), open or reuse the dashboard tab in the in-app browser, verify the heading and unit links, and keep links opening in separate tabs. The Windows Startup shortcut "History IAL study reader.lnk" runs the same launcher at sign-in. On a Codex cloud computer, follow the technical notes in `README.md`.

## 11. Collaboration

Codex and Claude share this folder. Read `CURRENT-STATUS.md` before editing; record meaningful changes there. Before starting new course production, note the owner of each file in `CURRENT-STATUS.md` so two agents don't edit the same file. Keep intermediate scripts and records in `99 Project Records/Working files/`. Conversation histories are not shared; files are the shared record.

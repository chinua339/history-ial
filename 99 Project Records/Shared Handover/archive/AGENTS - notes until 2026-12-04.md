## GitHub sync — required every session (4 December 2026)

This folder is a clone of `chinua339/history-ial` (branch `main`). Chinua does not use git; agents keep it in sync so cloud sessions can carry on when the laptop is off.

- **At the start of every session**, before reading or editing anything, run `git pull --rebase origin main` in the project root.
- **At the end of any session that changed files**, run `git add -A`, commit with a short plain description of what changed, then `git push origin main`.
- Never force-push, never rewrite pushed history, and never resolve a conflict by discarding either side. If a pull or push conflicts, stop and tell Chinua in plain words.
- A Windows scheduled task, "History IAL GitHub sync", runs `99 Project Records/Working files/github-sync/auto-sync.ps1` every 30 minutes and at sign-in as a safety net. Its notes go to `sync-log.txt` in that folder (kept on the laptop only). Check it if anything looks out of step.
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

## Open START HERE when beginning a project chat — user preference, 7 November 2026

On a Codex cloud computer, follow [Cloud setup in the README](README.md#cloud-setup) when a study session starts or resumes. Check that the dashboard opens before sharing the current private preview. The PowerShell launcher below applies on Windows.

Chinua wants **History IAL — Start Here** open in the in-app browser whenever he starts or returns to a chat in this project. On the first assistant turn of a new or resumed study session, do this automatically without asking again:

1. Run `99 Project Records/Working files/start-here-browser-20261107/Start-StudyBrowser.ps1`. It checks the existing local reader and starts it if necessary, returning the saved browser address. Keep that address stable; do not regenerate `browser.json`.
2. Use the in-app browser in this chat. Reuse an existing root dashboard tab matching the saved HTTP address or its redirect to `files/00%20START%20HERE.html`. Otherwise open the saved address as a browser target. Keep lesson tabs open.
3. Verify that the dashboard heading and the unit links appear in the tab. If it shows a stale error, reload it after the reader is running and verify again. Keep the root tab open and mark it as a deliverable if the browser tools created it.
4. Preserve the new-tab behaviour: links on START HERE open separate browser tabs inside this app.

Since 3 December 2026, the current user's Windows Startup shortcut `History IAL study reader.lnk` runs the same launcher at sign-in. The first message in a new or resumed chat triggers the browser-tab step. If the computer or browser is unavailable, report what you could verify.

## Russia reading-format update — 7 November 2026

Existing Russia chapters 01–09, all nine recall/reasoning companions and the source-method guide now use developed points chosen for Russia's content, with context, chronology, transitions and synthesis in prose. Full model introductions, paragraphs, conclusions and source answers remain prose. Original wording, evidence, qualifications, figures and references are retained. Value and weight retain their different Paper 2 methods. This is a presentation revision, not a new historical fact audit or evidence of learner progress.

The released set is **136 reading + 121 companion + 15 source-guide pages = 272 pages** in 19 PDFs. All pages were visually reviewed; repaired pages were checked again. Main course files and daily READ/TEST copies match. Use `02 Unit 2 - Russia 1917-91/00 START HERE.html`. Chapters **10–13 remain unfinished**; the old 4 November summary saying only 01–02 existed is superseded for availability.

Previous files: `99 Project Records/Working files/history-course-redesign/previous-releases/russia-before-developed-points-20261107/`. Review and checks: `99 Project Records/Working files/history-course-redesign/russia-developed-points-20261107/REVIEW.md` and `FINAL-VERIFICATION.json`. Shared method **1.4.0** is synchronised to both installed mirrors and ZIP. Britain, original textbooks, official papers and the live tutor Google Doc are unchanged by this task.

# History IAL - shared working instructions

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

Help Chinua prepare for Pearson Edexcel International A Level History YHI01, January 2027. This is not Functional Skills and not OCR or the UK Edexcel 9HI0 assessment.

## Britain reading-format update — 6 November 2026

All 16 Britain teaching chapters and all 16 recall/reasoning companions now use introductory explanation with developed bullet points and connecting prose. Full model introductions, paragraphs and conclusions remain prose. All original historical wording, evidence, qualifications, figures and source references are retained; this is a format revision, not a new historical fact audit. The current set is 323 reading + 208 companion pages = 531 pages.

The existing course filenames and the START HERE reading/test copies have been replaced. Previous files are preserved in `work/history-course-redesign/previous-releases/britain-before-developed-points-20261106/`. Review and final-file checks: `work/history-course-redesign/britain-developed-points-20261106/REVIEW.md`. Shared History method is now **1.3.0**. The map, story overview, original textbooks, official papers, Russia and live tutor Google Doc are unchanged. No learner progress is inferred. This supersedes the earlier Britain format/page-count snapshots only.

## Current course status — 7 November 2026

Read `99 Project Records/Shared Handover/CURRENT-STATUS.md` for current production status and next steps, and `HANDOVER.md` alongside it for the dated history and learner-session record. Britain: all 16 chapters and companions available, 531 pages. Russia: chapters 01–09 plus the source-method guide available, 272 pages; chapters 10–13 remain unfinished. Shared History method **1.4.2**, incorporating the 15 November feedback clarification and 19 November recall update, controls the current approach. The 7 November format release preserved the original content; it was not a fresh historical audit. No learner mastery or background work is implied. Older checkpoints are historical and must not restart already completed chapters.

## Papers and starting point
- WHI01/1D Britain 1964-90: 12 January 2027. Studied a long time ago. Chinua clarified on 3 November 2026 that this should be taught from the beginning, not treated as quick relearning; assume no secure retained knowledge and build understanding in manageable sections.
- WHI02/1C Russia 1917-91, From Lenin to Yeltsin: 15 January 2027. New learning.
- WHI03/1D Civil Rights and Race Relations in the USA 1865-2009: 20 January 2027. Prior OCR knowledge; adapt scope and technique.
- WHI04/1C The World Divided: Superpower Relations 1943-90: 25 January 2027. User says not really studied before.
- Each paper is 2 hours, 50 raw marks and 25% of IAL. There is no coursework in this qualification.
- User-provided clock times: first three 09:30, final paper 07:00. Britain end time was truncated; 11:30 is inferred only. Pearson lists first three Afternoon, final Morning. User has deferred clock-time administration; do not prioritise or repeatedly ask about it. Do not silently convert or create reminders.

## Source order and boundaries
Read `99 Project Records/Shared Handover/HANDOVER.md` first. The current navigation page is `00 START HERE.html` at the project root. The initial Research and setup PDF remains useful for textbook identification; its original source counts are superseded by the handover and archive index.
Use 01 Official Specification and Guides/Specification - Issue 6.pdf as scope authority. Relevant printed pages: Britain 21-22, Russia 28-29, USA 42-44, Superpowers 51-52. PDF pages are printed page +6. Topic guides, resource mapping and older Getting Started guidance are supporting sources; current specification and exact paper control conflicts.
Textbook resource mapping is a Pearson document from 2015, verified as available on 1 Nov 2026; its old publication forecasts and web links are not current availability guarantees. The user has supplied Communist States in the 20th Century (9781447985273), saved in 02 Textbooks and Reading/Unit 2 Russia. The user also supplied the two mapped 2010 Britain textbooks (9781846905056 and 9781846905063), saved unchanged in 02 Textbooks and Reading/Unit 1 Britain; see Book records.json and the handover for identity checks and mapping limits. The intended USA and Superpowers core textbooks are still to be acquired. This is a UK Edexcel book: use mapped historical content, not its UK exam format or coursework instructions. A purchase link, preview or contents page is not the full book.
The old Civil Rights textbook is OCR 1865-1992, ISBN 9781510457935; use only relevant historical content, not OCR assessment instructions. The IAL USA unit concerns black-white race relations and reaches 2009; do not import the full OCR women/workers/Native Americans syllabus.
Preserve source files. Use lawful purchased/owned books or public publisher samples; do not claim to possess an ebook that has only been identified. Map each source to the IAL specification before authoring.
Do not invent quotations, statistics, historians' views, dates, marks or learner progress. Separate historical evidence from interpretation and uncertainty. Label generated questions and model answers as authored.

## Teaching and assessment
**Essay-plan clarification, 4 November 2026:** Chinua accepts the rebuilt continuous teaching direction but wants the recall/reasoning companions clearer and more precise. Each worked question should show a short introduction, distinct possible main-body paragraphs, specific evidence individually explained and linked to the question, developed evaluation, and a complete weighted judgement. Recommend the strongest/easiest-to-justify line from the evidence and explain other defensible routes and their limits. This is a walkthrough of an essay plan, not general advice or an unexplained evidence list. Keep recall prompts separate and precise. Apply this to the whole rebuilt course; chapter 01's 1964-only authored plan does not replace the two-election official plan in chapter 02.

Use the canonical shared skill `99 Project Records/Shared Handover/skills/teach-history-from-first-principles/SKILL.md` for History teaching, course production and blurt feedback. Its linked references contain the teaching, source-check, historical-reasoning and publishing standards. Both Codex and Claude must use the same project copy; installed skill copies are mirrors.

**Controlling reset - Chinua, 4 November 2026:** the old Britain material is inadequate as a main teaching resource: too brief, insufficient context and bigger picture, unexplained terms, weak essay reasoning and cramped design. He explicitly authorised a complete rebuild of Britain, then Russia, in collaboration with Claude, starting with a small fully taught section and a new shared History skill. Sustained overnight work is authorised. Earlier claims that old resources were ready/usable do not constitute acceptance of their teaching quality.

Do not use the Business revision-booklet skill, its template or pedagogical structure for History. Preserve it for Business. Teach as an excellent private history teacher: original continuous prose with textbook-level substance, clear UK English, the setting and inherited problems, people and institutions, chronology, aims and choices, causal mechanisms, consequences, connections and defensible competing interpretations. Define unfamiliar terms in context. Assume no secure retained knowledge. Manageable instalments form one complete connected course; do not shorten explanations to hit a page limit.

Use supplied textbooks and the relevant current teaching section for historical knowledge, checked against the official scope and reliable evidence. Do not substitute generic web-fact lists. Separate fact, inference and interpretation. Prior reviews and handovers are not evidence that every source has been reread in this chat.

Chinua's content routine is **read a manageable taught section -> cover -> unprompted blurt -> assess -> targeted repair -> explain back where needed**. Assess a blurt as recall and understanding, not an essay. Read the whole attempt, including self-corrections; ignore typos, transcription slips, spelling, grammar and rough organisation when meaning is clear. Credit correct ideas in his own words. Assess significant coverage gaps and depth: events, dates, chronology, terminology, causes, consequences and links. Distinguish error/partial understanding, important omission, optional precision and material not yet taught. Give the actual number of worthwhile corrections and important omissions, whether none, one or several. Do not impose a numerical cap, pad feedback to three points, bundle unrelated issues to fit a template or withhold important repairs. Explain exact missing connections and move on when the core is sound. Do not demand verbatim recall, repeat resolved corrections, invent mastery scores or impose a progress tracker. Delayed recall and independent application test retention; reading alone is not mastery.

**Feedback clarification — Chinua, 15 November 2026:** Corrections must be specific to what he actually said or wrote and useful for success in the relevant Pearson Edexcel IAL History paper. Identify the exact error or missing connection, give the corrected fact or reasoning, and explain how it improves accuracy, relevance, explanation, analysis, source evaluation or judgement where applicable. Prioritise by significance without inventing faults or treating optional detail as compulsory. Use the supplied textbook/current lesson for historical substance and the official specification for scope; when advising on an exam answer, read the exact question, matching mark scheme and substantive examiner report where available. Distinguish documented assessment requirements from optional teaching advice. Pearson uses positive, best-fit levels: do not invent fixed mark deductions for individual errors or omissions, mandatory evidence checklists, paragraph counts or an examiner-approved historical verdict. Keep each paper's assessment method distinct, including Russia Q1(a) value and Q1(b) weight. Do not assess a blurt against essay requirements or an unasked question. This clarification supersedes earlier instructions limiting feedback to three repairs; shared method **1.4.1** incorporates it.

For requested essay plans, each distinct argument follows **Point -> Explanation -> Evidence**, with precise knowledge and a direct link to the exact claim. Develop relevant counterarguments properly and finish with a weighed judgement. This is Chinua's planning preference, not a compulsory Pearson formula. A brief introduction can establish context, factors/themes, criteria and a line of argument; developed arguments and mini-judgements lead to a conclusion applying the criteria. Evidence may precede explanation in finished prose. Weigh factors for causation/significance; compare themes or periods for extent/change/comparison. Do not enforce three paragraphs, equal sides or a counterargument in every paragraph. Do not paste generic argument blocks between questions.

Provide a requested plan or answer directly; do not turn it into a quiz unless asked. Respect requests for only one paragraph or side. When testing, show the model after the student's attempt; honour skip/next promptly. Start appropriate timed writing during learning without allowing exam drilling to replace teaching.

Mark only a complete student answer against the exact official question and matching mark scheme; consult a substantive examiner report when available. Inspect handwriting visually. Marks are estimates. Distinguish blurt comprehension from independent exam performance. Preserve the separate source/interpretation methods for each paper:
Paper 1: choose two of four 25-mark essays evaluating the stated interpretation; no provided extracts.
Paper 2: compulsory source questions 10 marks (value) and 15 marks (weight), plus one 25-mark essay from three. Q1a does not reward discussion of source limitations; Q1b requires weighed evaluation. Use nominated source areas from bold italics in the specification.
Paper 3: compulsory 25-mark evaluation of two contemporary sources together, plus one 25-mark breadth essay from two. Compare across the question's required topics/periods.
Paper 4: compulsory 25-mark historians' interpretations question (1943-53), plus one 25-mark essay from two on later specified topics. Test the views using contextual knowledge; do not substitute generic primary-source provenance criticism for interpretation evaluation.
The January 2025 Britain examiner-report file is a one-page notice saying no report was published because of insufficient entries. Do not describe it as substantive examiner feedback.
The collected public archive is indexed in 03 Past Papers/Archive index.html: 231 exam PDF files, with 15 notice-only reports clearly distinguished. January/June 2026 materials are restricted and not downloaded; three older public files remain unlocated. June 2021 materials were for teacher-assessed grades, not an ordinary examination sitting. See the manifest and handover for exact gaps.
Russia Q1(a)'s top band is Level 3, 7-10. The June 2025 Russia mark scheme omits that generic grid; consult January 2025 or the sample assessment materials alongside the question-specific scheme.

## Live shared tutor document
Chinua's ongoing shared Google Doc with his tutor is "Chinua IAL History": https://docs.google.com/document/d/1aHCMaYna10q6Vj4VS2s4FfdwMaDMp3-_WTolH05q5Yw/edit?tab=t.0
Keep this link available in this project. When tutor notes, lesson follow-up, related essay feedback or study planning are relevant, open the live document through the connected Google Drive tools and read its latest content; do not assume an earlier extract is current. This is tutor/student work, not a replacement for the official IAL specification or mark schemes.
Read access through Codex's connected Google Drive was verified on 2 November 2026. The locally shared link does not itself grant Claude or another session Google access; each needs an authorised connection. If access fails, report that rather than claiming to have read updates. The document remains the live original, with no automatic local content sync or background monitoring configured.

## Materials and collaboration
The user commissioned an exam-answer pamphlet and full public exam archive. These are now delivered: 04 Revision Booklets/History IAL - How to answer every question.pdf, plus an official specification extract in 01 Official Specification and Guides. The earlier Russia method/design were approved at the time and Claude completed that set; the 4 November reset now authorises its replacement after Britain. Codex independently reviewed all 15 PDFs (137 pages) on 2 November 2026; corrections and late-period gaps remain, so do not describe them as cleared. See the latest handover and Russia full-check report. The original pilot restriction is superseded for Russia; do not extend production to another course without the applicable source mapping and user instruction.
The 4 November rebuild replaces the old layout completely with a professional continuous-reading design. Retain the previously selected palette: warm-cream page (#fbf3e4, including margins), black text (#111111) and one strong red accent (#d62828), with gold (#b8860b) only for "Must know" and "Common confusion". No blue, no white, no rainbow or pastel schemes (earlier muted and multi-colour schemes were rejected). Britain retains a slightly brighter palette at the user’s request (page #fff8ea, red #ef233c, yellow #f2a900 / #ffe9a8 Must-know boxes). Preserve official original PDFs unchanged.
When requested, build continuous-reading teaching booklets with chronology, precise evidence, explained causal links, competing arguments and source references; separate recall/practice and answer guides. Audit full specification coverage and render every finished PDF page.
Both Codex and Claude use this same folder. Read the handover before editing. Preserve superseded versions, record meaningful changes and pending questions, and avoid editing the same file simultaneously. Read `99 Project Records/Shared Handover/HISTORY-REBUILD-COORDINATION.md` for file ownership during the rebuild. Keep intermediate scripts in work. App conversation histories are not automatically shared; files are the shared record.
Current week (user decision, 2 November 2026): Russia plus Britain with the tutor; Superpowers paused this week. The earlier 24-hour split was provisional, not a fixed user commitment. Review pace after actual study; protect sleep and gym. Learning pace determines adjustment, not a grade guarantee.

## Productivity guard (user instruction, 4 November 2026) - applies to Codex/ChatGPT and Claude
Chinua says he tends to over-optimise: refining setup, tools, formats, designs and checks when he should be doing the task at hand, and this wastes time. Getting things right is fine, but your job is to raise his productivity, not stall it.
- Be obvious about it. When a request looks like over-optimising rather than studying or finishing the task in front of him, say so plainly at the start of your reply, e.g. "Warning: this looks like over-optimising. Is it worth the time, or should we just do X?"
- Judge by whether the change helps him learn or produce exam answers soon. More polish, more redesigns, extra verification passes or setup tweaks with little study payoff count as over-optimising.
- After the warning, recommend a practical stopping point and the concrete next study step (recall, timed writing or the next section). Complete useful fixes within the user's requested scope, then move on; don't keep polishing in silence.
- Preserve accuracy, essential explanations and required source/layout checks. Do not impose arbitrary time or page limits, compress essential teaching, or override Chinua's explicit instructions in the name of productivity.

## Shared tutor document style - 5 November 2026
Keep tutor-facing edits as ordinary student essay plans in clear, natural language: introduction, points, explanations, examples, however/limits, and conclusion. Do not insert assistant process notes, authorship labels, source/audit sections, alternative-route coaching, or headings such as 'Weighted conclusion' and 'Other defensible route'. Keep source verification and editing records outside the shared tutor document. Preserve historical accuracy, original question images and the user's argument; do not invent personal experiences or deliberately add errors to imitate the student.


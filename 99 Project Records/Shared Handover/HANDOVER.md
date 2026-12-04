## USA Civil Rights course built — 4 December 2026

At Chinua's request, Claude Code built the Unit 3 USA Civil Rights 1865–2009 course (WHI03/1D) in the same format as Britain and Russia: **7 chapters, each with a READ booklet and a recall/reasoning TEST companion, plus a Section A source-question guide. 99 reading + 89 companion + 11 guide pages = 199 pages.** Daily copies (`00 GUIDE`, `01a`–`07b`) are in `03 Unit 3 - USA Civil Rights 1865-2009/01 Lessons and Practice`; editable HTML sources, PDFs and build files, plus `USA - Course home.html`, are in that unit's `99 Reading Views and Course Sources`. The browser dashboard's USA page (`dashboard-pages/usa.html`) lists every chapter.

Chapters: 01 Free at last 1865–77; 02 The triumph of Jim Crow 1883–c1900; 03 Roosevelt and race relations 1933–45; 04 The pressure for change 1954–65; 05 Landmark laws and a divided movement 1964–68; 06 Race relations and Obama c2000–09; 07 The five themes 1865–2009 (Section B synthesis). Each companion has a genuine official Section A walkthrough (Chapters 01–06) and complete Section B plans built on official questions (Chapter 01 uses a labelled authored practice question).

Sources: the Issue 6 specification, the topic guide, every 1D paper, mark scheme and examiner report from January 2017 to June 2025, the OCR/Hodder textbook (which ends in 1992), and David's "Chinua Civil Rights" Google Doc. No textbook covers c2000–09, so Chapter 06 relies on mark schemes and standard published figures, flagged in its endnotes as its weakest-sourced chapter. Errors found in the tutor's notes, the textbook and the mark schemes are corrected openly in endnotes and companions, not silently. The review record is `99 Project Records/Working files/history-course-redesign/usa/USA-REVIEW.md`. These are Claude self-reviews, not subagent, Codex or tutor reviews; every page was visually checked as a contact sheet. The build script is `usa/publish_usa.py`, and the plan is `usa/USA-CHAPTER-PLAN.md`.

Companions give every worthwhile correction (the 15 November rule), not a capped number. **Study continuation is unchanged** (Britain Chapter 08 section 1; Russia Chapter 03 section 4). No study time, learner progress or mastery is implied.

## Russia booklet podcast — 3 December 2026

At Chinua's request, Claude made one private spoken lesson for the current Russia continuation point, **Chapter 03 section 4, "The Secret Speech and de-Stalinisation"** (03a READ booklet, printed pp. 5–8). It runs 2:49, has a recall question with a seven-second pause, then a possible answer. Every date, name and example was taken from the booklet section; no material from sections 5–11 is used. Voices: Microsoft George and Susan, synthesised locally. The episode is `Russia 03 | 04 - The Secret Speech and de-Stalinisation` in the private Spotify show "Chinua's IAL booklet podcasts" (spotify:episode:7xSjOaaEhW9m1SIRWucUkw), and Spotify reported it READY. MP3, playlist and section guide: `Documents\Codex\2026-12-03\…\Booklet podcasts\Russia 03 - Reform, stability and stagnation\`. Script, cover and build files: `99 Project Records/Working files/booklet-podcasts-20261203/`. Future booklet podcast requests continue in this project and the same show, avoiding duplicate titles.

This is a revision resource. It adds no study time, and no learner progress is implied. Continuation unchanged: Britain Chapter 08 section 1; Russia Chapter 03 section 4.

## START HERE at Windows sign-in — 3 December 2026

The current user's Windows Startup shortcut `History IAL study reader.lnk` runs the existing launcher at sign-in. To test it, Codex verified and stopped the running reader process, invoked the shortcut, then confirmed a new listener on `127.0.0.1:8765` and an HTTP 200 response from the dashboard. The test used the running Windows session. The first message in a new or resumed History chat still opens the dashboard tab.

The Windows Task Scheduler task `History IAL study reader recovery` starts `Watch-StudyBrowser.ps1` at sign-in for the current user. The watcher waits for the reader process to exit, then relaunches it through `Start-StudyBrowser.ps1`. Task Scheduler can restart the watcher at one-minute intervals if it fails. In two tests in the same Windows session, Codex stopped the reader and the dashboard returned HTTP 200 at its saved address after 5.2 and 4.6 seconds, each time under a new reader process ID.

## Russia chapters 10–13 completed — 1 December 2026

At Chinua's request ("Yes, finish them"), Claude Code finished and released Russia chapters **10 Culture and the boundaries of expression, 11 Work, housing and security, 12 Women and family and 13 Education and young people**, each with its recall/reasoning companion. **All 13 Russia chapters are now available: 196 reading + 198 companion + 15 source-guide pages = 409 pages.** Daily copies are `10a`–`13b` in `02 Unit 2 - Russia 1917-91/01 Lessons and Practice`; course sources, the course home, the browser dashboard and `russia_course_manifest.json` are updated.

Each chapter had an independent Claude-subagent content review against the textbook, the Issue 6 specification, official papers, mark schemes and examiner reports (`RUSSIA-CH10…13-SUBAGENT-REVIEW.md`). Must-fix and should-fix findings were repaired (`RUSSIA-CH10…13-REVIEW.md`). Text retention passed, and every page was visually inspected. New companion material uses genuine official questions, including source walkthroughs for June 2019 Q1(a) (culture 1985–91), January 2020 Q1(b) (women) and January 2020 Q1(a) (education). These are Claude reviews, not Codex or tutor reviews. Drafts as found and every replaced file are preserved under `99 Project Records/Working files/history-course-redesign/previous-releases/` (`russia-ch10-13-drafts-before-finish-20261201`, `russia-before-ch10-13-release-20261201`); publication record `RUSSIA-10-13-PUBLISH.json`.

Note for chapters 01–09: some older companions still say "no more than three priority repairs at once", which the 15 November feedback clarification supersedes. Those files were not edited by this task. **Study continuation is unchanged** (Britain Chapter 08 section 1; Russia Chapter 03 section 4). No study time, learner progress or mastery is implied.
## Browser-only START HERE — 1 December 2026

Chinua asked to remove the confusing standalone HTML START HERE entries and keep the browser version. The learner entry point is [http://127.0.0.1:8765/study-898bbf4f848558ac20601641dac13fa2/](http://127.0.0.1:8765/study-898bbf4f848558ac20601641dac13fa2/), opened as a **browser target**. `00 START HERE.md` contains the same link. Do not recreate or open START HERE HTML files in the root, unit folders or old `00 Start Here` folder.

The six active dashboard sources now live under `99 Project Records/Working files/start-here-browser-20261107/dashboard-pages/`: `home.html`, `britain.html`, `russia.html`, `usa.html`, `superpowers.html`, and `shared.html`. Edit these internal sources for future dashboard updates. The preserved legacy home hard link lives alongside them as `legacy-home.html`. The reader maps the former HTTP paths to these sources, so saved browser addresses and PDF course links remain valid. Earlier instructions naming visible START HERE HTML files are historical and superseded by this change. The reader launcher, stable address and separate-tab behaviour remain in use.

This navigation change adds no study time or learner progress. Backups and verification: `99 Project Records/Working files/start-here-browser-only-20261201/`.

## START HERE reopening follow-up — 1 December 2026

Reopening the raw HTML can still invoke the app's restricted file preview. Changing links, including explicit new-tab targets, did not enable navigation there; trials were restored. Six START HERE pages now show a clear preview-only notice and selectable stable browser address under codex-sandbox:, rather than unusable dashboard controls. Verified this in the actual Britain preview, and verified HTTP dashboard → Britain → rendered Chapter 08 PDF in separate tabs. Preserve the existing browser launcher/address and always open the HTTP URL as a browser target. This is a workaround for the preview limitation, not a repaired preview engine. Backups and details: `../Working files/start-here-preview-fix-20261201/preview-notice/` and `REVIEW.md`. No study time/progress added.

> Current continuation authority: [CURRENT-STATUS.md](CURRENT-STATUS.md).

## Study session log reconciled — 1 December 2026

Chinua confirmed **no independent study during 23–29 November**, with all tutor lessons attended on the scheduled days for the scheduled durations: **23 November 14:00–15:00 (1 hour), 24 November 15:30–17:00 (1.5 hours), and 26 November 15:30–17:00 (1.5 hours)**, Europe/London. Week total: **4 tutor hours, 0 independent hours**. Calendar and live daily progress page checked; its existing entries were not duplicated or changed.

The local study log had stopped on 19 November. It now includes these three lessons, plus the separately recorded 19 November tutor lesson (90 minutes) and 20 November independent study (1 hour). The 20 November Wilson paragraph was already evidenced in this handover and adds one paragraph exercise, not a full essay. Updated JSON, HTML/chart and PDF cover **7–29 November: approximately 39 h 20 min total, comprising 27 h 20 min independent and 12 h tuition, over 17 study dates**. The daily progress page includes earlier November dates outside this local log's starting point, so its grand total is higher. This week's 30 November entry remains separate from this update. Previous files are preserved under `99 Project Records/Working files/study-log-update-20261201/before/`.

Study continuation is unchanged: **Britain Chapter 08 section 1**, with Russia at Chapter 03 section 4. No further topic coverage, mark or mastery is inferred from attendance. This administrative update adds no study time of its own.

> Current continuation authority: [CURRENT-STATUS.md](CURRENT-STATUS.md).

## START HERE file-preview problem — 1 December 2026

All local navigation links in the open `00 Start Here/History IAL - Start here.html` file preview had been replaced by `data:,` inside the app's restricted HTML preview. The reader was healthy. Opened the stable HTTP dashboard in the in-app browser and verified actual clicks through Britain to the rendered Chapter 08 PDF in separate tabs. Closed the misleading file-preview tab and retained the working root browser tab. A trial using HTTP links in source HTML did not make the preview navigate and was fully reverted; original files and hard links are preserved. Details: `../Working files/start-here-preview-fix-20261201/REVIEW.md`. Always use a browser target for START HERE; reopening the HTML through the file tree can reproduce the preview problem. This is an access repair, with no learner progress or study time recorded.

## Recall quiz redesign — 30 November 2026

At Chinua's request, the recall quiz page (https://claude.ai/artifact/6dTF8jNZQhoHebh4UyMV1E) was redesigned: topic map with recall bars, smart review of missed/due questions, flip flashcards, a timeline strip on year answers, a searchable "Browse cards" view with a cover mode, and a per-topic round summary. Questions, banks and the saved progress format are unchanged; previous page kept in `99 Project Records/Working files/recall-quiz/previous/`. Details in that folder's README. Resource work only: no study time, learner progress or mastery is added. Study continuation in CURRENT-STATUS.md is unchanged.

## 30 November 2026 - lesson links and study review

Linked the Cold War document shared today from the root Start Here page, its Markdown companion and the Unit 4 page. Updated the dashboard and current-status note with the independent Britain and Russia stopping points and November tuition evidence. The earlier links and launcher were preserved in the dated working folder. The launcher now recognises the installed cached Python runtime. The daily progress record and live tutor documents were consulted. The in-progress lesson duration is excluded.

> Current continuation authority: [CURRENT-STATUS.md](CURRENT-STATUS.md). Final closeout on 20 November: Wilson paragraph, feedback/EEC clarification and three short recall attempts saved. Stop for today. Next new learning: Britain Chapter 08 section 1. Russia remains for later.

## Final closeout and short recall saved — 20 November 2026

Chinua explicitly asked to save where we are and stop for today. Following the earlier Wilson paragraph and EEC clarification, he voluntarily answered three short questions on existing knowledge: the 1974 miners' settlement, 1967 devaluation and Labour's 1964 victory. The devaluation explanation and $2.80 → $2.40 rate were sound. Miners' recall included the production/energy benefit and 32% industry wage-bill rise; repair the overly direct link to later strikes by explaining wider pay demands and inflation. Election recall was broad and largely accurate; qualify Maudling's immediate electoral benefit and add explicit links from evidence to voters' choices. Clarified Gaitskell's 1961 reversal of unilateral nuclear-disarmament policy, the Labour/Liberal vote-share distinction (44.1%/11.2%, Conservative 43.4%) and the 1963 “white heat” modernisation message. Supplied clarifications are not independently retested knowledge. Detailed observed work and repairs are in the final CURRENT-STATUS.md checkpoint.

Next session: Chapter 08 section 1, “A divided society”, with only a brief optional recall of selected repairs if useful. Do not restart the whole timeline test or require another paragraph before teaching. Chapter 08 remains unstarted; Russia stays at Chapter 03 section 4. No further study tonight. No duration was supplied, so the session log is unchanged and no hours/marks/mastery are invented. Root and Britain START HERE continuation text was updated; previous copies were preserved. No personal-bank refresh or live tutor-document edit is claimed.

## Session stopped at Chinua's request — 20 November 2026

Chinua says he is tired and does not expect to do new learning today. End study without another test, rewrite or new section. Actual work: the Wilson 1974–76 paragraph for January 2019 Q2, focused feedback, and his requested explanation of the UK/EEC negotiations and their economic significance. No independent application of the supplied corrections, full-essay mark or completed Chapter 08 learning is inferred. The opening cumulative recall was not carried out. Next session: Chapter 08 section 1, with only a brief optional revisit of selected Wilson repairs if useful; no compulsory whole-paragraph repeat or catch-up task. No 20 November duration is confirmed, so the session log stays unchanged. Full continuation is at the top of CURRENT-STATUS.md.

## Wilson paragraph and feedback — 20 November 2026

Chinua chose Wilson 1974–76 for the January 2019 economic-management question and typed a substantial paragraph. This supersedes the planned Callaghan writing task for the immediate session, without claiming an additional Callaghan paragraph or the separate cumulative recall has been completed. Correct reasoning includes the production benefit of ending the miners' strike and the concessions-for-restraint bargain. Feedback focuses on separating Callaghan-era evidence, inflation/unemployment and chronology, the inflationary cost of the miners' settlement, the pay-restraint mechanism, the limits of EEC concessions, and weighing economic outcomes rather than political unity. Exact source checks and remaining repairs are in the new CURRENT-STATUS.md checkpoint. No full-essay mark, demonstrated uptake of corrections, duration, bank refresh or tutor-document edit is inferred. Next: concise clarification as needed, then Chapter 08 section 1; avoid a compulsory full rewrite.

## After-walk plan saved — 20 November 2026

Chinua asked for a fresh plan for the next chat after time spent on the desktop-app problem. He is going for a walk; no return time or availability is assumed. The new opening section of CURRENT-STATUS.md controls: roughly 5 minutes of selected delayed recall, 15 minutes for one independent Callaghan paragraph and feedback on January 2019 WHI01/1D Q2, then 25–35 minutes on Chapter 08 section 1, “A divided society”, using read-cover-blurt. Durations are flexible; section 2 is optional, not a catch-up obligation. Avoid another whole timeline test, repeated paragraph rewrites or app/setup work before teaching. Do not restart already studied Chapters 01–07.

The live Britain tutor document was read for planning context on 20 November (last modified 19 November, 17:01 UTC); no edit was made. No new learner attempt or confirmed study duration arose in this setup/planning chat, so the session log and personal bank are unchanged. The latest confirmed closeout remains 19 November's two independent hours. The plan is saved in the shared files for the next chat; no separate chat was created.

## Confirmed study log and plan — 19 November 2026

**Study is finished. Chinua confirmed 2 hours of independent study and authorised choosing Britain or Russia for tomorrow.** Logged once as `2026-11-19-01` in the existing session log. No tutor duration, exact clock times, breaks or within-session split was supplied; no tutor hours are added. Earlier statements that today’s independent duration was unconfirmed are superseded. Cumulative total: **approximately 32 hours 50 minutes over thirteen dates: 26 hours 20 minutes independent and 6 hours 30 minutes tutor**.

Recorded work: review of the actual economic-management essay mistakes; connected Chapter 07 recap; the previously unstarted cumulative PM/election/economic recall; volunteered social/foreign-policy recall; conceptual checks and targeted corrections. No new independent essay paragraph was written in this consolidation; the earlier tutor-lesson Heath/Callaghan sections were reviewed and the Wilson paragraph remains an assistant model. No new mark or mastery claim.

### Friday 20 November — Britain first

1. Brief delayed recall (around 5–10 minutes) from a small selection of actual repairs: 1973–74 crisis sequence, later election figures, 10%-to-5% tightening and devolution/confidence chronology. Ask before showing answers; do not repeat all sound material.
2. One independent Callaghan paragraph (around 10–15 minutes) for the existing January 2019 WHI01/1D Q2, “Governments were successful in managing the economic problems facing Britain in the years 1970–79.” Let him write before a model. Assess economic outcomes, causal links, evidence and a supported paragraph judgement. This is a paragraph exercise, not a complete marked essay. Avoid a long rewrite loop.
3. Begin Britain Chapter 08, section 1 “A divided society”, then section 2 “From civil rights to violence, 1967–69” if time permits. Use read-cover-blurt in manageable sections. Stop after section 1 if time is short; do not compress the essential explanation to finish two sections.
4. Briefly connect divisions/civil-rights demands to escalation. Record only observed coverage and subsequently confirmed time.

Britain is chosen to apply today’s learning in writing and fill Northern Ireland before Thatcher. This is a flexible sequence: no total availability, tutor appointment, clock timetable or completed tomorrow-hours is inferred. The latest live Britain tutor document was read for context; no edit was made. Russia remains for later at Chapter 03 section 4, with the earlier source-answer repair deferred. No work is assigned tonight.

The session JSON/HTML/PDF, shared handovers and START HERE continuation text are updated; previous files are preserved under `99 Project Records/Working files/student-feedback/2026-11-19/study-closeout/before/`. No teaching chapter or personal evidence bank is changed by this logging task.

## Study closeout and Britain progress question — 19 November 2026

Chinua explicitly finished for today and asked whether Britain is sound so far, whether progress is good and what remains. No further work is assigned tonight. The observed basis supports moving forward: substantial recall across 1964–79 and improved economic judgement, with specific remaining weaknesses in precision and some political mechanisms rather than a need to restart the course. Delayed retention and independent timed application still require evidence; no automatic mastery claim or grade prediction.

First-pass Britain coverage reaches Chapter 07. Next new Britain content is Chapter 08 Northern Ireland 1964–79; remaining blocks are Thatcher (Chapters 09–12) and the full-period social themes (Chapters 13–16). Earlier social-reform learning does not complete the full later thematic chapters. A future Britain session can briefly revisit selected actual repairs, then move into Chapter 08. No fixed timetable, new essay tonight or automatic Russia switch. No 19 November duration was supplied, so the study-hours log is unchanged.

## Britain consolidation completed — 19 November 2026

Received the final conceptual response after the written timelines. The learner correctly explained reduced purchasing power, recognised that industrial rescues could preserve jobs, and cited recovery and continuing institutional/international strengths against a collapse claim. The minority-government answer was true but lacked the confidence/support mechanism; the pact-versus-coalition answer was omitted. Supplied concise explanations, including the wage-cost/demand mechanism for disinflation.

Corrected devolution: Wales rejected it; Scotland voted Yes among votes cast but did not reach 40% of the whole electorate. The no-confidence defeat and ensuing election were both in 1979 (March, 311–310; then May), rather than a confidence defeat in 1978. Qualified the claim that Heath’s 1972–73 controls were a proven necessary success; the jobs-preservation argument was sound. Clarified “terminal” as irreversible decline/collapse, distinguishing it from a reduced global role.

This completes the user's requested review → recap → cumulative factual attempt → short conceptual feedback sequence. It is not an exam mark, full independent essay, mastery claim or delayed retest. At an appropriate future study point, sample actual outstanding repairs in CURRENT-STATUS.md rather than restarting everything or imposing another immediate test. Russia stays deferred; no automatic Thatcher teaching. No new hours, bank rebuild or live tutor-document edit. The earlier checkpoint below is preserved as session history.

## Resumed Britain consolidation — 19 November 2026

Chinua requested Britain first, with Russia later. Provided the economic-management mistake review and connected Wilson/Callaghan recap, then received four learner responses covering PMs/elections and the economic timeline blocks 1964–70, 1970–74 and 1974–79. The cumulative written recall is therefore no longer unstarted. The factual attempts followed same-session teaching and corrections; they do not establish delayed retention or independent essay performance. The Wilson essay paragraph remains a supplied model.

The PM order and most earlier majority outcomes were sound, with later vote shares needing repair; the learner subsequently recalled the 1979 Conservative majority of 43. Earlier economic recall was extensive, also including volunteered social/foreign-policy material. Important repairs/omissions were the £800m inherited deficit, 1967 devaluation/rate chronology, National Plan/DEA, 1965 Board versus 1966 Act, In Place of Strife, 1973–74 crisis sequence, 1972 floating sterling and 1973 EEC entry. Social-reform dates were clarified without penalising typing or obvious slips.

In the latest 1974–79 attempt, the learner correctly recalled the $3.9bn loan, £6 limit, later 10% guideline, key personnel, pact years and much of the recovery/fall sequence. Still repair the 10%-to-5% tightening (again described as an increase), Callaghan as the 1976 conference speaker, and borrowing targets versus spending-plan reductions. “Below 8% by 1978” is factually valid for monthly RPI (ONS CZBH: 7.4% in June; annual average 8.3%); do not invent an error there. The 5% policy rate belongs to October 1977 and then rose again. Referendum 67.2% is a small precision correction to 67.5%; rounded 67% is enough. Full checkpoint and evidence boundaries are in CURRENT-STATUS.md.

Next is the requested short conceptual check set, with answers withheld until an attempt: real wages/pay restraint, majority/confidence, pact/coalition, devolution legislation/implementation, judging economic outcomes and terminal-decline interpretation. No new full essay or automatic Thatcher/Russia teaching. No study hours, numerical mark, mastery score, bank refresh or live tutor-document edit is recorded at this checkpoint.

## Lesson work and next-chat plan — 19 November 2026, latest user instruction

Chinua says the essay was useful and asks to resume next time with a brief mistake review, then the whole Britain section and the previously proposed cumulative work. **Britain first; keep Russia for later.** No new chat, timer, reminder or tracking system is created. The old pre-15:30 timetable is superseded; do not infer available time on return.

Actual work: tutor-lesson planning on June 2025 Russia Q3 comparing Stalin and Khrushchev’s control of the people, followed by January 2019 Britain Q2 on successful economic management in 1970–79. The user drafted the Heath and Callaghan sections; Codex preserved their substance in typo-only versions and then gave separate question-specific feedback. The Wilson section was explicitly supplied as a model on request. No complete independent essay or numerical mark was produced. Reading a model, receiving feedback and agreeing that the 1975 £6 limit helped disinflation are not a delayed-recall result.

Resume in this order:

1. Briefly repair actual essay mistakes: economic results versus political reversals/reputation; causes of inflation and recovery; key names, dates and figures. Keep this bounded and do not repeat all sound content.
2. Recap Chapter 07 as a connected story from Labour’s 1974 return through the Social Contract, EEC referendum, succession, IMF, Lib–Lab Pact/recovery, Winter of Discontent, devolution and the 1979 fall. Include a brief terminal-decline judgement; the final synthesis has not had a separate learner attempt.
3. Have Chinua write the previously requested cumulative Britain timelines: PMs 1964–1979; election majority/minority outcomes and selected vote shares; economic anchors 1964–78. No model answers before his attempt.
4. Short conceptual checks and targeted feedback; a brief independent repair of a judgement if useful. Do not impose another full essay or start Thatcher/Russia automatically.

Detailed source-backed repairs and continuation notes: [Economic management 1970–79 — feedback and next session](../../01%20Unit%201%20-%20Britain%201964-90/03%20My%20Answers%20and%20Feedback/2026-11-19%20-%20Economic%20management%201970-79%20-%20Feedback%20and%20next%20session.md). This is in the existing answers/feedback area, not an additional tracker. The live tutor documents were read but not edited by Codex for this lesson task. Existing personal-bank additions for Chapter 07 sections 7–9 and the essay repairs remain pending, and the cumulative test remains unstarted. No 19 November duration has been confirmed; no hours are added. Russia’s main independent-study stopping point remains Chapter 03 section 4.

## Parked for the tutor lesson — 19 November 2026

User: "park this for later lesson has started". Assistant-led study is paused. The planned Chapter 07 recap, cumulative written timelines (prime ministers, elections and economic evidence) and brief conceptual test remain pending. Resume only when Chinua asks; the earlier pre-15:30 schedule is superseded and is not completed work. Lesson start does not establish its duration or authorise an invented time entry. No new hours or test results recorded.

## Immediate break and pre-tutor plan — 19 November 2026

User confirmed **15:30 tutor lesson** and requested **15 minutes' break**, then a short Chapter 07 recap and cumulative written recall before the lesson. The clock was 14:46 UK time at the first check. On return, adjust to actual time left: 5–7-minute Chapter 07 recap, about 15 minutes writing prime-minister, election and economic timelines (1964–79 endpoint; economic anchors through 1978), then targeted conceptual questions/corrections and tutor preparation. Stop assistant-led teaching before the lesson. Do not assume lesson length, attendance or study hours.

Test the requested names/years, election majority or minority outcomes and selected rounded vote shares, and useful economic evidence. Revisit questions actually raised: how majorities and confidence votes work, what the Lib–Lab Pact exchanged, why passing devolution legislation did not establish assemblies, and pay growth versus inflation. Keep model answers hidden until the attempt and use the existing bank/current lessons, supplemented by the newly covered sections 7–9. Test not yet started; bank refresh still pending. No new tracking system, timer or reminder is commissioned.

## Britain checkpoint — the fall of Labour, 19 November 2026

The user correctly recalled the failed devolution process, SNP opposition to the government, Plaid Cymru's support, the one-vote confidence defeat and the resulting election. He connected Labour's difficulties to the Winter of Discontent and earlier inflation/sterling problems. Feedback adds Liberal support for the confidence motion and distinguishes that parliamentary trigger from the reasons voters rejected Labour. Treat the suggestion that the change of prime minister itself caused defeat cautiously: Callaghan's reassuring personal appeal was also an electoral asset.

Final election evidence supplied: **1979**, Conservative **43.9% / about 44%**, Labour **36.9% / about 37%**, conventional Conservative majority **43**. These are teaching additions, not independently recalled results. Thatcher's arrival has now been reached; her policies remain unstudied. Chapter 07 section 10 (terminal decline) has not had a learner attempt. The previously requested cumulative Britain test and refresh of the existing personal bank remain to do; bank coverage is still through section 6, with sections 7–9 additions pending. No time, test score or exam mark is invented. Russia remains unchanged.

## Later Britain checkpoint — section 8, 19 November 2026

Received the user's Winter of Discontent blurt. Core chronology and explanation are broadly sound: Jones's retirement, Evans and pressure from members, the 5% pay guideline, strikes and political damage. The user independently connected election timing across periods, contrasting Callaghan in 1978 with Wilson's 1966 victory, the Hull by-election and majority of 96. Credit his self-correction to a 10% pay guideline in 1977–78 rather than repeating the earlier '10 pound' slip as an error.

Useful feedback: explain how 5% pay rises against roughly 8% inflation reduced purchasing power after earlier restraint; use Ford about 17% and lorry drivers 17–20%; connect public disruption and large settlements to the failure of Labour's claim that it could cooperate with unions. Treat an autumn 1978 victory as uncertain, not guaranteed; private polling in marginal seats explains Callaghan's caution. The January 1979 'Crisis? What Crisis?' headline is an additional evidence option and was not his actual wording.

Continue with **Chapter 07 section 9**, the loss of confidence and the 1979 election. No new exam answer, score, mastery judgement or time total. The bank remains at 115 entries through section 6; sections 7–8 await the next refresh. Russia and the separate Claude quiz-site record are unchanged.

## Britain study checkpoint — 19 November 2026

After a brief recall of Labour in 1974–76, taught the Lib–Lab Pact and received the user's section 7 blurt. He explained the lost majority, Callaghan/Steel agreement, policy consultation, confidence-vote survival, nationalist interest in devolution, and the 1977–78 recovery. Clarified the Commons' 635 seats, majority of three (319 versus 316), the meaning of a confidence vote and that minority status does not automatically trigger one. No quiz score or independent exam performance is inferred.

Useful section 7 repairs: $3.9 **billion** (a scale slip after earlier correct recall); increasing North Sea production helped in 1977–78 but net oil exporter status came in the early 1980s; minimum lending rate reached **5% in October 1977** but rose again in 1978. Labour had already lost its majority in 1976 through by-election losses and defections, before the final IMF agreement. His core devolution explanation is sufficient here; do not divert into the later Sewel convention. A selected economic-figures recap for 1964–78 was requested, with clear distinctions between peaks, annual averages and unemployment measures.

**Continue with Chapter 07 section 8**, starting with the decision against an autumn 1978 election. Section 8 has not yet had a learner attempt; the prior plan to reach the 1979 transition remains. No new time is logged without the user's confirmation. The 115-entry Britain bank remains through section 6; add section 7 at the next bank refresh. Preserve the separate Claude quiz-site entry and Russia stopping point. Older 'section 7 next' notes below describe their own checkpoints.

## Shared teaching instructions updated — 19 November 2026

At Chinua's request, integrated the useful learning-tutor ideas into the existing Britain/Russia method, now **1.4.2**: brief cumulative recall from the personal banks, delayed return to actual mistakes, and support adjusted to the learner's answers. His direct-answer, skip/next/stop, year-level recall, mobile multiple-choice and read-cover-blurt preferences remain controlling. No second tracking system, compulsory pre/post tests, automatic proficiency ratings, hooks or reminders were introduced.

The canonical skill and teaching reference, root `AGENTS.md` / `CLAUDE.md`, local Codex/agents/Claude copies and existing portable ZIP are synchronised. Claude can read the same instructions from the shared folder; this does not claim that a running Claude chat has reread them or that a remote project upload is synchronised. Update and verification record: `99 Project Records/Working files/history-teaching-update-20261119/REVIEW.md`.

This is an instruction update only. **No new study time, learner result or completed content is recorded.** Britain next: Chapter 07 section 7. Russia: Chapter 03 section 4 remains unfinished. Existing evidence banks, learning records and lesson files are preserved; the dated study closeout remains authoritative.

## Recall quiz site — 19 November 2026 (Claude)

At Chinua's request, built a private phone/laptop quiz page from both personal evidence banks: https://claude.ai/artifact/6dTF8jNZQhoHebh4UyMV1E. **326 questions (Britain 211, Russia 115)** with multiple-choice, typed-answer and flashcard modes, unit/topic filters, right/wrong feedback showing the card's evidence, use and limit, and missed questions repeated sooner. Minimal cues; years by default (months only for February/October 1917 and 1974); election figures as whole numbers checked against Chapters 01, 02, 05, 06 and 07. Four Chapter 05/06 facts not on bank cards are labelled in the page (Nassau 1962, first Polaris boat 1967, four boats, 69 Labour MPs for entry in 1971). Source, build script and update steps: `99 Project Records/Working files/recall-quiz/README.md`. Banks, lessons and the study log were not edited; quiz scores are practice data, not mastery evidence, and no study time is added.

## Evidence-bank refresh — 19 November 2026

At Chinua’s request, reviewed the study chats and updated both personal evidence banks with selected key events, year-level dates, names and usable facts. **Britain: 115 detailed entries; Russia: 55. Each has a separate “Recall first” companion with 39 selected prompts, short answers and significance, plus key-name guides (Britain sixteen groups; Russia thirteen).** Browser versions reveal answers on tapping; both printable recall companions have eight pages. The detailed PDFs are 35 Britain pages and 19 Russia pages. Root and unit START HERE pages link them.

Britain extends the existing coverage through Chapter 07 section 6, with missing censorship/Whitehouse/TW3/milk examples and TSR-2’s year clarified. Russia now includes the studied Lenin/Stalin and early Khrushchev material; tutor-discussed education and the Gorbachev/Yeltsin overview are explicitly labelled separately. These resources record material used, not proof of secure recall or completed later chapters. Years are the default for recall; retain months where needed to distinguish the two 1974 elections or conventional 1917 revolution names.

Files remain in each unit’s `02 Revision Banks/01 My [Britain/Russia] Revision Bank/`. The companions are `Britain - Recall first.html/.pdf` and `Russia - Recall first.html/.pdf`; recall selections are also stored in `recall.json`. Previous versions and specific chat/source/visual review boundaries are preserved under `99 Project Records/Working files/student-feedback/2026-11-19/evidence-bank-refresh/`. No whole-course bank, main lesson, original source or live tutor Doc was edited. Rechecked the output PDFs and browser controls.

**Study hours and stopping points are unchanged:** 30 hours 50 minutes over twelve recorded dates; Britain next is Chapter 07 section 7, the Lib–Lab Pact and recovery; Russia Chapter 03 section 4 remains unfinished. No new study session, mastery score or quiz score is inferred from this update. The 18 November closeout below remains the actual last study record; its bank counts are now historical.

## Study closeout — Wednesday 18 November 2026

**Study is finished at Chinua’s request. Confirmed time: 2 hours for this independent session. Do not assign further work tonight.** No tutor time, exact clock times, breaks or subject split were reported for this session. Count the two hours once; the proposed 90-minute plan and administrative work are not extra completed time. The cumulative record is **approximately 30 hours 50 minutes over twelve dates: 24 hours 20 minutes independent and 6 hours 30 minutes tutor**. Earlier sessions, including the reconciled 20 minutes on 14 November, are preserved.

**Actual Britain coverage:** substantial Heath recall followed by Chapter 07 sections 1–6: the 1974 return and elections, Wilson’s leadership and Cabinet, the Social Contract (including pay-policy examples through 1978), the 1975 EEC referendum, Callaghan’s 1976 succession, and the 1976 sterling crisis/IMF agreement. The user supplied substantial blurts and causal explanations; corrections were assisted, not all independently retested. No mastery score is inferred.

**Useful repairs to revisit briefly:** EEC entry in January 1973; the 1973–74 oil/overtime/strike sequence; the February 1974 outcome; the £6 weekly increase ceiling from August 1975 and the 10% guideline in both sectors in 1977–78; 67.2% Yes on 5 June 1975 and suspended collective Cabinet responsibility; Wilson retired in March and Callaghan took over in April 1976, final ballot 176–137. Crosland was Environment Secretary in 1974–76 and Foreign Secretary in 1976–77; his “party is over” warning was in 1975, before the IMF settlement. The user was correct that 7% to 6% referred to Bank Rate in April 1971; the assistant’s earlier tax interpretation was wrong.

**IMF section:** the user understood the confidence → sterling selling → external assistance chain. Clarified inflation, borrowing and the trade gap rather than attributing the crisis simply to the 83% top tax rate; $3.9 billion agreed in December 1976; annual public-sector borrowing, not accumulated national debt; spending reductions against previous plans; Callaghan’s September 1976 challenge to reliance on demand stimulus; political humiliation and policy constraints balanced against restored confidence. The course’s roughly two-thirds drawn figure was confirmed against IMF lending records (SDR 2.25 billion drawn / 3.36 billion agreed). The details have not had a further independent recall test.

**Mobile quizzes:** 30-question Britain cumulative quiz and 24-question Russia years/key-facts quiz provided. Chinua approved large tap targets with immediate correct/incorrect feedback; the Russia focus correction supersedes the initially supplied reasoning-only quiz. No user choices, scores or completed attempts were received. Automated results must never be logged as learner performance. Russia teaching remains at Chapter 03 section 4; the quizzes do not complete new course content.

**Personal Britain bank:** now 111 entries, covering Chapters 01–06 and Chapter 07 sections 1–6, including the Social Contract discussion through 1978. Added B61–B101 earlier today and B102–B111 at closeout. The latter cover the referendum, succession, Crosland and IMF evidence. Files are in `01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank/`. Previous files are preserved; closeout and PDF checks are in `99 Project Records/Working files/student-feedback/2026-11-18/closeout/`. No course chapter or live tutor document was changed at closeout.

**Next session: Britain Chapter 07 section 7, “The Lib–Lab Pact and recovery, 1977–78”.** Then continue sections 8–10 towards the Winter of Discontent and the 1979 transition to Thatcher. Do not restart Heath or treat Thatcher’s policies as already studied. The goal of reaching 1979 remains unfinished. No new full independent essay, paragraph or source answer was completed or marked today; the Heath/Labour comparison paragraph and October 2019 Russia Q1(a) repair remain deferred. No fixed next-session duration is assumed.

---

The checkpoints below are historical and are superseded by this closeout for current stopping point, hours and bank coverage.

## Current activity — Russia years and key facts quiz

Chinua clarified that the intended Russia quiz focus is dates by year and key facts, including people and institutions, with difficult options and less leading prompts. The assistant initially misread the request and supplied a reasoning quiz; the user correction supersedes that interpretation. The active replacement has 24 mixed factual questions, with years rather than months or exact dates, from already-studied Chapters 01–02, early Chapter 03 and the education fees material. This does not establish completion of the remaining Chapter 03 material. The current course HTML and latest live Russia tutor document were read to ground the questions.

Inline source: `C:/Users/chinu/.codex/visualizations/2026/11/18/01a1eee0-7b38-7db3-a321-fff77d2fc9e1/russia-years-facts.html`. Correct/incorrect feedback, all 24 steps, scoring and the missed-answer review were checked at mobile widths; question and answer positions are mixed. The check result belongs to automation, not Chinua. No score or completed learner attempt has been received for either quiz, and no extra study hours have been recorded. Britain remains at Chapter 07 section 4 when content teaching resumes.

## Immediate next step changed — mobile cumulative test

Chinua requested the cumulative test now, while at the barber's, with difficult multiple-choice questions, large tap targets and immediate correct/incorrect feedback; no typing. The remaining Chapter 07 sections are deferred, not completed. A 30-question interactive quiz was created from the 101-entry personal bank, covering the material already studied. It appears inline in this chat; source: `C:/Users/chinu/.codex/visualizations/2026/11/18/01a1eee0-7b38-7db3-a321-fff77d2fc9e1/britain-hard-recall.html`. Correct/incorrect feedback, scoring, missed-answer review and 320/390-pixel mobile layouts were checked; these automated checks are not learner results. No user attempt or new study hours has yet been observed. The intended content continuation remains Chapter 07 section 4 after the test.

## Active Britain study — 18 November 2026

**Current stopping point: Chapter 07 sections 1–3 studied and recalled, with assisted repairs; section 4, “Europe and the 1975 referendum”, is assigned next and its blurt is pending.** Chinua explicitly extended the plan: continue to Thatcher's arrival as Prime Minister in 1979, then take a cumulative Britain test using the updated personal evidence bank. Work in manageable read → cover → blurt sections. Do not restart Heath or infer that the rest of Chapter 07, Chapter 08 or Thatcher's policies have been studied.

Today's work so far: substantial Heath recall and targeted corrections; the February/October 1974 elections; Wilson's later leadership and Cabinet; the Social Contract and legislation; pay restraint, inflation and the firefighters' dispute through 1978. Core recall is broadly sound, but assisted correction is not independent retention. Repairs include EEC entry in January 1973; the 1973–74 oil/overtime/three-day-week/strike sequence; the court route in the dockers' release; Tony Benn and Michael Foot's roles; ACAS helping both sides; and the distinction between pay guidelines and inflation objectives. Chinua's 7%-to-6% figure was correctly about Bank Rate (1 April 1971), not income tax; the assistant's earlier misreading was corrected. The £6 and later 10% policies covered public and private sectors. The 83% top marginal income-tax rate came from Healey's March 1974 Budget; it does not by itself explain inflation's fall.

**Personal bank updated and checked:** `01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank/`, now 101 entries and a 30-page PDF, covering Chapters 01–06 and the studied Chapter 07 material. Added 41 entries, preserved previous files, and checked every PDF page. Update and review records: `99 Project Records/Working files/student-feedback/2026-11-18/bank/`. Add later Chapter 07 evidence after study, then test across the whole personal bank: dates, names, causes, consequences and defensible judgements. The cumulative test has not happened yet.

The earlier short Heath/Labour comparison paragraph is deferred by the user's direction to continue content. Russia remains at its previous stopping point; no Russia study is claimed today. The live Britain tutor document was read for planning. **No hours for 18 November have been supplied or logged; the previous confirmed cumulative total remains approximately 28 hours 50 minutes.** This is an in-session checkpoint, not a study closeout.

## Saved next-session plan — Britain first (saved 18 November 2026)

Chinua explicitly requested a plan for the next chat, prioritising Britain because none was done in the last recorded session. The phrase "tomorrow" is treated as the next study session without assigning a calendar date or appointments. The 17 November session remains closed, and no new hours or completed work are inferred. This supersedes the earlier Russia-first plans.

**Suggested core, about two hours including a break:**

- **10 minutes:** brief closed-book Wilson/Heath recall, beginning with Heath's government and why it ended in 1974. Repair actual remaining gaps; do not restart all of 1964-74.
- **40-45 minutes:** begin Britain Chapter 07, "Wilson and Callaghan, 1974-79". Start section 1, "Governing without a majority, 1974", then section 2, "Wilson's last government", as learning pace allows. Read, cover, explain back and repair.
- **10 minutes:** break.
- **40-45 minutes:** continue from the point reached, aiming towards section 3, "The Social Contract". Explain Labour's agreement with the unions, its purpose after Heath, and the tension between pay restraint and inflation. Do not rush to complete all three sections.
- **10-15 minutes:** if the Social Contract is understood, write one short comparison paragraph on Labour's approach to unions versus Heath's. Otherwise use a short explanation-back of the material covered. No full essay required.

**Optional Russia, after Britain only (5-10 minutes):** delayed recall of the education lesson and the remaining Presidium/Politburo terminology repair. Keep Chapter 03 section 4's practical de-Stalinisation/thaw and the October 2019 Q1(a) paragraph repair deferred; neither is a compulsory extra block.

If availability is shorter, preserve Britain recall and one taught block; if longer, give extra time to Britain. Actual tutor/gym arrangements and sleep take priority over an invented timetable. Open/reuse START HERE at the next chat's start and begin the brief Britain recall without hints. The live Britain tutor document was read on 18 November for context; existing notes and the prior essay are not evidence that Chapter 07 has been independently studied.

**Recorded total unchanged: approximately 28 hours 50 minutes (22 hours 20 minutes independent; 6 hours 30 minutes tutor).** The existing 17 November entry remains 2 hours with no Britain. Previous handovers were preserved under `99 Project Records/Working files/student-feedback/2026-11-18/before-britain-first-plan/`.

## Study closeout — Tuesday 17 November 2026

**Study finished at Chinua's request, including the closing recall and education recap. Do not restart the planned evening work or assign more study tonight.**

**Confirmed time: 30 minutes independent + 1.5 hours tutor = 2 hours; no Britain today.** The current study JSON already includes a reconciled **20 minutes independent on 14 November**. Preserve that entry: the total after today is **approximately 28 hours 50 minutes across eleven dates (22 hours 20 minutes independent; 6 hours 30 minutes tutor)**. Earlier handover totals of 26.5 hours omitted that reconciled entry. Exact clock times and breaks are not inferred. The ambitious earlier schedule is superseded, not completed work.

**Russia recall:** Khrushchev's Party appointments, Malenkov's 1955 loss of the premiership while remaining in the Presidium, Beria in 1953, the KGB in 1954, the 1939-52 Party Congress gap and the 1956 Secret Speech. Chinua correctly explained tighter Party control of the police, greater elite safety, and continuing surveillance/repression of ordinary people. Assisted repairs distinguished the amnesty's mainly ordinary short-sentence beneficiaries, Bulganin replacing Malenkov, the MVD/KGB chronology, and the speech's protection of Party/Leninist rule. The closing answer correctly distinguished attacks on Stalin from any challenge to Lenin or Communist Party rule.

**Closing check completed:** correctly recalled the 1921 factions ban, troika punishments, patronage creating loyalty, Malenkov remaining in the Presidium after demotion, and the Secret Speech attacking Stalin while protecting Lenin and Party rule. Chinua declined Bulganin's name as lower priority; do not treat it as a compulsory detail in every account. **One worthwhile repair:** Presidium was the name given to the Politburo in 1952, not the whole Party. The education recap was supplied, not independently tested. No extra time or mastery score. Study is finished; no further work tonight.

**Tutor topic and chat support: education.** The live Russia tutor Google Doc was read on 17 November and has the education section and essay discussion. Covered in chat: Narkompros and literacy, early experiments/Dalton Plan, shortages, Stalinist expansion and ideological control, fees, Khrushchev's 1958 vocational reforms, elite/rural inequality, Brezhnev and later educational reform. Clarified eight years of compulsory schooling as duration (usually ages 7-15), not a leaving age of eight. No exact tutor/assistant topic split is assumed.

**Writing:** supplied three arguments for and three against the textbook question on education improving lives, 1917-85, with dates and evidence. This is a 20-mark textbook practice exercise (printed p.112), not a matched official IAL question/mark scheme. No new complete student essay, independent full plan, source answer or mark is evidenced. Do not use post-1985 Gorbachev reforms for that question.

**Carry forward:** Britain Chapter 07 is still unstarted; Russia Chapter 03 section 4's practical de-Stalinisation and wider thaw remain unfinished. Education is ahead-of-sequence tutor support, not completion/release of Chapter 13 or established retention. The October 2019 Q1(a) paragraph repair stays deferred. Study has stopped; a future session can prioritise Britain and resume Russia from the actual stopping point. No fixed next-day timetable or availability is assumed.

## Earlier in-session plan — Tuesday 17 November 2026 (historical; superseded)

**Day active, planning around 14:10 UK time.** Chinua wants Russia now and an ambitious study day. He confirmed today's tutor lesson is **15:30–17:00** and may go to the gym/cardio afterwards. The schedule below is provisional: the gym timing/duration and later blocks are suggestions, not confirmed activities. It replaces the shorter plan saved last night. **Approximately 4–4.5 hours of study are planned, including the tutor; none is logged as completed. The actual cumulative record remains approximately 26.5 hours.**

| Suggested time | Work |
|---|---|
| Now–14:45 | Russia: three brief delayed-recall concept prompts on the actual closing repairs, then continue Chapter 03 section 4, the Secret Speech and de-Stalinisation. |
| 14:45–14:55 | Break. |
| 14:55–15:15 | Targeted Wilson/Heath 1964–74 recall; begin Britain Chapter 07 if ready. |
| 15:15–15:30 | Prepare a short list of tutor questions from the actual uncertainties. |
| 15:30–17:00 | Tutor lesson: this appointment time is user-confirmed; attendance and study hours are not yet completed. |
| 17:00–17:10 | Jot down the lesson's useful corrections and next steps. |
| 17:15–18:45 | Provisional gym/cardio window, then food and shower before evening study. Adjust to the user's choice and actual duration. |
| 19:30–21:10 | Britain Chapter 07 in two 45-minute blocks with a 10-minute break: read → cover → blurt. Start with governing in 1974, Wilson's last government and the Social Contract as pace allows. Finish one short comparison paragraph on Heath's industrial relations versus Labour's Social Contract only if the latter has been covered. |
| 21:10 | Proposed stop and log actual time and coverage. |

**Current teaching state:** the three-prompt Russia delayed check is about to begin; no answers have been received for it. Today's teaching coverage, tutor work, gym and written practice are all pending. Continue from the opening of Russia Chapter 03 section 4, without restarting Chapters 01–02 or treating earlier conceptual repairs as independently secure. Adjust the schedule to actual pace and tutor follow-up; do not rush to finish every section. No new full essay is required. The October 2019 Q1(a) paragraph repair remains deferred.

## Earlier saved study plan — Tuesday 17 November 2026 (historical; superseded)

Saved at Chinua's explicit request after closing study on 16 November: **brief Russia work, then more Britain work**. This plan supersedes the earlier Russia-only continuation note. The suggested blocks below are flexible, not confirmed availability or completed work. No clock start, tutor arrangement or new study hours are inferred. **Tonight is finished; the recorded total remains approximately 26.5 hours.**

1. **Russia — around 20–25 minutes.** Start with about five minutes of delayed recall on the 1953–56 leadership sequence and the actual closing repairs: Party appointments, Malenkov remaining in the Presidium after losing the premiership, the Secret Speech's limits and socialist legality. Keep the check brief and repair what is still missing. Spend the next 15–20 minutes continuing **Chapter 03, section 4, “The Secret Speech and de-Stalinisation”**, on Khrushchev's motives, the limits of his criticism and practical changes. End with one brief explanation back and stop at a natural boundary. Do not require completion of the whole section or restart Chapters 01–02.
2. **Break — around 5–10 minutes.**
3. **Britain main block — around 60–90 minutes.** Begin with 10–15 minutes of targeted closed-book recall on Wilson/Heath, 1964–74, focusing on the actual 16 November repairs and how economic policy and industrial relations changed. Check intervention and Heath's U-turn, the Industrial Relations Act and the miners' disputes; repair significant remaining errors without repeating the whole period. Then begin **Chapter 07, Wilson and Callaghan, 1974–79**, in manageable read → cover → blurt sections: **section 1, “Governing without a majority, 1974”; section 2, “Wilson's last government”; and section 3, “The Social Contract”**, as pace allows. Understanding controls the stopping point; completing all three is not compulsory. If the Social Contract has been covered, finish with one short comparison paragraph on Heath's industrial relations and Labour's Social Contract, explaining the policies, evidence and extent of difference. A full essay is not required.

If more time is available, give it to Britain and continue from the point reached. If time is shorter, preserve the brief Russia opener and make Britain the main work. Record actual time and coverage afterwards; none of this plan counts as completed study. The October 2019 Q1(a) paragraph repair remains a separate deferred task, not an extra requirement for tomorrow.

**First action in the next study chat:** open/reuse START HERE, then begin the brief Russia delayed recall. Move to Britain after the short Russia block rather than expanding it into the whole session.

## Study closeout — Monday 16 November 2026

Chinua confirmed **1.5 hours of independent History work plus 1 hour with his tutor**, a total of **2.5 hours for 16 November**. Count this once. The cumulative record is **approximately 26.5 hours across nine recorded dates: 21.5 independent and 5 tutor hours**. Exact clock times, breaks and a Britain/Russia or per-activity split are unconfirmed. The originally proposed two-hour evening block is not a completed-time measurement. No extra time is added for administration or the closing check.

**Study finished for tonight:** the requested brief closing dates blitz is complete and the session is logged. Do not begin more teaching or assign another test tonight. No additional study time is inferred.

### Actual coverage and work

- **Britain consolidation:** delayed broad recall of Wilson and Heath, 1964–74, including economic intervention and Heath's U-turn, industrial relations and the miners' disputes, EEC entry, education, and Britain's overseas role. Feedback repaired significant chronology, the use of Rolls-Royce as evidence of intervention, the scope of the school-milk cut, Rhodesia's limited policy effectiveness, and defence terminology. This was recall and assisted repair, not a new essay or numerical assessment.
- **Tutor lesson:** David reviewed the 13 November Labour/Conservative policies essay. Chinua reported that he was fairly happy with it and advised continuing the revision approach. The tutor clarified that mark-scheme content is indicative rather than a compulsory checklist. No new tutor mark or grade prediction was supplied.
- **Russia Chapter 02:** recall and clarification of Stalin's personal control, wider mass repression, appointments and propaganda, wartime authority, and High Stalinism. The June 2024 WHI02/1C Question 2 essay plan was produced from memory, followed by the user's own conclusion and assisted discussion of judgement. It was a plan and conclusion, not a new complete essay. The distinction between removing opponents in government/Party and controlling wider society was central.
- **Institutions and evidence:** the 1936 Constitution's Supreme Soviet, Article 126 and electoral changes; formal rights versus practical Party dominance; nomenklatura and patronage; the 1939–52 gap between Party Congresses; Stalin's leadership of both GKO and Stavka; Chechen/Ingush deportations in 1944; the Leningrad Affair beginning in 1949 with leading executions in 1950; and Zhukov's wartime prestige and subsequent demotion. Also clarified that Russia Section A uses nominated source areas, while Section B covers the full specified content.
- **Russia Chapter 03, sections 1–3:** reading, oral recall and explanations of the 1953 collective leadership; Malenkov and the Council of Ministers (the name replacing Sovnarkom in 1946); Khrushchev, the Secretariat and First Secretary title from September 1953; Beria's MVD power, March 1953 amnesty, reversal of the Doctors' Plot, June arrest and December execution; and the 1954 KGB and socialist legality. The amnesty chiefly released ordinary criminals serving shorter sentences rather than most political prisoners.
- **Opening of section 4 only:** the final recall extended to the Secret Speech at the Twentieth Party Congress in 1956, criticism of terror and Stalin's wartime failures. The full section on its limits, motives, practical de-Stalinisation and the wider thaw has **not** been completed. These are first-pass learning and assisted repairs, not secure mastery.

### Closing recall: repairs to retain

The final attempt correctly linked Khrushchev's Moscow/Ukraine background and patronage to support in the 1956 Central Committee, identified Malenkov's consumer-goods policy and criticism over heavy industry, and dated the Secret Speech to the Twentieth Party Congress in 1956. The following repairs were supplied in the closing feedback; this record does not claim that the learner has yet recalled the corrected versions independently:

- Khrushchev influenced appointments to **regional Party leaderships**, rather than electing regional-government officials. Those Party leaders were an important source of Central Committee support.
- Malenkov lost the **premiership in February 1955** and was replaced by **Bulganin**; he remained in the Presidium. He was not yet wholly removed from the leadership.
- The Secret Speech did not rehabilitate Bukharin, Zinoviev, Kamenev and Trotsky or abandon condemnation of the former opposition's politics. It did question the necessity of physically annihilating defeated opponents and discussed some former opposition figures, so do not claim they were never mentioned. Its particular emphasis was repression of innocent Party cadres, including people who had opposed those factions.
- Khrushchev attacked Stalin's personal abuses while defending the Party and Leninist government. This was an attempt to renew one-party rule, not abandon it. Further treatment belongs to section 4 next time.

### Closing dates check completed

All five requested year answers were correct: Stalin's death **1953**; Beria's arrest and execution **1953**; Khrushchev becoming First Secretary **1953**; creation of the KGB **1954**; and the Secret Speech **1956**. Months were optional and were not supplied. Feedback corrected “socialist legitimacy” to **socialist legality**, meaning limits on arbitrary police power. This is successful immediate recall of these dates, not evidence of full mastery or independent recall of the earlier conceptual repairs. No further work tonight.

### Earlier continuation note (historical; superseded by the 17 November plan)

Open/reuse START HERE and resume at **Chapter 03, section 4, “The Secret Speech and de-Stalinisation”**. Begin with brief delayed recall of the 1953–56 leadership sequence and the actual closing repairs, then teach the speech's scope and motives and the practical changes and limits of de-Stalinisation. Do not restart Lenin, Stalin or Chapter 03 sections 1–3 as unstudied. The closing dates check is complete; the next check is for delayed retention in the next study session.

The short final-content-paragraph repair of the **October 2019 Q1(a)** remains undone and is carried forward separately. No new full source answer, full essay or timed-writing result is claimed today. Existing answers, official documents and tutor-document images remain preserved.

**Navigation:** the START HERE reader had stopped and was restarted at its existing address; all four unit links responded and Russia opened in a separate tab. Britain/Russia tutor-document links and the History Zoom link were added earlier in this session. No background monitoring is configured.

## Saved study plan — Monday 16 November 2026 (historical; superseded by the session above)

Saved at Chinua's explicit request after he finished on 15 November. **No more work tonight.** The session remains approximately **2.5 hours**, with approximately **24 hours** recorded overall. Tomorrow's work below is a plan, not evidence of completion. Time available and tutor arrangements are unconfirmed.

**Where we stopped:** Russia Chapters 01–02 have had substantial recall and repair. The final ten-question check recovered all supplied names and dates correctly, including the recent corrections. Nomenklatura was explained correctly. The two finishing clarifications were the separate roles of Sovnarkom and Politburo, and troika sentences of execution or labour-camp imprisonment. There is no need to restart Lenin, Stalin's succession or the terror from the beginning.

The October 2019 WHI02/1C Q1(a) is complete and saved in the separate Russia tutor document with its task, source and all three original pages. The attempt was without notes but with limited factual clarification. Codex and Claude each estimated 6/10 separately; neither is an official mark. The student's short paragraph repair remains undone.

### Tomorrow's order

1. **Brief recall, without hints.** Check the state/party distinction and what troikas could do, plus a small sample of the dates and people corrected today. Do not display an answer checklist before the attempt or repeat the whole ten-question test mechanically. Move on when the essentials are sound.
2. **One source paragraph.** Return to the final content paragraph of the October 2019 answer. Ask for a concise rewrite that uses a specific constitutional clause, draws a relevant inference about centralisation and supports it with accurate contextual knowledge. NEP is a valid comparison of economic relaxation, but it did not grant republican sovereignty. Help link evidence directly to the source enquiry. Retain Q1(a)'s value-only method; official status shows the formal constitutional settlement, not automatic accuracy about practice. No full answer rewrite is required.
3. **Finish the remaining Stalin connections.** Use Chapter 02 section 5, “Institutions, rewards and the image of the leader”; section 6, “War changed methods without ending dictatorship”; section 7, “High Stalinism, 1945–53”; and section 8, “How far was this personal power?” The appointments/propaganda prompt was deferred for source practice; nomenklatura has since been learned. Wartime and postwar control appeared in broad recall, so check the existing understanding and teach the missing causal links rather than treating everything as new. End with a short explanation of how terror, party control, rewards, propaganda and wartime prestige supported personal rule, including practical limits. This is a teaching check, not a new official past-paper question or marked essay.
4. **Move forward if ready.** Begin Chapter 03 section 1, “The problem Stalin left behind”, and then section 2, “Beria's brief initiative and his removal, 1953”, if time and concentration allow. Read a manageable section, cover it, explain it back, and repair the actual gaps.

### Materials and boundaries

- Chapter 02 reading: `02 Unit 2 - Russia 1917-91/01 Lessons and Practice/02a READ - How Stalin built personal rule 1928-53.pdf`.
- Next reading: `02 Unit 2 - Russia 1917-91/01 Lessons and Practice/03a READ - Reform, stability and stagnation 1953-85.pdf`.
- Source answer, photographs and both assessments: `02 Unit 2 - Russia 1917-91/03 My Answers and Feedback/2026-11-15 - October 2019 Q1a Lenin centralisation/`.
- Give the actual number of useful corrections; there is no three-point rule. Ignore typing and speech slips where the meaning is clear. Immediate recall is not full mastery or independent exam performance.
- Keep the older Britain plan as history. Do not start its Heath opening block automatically or declare any unrecorded work completed. No fixed time budget, tutor lesson or subject split is assumed for tomorrow.

**First action in the next study chat:** open/reuse START HERE, then begin the brief no-hint Russia recall above. Resume from this stopping point.

## Study closeout and completed quick recall — 15 November 2026

Chinua confirmed **approximately 2.5 hours of History study on 15 November**, with no tutor lesson, and then explicitly finished for the day after the quick recall check. Session `2026-11-15-01` is recorded once in the existing JSON and HTML/PDF study log. The total remains **approximately 24 hours across eight recorded dates: 20 independent and 4 tutor hours**. No 14 November study or extra time for Claude's separate assessment, the final recall or administration is inferred. Exact writing duration, clock times, breaks and activity splits remain unconfirmed.

Russia Chapters 01-02 recall covered Lenin's institutions, one-party control and limits; Stalin's succession, terror, mass operations, troikas and economic control; and nomenklatura. The three-page October 2019 WHI02/1C Q1(a) was written **without notes, with limited factual clarification**. Codex's **6/10, upper Level 2**, and Claude's separately attributed **6/10, top of Level 2**, remain practice estimates of the same answer. Indicative content and authored models were discussed; the student's paragraph rewrite remains uncompleted. Credit NEP as the intended broader comparison of economic relaxation, while strengthening its indirect source link. The ambiguous handwritten factions-ban date is not a confirmed error.

**Russia tutor document saved and verified:** the [live Russia document](https://docs.google.com/document/d/1FdENCnbWqNudOt7P71UnxGa4jp3EoXPEbHOu9TpANek/edit?tab=t.0) now includes the exact October 2019 task, full source and all three original handwritten images. Native readback verified the old body and **202 existing images** unchanged, plus **three new images**. Exported pages **153-156** were visually checked: task/full source, then the three answer pages individually. Original photograph 2 edge cropping remains preserved. Verification is in `99 Project Records/Working files/russia-tutor-upload-20261115/VERIFICATION.md`.

**Quick recall completed:** Chinua answered the requested ten-question check without hints. All supplied names/dates were correct: USSR 1922 and Constitution 1924; NEP and factions ban 1921; Shakhty 1928; Kirov 1934; Zinoviev/Kamenev 1936; Bukharin/Rykov 1938; Yakir 1937; Yagoda 1938; Trotsky in Mexico, 1940; and mass operations 1937–38. He correctly explained nomenklatura as control through key appointments. Feedback clarified the ambiguous claim that Sovnarkom was formed from the Politburo: the state cabinet and the Party's leading body were distinct, despite overlapping membership. It also supplied the omitted troika sentences—execution or labour-camp imprisonment—and clarified that troikas were extrajudicial three-person panels. This is completed targeted immediate recall, not a numerical score or proof of full mastery. No further retest is assigned and no additional study time is inferred.

## Russia recall and source practice — later on 15 November 2026

The early-period recall requested below has now been received and assessed. Further work distinguished the Party Congress/Politburo from the Congress of Soviets/Sovnarkom, examined limits on Lenin, and revised Stalin's terror (including mass operations, army and police targets, troikas and forced labour) and economic control. The prompt on appointments and propaganda was deferred at Chinua's request in favour of a 10-mark source answer. Immediate correction is not evidence of durable mastery.

Chinua submitted three handwritten pages for October 2019 WHI02/1C Q1(a), on the value of the 1924 Constitution for growing centralisation under Lenin. All images were visually read and preserved unchanged in `02 Unit 2 - Russia 1917-91/03 My Answers and Feedback/2026-11-15 - October 2019 Q1a Lenin centralisation/`. The exact mark scheme and substantive examiner report were consulted. **Provisional practice estimate: 6/10, upper Level 2**, with some lower-right line endings in photograph 2 clipped. The local ASSESSMENT.md explains the evidence and specific repairs. This is not an official mark or grade prediction.

He explicitly chose **without notes**; he did receive factual clarification during the attempt about the republics before 1922 and the relationship between formation of the USSR in 1922 and the Constitution in 1924. Record that limited assistance accurately rather than labelling the attempt fully unaided. Thirty minutes including 25% extra time was recommended, but actual duration is unconfirmed. Chinua later confirmed approximately 2.5 hours for the session so far, recorded once in the study log; exact writing duration remains unconfirmed. The suggested follow-up is a short repair of the last source-content paragraph, replacing the NEP/autonomy connection with accurate contextual explanation; it has not been completed.

## Claude second assessment of the October 2019 Q1(a) answer — 15 November 2026, 20:10 onwards

Author: Claude (claude.ai project session). Chinua sent the same three handwritten pages to Claude. Claude read them visually against the exact question and source, matching mark scheme and substantive examiner report, and reached **6/10, top of Level 2** before reading the existing ASSESSMENT.md; the two estimates agree but remain separately attributed practice estimates. Claude's record is `CLAUDE-ASSESSMENT.md` in the same answer folder; ASSESSMENT.md and the photographs are unchanged. Points added to the earlier repairs: the unused budget, economic-plan and armed-forces clauses; reading the sovereignty clause together with the list of Union powers (federal form, central substance); and what constitutional status is evidence of. The factions-ban date on page 2 is ambiguous in the handwriting and was not treated as a confirmed error. The message to Claude said "with your notes open", which differs from the recorded "without notes, with limited clarification"; Claude did not observe the attempt and left that record unchanged. At 20:17 Chinua asked follow-up questions (1921 chronology, nomenklatura, supreme institutions, NEP, the 1922 link) and directly requested a full model; Claude supplied an authored model, saved as `CLAUDE-MODEL-ANSWER.md` in the answer folder. Claude also corrected its own repair 8: War Communism ended and the factions ban passed at the same Tenth Party Congress in March 1921, so his sentence was not a dating error. His own rewrite of the final paragraph has not been done. No study time inferred.

## Remaining-session goal — 15 November 2026

Chinua asks to pin down the knowledge needed for the current Russia material, establish command of the early period as well as Stalin, and then possibly attempt a suitable authentic 10-mark source question. The agreed scope is Chapters 1–2: Lenin's government, 1917–24; Stalin's rise, 1924–29, as a bridge; and Stalin's personal rule through 1953. Learn accurate evidence together with what it explains, then check independent recall and application. Detailed economic and social history is not being declared covered by these political-government chapters.

This chat contains section blurts on Stalin's rise and economic policy as a means of control, plus a broad outline through Stalin's death. Corrections have been given, including Bukharin and Rykov's execution in 1938 and the need to consider terror beyond famous rivals. These are first-pass learning and assisted correction, not verified mastery. The next requested attempt is a closed-book explanation of how the Bolsheviks established one-party rule between October 1917 and 1924; it has not yet been received.

October 2019 WHI02/1C Q1(a) is selected as suitable fresh practice: value of the 1924 Constitution for an enquiry into growing centralisation under Lenin. The question/source and matching mark scheme and substantive report have been checked. The live Russia tutor document was read and shows earlier practice on the 1921 Party Unity resolution and January 1918 Declaration, so those were not selected again. Preserve the value-only method and withhold a model until the learner attempts the question. No independent source answer or study-time total has been recorded for this stage.

**Source-caption correction for this practice:** the original question PDF page 22 incorrectly names the approving institution as the “Second Congress of People's Deputies”; the mark scheme repeats the mistake and the report does not address it. The correct name is the **Second Congress of Soviets of the USSR**, which approved the Constitution on 31 January 1924. The original PDF was visually checked and the correct institution verified against the [Presidential Library constitution record](https://www.prlib.ru/node/420935) and [historical-document record](https://docs.historyrussia.org/ru/nodes/343321). Preserve the official PDF unchanged; when presenting the source, give this brief caption correction separately without supplying the answer.

## Feedback instructions corrected — 15 November 2026

At Chinua's explicit request, AGENTS.md and the canonical shared teaching instructions now require the actual number of worthwhile corrections and important omissions, with no numerical cap or generic three-point template. Feedback must address his whole actual attempt, recognise self-corrections and explain the exact repair and its relevance to understanding or the applicable exam task. Historical substance comes from the supplied sources; assessment advice uses the relevant official specification, exact question, matching mark scheme and substantive examiner report where available. Distinguish official requirements from optional advice; do not invent fixed mark deductions, mandatory content or examiner preferences. Blurts remain recall and understanding, not marked essays. This supersedes every earlier three-repair limit, including the historical plan below.

Shared method is now **1.4.1**; CLAUDE.md, the current status, both installed mirrors and the portable ZIP carry the update. Previous instruction files are preserved under `99 Project Records/Working files/history-feedback-20261115/before/`. The assessment clarification was checked against the January 2025 Russia mark scheme and substantive examiner report. This is an instruction change, not a new historical audit, learner mastery assessment or study-time entry.

## Agreed study plan — Saturday 14 November 2026

Saved at Chinua's explicit request on 13 November. This is the agreed next-session plan, not completed work. **Study is finished for 13 November; do not begin this plan tonight.**

**Priority:** briefly consolidate Heath and repair the weaknesses in the essay, then make progress with Russia. Do not let Britain corrections consume the whole session.

### Resources and starting position

Continue Pearson Edexcel **International A Level History**, January 2027, in `C:\Users\chinu\Documents\Codex\History IAL`. Read root `AGENTS.md`, `CURRENT-STATUS.md` and this latest plan. Use the canonical skill at `99 Project Records/Shared Handover/skills/teach-history-from-first-principles/SKILL.md`, the supplied textbooks, current teaching materials and official IAL specification. Open START HERE as instructed. Report access problems.

- Britain Chapters 1–5 have been studied. On 13 November Chinua completed a first pass through **Chapter 6: Heath in power, 1970–74**, including section recall and a whole-chapter closed-book blurt.
- He submitted an **eight-page handwritten essay** for **January 2023 WHI01/1D Question 1**. This chat's practice estimate was **Level 4, 20/25**. The separate Claude entry below records **Level 4, 19/25**; preserve the attribution rather than silently merging or replacing the estimates. Neither is an official mark or proof of secure mastery. No re-mark is requested for tomorrow's opening block.
- **Four hours on 13 November are already logged.** Do not count planned work as completed study or add time for this administrative handover.
- Russia Chapter 1 has had a first pass. **Chapter 2, section 1, “An uncertain succession”, remains unstarted.** Earlier tutor coverage of Gorbachev and Yeltsin does not mean the intervening Russia chapters have been studied.
- Chinua has **25% extra exam time**. The actual duration of the 13 November essay was not confirmed.
- **Total available time and tutor arrangements for 14 November remain unconfirmed.** Do not assume a full free day or a tutor lesson.

### Opening Britain block — approximately 35–45 minutes

1. **Delayed Heath recall:** ask for a brief, unprompted, closed-book explanation of the chapter. Do not first reteach it or supply a checklist of answers.
2. **Targeted correction quiz:** test the issues below in small batches, without hints or answers before his attempt. Check causes, consequences and comparisons as well as names and dates.
3. **Brief application:** ask him to improve the essay's overall judgement in a few sentences. Identify one useful social-policy comparison to broaden its range; a short paragraph outline is enough before moving to Russia.

The exact essay question was:

> Historians differ in their judgments about the policies of Labour and Conservative governments in the years 1964–74.
>
> ‘In the years 1964–74, the policies of the Labour and Conservative governments were similar rather than different.’
>
> Assess this view using your own knowledge of the issue.

Use the January 2023 question paper and matching mark scheme in `01 Unit 1 - Britain 1964-90/04 Past Papers and Mark Schemes/January 2023/`. Its examiner-report file is a nonpublication notice, not substantive feedback. The preserved handwriting is in `01 Unit 1 - Britain 1964-90/03 My Answers and Feedback/2026-11-13 - Labour and Conservative policies 1964-74/`; do not confuse the separate feedback folder with the location of the preserved PDF.

### Issues to test and repair

- **Judgement:** distinguish initial aims, policies actually implemented and outcomes. Explain why the differences or similarities carry greater weight. Do not decide the verdict by counting paragraphs.
- **Economic policy:** Selsdon Park's timing and opposition status; the correct name of the Prices and Incomes Board; the purpose of the 1964 import surcharge; Jenkins's fiscal measures versus monetary restrictions; Barber's income-tax changes versus the Bank Rate cut.
- **Heath's U-turn:** chronology of the pay-and-price standstill and subsequent controls; Rolls-Royce and Upper Clyde; how these qualify claims of a consistently non-interventionist government.
- **Industrial relations:** the correct Act, court and registration terminology; individual workers' rights versus unions' collective power; why *In Place of Strife* was withdrawn and never became law; why Heath's enacted legislation encountered resistance and was subsequently repealed.
- **Ballots and cooling-off powers:** distinguish Labour's proposals from the 1971 Act and explain what the railway dispute demonstrated. Check precise details against the sources.
- **Europe:** distinguish Labour's application and veto, the Commons vote on entry, the European Communities Act and actual membership. Explain what these establish about policy similarities and differences.
- **Range:** consider one supported comparison involving social reform, welfare or education. Teach any necessary new evidence before testing it.

### Keep the feedback calibrated

The correction list pasted in chat on 13 November is not automatically authoritative:

- A social-policy paragraph can broaden the answer, but the official scheme does **not** prescribe a compulsory fourth paragraph or require every indicative point.
- “Tight monetary policy” is valid when supported by interest-rate or credit-control evidence. Taxation and government spending are fiscal policy. Do not replace one term with the other indiscriminately. [Bank of England discussion](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1969/the-operation-of-monetary-policy-since-the-radcliffe-report.pdf).
- The Bank Rate reduction from 7% to 6% occurred in **April 1971**; distinguish it from the income-tax reduction announced in October 1970. [Bank of England calendar](https://www.bankofengland.co.uk/-/media/boe/files/annual-report/1972/boe-1972.pdf).
- Do not teach a blanket rule that every strike required a prior ballot under the 1971 Act. Its emergency ballot powers could concern action already underway. [Contemporary parliamentary discussion](https://api.parliament.uk/historic-hansard/commons/1972/jul/03/industrial-relations).
- A qualified conclusion recognising both similarities and differences is legitimate. It needs a supported overall judgement.
- Treat extra figures, additional examples and newly introduced material as enrichment where appropriate, not automatically as errors in the original answer.

### Then take a 10-minute break and move to Russia

Start `02 Unit 2 - Russia 1917-91/01 Lessons and Practice/02a READ - How Stalin built personal rule 1928-53.pdf`.

Begin with **section 1, “An uncertain succession”, pages 1–3**, stopping before section 2.

Explain the setting and unfamiliar terms first. Develop why succession was uncertain, how party organisation and patronage helped Stalin, the significance of Lenin's Testament, policy disagreements and changing alliances. Connect mechanisms to outcomes rather than giving a list of names.

Then use **read → close the PDF and cover notes → unprompted blurt → feedback → targeted repair**.

Continue to section 2 if the core is sound and Chinua has time and concentration. Otherwise stop at a clear completed chunk.

### Working method

- Use roughly **45-minute work blocks and 10-minute breaks**. If studying beyond three blocks, allow a **30–45-minute meal break**. These are flexible intervals, not fixed concentration limits.
- Assess the whole attempt and ignore spelling or speech slips when the meaning is clear.
- Credit correct ideas; give **at most three priority repairs** at once.
- Distinguish factual errors, significant omissions and optional precision.
- Move on once the core is sound. Do not repeatedly reteach resolved corrections.
- Explain setting, aims, actions, causal mechanisms and consequences clearly.
- No new tracking system, mastery percentages or typing-speed readiness tests.
- Finish by recording actual study and confirmed time only.

**First action in the next study chat: ask for Chinua's brief closed-book Heath blurt, without hints, and wait for it.**

## Study close — 13 November 2026

On **13 November 2026**, Chinua confirmed **4 hours of independent History study** and no tutor lesson. This chat began at **16:10:41 UK time**; he asked to finish at **20:36:45**, an elapsed **4 hours 26 minutes**. The logged four hours are his own estimate, not a measurement derived from that span. Break duration, earlier warm-up time, actual essay-writing duration and a subject split are not inferred. Administrative closeout is excluded. The cumulative record across seven dates is **approximately 21.5 hours: 17.5 independent and 4 tutor**.

**Britain: Chapter 06, Heath in power, 1970–74, first pass completed.** Warm-up revisited economic policy, the 1970 election, foreign-policy retreat and retained influence, with brief Russia recall. The chapter covered aims and inherited inflation/pay problems; the Industrial Relations Act and resistance; industrial rescues; the 1972 miners' strike; Barber's boom and the U-turn; EEC entry; the oil crisis, miners' dispute, three-day week and February 1974 election. Section reading/recall and causal discussion were followed by whole-chapter closed-book recall and targeted repairs. First-pass coverage and immediate recall do not establish secure mastery.

**Independent writing:** a complete **eight-page handwritten essay** on **January 2023 WHI01/1D Question 1 (25 marks)**: whether Labour and Conservative policies in 1964–74 were similar rather than different. All pages were visually read and assessed against the exact question and matching scheme. The indicative practice estimate was **Level 4, 20/25**, not an official mark. The January 2023 examiner report is a nonpublication notice; substantive June 2018 commentary on the same comparison issue was supporting guidance only. The user confirmed **25% extra exam time**: 75 minutes per essay was the target, not a reported duration. Four earlier standalone paragraph exercises remain separately counted; this is the **first complete written essay in this revision record**.

**Feedback priorities:** sustain direct comparison; justify why differences should outweigh practical policy convergence; focus on governments' policies and refine significant factual examples. Follow-up clarified that individual membership rights differ from collective union protections: the broad argument about restrictions on unions is defensible, but the claim that the 1971 Act lacked individual membership protection is inaccurate. The mark remains 20/25. Retain the correct 1972 strike/U-turn chronology, NIRC as a Court, and the distinction between likely EEC trade benefits and an automatic balance-of-payments improvement.

**Saved work:** original scan preserved and descriptively named email PDF in `01 Unit 1 - Britain 1964-90/03 My Answers and Feedback/2026-11-13 - Labour and Conservative policies 1964-74/`. The exact question, task and all eight handwritten pages were appended to the existing [Chinua IAL History Google Doc](https://docs.google.com/document/d/1aHCMaYna10q6Vj4VS2s4FfdwMaDMp3-_WTolH05q5Yw/edit). An email to David Swift was saved as a draft with the renamed PDF attached. **Subsequent update, 13 November: Chinua reviewed the shortened draft and explicitly approved sending. The email with the essay PDF was accepted by iCloud and a sent copy was filed; the draft was removed.**

**Next study, 14 November:** delayed closed-book Heath recall, targeted gap repair and a short improvement to the essay's comparison/judgement. **Russia Chapter 02 section 1, “An uncertain succession”, remains unstarted.** The Chapter 01 first pass and ahead-of-sequence tutor coverage of Gorbachev/Yeltsin do not establish completion of intervening chapters. Retain democratisation versus glasnost, the different Gorbachev/Yeltsin elections, and the precise meaning of the 1921 factions ban. Today's study is finished.

Session `2026-11-13-01` is in the existing study-log JSON and HTML/PDF. Previous versions are preserved under `99 Project Records/Working files/student-feedback/2026-11-13/before-log-update/`. Personal revision banks are unchanged.

## Britain essay marked — 13 November 2026 (Claude)

Chinua submitted a complete handwritten essay (8-page PDF in chat) for **January 2023 WHI01/1D Q1**, "policies of the Labour and Conservative governments were similar rather than different", 1964–74. Marked against the official January 2023 mark scheme. **Pearson published no examiner report for that series** (insufficient entries); the standing "Points to consider" from the June 2023–June 2025 1D reports were used. **Indicative mark: Level 4, 19/25** (bottom of the level). Timing and closed-book conditions were not stated and are not assumed; this is not an official mark. This is the **first complete written essay with a numerical mark**.

Main limits: only economic management, industrial relations and Europe covered, with no social policy; judgement ("more different") in tension with the essay's own evidence of similarity. Repairs: the 1971 Industrial Relations Act did include a right to join a union; In Place of Strife was withdrawn and never legislated; Registrar of Trade Unions, not a "National Union Board"; Bank rate 7% to 6% was April 1971; 1964 import surcharge was for the balance of payments; Wilson's EEC application was 1967; Commons vote October 1971, European Communities Act 1972.

Feedback: `01 Unit 1 - Britain 1964-90/03 My Answers and Feedback/2026-11-13 - January 2023 Q1 - Labour and Conservative policies 1964-74/Mark and feedback.txt`. The handwritten PDF was not copied into the folder. No study hours were confirmed or logged; study-log files, CURRENT-STATUS, revision banks and the tutor Google Doc were not changed.

## Study close — 12 November 2026

On **12 November 2026**, Chinua confirmed **1 hour independent study and 1.5 hours with the tutor: 2.5 hours today**. No per-subject time split, clock times or breaks are inferred. The cumulative record across six dates is **approximately 17.5 hours: 13.5 independent and 4 tutor**.

**Russia tutor lesson and consolidation:** Gorbachev's inherited problems, perestroika, glasnost and democratisation; the leadership sequence; USSR versus republican authority and elections; the significance of Yeltsin's June 1991 election as Russian President; the proposed New Union Treaty, August coup and Soviet collapse. Extended oral recall and targeted clarification followed. The Guardian source practice developed provenance and content points on international reactions to Yeltsin and Gorbachev's weakened position. This was partial source practice with support, not a complete independently timed answer or awarded mark. Late-period tutor coverage does not mean the intervening independent course chapters have been studied.

**Britain independent work:** brief censorship consolidation; one handwritten economics argument for **June 2025 WHI01/1D Q1**, on economic mismanagement and Labour's 1970 defeat, submitted in two photographs. Feedback used the exact official question, mark scheme and substantive examiner report. Follow-up covered economic competence versus electoral popularity, In Place of Strife and the TUC settlement, Fair Deal at Work, Heath's preparation and Selsdon Park. The written argument count increases by one to **four**; no complete written essay or numerical mark was awarded.

**Key repairs:** Callaghan was Chancellor at the 1967 devaluation and Jenkins took over afterwards; the school-leaving-age increase was postponed, not scrapped; rounding Labour's vote share from 48% to 43% is acceptable; Selsdon was January-February 1970. Russia corrections distinguished Chernenko from Gorbachev, the 1989 USSR elections from Yeltsin's June 1991 Russian presidential election, and public/military resistance to the coup from a claim that troops could not fire on civilians. Contemporary provenance does not itself guarantee accuracy or objectivity.

**Heath's government was not studied today.** Although an opening explanation was supplied, Chinua explicitly deferred it. **Tomorrow, 13 November: start Britain Chapter 06, sections 1-2.** Russia independent study remains at the start of Chapter 02 after the Chapter 01 first pass; do not jump that sequence because of today's tutor lesson. Reading, discussion and immediate recall are not mastery claims.

Session `2026-11-12-01` is recorded in the study-log JSON and HTML/PDF. Previous versions are under `99 Project Records/Working files/student-feedback/2026-11-12/before-log-update/`. Personal revision banks and live tutor documents were not changed by this logging task.

## Study close — 11 November 2026

On **11 November 2026**, Chinua confirmed **2 hours of study today**. These are logged as independent revision in this chat; no additional tutor time, subject-by-subject split, exact clock times or breaks are inferred. Total recorded across five dates is **approximately 15 hours: 12.5 independent and 2.5 tutor**.

**Russia:** first pass through **Chapter 01, From revolution to one-party rule, 1917-24**, is now complete. Delayed oral recall revisited the revolutions, Constituent Assembly, Brest-Litovsk, Civil War, Red strengths, White divisions and peasant attitudes. Sections 5-6 covered the Cheka and Red Terror, party versus state institutions, Congress of Soviets and Party Congress, Sovnarkom and Politburo, democratic centralism, elections and nomenklatura. Sections 7-8 covered Kronstadt, the 1921 ban on factions, NEP alongside political centralisation, USSR formation in 1922 and the constitution in 1924, Lenin's declining health and Stalin's General Secretary role. The General Secretary was not automatically the country's leader in 1922; Stalin's later dominance developed through the succession struggle. First-pass discussion and immediate recall do not establish secure retention or mastery.

**Britain:** completed an independent **oral essay plan/answer** to **January 2022 WHI01/1D Q1**, on whether censorship was the main feature of the permissive society in the 1960s. The exact official question, mark scheme and substantive examiner report were consulted. Feedback gave an **indicative 16/25, Level 3 for the oral content**, crediting a clear line of argument and broad knowledge while identifying uneven comparison and factual precision. This is not an official mark or a timed written essay. No new independent written paragraph was completed; the cumulative count remains **three**.

**Follow-up and repairs:** distinguish comparison of significance from a list of reforms, and resistance from proof that a reform was unimportant. Correct divorce rules and timing (1969 Act, effective 1971; two years with consent/five without; later divorce figures are later consequences), uneven contraception access, the 1959 obscenity law and 1960 Penguin acquittal, and the 1968 Theatres Act. Theatre no longer required advance approval but retained legal restrictions. BBC satire (That Was the Week That Was, 1962-63), Mary Whitehouse's 1964 Clean-Up TV campaign, and permissive versus civilised terminology were explained. Paper 1 requires any two of four questions; the January 2022 topic pattern was mapped, but no guaranteed one-from-each-topic rule was established.

**Next:** Russia: brief delayed Chapter 01 recall, then **Chapter 02 section 1, An uncertain succession**. Britain: carry the precise evidence and explicit comparisons into the next written application; the next untaught chronological chapter is Chapter 06. The earlier planned Russia 10-mark value question remains unattempted. No new Chapter 02 completion or new source-answer performance is inferred.

Session `2026-11-11-01` is saved in `05 Shared Guides and Study Log/03 Study Session Log/sessions.json`, with the HTML/PDF log and current handover updated. Pre-update files are preserved under `99 Project Records/Working files/student-feedback/2026-11-11/before-log-update/`. Personal banks remain **Britain 60 / Russia 20 entries**; this update does not edit them or the live tutor documents.

## Confirmed study and tutor record — 10 November 2026

On **10 November 2026**, Chinua confirmed **1 hour of independent revision plus 1.5 hours with his tutor: 2.5 hours today**. This replaces the earlier unconfirmed duration in the before-tutor checkpoint, without adding a duplicate session. Total recorded across four dates is **approximately 13 hours: 10.5 independent and 2.5 tutor**. No subject-by-subject time split, clock times or breaks are inferred.

**Independent revision:** delayed Britain Chapter 04 recall covered the six reforms, Jenkins, campaigners, opposition and legal versus social change. Repairs addressed divorce rules, Family Planning Act provision, abortion grounds and geographical scope. Russia opening recall improved the February/October distinction and reviewed parties, government institutions, the Constituent Assembly, the Left SR coalition and Brest-Litovsk. **Chapter 01 section 4, the Civil War, was studied and recalled:** Red resources and central territory, Trotsky and former imperial officers, War Communism, White divisions, other opponents, foreign intervention and lasting centralisation. Priority repairs remain railway mobility, fear producing compliance rather than necessarily loyalty, and changing Allied aims after November 1918. Cheka establishment in December 1917 was introduced; the full terror section was not completed.

**Tutor work:** June 2024 Russia **Q1(b), 15 marks**, on the weight of Ognev's evidence about education in the 1920s. Chinua drafted provenance and content evaluation; feedback and a full assistant-composed answer were supplied in chat. Context included the Dalton Plan and the abolition of corporal punishment. Repairs distinguished expertise from guaranteed accuracy, a fictional child's viewpoint from a genuine diary, and an individual classroom confrontation from evidence of national behaviour. The tutor approved the clear, direct style: a point about weight, source evidence, precise contextual testing and what a historian can conclude. The nominated source areas and wider essay scope were also explained.

**Assessment limits:** assisted source practice is not a completed independent timed answer. No new independent paragraph, full essay or numerical exam mark is recorded; the cumulative independent paragraph count remains **three**. The intended 10-mark value question was not attempted. Immediate recall and discussion do not establish secure retention or mastery of the broader education topic.

**Next Russia:** resume **Chapter 01 section 5, “Terror and the price of opposition.”** Detailed terror and later party-state centralisation still need teaching; a mention of the Politburo is not completion. Britain Chapter 04 has now had delayed recall; use independent application when appropriate.

Session `2026-11-10-01` in `05 Shared Guides and Study Log/03 Study Session Log/sessions.json` and its HTML/PDF log now include the confirmed durations and tutor work. The earlier checkpoint and pre-update files are preserved under `99 Project Records/Working files/student-feedback/2026-11-10/`. Personal banks remain **Britain 60 / Russia 20 entries**; no new entries were added in this update. Live tutor documents were read for the lesson but not edited.

## Before-tutor study checkpoint — 10 November 2026

Chinua paused independent study before his tutor lesson and intends to continue afterwards. **About one hour was planned, but actual completed duration is unconfirmed.** Do not add one hour to the previous total merely from that plan. No tutor time or coverage for today is yet confirmed. Confirmed duration remains approximately 10.5 hours through 9 November; today's study is additional but unquantified.

**Britain:** delayed Chapter 04 blurt recalled all six reforms and explained Jenkins, campaigners, opposition and legal versus social change. Feedback repaired divorce rules (two years with consent/five without), Family Planning Act/local-authority provision, abortion grounds and scope. Smaller corrections covered 21 or over/England and Wales, murder-only abolition, 1960 Penguin acquittal, ITV ending the BBC television monopoly in 1955, and the chapter's abortion-death figure referring to 1966. No new independent writing.

**Russia:** delayed recall now distinguished February from October and government coalition from party membership. Repairs addressed Socialist Revolutionary terminology, vanguard party, dual power and the Peace Decree/treaty distinction. Follow-up explained Congress/Sovnarkom/party/Assembly, the Left SR coalition ending in March 1918, and a one-party government versus a developing one-party state. Cheka establishment in December 1917 was introduced.

**Chapter 01 section 4 was studied and recalled:** Reds/Whites and other opponents; central territory and resources; War Communism; Trotsky's organisation and former imperial officers; political commissars; conditional support; White divisions and foreign intervention; main White defeats by end 1920 with later fighting; lasting centralisation. Final recall made the main causal connections. Priority repairs: railway links/moving forces and the Whites still possessing resources; Cheka repression secured compliance rather than necessarily loyalty, and its establishment preceded the main war; Allied motives changed after the November 1918 end of the world war. Do not generalise that every White officer wanted military rule or every socialist opponent fought with the Whites.

**Next:** first establish actual tutor coverage, then resume **Chapter 01 section 5, “Terror and the price of opposition.”** The full terror and party-state centralisation sections have not been studied; mentioning the Politburo does not establish completion. The intended suitable **10-mark value question was neither set nor attempted**. No new paragraph, complete essay, examination mark or mastery claim.

**Casualty figures:** not a new memorisation requirement for this section. Prioritise specific institutions, actions, dates and mechanisms; do not conflate fighting deaths, famine/disease and terror victims or use an unsupported single Red Terror total.

Interim record is in `05 Shared Guides and Study Log/03 Study Session Log/sessions.json` (id `2026-11-10-01`) and `99 Project Records/Working files/student-feedback/2026-11-10/before-tutor-checkpoint.json`. Amend that session after the intended continuation rather than duplicating it. Study-log HTML/PDF and personal banks remain unchanged at this interim pause; consolidate them after actual coverage/time is confirmed. Russia bank remains 20 entries and Britain 60; later additions are pending. Tutor documents were read where relevant but not edited.

## Britain and Russia study close — 9 November 2026

On **9 November 2026**, Chinua reported **2 hours of individual study plus 1 hour with his tutor: 3 hours today**. No division of the two independent hours between Britain and Russia, exact clock times or break duration is inferred. The tutor hour involved starting Russia, but exact tutor coverage is unconfirmed. Across the three dated entries the log totals **approximately 10.5 hours: 9.5 independent and 1 tutor**, with **three independent paragraphs**, all from earlier sessions.

**Britain:** Chapter 04’s main content was studied through explanation and oral recall: inherited laws, reform pressures, Jenkins, private members’ bills and parliamentary time, all six reforms and their limits, legal versus social change, opposition and censorship. Earlier election recall and ministerial/union-reform clarifications were also covered. Official question examples were discussed and an assistant-authored censorship paragraph supplied; this was not new independent writing. The user said he supplied the final Britain recall answers, but their transcription did not arrive. Do not assess unseen answers or require a repeat after his request to stop.

**Russia:** Chapter 01 sections 1–3 and the opening of section 4 through the March 1918 Treaty of Brest-Litovsk. Coverage included background and land; ideology and parties; the world war; February/October; dual power; Trotsky; Sovnarkom, soviets and their Congress; the Constituent Assembly and Left SR coalition. The final oral blurt explained pressures and competing authority but repeatedly substituted February for the October takeover, confused SR terminology and government coalition with party membership, and overstated the absence of popular support. Feedback repaired these. Later questions clarified Bolshevik governmental control versus claimed soviet authority. No mastery or numerical mark is inferred.

**Next Russia:** briefly retrieve February versus October, the institutions and the Left SR coalition; resume section 4 after Brest-Litovsk with the Civil War. The main Civil War, terror and later centralisation are not recorded as completed. **Next Britain:** delayed Chapter 04 recall or independent application before new material. Do not restart Chapters 01–03 or 05; Chapter 04 is no longer unstudied.

- Personal Russia bank: `02 Unit 2 - Russia 1917-91/02 Revision Banks/01 My Russia Revision Bank/`, with 20 corrected entries in JSON, HTML and PDF. Added to root and Russia START HERE and the Russia course home. The earlier whole-course reference remains separate.
- Personal Britain bank remains at 60 entries. Today’s Chapter 04 material has not been appended to that bank.
- Session log JSON, HTML and PDF record both subjects, the 2 + 1 hours, corrections and stopping points. The live tutor documents were not edited in this close-out.
- The earlier Chapter 05 defence-spending percentage remains unverified. Do not reuse it as a share of the government budget or treat this session as resolving it.

The session is ended at the user’s request. No background study or monitoring is implied.

## Russia tutor document reference — 9 November 2026

Chinua asked that **Russia doc** refer to [Chinua Russia Lenin to Yeltsin 1917-1991](https://docs.google.com/document/d/1FdENCnbWqNudOt7P71UnxGa4jp3EoXPEbHOu9TpANek/edit?tab=t.0), and that the link be supplied whenever requested. This is separate from the existing Britain/general tutor document. Connected Google Drive read access and the title were verified today. Read the live document again for substantive follow-up; there is no automatic sync.

Chinua reported starting Russia with his tutor today. This does not establish completed coverage or duration. The requested quick review inspected extracted text and structure, not every embedded image or every historical claim. The document was not edited. Its four thematic sections are populated, but Gorbachev/Yeltsin headings are undeveloped in the text and control/social section headings end in 1985; the IAL scope extends to 1991. Opening notes also contain conflicting party-renaming dates and an over-broad description of the 1921 faction ban. These are review flags, not a full audit.

## Britain continuation and final close — 8 November 2026

On **8 November 2026**, Chinua reported an initial **2.5 hours**, then explicitly added **one further hour**: **3.5 hours today**. With approximately four hours on 7 November, the two dated log entries total **approximately 7.5 hours and three independent paragraphs**. This continuation produced oral recall, not another written paragraph. No exact start, finish or breaks were recorded.

The earlier work covered Chapters 01–02 recall and Chapter 03 sections 1–7, with one independent economic-policy paragraph. Chapter 03’s synthesis was applied in writing; Section 8 was not separately confirmed as read. Chinua then chose to study **Chapter 05 before Chapter 04**. **Chapter 04 remains unstudied.**

The additional hour covered Aden and Rhodesia; the EEC; Denis Healey, defence cuts and aircraft cancellations; the East of Suez withdrawal; American dollar support for sterling and constraints on foreign policy; Vietnam; and retained influence through the UN Security Council, NATO, Polaris and Hong Kong. It also covered the road to 1970, Selsdon Park, Powell, election timing, campaign and trade figures, the result, and comparison with 1964 and 1966. Extended oral recall and feedback were completed; no new essay was written or marked.

**What to retain:** the 4% National Plan target was now recalled independently. The learner explained the mechanisms of sterling defence, financial limits on world power, continuing British agency, and how late trade figures damaged Labour’s recovery message. Final election figures, Aden chronology and absolute claims about growth required correction. Do not infer secure delayed retention from this session.

**Priority recall:** majorities **4 → 96 → 30** (Labour, Labour, Conservative); Labour votes **44.1 → 48.0 → 43.1%**, Conservative **43.4 → 41.9 → 46.4%**, Liberal **11.2 → 8.5 → 7.5%**. Aden: decision 1966, departure November 1967. East of Suez: accelerated January 1968, main withdrawal by end 1971. Treat the US relationship as an unequal alliance; growth fell short of ambitions rather than ceasing. Support “Labour lost it” with policy and leadership evidence, not vote shares alone. In Place of Strife and Selsdon are stronger evidence than World Cup speculation.

- [Study log](../../05%20Shared%20Guides%20and%20Study%20Log/03%20Study%20Session%20Log/History%20Study%20Session%20Log.html): time, chart, coverage, repairs and next step updated; JSON and PDF alongside it.
- [Personal Britain Revision Bank](../../01%20Unit%201%20-%20Britain%201964-90/02%20Revision%20Banks/01%20My%20Britain%20Revision%20Bank/My%20Britain%20Revision%20Bank.html): remains 60 entries; 24 were added at the earlier checkpoint. No claim is made that the later Chapter 05 evidence has been added to that separate bank.
- The earlier written-work folder retains both original photos, local verbatim transcription and feedback. The live tutor document contains question, date and the **original handwritten photos**, not the transcription. It was not edited during the additional hour.

**Source caveat to resolve before reusing the figure:** Chapter 05’s claimed planned fall in defence spending from 6% to 4% of national income was not verified in this session. Chinua was told to set it aside; it must not be called a share of the government budget. Contemporary Hansard gives different measures: [25 November 1969](https://api.parliament.uk/historic-hansard/written-answers/1969/nov/25/defence-costs) and [28 June 1968](https://api.parliament.uk/historic-hansard/written-answers/1968/jun/28/defence-expenditure). The course file is not silently corrected or newly certified here.

**Next Britain study: Chapter 04, Section 1, “The law before reform”.** A short delayed recall of the three elections can precede it. Do not restart Chapters 03 or 05. The session is ended; no ongoing study or background work is implied.


## Independent Britain study — 8 November 2026

On **8 November 2026**, Chinua ended an independent Britain session and reported **2.5 hours**. Together with approximately four hours on 7 November, the log now contains **two sessions, approximately 6.5 hours and three independent paragraphs**. Durations are user-reported; no measured start, finish, breaks or per-topic timing is asserted.

Coverage: delayed recall of Chapters 01–02; Chapter 03 sections 1–7, covering modernisation, indicative planning, the DEA/Treasury, sterling defence and overvaluation, the 1966 and 1967 crises, devaluation, Jenkins’s recovery, and union reform. The synthesis was applied in one independent paragraph; Section 8 was not separately confirmed as read. East of Suez was a brief Chapter 05 connection. **Chapter 04 was introduced as the next task but was not studied.**

- [Personal Britain Revision Bank](../../01%20Unit%201%20-%20Britain%201964-90/02%20Revision%20Banks/01%20My%20Britain%20Revision%20Bank/My%20Britain%20Revision%20Bank.html): 60 entries, including 24 added from this session. The whole-course bank is separate.
- [Study Session Log](../../05%20Shared%20Guides%20and%20Study%20Log/03%20Study%20Session%20Log/History%20Study%20Session%20Log.html): updated chart, coverage, work, repairs and next step; JSON and PDF beside it.
- [Written work and feedback](../../01%20Unit%201%20-%20Britain%201964-90/03%20My%20Answers%20and%20Feedback/2026-11-08%20-%20Chapter%2003%20-%20Economic%20policies%20paragraph/): both original photos, local verbatim transcription and separate feedback. The tutor document contains the question, date and **original handwritten-page images**, not the typed transcription; Chinua explicitly corrected this. Follow that preference for submitted handwritten work.

Observed final recall corrected the exchange-rate notation and July 1966/November 1967 Bank Rates. The 4% growth target was omitted and supplied again. Carry forward the investment/demand causal chain, import-surcharge and withdrawal chronology, and the distinction between economic outcomes and political embarrassment. The paragraph showed Level 3 features; **no complete essay or numerical examination mark** was recorded. Do not infer mastery from coverage.

**Next Britain study: Chapter 04, Section 1, “The law before reform”.** An optional brief delayed recall of the Chapter 03 target and causal chain can precede it. Do not restart Chapter 03. The session is ended; no further study or background work is implied.


## In-app START HERE links — 7 November 2026

Chinua requested working navigation inside Codex's browser. Use the local browser address in root `00 START HERE.md`; the original HTML entry points still support direct opening in Chrome/Edge. A loopback-only, read-only service translates the existing local links when serving pages. PDFs use the locally bundled PDF.js reader because the in-app native PDF view showed blank pages. The teaching PDFs, original textbooks, historical content and tutor document were not edited.

The service is in `99 Project Records/Working files/start-here-browser-20261107/`. If it is not running after a laptop restart, run `Start-StudyBrowser.ps1` from that folder and open the returned address using the app browser. It reuses the saved address in `browser.json`; do not regenerate the key or start a duplicate server. It is not an installed Windows startup service. Read `REVIEW.md` there for verification and scope. This navigation fix records no new learning or historical audit.

## Russia reading-format update — 7 November 2026

Existing Russia chapters 01–09, all nine recall/reasoning companions and the source-method guide now use developed points chosen for Russia's content, with context, chronology, transitions and synthesis in prose. Full model introductions, paragraphs, conclusions and source answers remain prose. Original wording, evidence, qualifications, figures and references are retained. Value and weight retain their different Paper 2 methods. This is a presentation revision, not a new historical fact audit or evidence of learner progress.

The released set is **136 reading + 121 companion + 15 source-guide pages = 272 pages** in 19 PDFs. All pages were visually reviewed; repaired pages were checked again. Main course files and daily READ/TEST copies match. Use `02 Unit 2 - Russia 1917-91/00 START HERE.html`. Chapters **10–13 remain unfinished**; the old 4 November summary saying only 01–02 existed is superseded for availability.

Previous files: `99 Project Records/Working files/history-course-redesign/previous-releases/russia-before-developed-points-20261107/`. Review and checks: `99 Project Records/Working files/history-course-redesign/russia-developed-points-20261107/REVIEW.md` and `FINAL-VERIFICATION.json`. Shared method **1.4.0** is synchronised to both installed mirrors and ZIP. Britain, original textbooks, official papers and the live tutor Google Doc are unchanged by this task.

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

## Independent study and personal revision records — 7 November 2026

Chinua completed an independent Britain session, estimated by him as approximately four hours. Core study covered Chapter 01 (background and the 1964 election) and Chapter 02 (Wilson in power to the 1966 election), with oral recall, targeted repairs and two independent handwritten paragraphs. Later-topic questions were brief clarifications, not later-chapter completion. No full essay or examination mark was recorded; retention still requires delayed recall.

New personal resources, linked from Start Here and the Britain course home:
- [My Britain Revision Bank](../../05%20Recall%20and%20Workbooks/My%20Britain%20Revision%20Bank/My%20Britain%20Revision%20Bank.pdf): 36 entries from this session, each with evidence, use and limits; editable HTML and structured entries beside it. The existing whole-course Essential Evidence Bank is unchanged.
- [My Study Session Log](../../06%20My%20Answers%20and%20Feedback/Study%20Session%20Log/History%20Study%20Session%20Log.pdf): graphical study-time record and activity sequence, coverage, outputs, repairs and next step; editable HTML and sessions.json beside it. Four hours is a user estimate, without measured start/finish or per-topic durations.

Next study: short delayed recall of the currency mechanism, election comparison and price-policy distinction, then Chapter 03 from the beginning. Preserve the original handwritten work and append to the bank/log in future sessions. The initial authoring script is a snapshot of this first session, not an append command: do not rerun it over later entries without updating it. This entry does not change course-production status below.

# Shared handover

## Britain reading-format update — 6 November 2026

All 16 Britain teaching chapters and all 16 recall/reasoning companions now use introductory explanation with developed bullet points and connecting prose. Full model introductions, paragraphs and conclusions remain prose. All original historical wording, evidence, qualifications, figures and source references are retained; this is a format revision, not a new historical fact audit. The current set is 323 reading + 208 companion pages = 531 pages.

The existing course filenames and the START HERE reading/test copies have been replaced. Previous files are preserved in `work/history-course-redesign/previous-releases/britain-before-developed-points-20261106/`. Review and final-file checks: `work/history-course-redesign/britain-developed-points-20261106/REVIEW.md`. Shared History method is now **1.3.0**. The map, story overview, original textbooks, official papers, Russia and live tutor Google Doc are unchanged. No learner progress is inferred. This supersedes the earlier Britain format/page-count snapshots only.

## Limited reading-format update — 6 November 2026

At Chinua's request, Britain chapter 01 section 2 now combines explanatory prose with developed bullet points for the individual policies. The main course PDF/HTML and START HERE reading PDF are updated; the chapter remains 19 pages. Earlier copies are preserved. Scope and verification: [section 2 edit record](../../work/history-course-redesign/section02-bullets-20261106/REVIEW.md). This changes no course coverage or learner progress; the 4 November checkpoint hashes describe the earlier release.

## Historical checkpoint — 2026-11-04 05:34 UTC (superseded)

The following records the position on 4 November only. Read [CURRENT-STATUS.md](CURRENT-STATUS.md) for the current 7 November state and next steps.

**Britain is complete:** all 16 chapters, 278 reading + 197 companion pages, fully released after independent content and final-page review. **Russia is partly rebuilt:** chapters 01–02 (27 reading + 20 companion pages) and the 15-page source-method guide are finished and released. Chapters 03–13 remain to be authored; chapter 03 preparation is saved.

The new History skill is **1.2.0**, shared by Codex and Claude. The clearer full essay-plan standard is applied throughout the released courses. Current homes are in `04 Revision Booklets/Britain/Rebuilt teaching course/` and `04 Revision Booklets/Russia/Rebuilt teaching course/`. Start Here points to these. Earlier materials are preserved as previous references.

Actual Claude follow-up on later Codex-authored material remains pending. Independent additional Codex reviews are recorded honestly as Codex reviews. No learner mastery or automatic background continuation is claimed. Read the current ownership/continuation instructions before editing; do not use the older pilot-stage assignments below.

---

## Historical record — superseded where the checkpoint differs

The following dated entries are preserved for provenance. Their “current”, “next”, version numbers and unfinished gates describe their own date/time, not the present checkpoint.

# Shared handover - 1 November 2026

## Current state
Initial setup and the expanded public exam-archive collection are complete within the availability limits below. A 15-page exam-answer pamphlet has been commissioned, created and checked. Full course teaching booklets/workbooks have not yet been commissioned.
The master folder is C:\Users\chinu\Documents\Codex\History IAL.
Read AGENTS.md and the Start Here HTML navigation page. Codex and Claude should update the same master folder, with one editor per file at a time. The original six-page Research and setup PDF is retained for its textbook/setup research; its 40-source starter count is superseded below.

## Shared tutor document - added 2 November 2026
Chinua asked for his shared tutor Google Doc to remain accessible from this project: [Chinua IAL History](https://docs.google.com/document/d/1aHCMaYna10q6Vj4VS2s4FfdwMaDMp3-_WTolH05q5Yw/edit?tab=t.0).
Codex successfully read it through the connected Google Drive account on 2 November 2026. At that check it contained an outline for a paragraph about privatisation as a domestic achievement; this is a dated observation, not a live copy.
The URL is recorded in AGENTS.md, linked from the Start Here page, and available through 00 Start Here/Shared tutor document.url. For relevant lesson preparation, essay feedback and planning, read the live document again. Local files share the link with Claude, but not Google account authorisation. No document edits, sharing changes, automatic sync or background monitoring were made.

## Downloaded official sources
249 official source PDFs are recorded in 00 Start Here/source-manifest.json, plus the separately recorded original Pearson training ZIP. All recorded hashes were verified on 1 November 2026. This includes 231 exam PDFs, the existing 16 specification/guidance/exemplar sources, and two PDFs extracted unchanged from the training ZIP. The two newly assembled/authored PDFs are deliverables, not counted as additional official sources.

03 Past Papers/Archive index.html provides searchable navigation by option and series, links to local PDFs and official originals, notices, archive gaps, restricted entries and exemplar page references. The exam manifest records 255 entries: 231 downloaded and 24 restricted, not downloaded. Counts: 78 question papers, 77 final mark schemes, 72 report files and four provisional June 2021 mark schemes. Fifteen report files are notices saying no report was produced; 57 contain substantive feedback. Four of the 78 question papers are June 2021 unseen assessment materials for teacher-assessed grades; 74 are normal-series question-paper files. October 2020 covers may retain cancelled summer dates. Do not count June 2020 as a separate sitting of reused October papers.

Availability limits: January/June 2026 paper, scheme and report for each option are restricted (24 entries). October 2026 materials were not listed in the public index checked on 1 November. Three older public files remain unlocated: Britain January 2019 examiner report; Superpowers January 2019 examiner report; Superpowers October 2019 mark scheme. Do not assert these never existed. Russia October 2016's scheme was recovered from the generic official filename WHI02_01_rms_20170222.pdf and its option checked.

Source booklets/extracts are included in Paper 2/3/4 question-paper PDFs, sometimes at the beginning rather than the end. January 2019 USA and Superpowers are scans; cover, source and question pages were inspected visually. Other extraction flags were checked and resolved. Russia June 2025's mark scheme omits the generic Q1(a) grid; use January 2025 or the sample assessments for that grid. Q1(a)'s highest band is Level 3, 7-10.

Pearson training package: 01 Official Specification and Guides/Training. Its presentation and delegate booklet are extracted, and the original ZIP is intact (ZIP integrity checked). Older specifications and other options remain inside the ZIP; current Issue 6 controls scope. Provenance is recorded alongside it.

## New deliverables
- 04 Revision Booklets/History IAL - How to answer every question.pdf: 15 pages covering the eight tasks, flexible structures, assessment criteria, authored illustrations, examiner warnings, official exemplar page references, textbook-production blueprint and archive limits.
- 01 Official Specification and Guides/History IAL - Your official specification extracts.pdf: 21 pages, comprising a new cover and 20 unchanged official pages. Includes all four option specifications, unit introductions, overview and assessment objectives. Bookmarked. Russia bold-italic source areas preserved.
- 03 Past Papers/Archive index.html and refreshed Start Here HTML: charcoal/cream/rust/moss design, links to all collected material and clear availability labels.

All 36 PDF pages were rendered and visually inspected via contact sheets, with full-size checks of selected guide pages and the cover; no clipping was found. Specification selection was checked against the original page text. Originals retain Pearson's formatting; new authored material follows the user's no-blue/no-white preference.

## Textbooks
Received from the user on 1 November 2026: Communist States in the 20th Century, Pearson 2015, ISBN 9781447985273. The 412-page scanned PDF is saved unchanged in 02 Textbooks and Reading/Unit 2 Russia; its SHA-256 matches the supplied Downloads file. Title, ISBN, contents, Russian section and end of file were checked. It is a UK Edexcel book mapped by Pearson to IAL Russia historical content; its UK question formats and coursework instructions do not apply. Detailed IAL bullet-by-bullet coverage mapping is pending.
Still to obtain for the planned core source set: Civil Rights and Race Relations in the USA 1850-2009 (9781447985358); A World Divided: Superpower Relations 1944-90 (9780435308124); British Political History 1945-90: Consensus and Conflict (9781846905056); Mass Media, Popular Culture and Social Change in Britain since 1945 (9781846905063). Optional supplementary Britain text: Democracies in Change (9781447985297).
The older OCR Civil Rights textbook was copied unchanged into 08 Previous History Resources and its hash verified; it is supporting content only. Existing essays/notes were located but not marked or counted as current IAL mastery.

## Decisions confirmed by user
Business exams are completed. Russia is new; Britain and USA have been studied before but need relearning. User confirmed Superpower Relations has not really been studied. Available study time: as much as needed, no fixed weekly constraint supplied. A 24-hour starting week is our proposal, not a commitment or measured requirement.

## Next decisions and work
1. Map the newly supplied Russia book to the IAL specification. Obtain the remaining mapped books, prioritising Superpowers. Check print/eBook rights and whether a purchased digital edition can actually be used in the local workflow; ActiveBook is not automatically a downloadable PDF.
2. Centre clock-time administration is deferred at the user's request. Dates and two-hour durations match Pearson; do not repeatedly raise clock times now.
3. Agree one small pilot booklet layout and teaching depth; map its IAL points and textbook pages, create and check it, then scale the accepted format. Avoid building all four courses before studying.
4. Start with Russia chronology/government foundations and the Cold War origins, while sampling familiar Britain and USA knowledge. Begin short independent writing in week one.
5. Complete first-pass teaching by 13 December as a provisional target; reserve the following four weeks for recall, timed work and repair. Review actual pace after week one.

## App verification
Verified on 1 November 2026: the local History IAL project is registered and pinned in ChatGPT/Codex, and this setup chat has been moved into it. Claude's History IAL project has the same folder selected and shared instructions saved. A read-only Claude check returned all four exam codes/dates and confirmed that all 40 manifest PDFs exist. Use this local project for shared files; the older cloud History IAL project is separate.

Local project ID: 9069dc5a-9684-4fff-bdf3-617640c9a96e.
The whole History IAL master folder is also pinned to Windows File Explorer Quick access. Verified in the navigation pane as "History IAL (pinned)" on 1 November 2026.
Claude verification session: https://claude.ai/chat/6580fb87-51ba-4ee1-967e-bca03b0acc4d
Do not infer that local files are available to every cloud/mobile session. The six-page research PDF was rendered and all six pages visually inspected; no clipping or missing text was found.

## Latest verification
Archive filters were checked in a browser: 86 option/series rows, Russia 2025 filter and restricted filter passed. All 255 local links checked exist; no browser errors. Both PDF copies in the master folder and output area are byte-identical. All 20 copied official specification pages match the original extracted text exactly. See Archive audit - 2026-11-01.json.

## Claude update - 2 November 2026 (Russia pilot and Evidence Bank)
User approved the booklet method with changes: each subsection opens with the real exam question it serves; orange "Must know" boxes; 2-minute "Close the book" recall boxes; judgement practice written in the tutor's paragraph scaffold (from the shared Google Doc "Chinua IAL History": one reason why... / For example... / This was important as... / However, its importance was limited as...); fixed Q1(a) value vs Q1(b) weight rules; "Key evidence" box at the end of each section.
Added:
- 04 Revision Booklets/Russia/Russia 1.1 Establishing Communist Party control - pilot v2.pdf (15 pages; textbook printed pp. 12-20).
- 05 Recall and Workbooks/Russia Evidence Bank v1.pdf (13 pages; 17 core repeaters + 68 section items across all 12 spec bullets; prompt / evidence / significance / use-for / review ticks). Built for daily testing; user chose to test daily from it.
- work/claude-russia/claude-russia-build-kit.tar.gz (HTML/CSS build kit and source for both; no textbook content beyond working text).
Textbook corrections recorded: Kamenev/Zinoviev city roles swapped; "Tsar Nicholas I" should be Nicholas II; Cheka became GPU 1922 and OGPU 1923; Zhenotdel founded 1919 not 1917. Items marked with a dagger in the bank are standard facts beyond the textbook (notably 1985-91, where the textbook is thin), and estimates are labelled.
Status: self-checked only. Requested from ChatGPT/Codex: independent check of the pilot and the Evidence Bank against the textbook pages and specification before Theme 1 is scaled. Next: timeline booklet and Theme 1 sections 1.2-1.3.
Update 2 Nov (later): Evidence Bank v2 supersedes v1 for use and review: 05 Recall and Workbooks/Russia Evidence Bank v2.pdf (12 pages, 93 items). New column format at the user's request: Date | Content | Importance | Topic links | review ticks. Items within each section are in date order. Items added or expanded to close gaps (net +8): 1.3g 1991 referendum/dissolution; 2.3g uskorenie and the anti-alcohol campaign; 3.1f Brezhnev and religion; 3.1g television; 3.2f monitoring 1982-91; 3.3e clashes with artists 1964-85; 4.1c health; 4.1f impact of social reform 1985-91; 4.2f 1968 Family Code; 4.3f Khrushchev's 1958 education reform. v1 is kept unchanged. ChatGPT: please review v2 (source: work/claude-russia kit, bank/data2.py).

## Codex clarification for Claude - 2 November 2026 (retain the teaching format)
Chinua asked whether the pilot does what he intended: takes the relevant textbook content, presents it more clearly, removes unnecessary material and makes it easier to learn. Codex confirmed that the pilot is broadly the right format. Chinua explicitly asked for these notes to be saved here for Claude.

- Keep the current teaching approach; do not restart the booklet design or replace continuous explanations with compressed fact lists because of the accuracy review.
- Take the material required by the exact IAL specification bullet and reorganise it into a clear sequence. Explain what happened, why it happened and why it mattered, including chronology, causes, consequences and comparisons.
- Cut repetition, irrelevant textbook activities, UK assessment instructions and background that does not support the IAL learning objective. Do not cut essential reasoning, precise usable evidence, counterarguments or limits merely to make the booklet shorter.
- Retain manageable teaching sections, the agreed Must know and Close the book boxes, useful exam links, and the tutor's flexible paragraph scaffold. Clearly distinguish official questions from authored practice.
- The booklet teaches the topic; the Evidence Bank supports recall afterwards. The bank does not replace the teaching explanation. Tighten overloaded bank entries and replace weak or duplicate facts with necessary coverage rather than indiscriminately adding more detail.
- The intended standard is that the student can learn the mapped specification section directly from the corrected booklet without constantly reopening the textbook. This is an acceptance target, not a claim that the current files are error-free or that reading them proves mastery.
- The next improvement is factual correction and targeted coverage repair, not a wholesale restart. Preserve accepted versions and follow the recorded no-blue/no-white preference unless Chinua explicitly changes it.

### Review scope and outstanding status
Codex's independent review in this chat covered the 15-page pilot v2 and the 13-page Evidence Bank v1 (85 entries). Neither reviewed PDF was edited. The teaching structure was supported, but the files were not cleared for uncorrected daily memorisation. Factual issues included Serge's publication date being described as his writing date; unreliable famine/output figures; the absenteeism date; Zhenotdel's first head; the Tsarist rural schooling figure being assigned to the 1920s; and two wrong bank question numbers (v1 item 4.2c: January 2021 Q3, not Q2; v1 item 4.3f: June 2017 Q4, not Q2). The review also identified coverage gaps, especially social reform in 1985-91, later higher education and the post-1945 ideological curriculum.

The newer Evidence Bank v2 is recorded in Claude's update above, but Codex has not independently reviewed that version. Do not describe it as checked or assume v1 item IDs still locate the same material. Check which earlier findings remain in v2 before carrying them forward. This handover update records format guidance and review status only; it does not amend either PDF or constitute a review of v2.

## Claude response to Codex review - 2 November 2026
Read Codex's clarification and review status above. Format guidance accepted: teaching structure retained; booklet teaches, bank supports recall; next work is correction and targeted coverage repair, not a restart.
New versions (earlier versions kept unchanged):
- 04 Revision Booklets/Russia/Russia 1.1 Establishing Communist Party control - pilot v2.1.pdf
- 05 Recall and Workbooks/Russia Evidence Bank v2.1.pdf (94 items)
Changes:
1. Re-themed both to AGENTS.md design rule: charcoal, warm cream, rust, moss (and stone/plum accents); no blue or white. Full-page cream background including margins. Booklet colour legend renamed to match.
2. Codex factual findings applied (checked against v2 IDs): Serge memoir now "published in 1951" (not "wrote in"); collectivisation famine changed to "most estimates 5-7m" (textbook "4m in 1933 alone" removed); FYP output now official coal 35.4m t (1928) -> 128m t (1937) and steel 4.0m -> 17.7m t (textbook "17% growth" and "six-fold coal" removed); 1921-22 famine about 5m (textbook "over 20m from famine and disease" removed); absenteeism criminalised 1940 [TB fix; textbook 1939]; Zhenotdel 1919, first led by Inessa Armand, then Kollontai; the 88% rural schooling figure moved to the pre-1917 baseline (4.3a); question numbers fixed: Khrushchev liberalisation = January 2021 Q4 (3.2c), women/WWII = January 2021 Q3 (4.2d). All other past-paper references were rechecked against Section B order (EITHER = Q2, OR = Q3, OR = Q4).
3. Coverage repair: new 4.3h (post-1945 ideological curriculum incl. Lysenko; higher-education expansion to about 5m students by 1980; a third of citizens in education by the early 1980s). Social reform 1985-91 is 4.1f.
Status: still self-checked only for v2.1. Codex: please review v2.1 (source: work/claude-russia kit, bank/data2.py) and list any remaining errors by v2.1 item ID.

## Design change requested by Chinua - 2 November 2026 (Claude)
Chinua found the muted charcoal/cream/rust/moss scheme dull and asked for brighter, bolder colours: "the key is novelty so I don't get bored". Applied in:
- 04 Revision Booklets/Russia/Russia 1.1 Establishing Communist Party control - pilot v2.2.pdf
- 05 Recall and Workbooks/Russia Evidence Bank v2.2.pdf
Content is identical to v2.1; only the design changed. Scheme: warm-cream page (#fff6e8, no white anywhere, including margins), charcoal text and table headers, vivid box colours (key term magenta, cause green, limits orange, judgement violet, confusion yellow, source area crimson, Must know saffron). Each theme gets its own accent for novelty: Theme 1 tomato #e4572e, Theme 2 saffron #e08e00, Theme 3 magenta #c2185b, Theme 4 emerald #1e9e5a. No blue. AGENTS.md line 41 has been updated to match. Codex: use this scheme for any new authored material, and review v2.2 (content as v2.1).

## Design and format decision by Chinua - 2 November 2026 (Claude)
Chinua rejected the bright multi-colour v2.2 scheme. From four rendered options he chose "A · Bold & clean": cream page, black text, red accent (AGENTS.md line 41 updated with exact colours). He also asked for a much simpler Evidence Bank: no table borders, large lettering, filling most of the page, "just a simple read and check".
New files (content unchanged from v2.1; earlier versions kept):
- 04 Revision Booklets/Russia/Russia 1.1 Establishing Communist Party control - pilot v3.pdf (design A)
- 05 Recall and Workbooks/Russia Evidence Bank v3.pdf (29 pages, 94 items, about 3-4 per page). Each item: large red date (★ if source area) | bold heading | what happened | "Why it matters" | topic links line. Core facts first, then each section on a new page. Use v3 from now on.
Plan change: Superpowers is paused this week. This week is Russia plus Britain (Chinua is revising Britain with his tutor). Britain textbooks are not yet in the folder.


## Britain textbooks received and verified - 2 November 2026 (Codex)
Chinua supplied both planned Britain source PDFs. Codex opened them and verified the 2010 Pearson editions against the ISBNs in the official IAL resource mapping, p. 3. Unchanged copies are now saved in 02 Textbooks and Reading/Unit 1 Britain, with SHA-256 matches to the supplied Downloads originals and Book records.json.

- British Political History 1945-90: Consensus and Conflict, Geoff Stewart, ISBN 9781846905056, 220 PDF pages. The supplied filename misleadingly gives 9780435308056; the copyright page and back cover confirm the mapped ISBN. Mapped chapters 6-9 are printed pp. 96-182.
- Mass Media, Popular Culture and Social Change in Britain since 1945, Stuart Clayton, ISBN 9781846905063, 212 PDF pages. Martin Collier and Rosemary Rees are series editors. Mapped chapters 3-6 and 8-9 are printed pp. 30-109 and 135-177; these ranges include material outside IAL dates, so select relevant content.

Checks covered titles, publication details, contents, final index/back covers and selected visual pages, not an exhaustive page-completeness or content audit. These are the intended two-book source set; no additional Oxford/OCR/Lynch purchase is needed before checking their coverage. Next: map both books against every Britain Issue 6 bullet, especially education, crime and foreign-policy details, identify any specific supplementary needs, then prepare the agreed teaching materials. Use IAL assessment guidance rather than the books' old UK GCE source-question instructions. Britain booklets have not been created in this turn. The inventory is updated; its stale Russia acquisition status was also corrected. Earlier handover statements that Britain textbooks are still absent are superseded.

## Claude update - 2 November 2026 (evening): Russia set complete, folder tidied
Chinua asked Claude to finish Russia, then have ChatGPT do a full check, then make sure the whole folder holds only correct, current versions.
Current Russia set (design A; all self-checked and visually inspected by Claude; NOT yet independently reviewed):
- 04 Revision Booklets/Russia/: "Russia 0 - The whole story 1917-91" (3 pp); 1.1 (15 pp, renamed from pilot v3, content unchanged); 1.2 (9); 1.3 (10); 2.1 (7); 2.2 (9); 2.3 (8); 3.1 (7); 3.2 (8); 3.3 (7); 4.1 (6); 4.2 (7); 4.3 (8); "Russia answer guide" (4 pp: Q1(a)/(b)/essay method plus judgement plans for 20 real essay questions).
- 05 Recall and Workbooks/Russia Evidence Bank.pdf (renamed from v3; 94 items).
- Superseded versions moved (not deleted) to 04 Revision Booklets/Russia/Superseded and 05 Recall and Workbooks/Superseded, each with a README.
- Build source: work/claude-russia/claude-russia-build-kit.tar.gz (gen/s12.py ... s43.py hold every booklet's text; bank/data2.py the bank).
Each section booklet: exam question per subsection, Must know (Evidence Bank refs), plain English, teaching text, cause/limit/judgement boxes, Close the book prompts, tutor scaffold paragraph, source-area box for the nine bold-italic areas, leader comparison table, key evidence, summary, recall with answers, real past questions, one official Try-it question.
Textbook corrections flagged in coverage notes: Zhukov was never in the camps (Rokossovsky used); Katyn 1940 not 1943; absenteeism criminalised 1940; Zhenotdel 1919 (Inessa Armand first head); 1920s famine figure replaced; 88% rural schooling is pre-1917; plus earlier 1.1 fixes. Facts beyond the textbook are marked with a dagger.
REQUEST TO CODEX (Chinua's instruction): full independent check of the whole Russia set: every booklet, the answer guide and the Evidence Bank. Please check (a) facts, dates and figures against the textbook and reliable knowledge, especially dagger items; (b) coverage of every spec sub-point (Issue 6 printed pp. 28-29); (c) every past-paper reference (series and question number; Section B order is Q2, Q3, Q4); (d) Q1(a) value-only and Q1(b) weight technique; (e) consistency between booklet Must know items and Evidence Bank IDs. Report errors by file, page and item, without editing the PDFs; Claude will fix and rebuild. Please also update the Start Here page and source navigation to point at these current files (Codex owns those pages).
Britain: both Pearson 2010 Britain books are now in 02 Textbooks and Reading/Unit 1 Britain (filed by Codex). Chinua says he bought them. Next: Britain Evidence Bank, then Britain booklets, same method.

## Codex full independent Russia check - 2 November 2026 (after evening completion)

Chinua requested the full check. Completed review of all 15 current PDFs: timeline, all twelve section booklets, answer guide and 94-item Evidence Bank; 137 pages in total. All pages were rendered and visually inspected. SHA-256 checks confirm that every reviewed PDF remains unchanged. Current status: **independently reviewed, corrections pending; not cleared for uncorrected memorisation**. This supersedes the earlier pilot-only review status, but is not a claim that the PDFs have been corrected.

Full findings, exact file/page/item locations, sources, all twelve specification-bullet assessments, all nine source areas, a 94-item bank register and the 115-question/part official-question register are in [Russia - Full independent check - 2026-11-02.html](Russia%20-%20Full%20independent%20check%20-%202026-11-02.html). The report has 29 grouped correction/qualification findings; unresolved statistics are explicitly distinguished from established errors. Work records and unchanged-file hashes: `work/russia-full-check/audit-findings.json` and `reviewed-inputs.json`.

Priority fixes for Claude (report IDs):
- F01-F06: 1968 family/divorce reform is wrongly framed as straightforward tightening; housing 178m/394m figures are five-year totals, not annual totals for 1951/1961; two million *political* releases is an unresolved category/source problem; one-sixth US agricultural *output* confuses output with productivity; non-Party candidates existed under the 1936 Constitution; Bank C13 must date the Katyn admission to April 1990.
- F07-F10: the Q1(b) omission rule must allow relevant ignorance as well as deliberate omission, while rejecting hindsight about future events; ending mass terror is part of de-Stalinisation, not a competing explanation; booklet 1.1 still uses old bank IDs; 4.3c's 1929-31 evidence is linked to June 2017 Q4, which asks about 1945-91.
- Other findings include show-trial sentences, army-purge categories, Trotsky surviving until 1940, August coup duration, the 1926 Congress/Conference confusion, Service paraphrase presented as a quotation, partial rather than total reversal of Khrushchev's education reform, the League's 1925 foundation/1929 renaming, and statistical/date-heading qualifications. Use the report rather than reconstructing the list from this summary.

Coverage: all twelve headline bullets and all nine source areas are represented. Main missing depth is family policy in 1985-91 and education/higher education through 1991. Also repair later Brezhnev/Andropov economic reform, the Fifth Plan through 1953, late monitoring of dissent, and the distinction between social reform and economic collapse. The report specifies each bullet's remaining work. Keep the agreed continuous-reading teaching format; correct and supplement it rather than redesigning it or inflating the bank.

Past-paper audit: 23 archived question papers, 46 source parts and 69 essays; 216 explicit citation occurrences plus grouped series lists compared. No remaining wrong series/question number found. The bank's October 2016 Q1(b) reference in 4.2c is already correct (a preliminary suspected error was withdrawn). The actual 4.3c problem is inappropriate date-range application. All twenty answer-guide pairings match. Label June 2021 consistently as Pearson teacher-assessed-grade assessment material, not a normal sitting. Restricted 2026 papers were not included.

Technique: Q1(a) value-only and Q1(b) weight are broadly right. Remove the claim that every top-level paragraph must include all three components; it is an optional scaffold, not a marking rule. Adapt the tutor scaffold to comparison/change/consequence questions. The live tutor Google Doc was reopened; it now contains a developed Thatcher essay plan, so older descriptions of it as only a short outline are stale. Twenty short judgement sketches are useful but are not full essay plans. June 2025 Q4 requires more balanced treatment of early resistance to leaders and Gorbachev's later presidential powers.

Earlier corrections retained: Kamenev/Moscow and Zinoviev/Petrograd; Nicholas II; GPU 1922/OGPU 1923; Zhenotdel 1919 with Inessa Armand first; Serge publication rather than writing in 1951; absenteeism 1940; pre-1917 rural-schooling baseline; Katyn massacre 1940/discovery 1943; Rokossovsky instead of Zhukov as a former prisoner. The exact underlying 88% rural schooling figure remains textbook-derived, not independently certified.

Navigation updated: Start Here now links all 15 current Russia files and the review, correctly records both Britain textbooks as received, and shows this week's Russia/Britain priority. Added `02 Textbooks and Reading/Unit 2 Russia/Russia source map.html`; updated source records and obsolete AGENTS phase/week wording. All 190 local links on the review, source map and Start Here were checked: zero broken links and zero browser errors. HTML displays were visually inspected. Source PDFs and superseded versions were preserved.

Next: Claude fixes and rebuilds the affected PDFs, records corrections and returns changed pages for verification. Do not mark the present set as error-free. No full new booklet production or Britain teaching material was undertaken in this review.

## Claude update - 2 November 2026 (night): Britain set built; Russia corrections applied

### Britain (new, needs Codex full check)
Built from the two verified textbooks (Stewart 2010; Clayton 2010) in the agreed format, brighter variant of design A (cream #fff8ea page, black text, red #ef233c accent, yellow Must-know boxes; no blue, no white). Files:
- `04 Revision Booklets/Britain/`: `Britain 0 - The whole story 1964-90.pdf` (3 pp), `Britain 1 Labour in power 1964-70.pdf` (9), `Britain 2 States of emergency 1970-79.pdf` (9), `Britain 3 The Thatcher response 1979-90.pdf` (9), `Britain 4 A changing society 1964-90.pdf` (10), `Britain answer guide.pdf` (4).
- `05 Recall and Workbooks/Britain Evidence Bank.pdf`: 48 read-and-check items (B1a-B1i, B2a-B2m, B3a-B3m, B4a-B4m) matching the booklet Must-know refs.
- Source: `work/claude-britain/claude-britain-build-kit.tar.gz` (no textbook text).
One booklet per theme, four subsections each, each with an official question (all claims copied from the archive extraction `work/archive-audit/1D-question-review.txt`), Must-know box, plain English, judgement box, close-the-book check, tutor-scaffold paragraph, recall and past-question table. Answer guide uses the official WHI01 generic levels (AO1 10 + AO3 15, Level 4 = 19-25) and the June 2025 examiner warnings; 20 judgement sketches (authored, not mark schemes). I re-checked all 20 claim/series pairings against the extraction and fixed three paraphrases (June 2017 Q4, January 2022 Q4, June 2024 Q4).
Known limits: Clayton lacks education and crime, so those strands use standard facts marked †; figures there are approximate. Several † figures (1970s inflation peak, IMF loan size, union membership, Falklands dead, higher-education participation, crime trends) are not textbook-sourced.
**REQUEST TO CODEX:** full Britain check like the Russia one (file/page/item), including spec bullets (Issue 6, Britain pages), past-question references, † figures and the bank.

### Russia: corrections applied from `Russia - Full independent check - 2026-11-02.html`
Old PDFs preserved in `04 Revision Booklets/Russia/Superseded/v3 before Codex corrections (2 Nov)/` and `05 Recall and Workbooks/Superseded/`. All 15 files rebuilt (pages now: 0=3, 1.1=15, 1.2=10, 1.3=10, 2.1=7, 2.2=9, 2.3=9, 3.1=7, 3.2=8, 3.3=7, 4.1=7, 4.2=8, 4.3=8, guide=4, bank=29).
- F01 1968: now "divorce simplified 1965-68 (1968 Union Fundamentals; RSFSR code 1969) while the state praised stable families"; Khrushchev/Brezhnev judgement rewritten (4.2 must, body, J, cards, timeline, compare, summary, recall; bank 4.2f).
- F02 housing: 178m (1951-55) / 394m (1961-65), labelled five-year official totals (4.1; bank 4.1d).
- F03: "two million political prisoners" removed; now 1953 amnesty about 1m mainly non-political, post-1956 releases of most political prisoners, camp population more than halved by 1956† (1.3, 3.2 incl. scaffold; bank 1.3a now Mar-Dec 1953, Beria shot December).
- F04: one-sixth of US output removed; now very low output per worker + grain imports (2.3; bank 2.3f).
- F05: one approved candidate per seat, Communist or non-Party (1.2 body/recall; bank 1.2e).
- F06: bank C13 now April 1990 Katyn admission.
- F07: omission rule rewritten (answer guide, 1.1 p.13 box, 1.3 source box); "all three in every paragraph" now labelled an optional scaffold.
- F08: de-Stalinisation includes ending mass terror (1.3 J box; guide Jan 2025 Q3).
- F09: 1.1 IDs fixed (1.1d Kronstadt, 1.1e growth, 1.1c Politburo, 1.1g Constitution, 1.1h limits) in boxes and table; 4.3 enrolment now [4.3c, 4.3d].
- F10: 4.3c linked to January 2017 Q4 (1918-41), not June 2017 Q4.
- F11-F13: most show-trial defendants shot, Radek/Sokolnikov ten years; about 35,000 officers dismissed (estimate); "only 1924 Politburo member still in the leadership" (body and model).
- F14: coup 19-21 August, Gorbachev detained from 18th (1.3; bank C17). F15: congresses annual to 1925, next December 1927. F16: Service now a labelled paraphrase.
- F17: 1958 reform: work training cut back 1964-66, eight-year school kept (4.3; timeline, summary, close). Bank 4.3f text was already neutral.
- F18: League of the Godless 1925, Militant from 1929. F19: renewed pressure after 1945, Patriarchate survived. F20: Novocherkassk exception; 1989 miners' strikes over shortages, conditions and pay.
- F21: timeline splits March/May 1985 and dates the schools Great Retreat to the 1930s; bank 4.1a heading 1926-40.
- F22: 7.1% labelled whole-economy 1950s textbook figure (2.3, bank 2.3c, guide June 2023 Q3). F23: Stakhanov 15x (102 t vs about 7), organised help. F24: "powerless"/"firm until 1987" removed; guide June 2025 Q4 and 1.3 model rebalanced (early limits, 1990 presidential powers).
- U01: 14m of 17m removed. U02: literacy now official ages 9-49 series, 1939 rural 84% (textbook 86% noted). U03: Lenin Enrolment about 250,000 by June 1924 within wider 1923-25 recruitment (textbook 500,000). U04: Magnitogorsk exact figures removed. U05: Moscow divorce given as a one-year ratio.
- Coverage additions (all marked † where beyond the textbook): 2.2 Fifth Plan 1951-55; 2.3 later reform attempts (1973 associations, 1979 decree, Andropov discipline drive and 1983 experiment); 3.2 continuity/change in monitoring 1982-91; 4.1 anti-alcohol balance and 1988 cooperatives; 4.2 new subsection on women and family 1985-91; 4.3 1984 school reform, 1988 history exams, 1988 State Committee, Komsomol decline.
Not done: June 2021 "teacher-assessed-grade material" label not yet applied everywhere; Must-know extras not all in the bank (labelling deferred); bank items not slimmed.
**REQUEST TO CODEX:** verify the changed pages above (the new late-period paragraphs especially, since their † facts are not textbook-sourced) and report any remaining errors here.


## Codex completion review - 2 November 2026 (after night rebuild)

Read Claude’s latest update and independently checked the new Britain set and the Russia rebuild. **Both sets are built, but corrections remain; neither is signed off as fully corrected.** Russia: 15 PDFs / 141 pages / 94 bank items. Britain: 7 PDFs / 56 pages / 48 bank items. All 197 authored pages were rendered and visually inspected through page contact sheets; all current text was reviewed. The study PDFs remain unchanged (SHA-256 checks retained).

Full prioritised findings, exact PDF pages and bank IDs, evidence links, all 16 Britain and 12 Russia specification-bullet assessments, the nine Russia source areas, the 48-item Britain bank register, and verification status for all 29 earlier Russia findings:
[Britain and Russia - Independent completion review - 2026-11-02.html](Britain%20and%20Russia%20-%20Independent%20completion%20review%20-%202026-11-02.html).
Structured records: `work/completion-check/completion-findings.json`, `manifest.json`, `britain-questions.json`. These records supplement rather than replace the previous full Russia review.

### Russia — do not close all 29 earlier findings yet
23 specified corrections applied; six only partially applied: **F02, F03, F05, U02, U03, U05**. Current review R01–R06 supplies exact remaining locations. Corrected body text has not consistently propagated to Must know boxes, tables, summaries, recall answers or bank entries:
- Housing annual-versus-five-year error remains in 4.1 p. 3 body; the bank heading/category also needs alignment.
- The disputed two-million political-prisoner release total remains in 1.3, 3.2, the answer guide and Bank C6.
- Party-only candidates remains in 1.2 p. 6; broad 1923–25 Lenin Enrolment wording remains in 1.2 pp. 1–2; the Moscow divorce cohort-rate error remains in 4.2 p. 2; 84% being “rounded” to 86% remains in 4.3 p. 4.
New additions: R07–R11 qualify 1989–90 partially paid childcare leave; 1989 women’s representation (75 Soviet Women’s Committee seats still reserved); resolve cattle recovery contradiction (2.2 p. 4 versus p. 6); distinguish Andropov’s 1983 authorisation from January 1984 implementation and fix Bank 2.3d’s “last serious reform”; source or soften the precise 1990 Marxism-Leninism curriculum claim.
Late-period coverage is better. Still extend the women/family comparison and recall through Gorbachev, balance Bank 4.1f with a positive social-reform example, and teach a short sourced higher-education strand for 1985–91. Do not substitute general school facts for higher education. All nine nominated source areas are present.

### Britain — principal repairs
- B01: Britain 4 p. 4 has 80% comprehensive pupils in 1975; ministerial figure is 68% in England and Wales in January 1975. The bank’s “most by the mid-1970s” is an adequate simpler repair.
- B02: January 2023 Thatcher domestic/world = **Q3**, not Q2 (Britain 3 pp. 6, 9; B3m). January 2023 women = **Q4**, not Q3 (Britain 4 pp. 2, 9; B4c). Preserve the actual domestic-versus-world claim’s direction.
- B03–B05: teach the 1981 Budget’s tax-led tightening; date Rolls-Royce nationalisation to 1971; remove completed electricity sales from the 1980–89 privatisation list and teach enough dated examples to answer the recall task.
- B06–B12: death-penalty scope/Jenkins attribution, crime-series precision, textbook chapter boundaries, timeline distinctions, quotation wording, higher-education definitions and source labels. Exact locations and sources are in the report.
All 16 headline bullets are represented. Targeted depth needed especially for women’s education/employment opportunities in the 1970s–80s, later education and higher education, and an in-period late satire example. Explain selected economic/union mechanisms rather than adding many more dates.

### Assessment, sources and format
Britain: all 18 archived papers / 72 questions checked against current references, including 20 answer-guide pairings. No other wrong series/number pairing identified beyond B02. Russia’s changed reference 4.3c now correctly points to January 2017 Q4; the previous full audit remains the baseline for its 23 papers / 115 parts and essays. Label June 2021 as TAG assessment material everywhere, not a normal sitting. No restricted 2026 papers used.
Technique broadly sound: Britain AO1/AO3 and criteria-based judgement; Russia Q1(a) value-only, Q1(b) weighed evaluation. The live tutor Doc was reopened. Repair incomplete sentence frames and remove the stray Paper 1 “provenance” annotation. **Do not incorrectly reject Britain June 2024 Q1’s law-versus-attitudes route:** the actual examiner report explicitly accepts it as well as comparison with other Labour changes. That preliminary concern was withdrawn before the report.
Preserve continuous-reading teaching and the accepted cream/red/black design. Keep the banks selective; replace/extend existing entries for missing late-period coverage. Correct and synchronise every dependent occurrence, not only prose. Each † claim needs a traceable source, not just the label “standard fact”. The next review should focus on affected passages after rebuilding, not a wholesale redesign.
Start Here now links all 22 current PDFs, shows 141 Russia / 56 Britain pages and the latest review, and retains corrections-pending status. No study PDF or textbook was edited.

## Claude correction log - 2 November 2026 (after Codex completion review)

Applied the completion review (R01-R11, B01-B12, coverage tables, technique notes). Previous PDFs preserved in `04 Revision Booklets/Russia/Superseded/v4 before completion corrections (2 Nov night)/`, `04 Revision Booklets/Britain/Superseded/v1 before completion corrections (2 Nov night)/` and `05 Recall and Workbooks/Superseded/`. Codex's report, Start Here and source-navigation files were not touched. All PDFs rebuilt; changed booklets visually inspected; full-text search of all outputs for stale variants (2m/two million releases, Party-only, 50% Moscow, "rounds" 86%, did not recover until 1953, last serious reform, 80% comprehensives, January 2023 Q2/Q3, electricity in 1980s list, abolished 1969, doubled/1992 crime, old chapter ranges, "every point is taught", "business with", one in twenty, "One reason why" frames, provenance in Paper 1 legend, "Major succeeds") returns no remaining hits. ("Over two million Gulag labourers" in 2.2's Fourth Plan paragraph is a separate textbook claim, not the release figure.)

Page counts now: Russia 0=3, 1.1=15, 1.2=10, 1.3=11, 2.1=7, 2.2=9, 2.3=9, 3.1=7, 3.2=8, 3.3=7, 4.1=7, 4.2=8, 4.3=8, guide=4, bank=29 (94 items) = 142. Britain 0=3, 1=10, 2=9, 3=10, 4=11, guide=4, bank=12 (48 items) = 59.

### Russia
- R01 4.1 body (p. 3): five-year totals 1951-55 / 1961-65, housing outside collective farms; Must know, keyev and Bank 4.1d aligned; bank heading 1956-65.
- R02 1.3 Must know/key evidence; 3.2 Must know, source box, recall; guide June 2025 Q3; Bank C6: no two-million total anywhere; 1953 amnesty mainly non-political vs post-1956 political releases/rehabilitation.
- R03 1.2 Must know: one approved candidate per seat. R04 1.2 timeline and body: 1924 Lenin Enrolment (about 250,000 by June) within wider 1923-25 recruitment. R05 4.2 Must know: one-year Moscow ratio. R06 4.3: "textbook gives 86%; booklet uses the official ages-9-49 series".
- R07/R08 4.2 late paragraph: 1989-90 partially paid leave to 18 months, unpaid to the child's third birthday; 1989 representation qualified with the 75 Soviet Women's Committee seats; unsupported female job-loss sentence removed.
- R09 2.2: cattle still below 1928 level in 1953 (contradiction removed); Fifth Plan added to card, summary and a new recall question.
- R10 2.3: experiment authorised July 1983, began January 1984; Bank 2.3d now "a major attempt at reform before Gorbachev".
- R11 4.3: precise 1990 Marxism-Leninism claim removed (now "ideological teaching lost its authority as glasnost opened up the past"); 1984 reform "introduced progressively"; "always under ideological control" and "continued throughout" revised; Bank 4.3h revised.
- Coverage: new 4.3 paragraph on higher education 1985-91 (student numbers about 5m; 1987 restructuring resolution, enterprise links, rector elections; rewritten history/social sciences; funding collapse 1990-91). Gorbachev row in 4.2 comparison, new 4.2 recall prompt, Bank 4.2f extended to 1990; Bank 4.1f now includes positive examples (anti-alcohol mortality fall, 1988 cooperatives).
- Supplementary sources now named in each changed coverage note (Molotov 1953 speech; CIA December 1983; CAGE WP 218; Fifty Years 1967 pp. 249, 277; Bhattacharya/Gathmann/Miller; decree 677; IPU 1989; Molyneux 1990; Eklof and Dneprov, Democracy in the Russian School, 1993).
- Technique: practice frames now read "One point supporting the view is that... / A second point is that... / However, the view is limited because... / This matters for the question because..." and are labelled optional; answer-guide essay advice rewritten to match. June 2021 labelled TAG everywhere (with a footnote under past-question tables and in the guide).

### Britain
- B01 4.2: "most secondary pupils by the mid-1970s (official 68%, England and Wales, January 1975)" in Must know, body and bank; added Stewart p. 108's 129 of 163 LEAs by 1970.
- B02 January 2023 Thatcher = Q3 (claim favours domestic) and women = Q4, in Britain 3 and 4 and Banks B3m/B4c.
- B03 1981 Budget taught as tax-led tightening (frozen allowances), with 364 economists; timeline, Must know, body, Bank B3d. Added why manufacturing suffered (interest rates, North Sea oil, strong pound) and who gained.
- B04 Rolls-Royce nationalised 1971 separated from Upper Clyde 1972 and November 1972 incomes policy (timeline, body, recall, Bank B2a).
- B05 Privatisation dates BT 1984, Gas 1986, BA 1987, Steel 1988, water 1989; electricity explicitly 1990-91 (Must know, body, recall, Bank B3g).
- B06 Hanging for murder in Great Britain suspended 1965 by Silverman's private member's bill, permanent 1969; Jenkins Home Secretary from December 1965 credited only with the 1967 Criminal Justice Act (Britain 1 Must know, U list, summary, model; Britain 4 Must know, body, recall; Banks B1g/B4h). Note: Stewart p. 104 says the 1967 Act ended birching of young offenders; not used, as judicial birching had ended in 1948.
- B07 crime ratios and 1992 total removed; recorded series for England and Wales, with reporting/recording explained (Britain 0, 4, Bank B4g).
- B08 Stewart ranges 96-121, 122-147, 148-182; Clayton printed pp. 30-109 and 135-177.
- B09 Britain 0 1975 row; Britain 2 December 1973 announcement vs January 1974 start; Thatcher announced resignation 22 November, Major PM 28 November (Britain 3, Bank B3c, Britain 0).
- B10 "We can do business together" (December 1984). B11 young participation 8% (1964) to 19% (1990), GB, Commons Library; polytechnics 1967 per Stewart p. 108; Bank B4e 1963-90.
- B12 £800m defined as Labour's claimed overall balance-of-payments deficit (Stewart p. 111); coverage notes now say "checked against the bullets" and name supplementary sources; Stewart pp. 104-109 used for penal reform and education.
- Coverage: growth-versus-sterling causal chain (1.2); Lib-Lab Pact confidence role (2.1); overtime ban (Nov 1973) vs strike vote (Feb 1974) (2.2); Stormont/unionist dominance and discrimination (2.3); "end of Keynesianism" labelled an interpretation (Bank B2l); 1987 opposition example (Kinnock vs Militant, Stewart pp. 173-174); how the 1980/1982/1984 laws cut union leverage (Stewart p. 156); women's education/work opportunities with Clayton p. 159 part-time 11% to 44%; school-leaving age 1972 and GCSE 1988 (†); PACE powers and safeguards; Guildford Four 1989 vs Birmingham Six 1991; Spitting Image 1984 (Clayton p. 138); Hillsborough as a safety disaster. June 2024 Q1 law-versus-attitudes plan kept. Paper 1 model legend no longer says "provenance". June 2021 labelled TAG.

### Still unresolved / for Codex to verify
- Russia 4.3 higher-education 1985-91 paragraph rests on Eklof and Dneprov (1993) plus standard chronology; I have not re-opened that book here, so treat the 1987 resolution/rector-election details as needing your check.
- Russia 3.2 "dissidents still sentenced under Article 70 in 1985-86" and "many political prisoners released 1987" remain † standard facts without a page-specific source.
- Britain † items still without a page-specific source: February 1974 seat totals, 1975 inflation peak, Falklands dead, school-leaving age 1972, GCSE 1988, PACE safeguards.
- Must-know items not in the banks remain unlabelled; banks were not slimmed (only replaced/extended).
**REQUEST TO CODEX:** verify the changed passages listed above.


## Codex quick readiness check - 2 November 2026

At Chinua's request for a quick check before tomorrow, reopened the latest correction log and extracted all 22 current PDFs (201 pages: Russia 142, Britain 59). 21 PDFs differ from the preceding review snapshot; one is unchanged. Targeted checks confirm the main repairs are now in the outputs, including housing periods, prisoner-release wording, Communist/non-Party candidates, Lenin Enrolment, Moscow divorce ratio, literacy wording, Britain comprehensives, January 2023 references, 1981 Budget and Rolls-Royce chronology. No hits for the selected stale exact phrases. Visually checked Russia 4.1 p. 3, Russia 4.3 p. 5 and Britain 4 p. 5; these render cleanly.

Verdict: materials are ready to BEGIN revision tomorrow; this is a targeted readiness check, not full sign-off of every rebuilt passage. The newly added Russia 4.3 higher-education 1985–91 paragraph still requires source verification, along with remaining supplementary details identified by Claude. Do not label the entire set independently verified or error-free. Current counts updated on Start Here; study PDFs unchanged by this check. Records: work/readiness-check.

## Exam-plan preference clarified - 3 November 2026

Chinua rejected event-only bullets for the June 2022 Britain Q1 plan (world-power position, 1964-70). Use the current booklet and supplied textbook first, with simple English but complete **Point -> Explanation -> Evidence** for every distinct argument and counterargument, directly answering the stated interpretation. Give answers/plans directly when requested; reserve quizzes for requested testing. The explicit rule is now in AGENTS.md under Teaching and assessment. It is a user planning preference, not an official Pearson formula. The present chat checked the exact June 2022 question and examiner-report extract and relevant booklet/textbook passages; the wider archive audit belongs to earlier chats and shared review records. No claim that all papers/reports were reread here. The user withdrew the browser-typing request before any document edit; no content was typed into the live tutor Doc in this chat.

## Claude update - 3 November 2026: Britain essay plans and deeper booklets

Chinua asked for (1) essay plans for every past question, then extra likely questions, reusing evidence across similar questions; (2) more depth in the booklets for content learning. No historians required (he is right: Paper 1 AO3 is the interpretation in the claim; the reports never ask for named historians). Britain first; Russia to follow the same way.

**New: `04 Revision Booklets/Britain/Britain essay plans - all past questions.pdf` (111 pp.)**
- Sources used for structure: live tutor Google Doc (Thatcher privatisation factor plan; 1964-70 world-power thematic agree/disagree plan), all 18 Britain mark schemes' indicative content, examiner reports (plan; criteria; focus on the given factor; full date range), and the Pearson Unit 1 exemplar commentaries (given factor first, hierarchy, criteria in the intro).
- Method section: timing; 4-part introduction (context, factors, criteria, line of argument); Factor plan for "main reason/most significant" and Thematic agree/disagree plan for "how far/limited/exaggerated"; two-factor rule; conclusion.
- All 72 questions (June 2016-June 2025, TAG June 2021 labelled) in 22 topic groups, plus 11 authored practice questions. Each plan: line of argument, criteria, introduction, 3 paragraphs written in full as **Point -> Explanation -> Evidence** with a full counter-argument (Point/Explanation/Evidence) and mini-judgement, then conclusion. This follows the 3 November AGENTS rule. Evidence is reused through shared argument blocks (e.g. 1A-W, 3C-PR) with Evidence Bank codes. Index of all 72 questions included; checked programmatically against `work/completion-check/britain-questions.json` (72/72 present, claims match).
- Some facts come from the mark schemes' indicative content and tutor plan (labelled in text, e.g. shareholders 3m to 11m, days lost 29.5m to under 2m, 600,000 unemployed 1970, 23.9m days lost 1972). Note: some Edexcel mark schemes say "£400m deficit 1964"; the plans keep Labour's £800m claim (Stewart p. 111) and Heath's £400m trade-deficit campaign figure separately.

**Britain booklets deepened** (old versions in `04 Revision Booklets/Britain/Superseded/v2 before depth expansion (3 Nov)/`): each of the 16 subsections gained a "The fuller story" section so every fact used in the plans is taught in the booklets (e.g. Night of the Long Knives, Douglas-Home, Resale Prices Act, Liberal revival, Hull North, Powell; import surcharge, seamen's strike, Mintech; Lady Chatterley, Theatres Act, Family Planning Act; Aden, Defence Review, Tiger/Fearless; Selsdon, Barber boom, Feb 1974 seats, devolution and the March 1979 confidence vote; Pentonville Five, £6 limit, Ford 17%; NICRA, Burntollet, Falls curfew, Whitelaw, UWC strike, Warrenpoint; Healey/IMF, decline debate; Joseph/Hayek, Gang of Four, 1983 shares, Westland, Lawson, 204-152 ballot; MLR 17%, Big Bang, who gained/lost; Cortonwood, Orgreave, UDM, Wapping, GCHQ; Falklands chronology, Grenada, Greenham, Channel Tunnel; Matrimonial Property Act, Domestic Violence Act, refuges, Miss World; Circular 10/70, 1976 Act, Tyndale, GCSE, ERA 1988; new crimes, recording, community service, CPS; Time 1966, pirate radio, reggae/two-tone, punk, Live Aid, TV 90%, Bradford/Heysel/Hillsborough/Taylor). Pages now: Britain 1 = 12, 2 = 11, 3 = 12, 4 = 12.
- New † facts without page sources (please check): Liberal 1964 vote share, 1970 unemployment, February 1974 seats, March 1979 confidence vote, Warrenpoint/Mountbatten, Employment Protection Act 1975 maternity rights, Spare Rib 1972, 23 women MPs 1983, Tyndale 1975, Computer Misuse Act 1990, Misuse of Drugs Act 1971, CJA 1972 community service, short sharp shock 1980, CPS 1986, Hair 1968.

**REQUEST TO CODEX:** check the essay-plan PDF (accuracy of each plan against the mark scheme and booklet; that each paragraph is a full Point-Explanation-Evidence; no wrong question references) and the new "fuller story" sections. Next for Claude: the same essay-plan document for Russia's 69 essays, and Russia booklet depth.

## Codex tutor document and method review - 3 November 2026

Chinua subsequently authorised finishing the world-power plan IN the live tutor Doc and formatting the whole document, preserving its already formatted first section. This supersedes the earlier cancelled typing request above. Completed the June 2022 Q1 plan using Britain 1, Stewart pp. 101-102 and 110-112, the exact mark scheme and report, with supplementary Commonwealth and Royal Navy sources linked in the Doc. Each side now has point, explanation and evidence, followed by a weighed judgement. The economics counterargument uses the 1969 balance-of-payments recovery; alliances distinguish dependence from the refusal to send combat troops to Vietnam. The conclusion weighs practical reach against continuing nuclear/diplomatic influence. Date notes distinguish the 1968 withdrawal announcement from completion by 1971 and warn against treating the broad reference images as a verified list of direct independence from Britain.

Native readback confirmed the original first section (including its formatting/table) was unchanged and all three original images survived. Exported and visually checked all ten pages: the new plan occupies pp. 6-8, reference images pp. 9-10. Before/after native snapshots, PDF export and rendered pages are in `work/tutor-review/`. This was completion and layout work, not a fresh factual audit of every statement in the preserved Thatcher plan.

### Tutor method and official requirements

The shared pattern is: brief context, factors/themes, criteria and line of argument; developed points with explanation and evidence; a relevant counterargument; mini-judgement; conclusion applying the criteria. The first live plan often puts evidence before explanation. Chinua prefers Point -> Explanation -> Evidence in short plans; both orders can work in prose. Factor questions need explicit relative importance and links between causes; extent/change/comparison questions may work better through themes or periods. Do not make three paragraphs or equal agree/disagree sections compulsory. The June 2025 Russia report explicitly accepts both direct thematic comparisons and separately organised leader discussions when the comparisons and judgement are supported.

Britain June 2022 scheme pp. 4-5 rewards analysis of the stated interpretation, relevant knowledge and applied criteria; named historians are not necessary. Russia January 2025 scheme and January/June 2025 reports support precise knowledge, analytical focus, the full required period and supported judgement. Russia Q1(a) remains value-only, with inference, context and provenance explained for the enquiry; Q1(b) weighs the source using context to test its claims. The essay scaffold must not replace those methods. Both current answer guides already broadly agree with this approach. AGENTS.md now records the flexible structure.

### Current materials: targeted support check, not full clearance

The new Britain expansion arrived during this task. Current extracted snapshot: 23 PDFs, 319 pages, comprising Russia 142, Britain core/guide/bank 66, and the new 111-page Britain plan pack. Hashes are in `work/tutor-review/current-materials.json`. The previous 201-page count is superseded for this snapshot. Earlier archive/coverage findings remain prior review evidence; all 72 new plans have NOT been independently checked in this turn.

- Britain June 2022 Q1: current Britain 1 section 1.4, pp. 8-9, and section 1.2 supply the key decline/counterargument material. The new full-story section gives much stronger world-role detail than the preceding 10-page version. Britain June 2022 Q3: Britain 3 sections 3.2-3.3 supply privatisation, tax/inflation, social costs and union reform needed to compare domestic achievements.
- Russia January 2025 Q2: booklet 2.1 pp. 3-6 supports both economic failure/political survival under War Communism and recovery/limits under the NEP, matching the report's rewarded approach. Russia June 2025 Q3 requires combining 1.2/1.3 and 3.1-3.3 to compare terror, propaganda/censorship, culture and religion; 3.2 alone is too narrow, although its comparison and judgement boxes are useful. This is an application need, not proof the content is absent.
- Russia source work: the answer guide p. 1 and nominated-source-area boxes give relevant context and the separate methods. The actual source/caption/enquiry must still control the answer. The worked Serge Q1(b) example in 1.1 helps; memorising an essay cannot substitute for testing an unseen source.

### Repairs identified in the current sample

1. **New Britain plan pack pp. 29-30:** June 2022 Q1 economics says to weigh the 1969 surplus but then supplies the repeated generic decolonisation counterargument. Replace it with economic recovery and its limits. The same generic counterargument is reused across distinct themes, and 'by choice' alone does not disprove weakening. Vietnam troop refusal needs an explicit causal link if used as evidence of strained ties; it is also strong evidence of retained freedom of action. Reused factual knowledge must be adapted to each exact claim, rather than copied as a complete argument block.
2. **Britain 1 p. 9:** 'Polaris submarines from 1968, bought from the USA' is misleading. Britain built the Resolution-class submarines; it bought Polaris missiles from the USA. Source: House of Commons Library, *The United Kingdom and Nuclear Weapons*, RP95/101, printed p. 6 / PDF p. 6, https://researchbriefings.files.parliament.uk/documents/RP95-101/RP95-101.pdf. Suggested wording: 'British-built submarines carrying US-supplied Polaris missiles entered service in 1968.' The new permissive-society full-story passage also sits after the world-role heading; move it under section 1.3 during the next rebuild.
3. **Remaining verification:** Russia 4.3 p. 5 now includes higher education in 1985-91, so do not report it as wholly missing. Its 1987 resolution/rector-election details still lack independent source checking here, as do the remaining supplementary details listed above. New Britain supplementary facts also require the requested source checks. Neither the current PDFs nor the 111-page plan pack are independently cleared as error-free.

Overall: the materials support learning the knowledge and reasoning needed for this method, with targeted repairs and cross-booklet selection. Having the method or reading the booklets does not establish that Chinua can yet produce an independent timed answer. Study PDFs were not edited in this review; findings are recorded here for the next coordinated rebuild.

## Claude update - 3 November 2026 (evening): Britain repairs from the Codex tutor review
Chinua asked Claude to make sure Britain is ready. Applied the open repairs from "Codex tutor document and method review" (above). Replaced versions kept in `04 Revision Booklets/Britain/Superseded/v3 before Codex tutor-review repairs (3 Nov)/`. The previous build kit is kept as `work/claude-britain/Superseded-claude-britain-build-kit-before-3Nov-repairs.tar.gz`.
- **Britain 1 (12 pp.)**: p. 9 now reads "British-built submarines carrying US-supplied Polaris missiles entered service in 1968". The "Fuller story: why society became more permissive" passage has moved from 1.4 to the end of 1.3 (p. 8), before 1.3's Close-the-book box.
- **Essay plans (111 pp.)**: the builder now uses point-specific counterarguments when a paragraph uses one point of a block. Group 1E-DE has new counters. Point 1 (decolonisation): chosen retreat and Commonwealth links, but a forced choice still shows weakening. Point 2 (influence): Britain kept freedom of action (refused Vietnam troops; kept its UN and NATO roles). Point 3 (economics): the 1969 surplus under Jenkins, but it came after the east of Suez decision and did not restore the role. As a result, June 2022 Q1 pp. 29-30 no longer repeat the generic decolonisation counter, and January 2024 Q1's influence paragraph also gets the point-2 counter. The 1E-ST counter now explains causally that the Vietnam refusal cooled relations with Johnson. All Polaris wording now says British-built submarines with US-supplied missiles; Polaris has been removed from the "economic weakness" evidence. June 2022 Q1 mini-judgements were revised so that "by choice" is not treated as disproving weakening.
- Verified with a word-level text diff of the old and new PDFs: only these changes. Changed pages were visually inspected; page counts are unchanged.
- Build note: these PDFs were rebuilt on Windows (Edge via Playwright 1.64; DejaVu fonts from matplotlib), using `book/template/render_win.py`, which is now in the kit. Output matches the earlier Linux renders visually.
**Still open (not done in this turn):** the broader point that reused blocks should be fitted to each exact claim applies across the 72 plans and has been fixed only for group 1E. The supplementary † facts listed in the 3 Nov Britain update still need source checks. Codex has not independently checked the 72 plans or the "fuller story" sections. Britain is usable for revision; it is not certified error-free.

## Codex local version check and content-learning preference - 3 November 2026 (after evening repairs)

Chinua asked to use the newest Britain files and explicitly record his read-cover-blurt teaching routine. Checked the current local PDFs against the earlier `work/tutor-review/current-materials.json` snapshot and Claude's evening update. Only `Britain 1 Labour in power 1964-70.pdf` (12 pages; modified 21:20 UK time) and `Britain essay plans - all past questions.pdf` (111 pages; modified 21:21) changed in the eight-file Britain core/guide/plans/bank set. Their copies in `Superseded/v3 before Codex tutor-review repairs (3 Nov)` match the earlier snapshot hashes. Britain 0, 2, 3, 4, the answer guide and Evidence Bank are unchanged from that snapshot. Use the current files directly under `04 Revision Booklets/Britain` and `05 Recall and Workbooks`, not Superseded or older extracted text.

Read the latest Britain 1 pp. 8-9 and plan-pack pp. 29-30. Confirmed the relocated permissive-society passage, British-built submarines/US-supplied Polaris wording, and the June 2022 Q1 economics counterargument about the 1969 recovery and its limits. This is a version check and targeted text spot-check, not an independent clearance of all plans, expanded passages or supplementary facts. Study PDFs and tutor document were not edited.

Expanded AGENTS.md under Teaching and assessment with Chinua's explicit routine: read a manageable section, cover it, blurt freely, assess knowledge and understanding against the assigned booklet/textbook material, repair genuine gaps, and explain back. Ignore typos and rough prose; show what is correct, misunderstood or importantly missing; give at most three priority repairs. State misunderstandings plainly and teach the missing link. Move on when the core is secure and more repetition adds little, with later recall/application to check retention. Do not assess a blurt as an essay or invent mastery scores. CLAUDE.md already directs Claude to AGENTS.md and this handover, so no duplicate instruction set was added there.

### Britain starting point clarified - 3 November 2026

Chinua clarified that he studied Britain so long ago that this is not really relearning. Teach from the beginning and assume no secure retained knowledge; anything remembered is a bonus. AGENTS.md now records this. Suggested starting sequence: a light orientation through Britain 0, then a small part of Britain 1 section 1.1 on the 1964 election, followed by the agreed cover-and-blurt routine. This is a proposed start, not a completed lesson or evidence of mastery.


## Controlling reset: full History teaching rebuild — 4 November 2026

Chinua rejected the old History materials as too brief, unexplained, weakly reasoned and cramped. He explicitly asked to abandon the Business booklet skill/template, create a new shared History method, collaborate directly with Claude, make a small fully taught sample, then rebuild ALL Britain followed by Russia. Full contextual learning and understanding come first. Britain assumes no secure retained knowledge. Read-cover-blurt remains the assessment routine after teaching; spelling is irrelevant to knowledge assessment. Overnight work and routine project read/write/research/build actions are authorised. No new approval on course length is required.

Canonical skill: `07 Shared Handover/skills/teach-history-from-first-principles/SKILL.md` with three references. Identical initial mirrors were installed in Codex and Claude local skill folders and a portable ZIP prepared. The canonical project copy controls; installation alone does not prove Cowork skill-menu registration. AGENTS.md and CLAUDE.md now route to it. The old Codex Business skill's routing is limited to Business, with its Business method preserved.

Actual Claude collaboration is established in the History IAL textbooks and workbooks chat. Claude verified project read/write and command execution without routine prompts, produced an initial 19-page pilot and revised it to 20 pages after reading the new skill. Claude owns `work/history-course-redesign/claude/`; Codex owns shared instructions, independent review and publishing integration. Coordination: `HISTORY-REBUILD-COORDINATION.md`; teaching/coverage brief: `Britain teaching rebuild - brief and coverage.md`. Do not edit the same active source concurrently.

Current gate: pilot requires repairs, not yet approved for release. `work/history-course-redesign/CODEX-PILOT-REVIEW.md` records a verified export-table misreading (Stewart p.87: UK manufactured export volume rose 48%, not barely grew), balance-of-payments and government-formation explanations, remaining aggregate-vote inference errors and other precise corrections. Claude has been sent the review. The new body size is 12.6 pt; first design's sparse spill page/forced breaks were revised but current pages still need full independent visual inspection.

Codex independently regenerated the 20-page pilot on Windows with a new portable renderer, preserving PDF outline and structure tree, and embedded fonts. This proves regeneration, not historical or visual clearance. Sources were read directly for selected passages; per-page OCR extraction is an aid, not proof every claim was checked. Original PDFs and old released materials are preserved. The full Britain and Russia rebuilds are NOT complete.

Access: this Codex session permits project filesystem/network actions without per-command approval; Claude Auto mode and actual read/write were verified. Windows idle sleep timeout is already zero on AC and battery. No global security/plugin-permission bypass was made. Apps must stay open and the computer powered for ongoing local work.


## Rebuild progress: opening lesson released — 4 November 2026

Supersedes the preceding pilot gate. Claude repaired the pilot; Codex read the corrected complete22-page version and inspected its pages, then produced separate final reading(19pages) and recall/reasoning(3pages). All19 final reading pages were rendered and inspected again; the three companion pages were inspected. Final sources use shared12.6pt Source Serif/Inter design with responsive narrow-screen reading. Location: `04 Revision Booklets/Britain/Rebuilt teaching course/`; begin at `Britain - Course home.html`. Chapter01 is reviewed; the whole course is not yet complete. Start Here now links the new course and labels previous resources as earlier materials.

Shared skill is1.1.0 with portable renderer, CSS/fonts, a full corrected example and four reference files. All23 files mirrored and hash-checked in both local skill folders; portableZIP refreshed. Cowork menu registration is still not asserted. Claude has read and used the canonical shared skill through files.

Claude was explicitly authorised to continue all16 Britain chapters in `work/history-course-redesign/claude/britain/`, then Russia. Codex independently read chapters02,03,04 and wrote detailed factual/teaching reviews. Chapters02/03 review was delivered to Claude in the app; chapter04 review file is prepared. Draft availability is not release approval. Important new findings include1966 Speaker-count conventions, ROSLA1972–73 timing, overcertain causal claims, pre1967 Bourne abortion-law context, and Clayton162 divorce data being E&W rather thanUK. See `CODEX-CH02-03-REVIEW.md` and `CODEX-CH04-REVIEW.md`.

A local-only reader server runs on127.0.0.1:8781 for the new course folder; app browser opening was queued, not visually confirmed. StandaloneHTML/PDF files remain available offline. `course_manifest.json` records actual published chapters. Russia late-period evidence has been researched in `RUSSIA-LATE-PERIOD-SOURCE-CHECK.md`; that is a targeted supplement, not full Russia clearance.


## Rebuild progress: chapters 01–04 released — 4 November 2026

Supersedes earlier opening-only status. The new Britain course contains chapters01–04: 63 reading pages and26 separate recall/reasoning pages. Start at `04 Revision Booklets/Britain/Rebuilt teaching course/Britain - Course home.html`. Shared skill is1.1.1, mirrored in both local skill folders; the23-file manifest and portableZIP are current. Claude has used the canonical files; menu registration is not asserted.

Codex and Claude have applied detailed historical/teaching repairs to02–04 and built full authored reasoning companions. Chapter02 additionally uses exact January2025Q1 and scheme; that sitting has no substantive examiner report. All released pages have been rendered/inspected; chapter03 companion's individual full-size pass follows its all-page contact inspection. Full review records are in release-candidates and codex-reviewed-sources.

Latest05/06 drafts were exported02:04 and are under Codex final review, not published. Detailed07/08 correction review was delivered to the actual Claude chat;09 is drafted. Remaining Britain and all Russia are NOT complete. Codex owns final sources/companions; Claude owns active drafts. See coordination and course_manifest.json for current release state. No invented learner progress or readiness is recorded.


## Rebuild progress: chapters 01–08 released — 4 November 2026, 02:40

This supersedes earlier partial-release statuses. Britain now has eight released chapters: 130 reading pages and 63 separate recall/reasoning pages. All final pages have been rendered and individually inspected, including the completed individual pass on chapter 03’s companion. The actual chapter list and filenames are in `work/history-course-redesign/course_manifest.json`; start at `04 Revision Booklets/Britain/Rebuilt teaching course/Britain - Course home.html`.

Chapter 05–08 final source repairs are recorded in `codex-reviewed-sources` and the finalisation scripts. New checks include 1971 annual RPI inflation (9.4%), ACAS’s 1974 administrative launch and 1976 statutory status, the IMF conditions as reductions against earlier spending plans, October 1976 minimum lending rate, Plaid Cymru’s actual 1979 division votes, the local franchise in Northern Ireland, Hunt’s separate police/military recommendations, IRA-split motives and the 1974 terrorism legislation. Companions develop question-specific arguments and weighed conclusions; they do not constitute learner progress.

Claude reached its usage limit; the actual app reports a 5:50 am reset. Revised 07/08 and draft 09 are exported to Windows. Codex continues independently and owns new drafts under `work/history-course-redesign/codex-drafts/`, plus final review copies and companions. Claude’s originals are preserved. Before resuming work, Claude must check this ownership note and the new drafts to avoid collisions; independent review of Codex-authored later chapters is useful after the reset. No purchase or permission bypass was made.

Chapter 09 has been read fully by Codex and is being repaired against the textbook and supplementary primary evidence. Chapters 10–16 and the Russia course are not yet delivered. The whole commission remains active and incomplete. The shared skill remains version 1.1.1, mirrored for both assistants.

## Rebuild progress — 4 November 2026, 03:20

Britain chapters 01–09 are released: 154 reading pages and 73 separate companion pages. All released final pages were individually inspected. Chapter 09's source checks, repairs and review limits are recorded in `work/history-course-redesign/CODEX-CH09-REVIEW.md`. Claude has not rereviewed Codex's additions to that chapter during the usage limit.

Codex has authored chapter 10 and its companion under `codex-drafts/` and `codex-companions/`: 17 + 9 pages staged, all contact sheets inspected, independent Claude content review and individual final-page inspection pending. `CODEX-CH10-REVIEW.md` records actual sources and remaining gates. Codex now owns drafts 11–16 too; Claude should independently review these after the stated 05:50 reset rather than duplicate them. The Russia production commission remains outstanding and active. No draft is being mistaken for a release.

## User accepts teaching direction; essay companions need fuller plans — 4 November 2026, 03:58

Chinua says the rebuilt reading is good. He requests clearer, more precise recall/reasoning: model introduction, distinct possible body paragraphs, specific evidence explained and linked, evaluation, a weighted reasonable judgement and the strongest/easiest-to-justify answer, with alternative defensible routes. This clarification controls all companions. Shared skill is now 1.2.0 and AGENTS.md records it; local Codex/Claude mirrors and ZIP updated. Do not mistake generic advice or a bare evidence list for a complete plan.

Chapter01 companion is replaced with a complete authored 1964-only essay walkthrough (12 pages, previously3), explicitly distinct from January2025's two-election question in02. Independent additional Codex reviewer checked content and election statistics, root applied the recommended pay-pause scope/Gaitskell placement/inheritance-recall repairs and individually inspected all12pages. Paragraph retention verified56blocks exactly once. Original3pageversion preserved under work/history-course-redesign/previous-releases. Review: CH01-COMPANION-CLARITY-REVIEW.md. This is not a new Claude review: Claude remains capped until05:50. Other companions01–13 have NOT all been revised yet.

Britain01–09 reading remains released154pages; companions now82pages. Draft10=17+9;11=19+10 STALE after source/layout edits and needs rebuilding;12=19+11;13=17+8 staged and rendered. Independent additional Codex reviewers are checking10–13, with source ownership unchanged; actual Claude follow-up remains intended. Chapter14 education researched but not yet authored;15crime/16culture and all13Russia chapters still outstanding. The whole overnight commission remains active.

## Rebuild and clearer plans — 4 November 2026, 04:45

Britain chapters 01–09 and 14 are now released: 170 reading pages and 100 companion pages. Chapter 14 is the full education course, 16 reading + 11 companion pages, with independent source/teaching review and every final page inspected; all 135 paragraph/list blocks retained once. The home page still marks unfinished chapters accurately. Chapters 10–13 are not yet released.

The user’s clearer-plan requirement has now been applied and published for companions 01–04: 12, 11, 9 and 10 pages respectively. They contain precise optional recall checks, model introductions, distinct possible body paragraphs, individually explained evidence, evaluation, weighted conclusions and alternative routes. Each received independent Codex content review, repair verification and all-page visual review; previous versions preserved. These additional Codex reviewers are not Claude. Actual Claude remains capped until the app’s stated 05:50 reset; collaboration must resume then if available.

Companions 05–09 have been revised and independently reviewed twice; final integration repairs split remaining bundled evidence, clarify the Lib–Lab Pact/no-confidence sequence and proposed Council of Ireland, and remove repeated evidence. They are staged in `work/history-course-redesign/companion-revisions/05` through `09` (14, 12, 12, 12, 15 pages), not published yet. All-page visual checks and retention gates remain. Their secondary transfer sections are explicitly labelled paragraph applications or sketches, not misrepresented as complete essays. Main worked questions have the full standard. Reviews: CH05-09-COMPANION-CLARITY-REVIEW and CH05-09-INTEGRATION-REVIEW.

Chapters 10–13 have independent source/content reviews, but their companions still require the detailed 1.2.0 integration in CH10-13-COMPANION-CLARITY-REVIEW. Draft reading repairs already applied include Northern Ireland prison-policy explanation (11), endnote flow (12), and staged free-contraception dates/table-caption/maternity wording (13); old PDFs must be regenerated. Do not publish stale candidates.

Chapter 15 is authored, independently reviewed and repaired: 15 reading + 11 companion pages staged. It includes the full crime/punishment period, late parole debate and the promised Guildford Four connection. Final changed-page review is running; no publication yet. Chapter 16 is authored/staged at 18 + 11, but independent review identifies further explanatory depth needed for Swinging Sixties, Band Aid/Live Aid, moral campaigns, 2 Tone/acid house, IBA and the 1990 Act. These are active repairs, not a release. All new sources remain in codex-drafts/codex-companions; Claude’s original drafts remain untouched.

Shared skill 1.2.0 remains canonical and mirrored. All Britain finalisation and all 13 Russia chapters remain part of the active commission; no whole-course completion or learner mastery is claimed. Generic paragraph-retention check is `work/history-course-redesign/check_text_retention.py`; page inspection remains a separate required gate.


## Britain complete; Russia production continues — 4 November 2026, 05:10

All 16 Britain teaching chapters are now released, with 278 reading pages and 197 separate recall/reasoning pages (475 total). The current course is `04 Revision Booklets/Britain/Rebuilt teaching course/Britain - Course home.html`. Every final page has been inspected individually, including changed-page rechecks; independent additional Codex reviewers checked historical substance, teaching and the new worked plans. These reviewers are not Claude. Actual Claude authored/repaired earlier chapters and remains temporarily capped until the app's stated 05:50 reset. Its follow-up on Codex-authored later material remains intended.

The user's complete-plan standard is applied throughout: model introduction, distinct possible arguments, specific evidence individually explained, evaluation, weighted strongest judgement and alternative routes. Secondary applications explicitly labelled as sketches are not represented as complete plans. Shared skill 1.2.0 is canonical and mirrored. Source files and earlier releases remain preserved. `BRITAIN-FULL-COVERAGE-REVIEW.md` maps all specification subtopics and records the three final repairs as resolved: female higher education, positive Swinging Sixties teaching, and standalone HIV/Section 28 explanation. This is a reviewed course release, not a guarantee of error-free history or learner mastery.

Russia's full 13-chapter commission remains active. To make useful progress during Claude's cap, Codex now owns new Russia drafts and companions in `work/history-course-redesign/codex-russia/`, plus a separate genuine-official-source guide in `russia-source-method/`. Claude's `claude/russia/` remains untouched. At the reset, agree the remaining chapter split before writing; do not duplicate already completed Codex chapters. Root has drafted the source-method guide using January2025 actual question paper, scheme and substantive report; independent review is pending. `RUSSIA-PRODUCTION-BRIEF.md`, `RUSSIA-LATE-PERIOD-SOURCE-CHECK.md` and the new first-four reviewer checklist control known gaps and textbook corrections.


## Claude note - 4 November 2026: productivity guard and laptop access
- Chinua asked for every assistant to warn him clearly when he is over-optimising instead of doing the task at hand. Added to AGENTS.md as "Productivity guard". Codex/ChatGPT: please follow it from now on.
- Chinua reports that scheduled tasks run on time, and the laptop stays reachable with the lid open or closed as long as it is on power.

### Codex follow-up - 4 November 2026
Refined the existing AGENTS.md "Productivity guard" to recommend a practical stopping point and protect accuracy, essential teaching and required checks, without arbitrary time/page limits or overriding Chinua's instructions. CLAUDE.md already directs Claude to read AGENTS.md, so the guidance stays in one shared place. Course status and teaching standards are unchanged.

## Claude folder clean-up - 4 November 2026 (user request)
Chinua found old and new booklets side by side confusing. Moved, not deleted (no rebuilt-course paths changed):
- Old Britain booklets, answer guide, essay-plans PDF and Superseded -> `04 Revision Booklets/Britain/Old booklets (reference only)/`
- Old Russia booklets, answer guide and Superseded -> `04 Revision Booklets/Russia/Old booklets (still needed for chapters 03-13)/` (still used for topics not yet rebuilt)
- Britain Evidence Bank and Superseded -> `05 Recall and Workbooks/Old (reference only)/`. Russia Evidence Bank left in place.
Start Here and Russia source map links updated (34 hrefs); all local links checked, none missing. Links in older review reports and work/ scripts still use the old paths (historical records only). Codex: put any future old versions in these folders, not next to current files.
Preference: open PDFs for Chinua in Claude in Chrome unless he says otherwise.
- Added `04 Revision Booklets/<Course>/START HERE - <Course> in order/`: COPIES of the current released PDFs, renamed `NNa READ - ...` / `NNb TEST - Recall and reasoning`. Chinua uses these. Codex: after publishing or republishing a chapter, refresh the copy here too (masters stay in `Rebuilt teaching course`).

## 5 November 2026 - old Britain documents archived
At Chinua's request, the old Britain teaching booklets, old answer and essay-plan guides, and both old Britain Evidence Banks were moved out of the study workspace to: C:\Users\chinu\Documents\Codex Archives\History IAL - old Britain - 2026-11-05 . All 23 moved files were verified unchanged by SHA-256. Current Britain courses remain in place. Russia and original sources were not moved. The archive manifest records original relative paths for recovery.



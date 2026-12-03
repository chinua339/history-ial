# Russia chapters 03–13: Claude production plan

Drafted by Claude, 5 November 2026. **Status: proposed, awaiting Chinua's go-ahead. No chapter 03–13 drafting has started.** This plan follows `RUSSIA-PRODUCTION-BRIEF.md`, `CODEX-TO-CLAUDE.md`, `07 Shared Handover/CURRENT-STATUS.md` and the History skill 1.2.0. Where they differ, they control.

## Starting point

- Released: Russia 01 (14 + 10 pages), 02 (13 + 10 pages), and the 15-page source-method guide.
- Prepared but not drafted: chapter 03 (`RUSSIA-CH03-PREPARATION.md`, with ten checked traps).
- Remaining: chapters 03–13, which is 11 chapters. Using 01–02 as the guide, expect about 13–16 reading pages and about 10 companion pages each, so roughly 150 reading pages and 110 companion pages. These are estimates, not page limits.
- Old booklets stay in `04 Revision Booklets/Russia/Old booklets (still needed for chapters 03-13)/` until each chapter is replaced.

## Ownership (to record in the coordination file before writing)

Claude owns new drafts `codex-russia/ch03…ch13-reading.html` / `-companion.html` (the stage script reads that folder). Codex's 01/02 sources and the source guide are not edited. If Codex is asked to work on Russia at the same time, split by chapter number and record the split first.

## Per-chapter pipeline (identical to the one used for 01–02)

1. **Scope.** Reread the exact Issue 6 bullet(s) on spec pp. 28–29 and list which dates this chapter must reach.
2. **Source map.** Read the textbook pages named in the brief (printed page + 2 = PDF page; OCR in `source-pages/russia/`, scans for tables). Check them against `RUSSIA-FIRST-FOUR-REVIEW-CHECKLIST.md`, `RUSSIA-LATE-PERIOD-SOURCE-CHECK.md` and the old full-check report. Record textbook errors and unverified figures. Leave out any figure that can't be checked.
3. **Reading.** Original continuous teaching in the 01/02 design: orientation, people and institutions introduced as they appear, chronology, mechanisms, consequences, limits, interpretations, and Must-know / Common-confusion boxes used sparingly.
4. **Companion.** Precise recall checks, then at least one complete essay-plan walkthrough (introduction; distinct paragraphs in Point → Explanation → Evidence; each piece of evidence explained and linked; evaluation; mini-judgements; weighted conclusion; strongest route and alternatives). Where the chapter covers a nominated source area, add a short source-context section that links to the value/weight guide rather than repeating it.
5. **Independent content review.** A separate Claude reviewer agent reads the draft against the source pages and preparation notes. It is recorded honestly as a *Claude subagent review*, not a Codex review and not Chinua's acceptance. Repairs are made and then checked.
6. **Stage and render.** Run `stage_russia_chapter.py N "<stem>"`, then `render_review_pages.py`, then `check_text_retention.py`.
7. **Every-page visual inspection.** Fix any clipping, orphans or overcrowding, then recheck the changed pages and everything after them.
8. **Publish.** Run `publish_russia_chapter.py N --review-note …`. This updates the manifest and rebuilds the course home. Then copy the chapter into `START HERE - Russia in order` (NNa READ / NNb TEST) and check the hashes match.
9. **Record.** Write a short `RUSSIA-CHNN-REVIEW.md` (sources read, corrections, uncertainties, file hashes). Update the handover checkpoint after each batch.

## Order and batches

The order is numeric because each chapter bridges into the next. ★ marks a nominated source area, which needs extra contextual depth.

| Batch | Chapter | Spec scope | Textbook (printed pp.) | Key traps already logged |
|---|---|---|---|---|
| **A: quality gate** | 03 Reform then stability 1953–85 ★ Khrushchev liberalisation | 1.3 | 31–35, 74–76 | All ten checks in CH03-PREPARATION: amnesty ≠ rehabilitation; KGB 1954; 1961 renewal quotas not "three-year limit"; three separate reforms; Novocherkassk; Brezhnev 1964/1966 titles; Chernenko and 1984 |
| A | 04 Reform and the end of the USSR 1985–91 ★ Yeltsin June 1991, August coup | 1.4 | 114–138 | Collapse neither planned nor inevitable; USSR vs RSFSR presidency; Article 6 |
| **B: economy** | 05 War Communism and NEP 1917–28 | 2.1 | 36–43 | Famine has several causes |
| B | 06 Stalin's economic transformation 1928–53 ★ collectivisation/kulaks | 2.2 | 43–52 | Targets vs output; procurement vs production; Fifth Plan bridge |
| B | 07 Economic reform and its limits 1953–91 ★ Brezhnev economy and Gorbachev reforms | 2.3 | 52–61, 117–121 | Don't skip the 1965–85 reforms (Kosygin, 1973 associations, Andropov) |
| **C: control and culture** | 08 Media, propaganda and religion | 3.1 | 62–69, 122–125 | Exact spec dates; glasnost links to 10 |
| C | 09 Police, terror and dissent 1917–91 | 3.2 | 70–79, 122–125, 134–138 | No invented Article 70 statistics; forced labour continued after 1953 |
| C | 10 Culture and expression 1917–91 ★ breakdown of cultural controls 1985–91 | 3.3 | 80–89, 122–125 | Explain what the works communicated, not just names |
| **D: society** | 11 Work, housing and security 1917–91 | 4.1 | 88–96, 117–121 | Having an entitlement ≠ having the thing |
| D | 12 Women and family 1917–91 ★ women under Lenin and Stalin | 4.2 | 97–103 + supplement | Correct 1968 chronology; 1989 leave not fully paid |
| D | 13 Education and young people 1917–91 ★ education 1920s–30s | 4.3 | 105–113 + supplement | No universal rector elections from 1987; no 1993 rules |

**Gate after chapter 03:** release 03, show it to Chinua, and adjust the approach if needed before scaling. After that, continue batch by batch without routine approval, as the brief already authorises. Update the checkpoint after every batch so stopping at any point leaves an accurate record.

**Final step after 13:** a full Russia coverage review mapping all 12 specification bullets with their full dates and the 8 nominated source areas to taught sections (the equivalent of `BRITAIN-FULL-COVERAGE-REVIEW.md`). Then a navigation and START HERE check, plus updates to `CURRENT-STATUS.md`, `HANDOVER.md`, `CODEX-TO-CLAUDE.md` and `AGENTS.md`. The old booklets folder is relabelled as previous references and nothing is deleted.

## Setup blocker

`render_history.py` needs Python with `playwright`, `pypdf` and `reportlab`, plus a Chromium build. No system Python is on PATH. The Codex runtime Python (3.12) lacks Playwright. Proposed fix: create an isolated venv at `work/history-course-redesign/.venv-claude`, `pip install playwright pypdf reportlab`, then `python -m playwright install chromium`. This downloads packages from PyPI and the Playwright CDN and touches nothing else. The alternative is to have Codex render each staged chapter.

## Honest limits

- Reviews are Claude-subagent reviews. They are not Codex reviews or tutor reviews, and they don't certify every fact.
- Text-only OCR is used, with scans checked for tables and ambiguous passages. Supplementary web evidence is used only where the brief already allows it or a checked primary or institutional page exists.
- Finished booklets don't mean Chinua has learned them.
- This is multi-session work. Each saved checkpoint states exactly which chapters are released, and nothing is claimed to keep running in the background after a session ends.

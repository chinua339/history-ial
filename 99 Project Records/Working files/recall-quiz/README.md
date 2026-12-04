# History IAL Recall (quiz site)

Live page: https://claude.ai/artifact/6dTF8jNZQhoHebh4UyMV1E (private to Chinua; artifact slug 2d94a46b-3330-4a93-9939-190ad3e1693d)

Built 19 November 2026 from the two personal evidence banks (Britain 115 entries, Russia 55).
326 questions: Britain 211, Russia 115 (139 year, 92 name, 50 number, 41 meaning, 4 month-and-year).
Year questions can also appear reversed in multiple choice ("Which happened in 1967?").

Rules used: minimal cues; years by default, months only for Feb/Oct 1917 and Feb/Oct 1974;
election figures as whole numbers (seats and majorities exact, vote shares to nearest %).
Five extra facts not in the bank cards are marked in the page: Nassau 1962, first Polaris boat 1967,
four Polaris boats (Chapter 05), 69 Labour MPs for EEC entry in 1971 (Chapter 06).

To update after new study:
1. Add entries to the bank's entries.json as usual.
2. Add question lines to questions_src.py (helpers Y/M/N/X/E are explained at the top).
3. python3 build.py "<Britain entries.json>" "<Russia entries.json>" "<USA entries.json>" "<Superpowers entries.json>" questions.json
   (it refuses to build if a card id is unknown, an option list is wrong, or the answer appears among wrong options).
4. Republish only questions.json to the same artifact (publish_files, mode patch). Progress is kept, keyed by question id
   (card id + number), so append new questions for a card rather than reordering existing ones.

Progress: stored per person in the artifact database (syncs across devices when signed in), with a localStorage copy.
Scores are practice data only, not mastery evidence; nothing is written to the study log.

## Redesign — 30 November 2026 (Claude)
index.html rebuilt at Chinua's request (questions.json and the progress format/database path unchanged, so saved progress carries over).
Previous page: previous/index-2026-11-19.html. Added: exam countdown; topic map with per-topic recall bars (tap to include/exclude);
"Smart review" (missed first, then answers due again after 1/3/7/14/30 days by streak, then new), "Missed only", "Not tried yet";
3D flip flashcards; timeline strip placing each year answer among neighbouring events; near-miss year notes; small spelling
tolerance on names (flagged); round summary by topic; "Browse cards" view with search and a cover mode for read-cover-blurt,
plus "Quiz this card"; keyboard shortcuts. Labels remain practice data, not mastery.

## All four units and core facts — 4 December 2026 (Claude)
At Chinua's request the quiz now covers USA Civil Rights and Superpower Relations as well as Britain and Russia.
76 "core fact" cards (ids BK01–23 Britain, RK01–17 Russia, UC01–18 USA, SK01–18 Superpowers) and 271 questions were added:
597 questions in all. Selection: facts that recur in the indicative content of every mark scheme 2016–25 for each paper
(text in ../archive-audit/text), checked against standard published facts. Where a mark scheme is wrong the card's
"Careful" note says so (e.g. Marshall Aid "$17 million", "Ulster Defence Force", troops/Direct Rule timing).
Cards and questions live in core_src.py; the cards were also appended to the personal revision banks (Britain and Russia
add-only; USA and Superpowers banks created) by ../core-facts-20261204/add_core_to_banks.py, and PDFs re-rendered by
../core-facts-20261204/render_banks.py. All previous question ids are unchanged, so saved progress carries over.
Page changes: four-unit picker and countdown, unit colours (USA green, Superpowers violet), "core facts" badges,
year distractors capped per unit (USA to 2009). Previous page: previous/index-2026-11-30.html.

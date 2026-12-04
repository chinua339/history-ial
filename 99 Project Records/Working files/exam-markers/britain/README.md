# Britain essay marker (WHI01/1D)

Live page: https://claude.ai/artifact/T6UhCunYxv9m5F3fU8ewQC (private to Chinua)

Built 4 December 2026 by Claude Code. Chinua picks a past-paper question, types or photographs his answer, and Claude marks it inside the page.

- `questions.json`: all 72 Britain questions (June 2016 to June 2025), each with its mark scheme indicative content and examiner report comment. 16 are starred as key (4 per question slot, covering main-reason, most-significant, extent and two-factor questions).
- `index.html`: the page. The marking prompt holds the generic Paper 1 levels, the question's indicative content, its examiner report comment, recurring examiner points 2016-25, the exemplar commentary on Level 3 vs 4, and the 15 November feedback rule (all worthwhile corrections, no cap).
- `parse.py`, `parse2.py`: extract the bank from the PDFs in `01 Unit 1 - Britain 1964-90/04 Past Papers and Mark Schemes` (run pdftotext -layout first).

Photos are transcribed first into the typed box so misread words can be fixed before marking. Marks are indicative, not official Pearson marks. Pearson published no question-level report for January 2018-21, 2023 and 2025 (small entries); those questions use the recurring points only.

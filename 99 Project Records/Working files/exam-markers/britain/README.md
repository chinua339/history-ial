# Britain essay marker (WHI01/1D)

Live page: https://claude.ai/artifact/T6UhCunYxv9m5F3fU8ewQC (Chinua's account; share from its Share menu)

Built 4 December 2026 by Claude Code at Chinua's request. Pick a past-paper question, type or photograph an answer, and Claude marks it inside the page against that question's own mark scheme and examiner report.

## What the page does
- **Mark an essay**: all 72 Britain questions (June 2016 to June 2025), 16 starred as key (4 per slot, covering main-reason, most-significant, extent and two-factor questions). Photos are transcribed first so misread words can be fixed.
- **Model answer** tab: an annotated top-Level-4 answer written from Chinua's Essential evidence bank (packet numbers cited), saved once written.
- **Your attempts** tab and **My progress**: every marked essay is saved to the page's database (Chinua's account only), with marks over time, per-slot averages, a recurring-mistakes analysis and an export of every answer plus feedback.
- **Sources**: what the marking uses.

## Files
- `index.html`, `questions.json`, `evidence.txt`: the published page and its data (copy of the live version).
- `parse.py`, `parse2.py`: rebuild `questions.json` from the PDFs in `01 Unit 1 - Britain 1964-90/04 Past Papers and Mark Schemes` (run `pdftotext -layout` first).
- `sync_attempts.py`: copies saved attempts into `01 Unit 1 - Britain 1964-90/03 My Answers and Feedback/Essay marker/` (one Markdown file per attempt: answer, mark, full feedback) and into the study log (`marker-attempts.json`, then rebuilds the log).

## Daily sync
A Claude scheduled task runs every evening: it exports the marker's `attempts` collection, runs `sync_attempts.py`, and pushes to GitHub, so the laptop's auto-sync brings the files down. Codex or ChatGPT can read them from the Essay marker folder.

## Limits
Marks are Claude's estimates, not official Pearson marks. Pearson gave no question-level examiner comment for some January series (small entries); those questions use the recurring examiner points only.

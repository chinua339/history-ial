# Folder organisation — 7 November 2026

## Completed

Moved the resource-type layout into four clearly named unit folders, plus shared guides/log, previous versions and project records. Each unit has consistent numbered sections, a start page and a session-based official-paper index. Current lessons retain their existing numbered READ/TEST filenames. No historical teaching was rewritten.

Moved 51 file/directory groups; all 8,520 pre-existing files are accounted for. All 634 hashed study files were checked: non-HTML originals are byte-identical, and pre-edit HTML copies are preserved. Current HTML links were adapted to the new locations. Historical build manifests remain the records of their original builds; this relocation is a separate event, not a PDF rebuild.

The old category folders are hidden compatibility paths. Directory junctions and file hard links keep older chat, PDF and script paths working without duplicate PDF data. Never recursively delete those aliases or treat them as disposable duplicates. The visible unit folders are the intended places for future work. There are no deletion commands in the move workflow.

## Verification

- All 8,520 inventoried files present at their mapped destinations.
- 634 hashes checked; original PDFs, source books, official papers, handwritten files and other non-HTML study content unchanged.
- 79 HTML files / 1,171 local links checked. The only five unresolved paths belong to untouched reusable `assets/chapter-template.html` templates, whose stylesheet path expects the template to be copied out of assets when used. No broken links were found in the current learner materials or new navigation pages.
- Six navigation pages fit a 390-pixel viewport. Main, four unit and shared dashboards inspected visually, plus the mobile main dashboard.
- Old paths all still exist; new physical folders are not hidden.

## Status discrepancy recorded

Russia 03–09 reading and companion files, manifest entries and Claude review reports dated 5 November were found. The new navigation correctly lists 01–09 as available and 10–13 as pending. Older checkpoint prose had not been updated. This is a file-availability observation, not a new content audit or mastery claim. The discrepancy and new physical paths are documented at the top of AGENTS, CLAUDE, HANDOVER and CURRENT-STATUS.

## Recoverability and future work

`move-plan.json`, `completed-moves.json` and `before-inventory.json` record the exact original and new paths. Pre-edit instructions and HTML are under `previous-content/`. `apply_layout.ps1` is a one-time migration and deliberately refuses existing destinations. Do not rerun it. Use the visible unit folders and update their start pages when publishing new material. Preserve compatibility paths while earlier documents and publishing scripts still reference them.

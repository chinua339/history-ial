# Reproduce the reviewed History design

## Version 1.4.0 — Russia adaptation, 7 November 2026

Use `examples/russia-developed-points.html` for the Russia-specific combination of context and chronological prose with developed analytical points. Preserve full model answers in prose and the separate value/weight methods. The renderer, fonts, body size and palette are unchanged. The 272-page presentation release covers existing chapters 01–09 and the source guide; chapters 10–13 remain unfinished.

## Files and design

- `assets/history.css`: shared layout and responsive screen reading. Source Serif 4 body, 12.6 pt/1.6 in A4 print; Inter headings and glosses. Printed main column 126 mm; optional 44 mm outer glosses. Full cream margins, black text, red hierarchy. Fonts and their OFL licences are bundled in `assets/fonts/`.
- `assets/chapter-template.html`: plain semantic starting structure, not a prescribed lesson formula.
- `examples/britain-opening.html`: complete original opening lesson with source notes. It refers to `../assets/history.css`.
- `examples/britain-1964-essay-plan.html`: the reviewed complete 1964 recall/essay companion. It illustrates the 1.2.0 standard for an introduction, possible paragraphs, individually explained evidence, evaluation, weighed conclusion and alternative routes. It is an authored narrow question, distinct from the official question covering both1964 and1966.
- `scripts/render_history.py`: portable renderer; uses installed Edge on Windows or Playwright Chromium, isolated from open user browser profiles. Waits for fonts, preserves document outline/structure when adding cream underlay, records a build manifest.

## Build

Dependencies: Python with `playwright`, `pypdf` and `reportlab`. On Linux install Playwright Chromium if absent; on this Windows workspace the installed Edge is sufficient. `--browser` accepts an explicit Chromium-family executable if required. Version 1.1.1 adds consistent running headers and page numbers after browser rendering. Body fonts are embedded; the small running text uses standard PDF Helvetica and is marked as an artifact.

```text
python scripts/render_history.py examples/britain-opening.html opening.pdf --left "Britain 1964–90" --right "01 · The Britain Wilson inherited" --title "Britain — opening chapter"
```

Windows workspace runtime currently verified:
`C:\Users\chinu\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`

Use a sibling `assets/` directory with each published HTML collection so it reads offline. Copy the common assets unchanged. Write each chapter as original connected teaching, then render it; copying a previous chapter's argument blocks is not this method. Change the HTML title and running head for each output. For Russia set the document's CSS variables to `--page:#fbf3e4;--red:#d62828`; the renderer reads the computed page colour automatically. Do not edit the renderer to change palette.

The screen stylesheet gives the main prose a comfortable width and hides redundant marginal lookup notes on narrow screens. Every essential definition must remain in the body. Test narrow reading at approximately 600 px wide and ensure tables/figures stay within the page; PDF print styles remain separate.

## Verification

Use Poppler `pdftoppm -r 105 -png output.pdf pages/page` to render every page. Inspect the complete result as specified in `publishing-and-review.md`. A `.build.json` records source/output hashes, pages, loaded fonts, outline/structure flags and text counts. These are technical checks, not historical, pedagogical or accessibility certification. Do not claim a tagged PDF has passed an accessibility audit merely because it retains a structure tree.

Separate learner reading, recall/practice and answer guidance. Author separate HTML sources for those outputs, preserving the same shared CSS. Use the course home to show the intended reading order and release status. All originals and previously released materials remain preserved.

For a change to the method or design, update the canonical project skill first, rerender the affected example, then synchronise the Codex/Claude mirrors and ZIP. Record a version and what changed. Do not let installed copies diverge silently.

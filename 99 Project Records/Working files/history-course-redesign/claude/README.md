# History course editorial design - build instructions (pilot v1)

Files
- `chapter.html` - the chapter source. Plain HTML: prose in `<p>`, sections as `<h2><span class="no">N</span>Title</h2>` followed by `<p class="ctx">...</p>`, subheads `<h3>`, margin glosses `<aside class="gloss">` (variants `red`, `date`), figures `<figure class="fig">` (add `wide` to extend into the margin), interpretation passages `<div class="view">`, endnote markers `<sup>n</sup>`, end matter sections `<section class="endnotes pb">` and `<section class="part pb">`.
- `assets/history.css` - the shared design (palette, type, grid, components). Do not fork it per chapter.
- `assets/fonts/` - Source Serif 4 (body) and Inter (headings, glosses, captions) as woff2, SIL Open Font Licence.
- `render.py` - Playwright/Chromium to A4 PDF, then a pypdf underlay so the whole page including margins is cream.

Build
    pip install playwright pypdf   # Chromium must be available to Playwright
    RUN_R="Chapter 1 · The Britain Wilson inherited" python3 render.py chapter.html "out.pdf"
    pdftoppm -r 80 -png out.pdf pages/page   # inspect every page

New section
1. Copy `chapter.html`, keep the `<head>` (stylesheet link) and replace the body.
2. Set `RUN_R` for the running head; `RUN_L` defaults to "Britain 1964–90 · A teaching course".
3. For Russia, change the CSS variables `--page:#fbf3e4; --red:#d62828` (and the underlay colour `0.984 0.953 0.894` in render.py).
4. Render, then inspect every page for orphaned headings, split glosses, spill pages and figure placement.

Grid: A4; text column from 22 mm to 62 mm from the right edge (about 126 mm wide, ~70 characters at 12.6 pt); glosses 44 mm wide in the outer margin.

# In-app START HERE repair — 7 November 2026

User request: make START HERE links work inside this app's browser.

The existing dashboards used absolute file URLs. A read-only HTTP service bound exclusively to 127.0.0.1 now provides a browser-compatible view, translating local URLs in HTML responses without rewriting the study documents. The one explicitly linked old Britain archive outside the project has its own constrained mount. Directory views support the existing folder links.

The in-app native PDF view remained blank despite a successful response. The local reader therefore uses the already bundled Mozilla PDF.js 5.6.205 library, copied with its licence, to display the original PDF bytes in HTML. It supports scrolling, page selection, zoom, text selection, find, and downloading the original PDF. No PDF was regenerated or changed. The reader does not enable PDF scripting or annotation editing.

## Operation

Run `Start-StudyBrowser.ps1` to start or reuse the hidden Python process and print its browser address. Open that address in the in-app browser. The saved `browser.json` keeps the address stable. The process is not registered to start with Windows; it must be restarted after a laptop reboot. `server.pid` records the last process started by the helper. Verify that process's command line before stopping it. No app or browser security settings were changed, and nothing is published externally.

The service requires its saved random path, validates the Host and Origin headers, confines resolved paths to the mounted study locations, and accepts only GET/HEAD. It supports PDF range requests. Browser endpoints for PDFs show the reader; `?raw=1` returns the original bytes, and `&download=1` makes a download.

Root `00 START HERE.md` saves the user-facing link. FOLDER GUIDE.md and HANDOVER.md explain the entry point and restart procedure; their previous versions are in `before/`. Existing HTML files, PDF files and compatibility links are unchanged.

## Verification

`check_links.py` checked 139 existing HTML pages and 448 unique local destinations over HTTP, with no failed links or surviving file URLs in their navigation. The raw PDF range matched the source file bytes. Tests confirmed that traversal outside the mounted root, a missing address key, an unrelated Host or Origin, and write requests are rejected. Results are in `verification.json`.

In the actual in-app browser, START HERE → Britain → Chapter 03 reading was opened and visibly rendered. Its Next page control moved from page 1 to page 2. Back to course → Chapter 03 practice opened its nine-page companion. Searching for “devaluation” returned 14 matches and highlighted the text. All four units returned to the main dashboard, which was left open as the deliverable. Restart-helper reuse succeeded, and the listener was verified as 127.0.0.1 only. This is access and presentation verification only, not a fresh content audit.

Implementation references: https://learn.chatgpt.com/docs/browser?surface=app and https://mozilla.github.io/pdf.js/examples/ .

## New-tab preference — 7 November 2026

Chinua clarified that START HERE links should open in a new browser tab inside the app. Served root/unit START HERE pages now give each link a new-tab target with opener isolation. Existing source HTML remains unchanged; the previous server is in before/serve_study-before-new-tabs.py. In the actual in-app browser, clicking Read Chapter 03 opened a separate lesson tab while the Britain START HERE tab retained its URL. All four already-open start pages were refreshed, and the lesson and Britain page were retained. No additional PDF/content changes were made.

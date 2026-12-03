# START HERE navigation diagnosis — 1 December 2026

The user reported that all START HERE links were unresponsive. The open tab was the local file preview of `00 Start Here/History IAL - Start here.html`, the existing hard link to the root dashboard. The native accessibility view showed the preview running under `codex-sandbox://...`, with local-file link destinations replaced by `data:,`.

The local study reader was already healthy. Opened its stable HTTP root in the chat's in-app browser. Clicked Continue Britain and then Read Chapter 08: each opened a separate browser tab, and the PDF reader visibly rendered the Northern Ireland chapter, page 1 of 17. Closed the temporary test tabs and kept the root dashboard.

A trial replaced local file URLs in six START HERE files with the same reader's absolute HTTP destinations and added a new-tab base target. All 134 local link occurrences returned HTTP 200. Although the preview then displayed valid destinations, clicking Continue Britain still produced no navigation or new tab in either the in-app browser or Chrome. This trial was therefore not accepted as a fix. All six HTML files were restored byte-for-byte from the preserved copies, using in-place writes to preserve hard links. `verification.json` describes the trial only; `restored.json` verifies the final restoration.

Closed the misleading file-preview tab. The remaining START HERE tab is the verified working HTTP browser page. The existing launcher and stable address were not changed; no server restart, security change, startup task, or study progress was recorded. Reopening an HTML file through the file tree can still invoke the restricted preview. The assistant should open the stable HTTP address as a browser target, as the existing project instructions require.


## Reopening follow-up — 1 December 2026

The user reopened the Britain HTML from the file tree and reproduced the blocked preview. A second narrow trial used explicit target="_blank" on each absolute HTTP anchor. The preview exposed the valid address but clicking Read Chapter 08 still opened no tab. Restored the original Britain bytes in place. The app's file viewer menus offered no persistent browser-opening preference. The Markdown file opens in an editable view; a plain click entered editing, so it was not presented as a verified one-click alternative.

Added a notice to the six root/unit/shared START HERE pages that activates only under the observed codex-sandbox: document protocol. It hides the unusable dashboard controls and shows the stable selectable HTTP address plus directions to the working browser tab. Original dashboard content, file URLs and compatibility hard links remain intact. HTTP and ordinary file browser views are unchanged. Before/after copies are preserved in preview-notice/.

Verified the notice in the actual Britain sandbox preview. Verified it was hidden on the HTTP dashboard, clicked Continue Britain into a separate new tab, then clicked Read Chapter 08 into another new tab and observed the rendered PDF, page 1 of 17. Closed those two verification tabs and retained the working root dashboard. The app's HTML-preview navigation remains unsupported: this notice prevents silent dead-end clicks; it does not repair the preview engine. No study time or learner progress was added.

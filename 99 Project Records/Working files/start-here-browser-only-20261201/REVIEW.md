# Browser-only START HERE — 1 December 2026

At Chinua's request, moved all six visible START HERE HTML pages and the old home hard link out of the root/unit folders into the reader's internal dashboard-pages directory. The browser is now the learner entry point. The original root/legacy hard-link relationship is preserved after moving both paths. Removed the superseded preview warning from the internal source pages.

The seven old HTTP dashboard addresses remain valid through exact aliases in serve_study.py. browser.json and the root redirect are unchanged. New-tab links and PDF Back to course recognise the internal sources. Restarted only the verified loopback reader process after the migration. Updated AGENTS.md, CLAUDE.md, FOLDER GUIDE.md, the Markdown browser link, HANDOVER.md and CURRENT-STATUS.md so later updates use the internal source locations rather than recreating visible HTML entry files.

Verification: all seven saved page addresses returned 200; all 117 unique local dashboard links returned 200; Britain and Russia PDF course-back links point to their retained unit addresses; Host and Origin guards still reject unrelated origins; all seven former visible file paths are absent. Browser check: reloaded the retained home tab, clicked Continue Britain into a separate tab, opened Chapter 08 into another tab and observed page 1 of 17, then clicked Back to course successfully. Closed those two test tabs and retained the home browser tab.

No study materials, study time, learner progress, browser address or Windows startup configuration changed. The reader still needs to run for the browser address to load; the existing first-message launcher procedure remains in effect.

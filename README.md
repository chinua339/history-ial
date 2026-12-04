# history-ial
History IAL revision workspace

## Open your lessons

Use this GitHub page for everyday revision. Choose a unit below to open its lessons or topic guide from any device. The Surface can be switched off.

- [Britain, 1964–90](01%20Unit%201%20-%20Britain%201964-90/01%20Lessons%20and%20Practice)
- [Russia, 1917–91](02%20Unit%202%20-%20Russia%201917-91/01%20Lessons%20and%20Practice)
- [US civil rights, 1865–2009 — topic guide](03%20Unit%203%20-%20USA%20Civil%20Rights%201865-2009/06%20Specification%20and%20Exemplars/Unit%203%20USA%20-%20Topic%20guide.pdf)
- [Superpower relations, 1943–90 — topic guide](04%20Unit%204%20-%20Superpower%20Relations%201943-90/06%20Specification%20and%20Exemplars/Unit%204%20Superpowers%20-%20Topic%20guide.pdf)

## Study with a tutor

For course updates, ask Codex to edit `chinua339/history-ial` on GitHub. Changes saved to `main` are available here on every device. For tutoring, open the repository in a Codex cloud session or a Claude Code checkout. Ask it to quiz you on a topic, analyse a source with you, or give feedback on a timed answer using your mark scheme.

Try “Use the History IAL tutor to find the mark scheme for this essay and show me one change that would improve my judgement.” Supply the essay question and your answer.

The tutor definitions live in [.codex/agents/history-ial-tutor.toml](.codex/agents/history-ial-tutor.toml) and [.claude/agents/history-ial-tutor.md](.claude/agents/history-ial-tutor.md). They use the course materials available in the working copy.

## Cloud setup

When a Codex cloud study session starts or resumes, check the current computer’s HTTP preview settings for the port and URL. Check the reader at `/course/health` on that port. If the port is free, start `python3 setup/cloud-history-reader.py --port PORT --preview-origin URL` in the background from the project root, substituting the port and full HTTPS URL from those settings. Follow the home page redirect and verify that the unit links load before sharing the private preview URL. If the computer is asleep, the lesson links above remain available.

On a fresh Linux checkout, run `python3 setup/restore-study-hardlinks.py` before editing to restore the original file aliases. For the local study dashboard, run `python3 setup/cloud-history-reader.py` and open the local address it reports.

On a compatible Debian cloud computer, run `bash setup/install-google-chrome.sh` to install or update Google Chrome for the current user. The installer verifies Google's package and tests the browser before adding it to the application menu.

Continue revision in the existing History IAL chat. For a specific job that should carry on while the Surface is off, ask Dot to start it in the existing `history-ial` Codex cloud environment. That environment opens the `main` branch of this repository. Save the course changes the job needs to GitHub before starting it.

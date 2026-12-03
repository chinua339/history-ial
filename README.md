# history-ial
History IAL revision workspace

Open this folder in Codex or Claude Code to use the History IAL tutor. Ask it to quiz you on a topic, analyse a source with you, or give feedback on a timed answer using your mark scheme.

Try “Use the History IAL tutor to find the mark scheme for this essay and show me one change that would improve my judgement.” Supply the essay question and your answer.

The tutor definitions live in [.codex/agents/history-ial-tutor.toml](.codex/agents/history-ial-tutor.toml) and [.claude/agents/history-ial-tutor.md](.claude/agents/history-ial-tutor.md). They use the course materials available in the working copy.

## Cloud setup

On a fresh Linux checkout, run `python3 setup/restore-study-hardlinks.py` before editing to restore the original file aliases. For the local study dashboard, run `python3 setup/cloud-history-reader.py` and open the local address it reports.

On a compatible Debian cloud computer, run `bash setup/install-google-chrome.sh` to install or update Google Chrome for the current user. The installer verifies Google's package and tests the browser before adding it to the application menu.

For future tasks, attach the private repository to a saved Codex cloud environment. Your Dot can then start a task in that environment by name. Commit and push the project files you want the next task to receive.

# Automatic GitHub sync

Set up 4 December 2026 at Chinua's request. Chinua does not use git; this folder keeps itself in step with `chinua339/history-ial` (branch `main`) so cloud agents can continue when the laptop is off.

- **Agents (Codex and Claude):** pull at the start of each session, commit and push at the end (rule at the top of `AGENTS.md` and `CLAUDE.md`).
- **Safety net:** Windows scheduled task **History IAL GitHub sync** runs `auto-sync.ps1` every 30 minutes and at sign-in, hidden. It commits local changes, pulls GitHub's latest with rebase, then pushes. It never force-pushes.
- **When it stops:** on a conflict, an unreachable GitHub, more than 400 changed files at once, or a file over 95 MB, it writes a line to `sync-log.txt` here (laptop only) and changes nothing on GitHub.
- **Folder aliases:** the old-name links (`work`, `07 Shared Handover`, `03 Past Papers/...` and so on) are Windows junctions locally and symlinks on GitHub. On the laptop they are marked `skip-worktree` and listed in `.git/info/exclude`. Without that, `git add -A` reads them as about 11,000 duplicate files. If the laptop folder is ever re-cloned, repeat that step for the 20 alias paths.

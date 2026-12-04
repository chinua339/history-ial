# History IAL

Pearson Edexcel International A Level History, January 2027.

**The start page is `00 START HERE.html` at the top of this folder (on the laptop).** Double-click it. It builds itself from the folder, so it is always current. This README is only for viewing the folder on GitHub.

## Open your lessons

**On the laptop:** double-click `00 START HERE.html`, or [open the study dashboard](http://127.0.0.1:8765/study-898bbf4f848558ac20601641dac13fa2/). The reader starts when you sign in to Windows. PDFs open in it with page controls, zoom, search and a Save PDF button.

**From any device (laptop off):** open a unit's lessons on GitHub.

| Unit | Paper | Lessons |
|---|---|---|
| Britain 1964–90 | WHI01/1D · 12 Jan 2027 | [16 chapters + context map](01%20Unit%201%20-%20Britain%201964-90/01%20Lessons%20and%20Practice) |
| Russia 1917–91 | WHI02/1C · 15 Jan 2027 | [13 chapters + source guide](02%20Unit%202%20-%20Russia%201917-91/01%20Lessons%20and%20Practice) |
| USA Civil Rights 1865–2009 | WHI03/1D · 20 Jan 2027 | [7 chapters + source guide](03%20Unit%203%20-%20USA%20Civil%20Rights%201865-2009/01%20Lessons%20and%20Practice) |
| Superpower Relations 1943–90 | WHI04/1C · 25 Jan 2027 | [10 chapters + interpretations guide](04%20Unit%204%20-%20Superpower%20Relations%201943-90/01%20Lessons%20and%20Practice) |

Each chapter has an **a READ** booklet and a **b TEST** recall-and-reasoning companion.

## What's in each folder

Every unit folder has the same sections:

- `01 Lessons and Practice`: the daily READ and TEST PDFs
- `02 Revision Banks`: your personal revision and evidence banks
- `03 My Answers and Feedback`: your written work, original photos and feedback
- `04 Past Papers and Mark Schemes`: question papers, mark schemes and examiner reports
- `05 Textbooks and Reading`
- `06 Specification and Exemplars`
- `99 Reading Views and Course Sources`: editable sources for the booklets

The other top-level folders:

- `05 Shared Guides and Study Log`: exam method, the specification and official guides, the study session log, the full exam archive index
- `90 Previous Versions`: older booklets and banks, kept for reference only
- `99 Project Records`: the shared handover, the teaching method and build records (for Claude and Codex)

## Tutor documents and lessons

- [Britain: shared tutor document](https://docs.google.com/document/d/1aHCMaYna10q6Vj4VS2s4FfdwMaDMp3-_WTolH05q5Yw/edit?tab=t.0)
- [Russia: shared tutor document](https://docs.google.com/document/d/1FdENCnbWqNudOt7P71UnxGa4jp3EoXPEbHOu9TpANek/edit?tab=t.0)
- [Cold War (Superpower Relations): shared tutor document](https://docs.google.com/document/d/1zcrr3nR9QrQWrKee7TOApD0PEbw0aDLdLX39JPvIPT0/edit?usp=drivesdk)
- [Join History lesson with David on Zoom](https://us02web.zoom.us/j/86939129792?pwd=DQTQyvEbfMbZsYH9aP39bkHvfib2fm.1)

## Tutoring in a cloud session

Open this repository in a Codex cloud session or Claude Code. Ask it to quiz you on a topic, analyse a source with you, or mark a timed answer against the mark scheme. Try: "Use the History IAL tutor to find the mark scheme for this essay and show me one change that would improve my judgement." The tutor definitions are in `.codex/agents/` and `.claude/agents/`.

## Technical notes (for Claude and Codex)

- Working instructions: `AGENTS.md` (Claude reads it through `CLAUDE.md`).
- Codex cloud preview: check the computer's HTTP preview port and URL, check `/course/health` on that port, and if it is free start `python3 setup/cloud-history-reader.py --port PORT --preview-origin URL` in the background from the project root. Verify the unit links load before sharing the preview URL.
- On a fresh Linux checkout, run `python3 setup/restore-study-hardlinks.py` before editing. For a local dashboard, run `python3 setup/cloud-history-reader.py`.
- On a compatible Debian cloud computer, `bash setup/install-google-chrome.sh` installs Google Chrome.

from pathlib import Path
import runpy
import sys

root = Path.cwd()
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(root / '99 Project Records/Working files/student-feedback/2026-11-09/runtime-deps'))
renderer = root / '99 Project Records/Shared Handover/skills/teach-history-from-first-principles/scripts/render_history.py'
folder = root / '05 Shared Guides and Study Log/03 Study Session Log'
name = 'History Study Session Log'
sys.argv = [str(renderer), str(folder / (name + '.html')), str(folder / (name + '.pdf')),
            '--left', 'History IAL · Study record', '--right', 'Updated 19 November 2026', '--title', name]
runpy.run_path(str(renderer), run_name='__main__')

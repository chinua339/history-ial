from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(ROOT / '99 Project Records/Working files/student-feedback/2026-11-09/runtime-deps'))
renderer = ROOT / '99 Project Records/Shared Handover/skills/teach-history-from-first-principles/scripts/render_history.py'
folder = ROOT / '05 Shared Guides and Study Log/03 Study Session Log'
name = 'History Study Session Log'
sys.argv = [str(renderer), str(folder / (name + '.html')), str(folder / (name + '.pdf')),
            '--left', 'History IAL · Study record', '--right', 'Updated 1 December 2026', '--title', name]
runpy.run_path(str(renderer), run_name='__main__')

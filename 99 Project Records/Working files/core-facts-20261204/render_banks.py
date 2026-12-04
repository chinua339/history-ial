"""Render the four personal revision banks to PDF on Linux (Windows file:/// links mapped to this clone)."""
from pathlib import Path
import subprocess, sys, tempfile, shutil
ROOT = Path.cwd()
R = ROOT / '99 Project Records/Shared Handover/skills/teach-history-from-first-principles/scripts/render_history.py'
WIN = 'file:///C:/Users/chinu/Documents/Codex/History%20IAL/'
BANKS = {'Britain': '01 Unit 1 - Britain 1964-90', 'Russia': '02 Unit 2 - Russia 1917-91',
         'USA': '03 Unit 3 - USA Civil Rights 1865-2009', 'Superpowers': '04 Unit 4 - Superpower Relations 1943-90'}
browser = sys.argv[1] if len(sys.argv) > 1 else '/opt/pw-browsers/chromium'
for unit in (sys.argv[2:] or BANKS):
    folder = ROOT / BANKS[unit] / '02 Revision Banks' / f'01 My {unit} Revision Bank'
    name = f'My {unit} Revision Bank'
    html = (folder / f'{name}.html').read_text(encoding='utf-8').replace(WIN, ROOT.as_uri().replace(' ', '%20') + '/')
    tmp = folder / f'.render-{name}.html'
    tmp.write_text(html, encoding='utf-8')
    try:
        subprocess.run([sys.executable, str(R), str(tmp), str(folder / f'{name}.pdf'), '--browser', browser,
                        '--left', f'{unit} · My evidence bank', '--right', 'Updated 4 December 2026', '--title', name], check=True)
    finally:
        tmp.unlink()

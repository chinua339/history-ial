from pathlib import Path
import runpy,sys
from build_paths import FOLDERS
root=Path.cwd()
sys.path.insert(0,str(root/'99 Project Records/Working files/student-feedback/2026-11-09/runtime-deps'))
renderer=root/'99 Project Records/Shared Handover/skills/teach-history-from-first-principles/scripts/render_history.py'
nation=sys.argv[1];kind=sys.argv[2]
folder=FOLDERS[nation];name=f'My {nation} Revision Bank' if kind=='bank' else f'{nation} - Recall first'
sys.argv=[str(renderer),str(folder/(name+'.html')),str(folder/(name+'.pdf')),'--left',f'{nation} · My evidence bank','--right','Key recall · 19 November 2026' if kind!='bank' else 'Updated 19 November 2026','--title',name]
runpy.run_path(str(renderer),run_name='__main__')

from pathlib import Path
import runpy, sys

root=Path.cwd()
sys.path.insert(0,str(root/'99 Project Records/Working files/student-feedback/2026-11-09/runtime-deps'))
renderer=root/'99 Project Records/Shared Handover/skills/teach-history-from-first-principles/scripts/render_history.py'
if sys.argv[1]=='bank':
    folder=root/'01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank'
    name='My Britain Revision Bank'; left='Britain 1964–90'; right='Cumulative evidence · through current study'
else:
    folder=root/'05 Shared Guides and Study Log/03 Study Session Log'
    name='History Study Session Log'; left='History IAL · Study record'; right='Updated 18 November 2026'
sys.argv=[str(renderer),str(folder/(name+'.html')),str(folder/(name+'.pdf')),'--left',left,'--right',right,'--title',name]
runpy.run_path(str(renderer),run_name='__main__')

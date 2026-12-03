from pathlib import Path
import runpy, sys

root=Path.cwd()
sys.path.insert(0,str(root/'99 Project Records/Working files/student-feedback/2026-11-09/runtime-deps'))
bank=root/'01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank'
renderer=root/'99 Project Records/Shared Handover/skills/teach-history-from-first-principles/scripts/render_history.py'
sys.argv=[str(renderer),str(bank/'My Britain Revision Bank.html'),str(bank/'My Britain Revision Bank.pdf'),'--left','Britain 1964–90','--right','Cumulative evidence · through current study','--title','My Britain Revision Bank']
runpy.run_path(str(renderer),run_name='__main__')

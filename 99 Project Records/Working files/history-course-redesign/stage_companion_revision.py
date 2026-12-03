from pathlib import Path
import argparse, shutil, subprocess, sys, json
root=Path(__file__).resolve().parents[2]
ap=argparse.ArgumentParser();ap.add_argument('number',type=int);args=ap.parse_args()
n=f'{args.number:02}'
skill=root/'07 Shared Handover/skills/teach-history-from-first-principles'
dest=root/'work/history-course-redesign/companion-revisions'/n
dest.mkdir(parents=True,exist_ok=True)
shutil.copytree(skill/'assets',dest/'assets',dirs_exist_ok=True)
manifest=json.loads((root/'work/history-course-redesign/course_manifest.json').read_text(encoding='utf-8'))
chapter=manifest['chapters'][args.number-1]
body=(root/f'work/history-course-redesign/codex-companions/ch{n}-body.html').read_text(encoding='utf-8-sig')
html='<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+n+' - Recall and essay planning</title><link rel="stylesheet" href="assets/history.css"></head><body><div class="page"><nav class="reading-nav"><a href="'+chapter['html']+'">Return to the lesson</a><a href="Britain - Course home.html">Course home</a></nav>'+body+'</div></body></html>'
path=dest/(n+' - Recall and reasoning.html');path.write_text(html,encoding='utf-8')
subprocess.run([sys.executable,str(skill/'scripts/render_history.py'),str(path),str(path.with_suffix('.pdf')),'--right',f'Chapter {n} - Recall and essay planning'],check=True)
print('Staged companion revision only:',dest)

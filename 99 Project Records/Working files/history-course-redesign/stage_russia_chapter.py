from pathlib import Path
import argparse,subprocess,sys,json,shutil,hashlib
w=Path(__file__).resolve().parent;root=w.parents[1];skill=root/'07 Shared Handover/skills/teach-history-from-first-principles'
ap=argparse.ArgumentParser();ap.add_argument('number',type=int);ap.add_argument('stem');args=ap.parse_args();num=f'{args.number:02}'
out=w/'russia-release-candidates'/num;out.mkdir(parents=True,exist_ok=True)
shutil.copytree(skill/'assets',out/'assets',dirs_exist_ok=True)
readname=f'{num} - {args.stem}';compname=f'{num} - Recall and reasoning'
head='<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><link rel="stylesheet" href="assets/history.css"><style>:root{{--page:#fbf3e4;--red:#d62828;--yel:#b8860b}}</style></head><body><div class="page">'
for kind,name in [('reading',readname),('companion',compname)]:
 source=w/'codex-russia'/f'ch{num}-{kind}.html';body=source.read_text(encoding='utf-8-sig')
 nav=f'<nav class="reading-nav"><a href="Russia - Course home.html">Course home</a><a href="{compname if kind=="reading" else readname}.html">{"Recall and reasoning" if kind=="reading" else "Return to the lesson"}</a></nav>'
 html=out/(name+'.html');html.write_text(head.format(title=name)+nav+body+'</div></body></html>',encoding='utf-8')
 subprocess.run([sys.executable,str(skill/'scripts/render_history.py'),str(html),str(html.with_suffix('.pdf')),'--left','Russia 1917–91 · A teaching course','--right',f'Chapter {num}'+(' - Recall and reasoning' if kind=='companion' else '')],check=True)
(out/'review-status.json').write_text(json.dumps({'number':args.number,'reading':readname,'companion':compname,'status':'Awaiting independent content and final page review','source_sha256':{kind:hashlib.sha256((w/'codex-russia'/f'ch{num}-{kind}.html').read_bytes()).hexdigest() for kind in ['reading','companion']},'design_version':'1.2.0'},indent=2),encoding='utf-8')
print('Staged Russia',num)

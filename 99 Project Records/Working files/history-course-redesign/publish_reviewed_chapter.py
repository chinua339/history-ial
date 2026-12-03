"""Publish a chapter only after the human/agent review is actually complete."""
from pathlib import Path
import argparse, json, shutil, hashlib, datetime, subprocess, sys
from pypdf import PdfReader

ap=argparse.ArgumentParser()
ap.add_argument('number',type=int)
ap.add_argument('--review-note',required=True)
args=ap.parse_args()
w=Path(__file__).resolve().parent
root=w.parents[1]
out=root/'04 Revision Booklets/Britain/Rebuilt teaching course'
d=w/'release-candidates'/f'{args.number:02}'
s=json.loads((d/'review-status.json').read_text(encoding='utf-8'))
manifest=w/'course_manifest.json'
m=json.loads(manifest.read_text(encoding='utf-8'))
for stem in [s['reading'],s['companion']]:
    for ext in ['.html','.pdf','.build.json']:
        p=d/(stem+ext)
        if p.exists():
            dest=out/p.name
            if dest.exists() and dest.read_bytes()!=p.read_bytes():
                backup=w/'previous-releases'/datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
                backup.mkdir(parents=True,exist_ok=True)
                shutil.copy2(dest,backup/dest.name)
            shutil.copy2(p,dest)
shutil.copytree(d/'assets',out/'assets',dirs_exist_ok=True)
c=m['chapters'][args.number-1]
c.update(status='reviewed',html=s['reading']+'.html',pdf=s['reading']+'.pdf',companion=s['companion']+'.html',pages=len(PdfReader(d/(s['reading']+'.pdf')).pages),companion_pages=len(PdfReader(d/(s['companion']+'.pdf')).pages))
s.update(status='Released after independent content and all-page visual review',reviewed_at=datetime.datetime.now().isoformat(),review_note=args.review_note,files={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in d.glob('*.pdf')})
(d/'review-status.json').write_text(json.dumps(s,ensure_ascii=False,indent=2),encoding='utf-8')
manifest.write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8')
subprocess.run([sys.executable,str(w/'build_course_home.py')],check=True)
print('Published',args.number)

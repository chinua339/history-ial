from pathlib import Path
import argparse,json,shutil,datetime,hashlib,subprocess,sys
from pypdf import PdfReader
w=Path(__file__).resolve().parent;root=w.parents[1]
ap=argparse.ArgumentParser();ap.add_argument('number',type=int);ap.add_argument('--review-note',required=True);args=ap.parse_args()
p=w/'russia_course_manifest.json'
if not p.exists():subprocess.run([sys.executable,str(w/'build_russia_course_home.py')],check=True)
d=w/'russia-release-candidates'/f'{args.number:02}';s=json.loads((d/'review-status.json').read_text(encoding='utf-8'));m=json.loads(p.read_text(encoding='utf-8'));out=root/'04 Revision Booklets/Russia/Rebuilt teaching course';out.mkdir(parents=True,exist_ok=True)
qa=json.loads((d/'text-retention.json').read_text(encoding='utf-8'));assert not any(r['failures'] for r in qa)
for r in qa:assert r['pdf_sha256']==hashlib.sha256((d/r['file']).read_bytes()).hexdigest()
for stem in [s['reading'],s['companion']]:
 for ext in ['.html','.pdf','.build.json']:
  src=d/(stem+ext);dest=out/src.name
  if dest.exists() and dest.read_bytes()!=src.read_bytes():
   backup=w/'previous-releases'/('russia-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));backup.mkdir(parents=True,exist_ok=True);shutil.copy2(dest,backup/dest.name)
  shutil.copy2(src,dest)
shutil.copytree(d/'assets',out/'assets',dirs_exist_ok=True)
c=m['chapters'][args.number-1];c.update(status='reviewed',html=s['reading']+'.html',pdf=s['reading']+'.pdf',companion=s['companion']+'.html',pages=len(PdfReader(d/(s['reading']+'.pdf')).pages),companion_pages=len(PdfReader(d/(s['companion']+'.pdf')).pages),companion_method='Complete essay-plan walkthrough v1.2.0')
s.update(status='Released after independent content and all-page visual review',review_note=args.review_note,released_at=datetime.datetime.now().isoformat(),files={r['file']:r['pdf_sha256'] for r in qa});(d/'review-status.json').write_text(json.dumps(s,ensure_ascii=False,indent=2),encoding='utf-8');p.write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8');subprocess.run([sys.executable,str(w/'build_russia_course_home.py')],check=True)
print('Published Russia',args.number)

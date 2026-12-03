from pathlib import Path
import argparse,subprocess,sys,os,json,concurrent.futures
from PIL import Image,ImageDraw
ROOT=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK=Path(__file__).parent
STAGED=WORK/'staged'
RENDER=ROOT/'99 Project Records/Shared Handover/skills/teach-history-from-first-principles/scripts/render_history.py'
ap=argparse.ArgumentParser();ap.add_argument('--chapters',nargs='*');ap.add_argument('--files',nargs='*');ap.add_argument('--guide',action='store_true');ap.add_argument('--images-only',action='store_true');args=ap.parse_args()
files=[f for f in STAGED.glob('*.html') if (args.chapters and f.name[:2] in args.chapters) or (args.guide and f.name.startswith('Source questions')) or (args.files and f.name in args.files)]
env=os.environ.copy()
env['PYTHONPATH']=str(WORK/'deps')+os.pathsep+str(ROOT/'99 Project Records/Working files/student-feedback/2026-11-07/revision-bank/render-deps')

def run(file):
    pdf=file.with_suffix('.pdf')
    if not args.images_only:
        right='Source questions' if file.name.startswith('Source') else 'Chapter '+file.name[:2]+(' | Recall and reasoning' if 'Recall' in file.name else '')
        proc=subprocess.run([sys.executable,str(RENDER),str(file),str(pdf),'--left','Russia 1917-91 | History IAL','--right',right,'--title',file.stem],capture_output=True,text=True,env=env)
        if proc.returncode:raise RuntimeError(proc.stderr)
    key='guide' if file.name.startswith('Source') else file.name[:2]+('-companion' if 'Recall' in file.name else '-reading')
    folder=WORK/'rendered'/key
    if folder.exists():
        import shutil,time
        archive=WORK/'earlier-rendered'/key/str(time.time_ns());archive.parent.mkdir(parents=True,exist_ok=True)
        shutil.move(str(folder),str(archive))
    folder.mkdir(parents=True,exist_ok=True)
    proc=subprocess.run(['pdftoppm','-scale-to','1500','-png',str(pdf),str(folder/'page')],capture_output=True,text=True)
    if proc.returncode:raise RuntimeError(proc.stderr)
    pages=sorted(folder.glob('page-*.png'))
    for start in range(0,len(pages),12):
        subset=pages[start:start+12];sheet=Image.new('RGB',(1000,((len(subset)+3)//4)*375),(230,220,205));draw=ImageDraw.Draw(sheet)
        for j,path in enumerate(subset):
            im=Image.open(path);im.thumbnail((244,345));x=(j%4)*250;y=(j//4)*375
            sheet.paste(im,(x+(250-im.width)//2,y+22));draw.text((x+8,y+4),f'{key} | {start+j+1}',fill='black')
        sheet.save(folder/f'contact-{start//12+1:02d}.jpg')
    info=json.loads(pdf.with_suffix('.build.json').read_text(encoding='utf-8'))
    return {'key':key,'pdf':str(pdf),'pages':len(pages),'text_per_page':info['text_characters_per_page'],'images':str(folder)}

with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    futures=[pool.submit(run,f) for f in files]
    for future in concurrent.futures.as_completed(futures):
        result=future.result();print(json.dumps(result),flush=True)

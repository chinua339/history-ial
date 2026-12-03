from pathlib import Path
import argparse, subprocess
from PIL import Image, ImageDraw
ap=argparse.ArgumentParser(); ap.add_argument('folder',type=Path); args=ap.parse_args()
poppler=Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/native/poppler/Library/bin/pdftoppm.exe'
for pdf in args.folder.glob('*.pdf'):
    kind='companion' if 'Recall' in pdf.name else 'reading'
    out=args.folder/('pages-'+kind);out.mkdir(exist_ok=True)
    # Remove only this renderer's previous page images, so shorter revisions
    # cannot leave obsolete pages in the contact sheets.
    resolved=out.resolve();expected=args.folder.resolve()
    if not resolved.is_relative_to(expected):raise RuntimeError('Unsafe render output path')
    for pattern in ('page-*.png','contact-*.jpg'):
        for old in out.glob(pattern):
            if old.is_file():old.unlink()
    result=subprocess.run([str(poppler),'-scale-to','1050','-png',str(pdf),str(out/'page')],capture_output=True,text=True)
    if result.returncode: raise RuntimeError(result.stderr)
    images=sorted(out.glob('page-*.png'))
    for start in range(0,len(images),4):
        sheet=Image.new('RGB',(1500,2140),'#d6d1c9');draw=ImageDraw.Draw(sheet)
        for j,path in enumerate(images[start:start+4]):
            im=Image.open(path).convert('RGB'); im.thumbnail((730,1030))
            x=(j%2)*750+10;y=(j//2)*1070+25
            sheet.paste(im,(x,y));draw.text((x,y-18),path.stem,fill='black')
        sheet.save(out/f'contact-{start//4+1}.jpg')
    print(pdf.name,len(images),'pages rendered')

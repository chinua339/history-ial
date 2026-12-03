from pathlib import Path
import json,hashlib,sys,math
work=Path(__file__).resolve().parent
sys.path.insert(0,str(work/'vendor'))
from PIL import Image,ImageDraw
before=json.loads((work/'britain_07_11_pre_layout_hashes.json').read_text())
changed={}
for stem,old in before.items():
    pages=sorted((work/'review'/stem).glob('page-*.png'))
    changed[stem]=[int(f.stem.split('-')[-1]) for f in pages if old.get(f.name)!=hashlib.sha256(f.read_bytes()).hexdigest()]
    cols=7 if len(pages)>20 else 5
    out=Image.new('RGB',(cols*260,math.ceil(len(pages)/cols)*380),'#ccc5b8');d=ImageDraw.Draw(out)
    for i,f in enumerate(pages):
        pic=Image.open(f);pic.thumbnail((250,354))
        x=(i%cols)*260+5;y=(i//cols)*380+20
        out.paste(pic,(x,y));d.text((x,y-17),str(i+1),fill='black')
    out.save(work/'review'/stem/'britain_07_11_all_pages_contact.jpg')
(work/'britain_07_11_changed_pages.json').write_text(json.dumps(changed,indent=2))
print(json.dumps(changed,indent=2))

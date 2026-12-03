from pathlib import Path
from PIL import Image, ImageDraw
w=Path(__file__).parent
out=w/'britain_12_16_contact_strips'
out.mkdir(exist_ok=True)
stems=['13 - Women work and family','14 - Education and opportunity 1964-90','15 - Crime punishment and the state 1964-90','16 - Culture media and social change 1964-90']+[str(n)+' - Recall and reasoning' for n in range(12,16)]
count=0
for stem in stems:
    paths=sorted((w/'review'/stem).glob('contact-*.jpg'))
    for i in range(0,len(paths),3):
        group=paths[i:i+3]
        canvas=Image.new('RGB',(480*len(group),710),(255,248,234))
        draw=ImageDraw.Draw(canvas)
        draw.text((8,5),stem,fill=(0,0,0))
        for j,p in enumerate(group):
            im=Image.open(p)
            im.thumbnail((475,680))
            canvas.paste(im,(j*480,25))
        count+=1
        f=out/f'strip-{count:02}.png'
        canvas.save(f)
        print(f.name,stem,[p.name for p in group])

from pathlib import Path
import json, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageOps, ImageDraw

root=Path(__file__).parent
data=json.loads((root/'doc-snapshot.json').read_text(encoding='utf-8'))
selected=[x for x in data['images'] if 15680<=x['index']<=15685 or 29830<=x['index']<=29842 or x['index']>=71220]
def fetch(x):
    p=root/(str(x['index'])+'.png')
    try:
        urllib.request.urlretrieve(x['url'],p)
        im=Image.open(p).convert('RGB'); print(x['index'],im.size)
        im.thumbnail((800,1000))
        return x['index'],im
    except Exception as e: print(x['index'],type(e).__name__)
with ThreadPoolExecutor(max_workers=5) as pool: results=[x for x in pool.map(fetch,selected) if x]
for batch in range(0,len(results),4):
    group=results[batch:batch+4]
    canvas=Image.new('RGB',(1600,2100),'#eeeeee'); draw=ImageDraw.Draw(canvas)
    for n,(idx,im) in enumerate(group):
        x=(n%2)*800; y=(n//2)*1050
        draw.text((x+8,y+5),str(idx),fill='black'); canvas.paste(im,(x,y+25))
    canvas.save(root/('questions-'+str(batch//4)+'.jpg'))

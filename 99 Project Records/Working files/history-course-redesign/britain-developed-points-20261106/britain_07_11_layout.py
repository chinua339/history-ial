from pathlib import Path
import sys, json, hashlib
work=Path(__file__).resolve().parent
sys.path.insert(0,str(work/'vendor'))
from bs4 import BeautifulSoup
from PIL import Image,ImageDraw

patches={
'07 - Recall and reasoning.html':[
 ('p','The tutor should acknowledge every significant omission','break-inside:avoid'),
 ('div','A different historical problem','break-after:avoid'),
 ('p','Judgement. It was an important turning point','widows:3;orphans:3'),
],
'08 - Northern Ireland 1964-79.html':[
 ('p','Whyte found the worst local abuses','widows:3;orphans:3'),
],
'08 - Recall and reasoning.html':[
 ('p','Between 1969 and 1979 British governments','widows:3;orphans:3'),
 ('p','Explain how an action intended to restore order','break-inside:avoid'),
],
'09 - Thatcher domestic transformation 1979-90.html':[
 ('li','Incentives. High taxes on income','break-inside:avoid'),
 ('p','Different disturbances had different local triggers','break-inside:avoid'),
 ('p','The late-1980s boom increasingly strained capacity','widows:3;orphans:3'),
 ('p','Nationalisation had made the state the owner','widows:3;orphans:3'),
 ('p','Judgements of Thatcher’s domestic record are sharply','widows:3;orphans:3'),
],
'09 - Recall and reasoning.html':[
 ('p',"Thatcher's governments achieved substantial successes",'widows:3;orphans:3'),
 ('p','The following arguments illustrate transfer','break-inside:avoid'),
 ('div','Adapting the argument','break-after:avoid'),
],
'10 - Government unions and the miners strike.html':[
 ('p','Nor did law alone determine union power','widows:3;orphans:3'),
 ('p','Arthur Scargill was elected NUM president','widows:3;orphans:3'),
 ('p','This support helps explain why the strike lasted so long','widows:3;orphans:3'),
 ('p','The National Coal Board, or NCB','widows:3;orphans:3'),
],
'11 - Thatcher and the wider world.html':[
 ('p','The Falkland Islands lie in the South Atlantic','widows:3;orphans:3'),
 ('p','Trade can be obstructed even when tariffs have been','break-inside:avoid'),
 ('p','There were later changes in prison conditions without','widows:3;orphans:3'),
],
'11 - Recall and reasoning.html':[
 ('p','Recovery of the Falklands, the budget agreement and','break-inside:avoid'),
],
}

hashfile=work/'britain_07_11_pre_layout_hashes.json'
if not hashfile.exists():
    hashes={}
    for folder in sorted((work/'review').iterdir()):
        if folder.name[:2] not in {'07','08','09','10','11'}: continue
        hashes[folder.name]={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in folder.glob('page-*.png')}
    hashfile.write_text(json.dumps(hashes,indent=2),encoding='utf-8')

for filename,entries in patches.items():
    file=work/'candidate'/filename
    soup=BeautifulSoup(file.read_text(encoding='utf-8'),'html.parser')
    for tag,prefix,style in entries:
        matches=[n for n in soup.find_all(tag) if n.get_text(' ',strip=True).startswith(prefix)]
        if len(matches)!=1: raise ValueError((filename,prefix,len(matches)))
        matches[0]['style']=style
    file.write_text(str(soup),encoding='utf-8')
    print(filename,len(entries))
(work/'britain_07_11_layout_repairs.json').write_text(json.dumps(patches,ensure_ascii=False,indent=2),encoding='utf-8')

# Inspect apparent missing characters in full-page tool previews using true pixels.
samples=[('09 - Thatcher domestic transformation 1979-90',11,(90,70,710,150)),
 ('10 - Recall and reasoning',14,(90,70,710,270)),
 ('11 - Thatcher and the wider world',7,(90,70,710,160)),
 ('11 - Recall and reasoning',14,(90,70,710,840))]
out=Image.new('RGB',(800,1200),'#fff8ea'); draw=ImageDraw.Draw(out);y=0
for stem,page,box in samples:
    draw.text((10,y+5),stem+' p'+str(page),fill='black');y+=25
    crop=Image.open(work/'review'/stem/f'page-{page:02}.png').crop(box)
    out.paste(crop,(10,y));y+=crop.height+15
out.save(work/'britain_07_11_pixels_check.png')

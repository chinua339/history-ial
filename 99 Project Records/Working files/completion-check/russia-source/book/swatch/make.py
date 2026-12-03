from playwright.sync_api import sync_playwright
items=[("Mar 1921","Ban on factions","10th Party Congress passes “On Party Unity”: organised groups opposing the leadership are banned; breaking it means expulsion.","Disagreement now counts as disloyalty, the tool Stalin later uses against the Left and Right.","1.1 · 1.2 · 3.2"),
("Jan 1918","Constituent Assembly dissolved","SRs 410 seats against 175 Bolsheviks. Lenin closes it after a single meeting.","The end of any electoral route to power: the start of dictatorship.","1.1 ★ · June 2017 Q1(a)"),
("1919","Politburo over Sovnarkom","The Politburo (7–9 leaders) meets daily; the secret police is made answerable to it.","The Party has overtaken the state; “democratic centralism” exists in name only.","1.1 ★ · June 2025 Q1(b)"),
("Dec 1922 / 1924","USSR formed; 1924 Constitution","Federal in name, but Russia has 90% of the land and 72% of the population.","Form against reality: the republics are run from Moscow.","1.1 ★ centralisation")]
P={
"A · Bold & clean (black + red)":dict(page="#fbf3e4",ink="#111111",acc="#d62828",soft="#5a5248",line="#e8d9bf"),
"B · Dark mode (charcoal + neon)":dict(page="#1c1b1f",ink="#f5ecd7",acc="#ffd23f",soft="#c9c0ad",line="#3a3840"),
"C · Sunset (plum + coral + gold)":dict(page="#ffe9d6",ink="#3d1442",acc="#e8505b",soft="#7a4b6d",line="#f6c9a8"),
"D · Fresh (forest + lime + gold)":dict(page="#eef7e3",ink="#12372a",acc="#2a9d3f",soft="#4f6b5a",line="#cfe6bd"),
}
def html(name,c):
    rows=''.join(f'''<div class="it"><div class="d">{d}</div><div class="b"><div class="h">{h}</div><div class="c">{ct}</div><div class="i"><span>Why it matters:</span> {im}</div><div class="l">→ {l}</div></div></div>''' for d,h,ct,im,l in items)
    return f'''<html><head><style>
body{{margin:0;background:{c["page"]};color:{c["ink"]};font-family:"DejaVu Sans",sans-serif;padding:16mm 15mm}}
.top{{font-size:11pt;letter-spacing:.12em;text-transform:uppercase;color:{c["acc"]};font-weight:bold;margin-bottom:2mm}}
h1{{font-size:24pt;margin:0 0 7mm}}
.it{{display:flex;gap:6mm;padding:5mm 0;border-bottom:1.5px solid {c["line"]}}}
.d{{width:34mm;flex:none;font-size:17pt;font-weight:bold;color:{c["acc"]};line-height:1.15}}
.h{{font-size:17pt;font-weight:bold;margin-bottom:1.5mm}}
.c{{font-size:14pt;line-height:1.38;margin-bottom:2mm}}
.i{{font-size:12.5pt;line-height:1.38;color:{c["soft"]}}} .i span{{font-weight:bold;color:{c["acc"]}}}
.l{{font-size:10.5pt;margin-top:1.5mm;color:{c["soft"]};font-weight:bold}}
.tag{{position:absolute;top:6mm;right:15mm;font-size:12pt;font-weight:bold;background:{c["acc"]};color:{c["page"]};padding:1.5mm 3mm;border-radius:2mm}}
</style></head><body><div class="tag">{name}</div><div class="top">Russia Evidence Bank · 1.1</div><h1>Establishing control, 1917–24</h1>{rows}</body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":794,"height":1123})
    for i,(n,c) in enumerate(P.items()):
        pg.set_content(html(n,c)); pg.screenshot(path=f"s{i}.png")
    b.close()
from PIL import Image
ims=[Image.open(f"s{i}.png") for i in range(4)]; w,h=ims[0].size
M=Image.new('RGB',(w*2+20,h*2+20),(120,120,120))
for i,im in enumerate(ims): M.paste(im,((i%2)*(w+20),(i//2)*(h+20)))
M=M.resize((M.width*3//5,M.height*3//5)); M.save('/mnt/user-data/outputs/Evidence bank - layout and colour options.png')

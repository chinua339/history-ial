import sys, re; sys.path.insert(0,'bank')
from data import SECTIONS
C=dict(page="#fff8ea",ink="#111111",acc="#ef233c",soft="#5a5248",line="#f3dcb5")
def split(c):
    m=re.match(r'\s*<b>(.*?)</b>\s*[:,]?\s*(.*)$', c, re.S)
    if not m: return '', c
    rest=m.group(2).strip().lstrip('.,;: ')
    if rest[:1].islower(): rest=rest[0].upper()+rest[1:]
    return m.group(1), rest
def item(it):
    i,d,c,imp,l=it; h,rest=split(c)
    return f'<div class="it"><div class="d">{d}<div class="id">{i} ☐☐☐</div></div><div class="b"><div class="h">{h}</div><div class="c">{rest}</div><div class="i"><span>Why it matters:</span> {imp}</div><div class="l">→ {l}</div></div></div>'
css=f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><style>
html,body{{background:{C["page"]};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{margin:0;color:{C["ink"]};font-family:"DejaVu Sans",sans-serif}}
.top{{font-size:10.5pt;letter-spacing:.12em;text-transform:uppercase;color:{C["acc"]};font-weight:bold;margin:0 0 1mm}}
h1{{font-size:26pt;margin:0 0 4mm}} h2{{font-size:21pt;margin:0 0 4mm}}
.sec{{break-before:page}}
.it{{display:flex;gap:6mm;padding:4.6mm 0;border-bottom:1.5px solid {C["line"]};break-inside:avoid}}
.d{{width:34mm;flex:none;font-size:15pt;font-weight:bold;color:{C["acc"]};line-height:1.15}}
.id{{font-size:9pt;color:{C["soft"]};margin-top:2mm;font-weight:bold}}
.h{{font-size:16.5pt;font-weight:bold;margin-bottom:1.4mm;line-height:1.2}}
.c{{font-size:13.5pt;line-height:1.38;margin-bottom:2mm}}
.i{{font-size:12pt;line-height:1.38;color:{C["soft"]}}} .i span{{font-weight:bold;color:{C["acc"]}}}
.l{{font-size:10pt;margin-top:1.5mm;color:{C["soft"]};font-weight:bold}}
.how p{{font-size:13pt;line-height:1.45;margin:0 0 3mm}} .how b{{color:{C["acc"]}}}
</style></head><body>'''
n=sum(len(s[3]) for s in SECTIONS)
intro=f'''<div class="top">Edexcel IAL History · WHI01/1D Britain 1964–90</div><h1>Britain Evidence Bank</h1>
<div class="how"><p>These are the <b>{n} facts</b> you must know cold for Paper 1. Each has a <b>date</b>, a <b>heading</b>, <b>what happened</b> and <b>why it matters</b>, with the topics it links to underneath.</p>
<p><b>Read and check, every day (15–20 minutes):</b></p>
<p>1. Cover everything to the right of the date. Say the heading, what happened and why it matters.</p>
<p>2. Uncover and check. You are only right if you had the <b>key number, date or name</b>.</p>
<p>3. Tick a box (☐) when you get it fully right on a different day. Three ticks: learned, so test it weekly.</p>
<p><b>The exam:</b> Paper 1 is two essays from four, each assessing a historian’s view (“Assess this view”). Use these facts to <b>test the view</b>: agree, challenge, and reach a judgement with clear criteria. Cover the whole date range in the question.</p>
<p style="font-size:10pt;color:#5a5248">Facts come from Stewart (2010) and Clayton (2010) unless marked † (standard facts the textbooks lack, mainly education and crime). Past questions are in <i>03 Past Papers/Unit 1 Britain</i>.</p></div>'''
body=css+intro
for code,title,lab,items in SECTIONS:
    body+=f'<div class="sec"><div class="top">{lab}</div><h2>{title}</h2>'+''.join(item(x) for x in items)+'</div>'
open('bank/bank.html','w').write(body+'</body></html>'); print(n)

import sys, re; sys.path.insert(0,'bank')
from data2 import CORE, SECTIONS
C=dict(page="#fbf3e4",ink="#111111",acc="#d62828",soft="#5a5248",line="#e8d9bf")
def split(c):
    m=re.match(r'\s*<b>(.*?)</b>\s*[:,]?\s*(.*)$', c, re.S)
    if not m: return '', c
    rest=m.group(2).strip().lstrip('.,;: ')
    if rest[:1].islower() or rest[:1] in '(“"': rest=rest[0].upper()+rest[1:] if rest[:1].islower() else rest
    return m.group(1), rest
def item(it):
    i,d,c,imp,l=it
    h,rest=split(c)
    star='<span class="st">★</span>' if '★' in l else ''
    return f'<div class="it"><div class="d">{d}{star}<div class="id">{i} ☐☐☐</div></div><div class="b"><div class="h">{h}</div><div class="c">{rest}</div><div class="i"><span>Why it matters:</span> {imp}</div><div class="l">→ {l}</div></div></div>'
css=f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><style>
@page{{size:A4;margin:16mm 15mm 17mm 15mm}}
html,body{{background:{C["page"]};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{margin:0;color:{C["ink"]};font-family:"DejaVu Sans",sans-serif}}
.top{{font-size:10.5pt;letter-spacing:.12em;text-transform:uppercase;color:{C["acc"]};font-weight:bold;margin:0 0 1mm}}
h1{{font-size:26pt;margin:0 0 4mm}} h2{{font-size:21pt;margin:0 0 4mm;padding-top:1mm}}
.sec{{break-before:page}} .meta{{font-size:11pt;color:{C["soft"]};margin:-2mm 0 4mm}}
.it{{display:flex;gap:6mm;padding:4.6mm 0;border-bottom:1.5px solid {C["line"]};break-inside:avoid}}
.d{{width:34mm;flex:none;font-size:16pt;font-weight:bold;color:{C["acc"]};line-height:1.15}}
.st{{color:{C["acc"]};margin-left:1.5mm}}
.id{{font-size:9pt;color:{C["soft"]};margin-top:2mm;letter-spacing:.06em;font-weight:bold}}
.h{{font-size:16.5pt;font-weight:bold;margin-bottom:1.4mm;line-height:1.2}}
.c{{font-size:13.5pt;line-height:1.38;margin-bottom:2mm}} .c b{{font-weight:bold}}
.i{{font-size:12pt;line-height:1.38;color:{C["soft"]}}} .i span{{font-weight:bold;color:{C["acc"]}}}
.l{{font-size:10pt;margin-top:1.5mm;color:{C["soft"]};font-weight:bold}}
.how p{{font-size:13pt;line-height:1.45;margin:0 0 3mm}} .how b{{color:{C["acc"]}}}
.rule{{font-size:12.5pt;line-height:1.45;margin:0 0 2.5mm}}
</style></head><body>'''
intro='''<div class="top">Edexcel IAL History · WHI02/1C Russia 1917–91</div><h1>Russia Evidence Bank</h1>
<div class="how"><p>These are the <b>94 facts</b> you must know cold for Paper 2. Each one has a <b>date</b>, a <b>heading</b>, <b>what happened</b> and <b>why it matters</b>, with the topics it links to underneath.</p>
<p><b>Read and check, every day (15–20 minutes):</b></p>
<p>1. Cover everything to the right of the date. Say the heading, what happened and why it matters.</p>
<p>2. Uncover and check. You are only right if you had the <b>key number, date or name</b>.</p>
<p>3. Tick a box (☐) when you get it fully right on a different day. Three ticks: learned, so test it weekly.</p>
<p><b>Order:</b> learn the <b>Core</b> facts first (C1–C17); they prove questions across every theme. ★ marks a Section A source area: know these best.</p></div>
<h2 style="margin-top:6mm">The exam rules this bank serves</h2>
<p class="rule"><b style="color:#d62828">Q1(a), value (10 marks):</b> use these facts to <i>support</i> what the source says. Write only about value; limitations score nothing.</p>
<p class="rule"><b style="color:#d62828">Q1(b), weight (15 marks):</b> use facts to confirm <i>and</i> challenge the source, then judge how much weight it can bear.</p>
<p class="rule"><b style="color:#d62828">Essays (25 marks):</b> cover the whole date range and compare leaders or periods directly.</p>
<p class="rule" style="font-size:10pt;color:#5a5248;margin-top:6mm">Figures come from the textbook (<i>Communist States in the 20th Century</i>, Pearson 2015) unless marked † (a standard fact the textbook lacks). [TB fix] marks a corrected textbook error. Past questions are in <i>03 Past Papers/Unit 2 Russia</i>.</p>'''
body=css+intro
body+='<div class="sec"><div class="top">Learn these first</div><h2>Core facts</h2><div class="meta">These prove questions across all four themes.</div>'+''.join(item(x) for x in CORE)+'</div>'
for code,title,core,items in SECTIONS:
    body+=f'<div class="sec"><div class="top">Section {code} · {core}</div><h2>{title.replace(" ★","")}</h2>'+''.join(item(x) for x in items)+'</div>'
body+='</body></html>'
open('bank3/bank3.html','w').write(body)
print(len(CORE)+sum(len(s[3]) for s in SECTIONS))

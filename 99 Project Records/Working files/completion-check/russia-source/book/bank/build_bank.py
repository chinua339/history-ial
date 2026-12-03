import sys; sys.path.insert(0,'bank')
from data2 import CORE, SECTIONS
def row(it, core=False):
    i,d,c,imp,u = it
    star = ' class="srcrow"' if ('★' in u) else ''
    return f'<tr{star}><td class="id">{i}</td><td class="dt">{d}</td><td class="evd">{c}</td><td class="sg">{imp}</td><td class="lk">{u}</td><td class="tk">☐☐☐</td></tr>'
def table_one(items, cap='', brk=False, extra=''):
    return (f'<table class="bank"' + (' style="break-before:page"' if brk else '') + extra + f'>{cap}<thead><tr><th style="width:5%">#</th><th style="width:11%">Date</th><th style="width:37%">Content</th><th style="width:25%">Importance</th><th style="width:16%">Topic links</th><th style="width:6%">✓</th></tr></thead><tbody>'
            + ''.join(row(x) for x in items) + '</tbody></table>')
css = '''<style>
table.bank{font-size:8.6pt;line-height:11.6pt;margin:2mm 0 4mm}
table.bank td{padding:1.5mm 1.8mm}
table.bank td.id{font-weight:bold;color:var(--sec);white-space:nowrap}
table.bank td.dt{font-weight:bold;color:var(--navy);white-space:normal}
table.bank td.lk{font-size:7.9pt;color:var(--sec);font-weight:bold}
table.bank td.evd b{color:var(--navy)}
table.bank td.evd{color:var(--ink)}
table.bank td.sg{color:#3a3128}
table.bank .use{margin-top:1mm;font-size:7.8pt;color:var(--sec);font-weight:bold}
table.bank td.tk{color:#b08a55;font-size:9pt;letter-spacing:1px}
table.bank tr.srcrow td.id{border-left:3px solid var(--src)}
caption{text-align:left;caption-side:top}
caption h2{margin-top:6mm}
.secmeta{font-size:8.8pt;color:var(--muted);margin:-1mm 0 1mm}
</style>'''
BREAKS=set()
def table(items, cap='', brk=False):
    if not cap: return table_one(items)
    a = table_one(items[:2], cap, brk, ' style="break-inside:avoid;margin-bottom:0"')
    b = table_one(items[2:], '', False, ' style="margin-top:0"') if len(items)>2 else ''
    return a + b.replace('<thead>','<thead style="visibility:collapse">',1)
intro = open('bank/intro.html').read()
body = css + intro
body += '<h2 class="page-break">Core repeaters: learn these first</h2><p class="secmeta">These 17 items carry evidence into many different questions. Each section below points back to the ones it uses (e.g. “Core: C1, C2”).</p>' + table(CORE)
for code,title,core,items in SECTIONS:
    th={'1':'#e4572e','2':'#e08e00','3':'#c2185b','4':'#1e9e5a'}[code[0]]
    body += f'<div style="--sec:{th}">' + table(items, f'<caption><h2>{code} | {title}</h2><p class="secmeta">{core} · then these section items:</p></caption>', code in BREAKS) + '</div>'
body += '<p class="small"><b>Sources and checks:</b> figures are from the textbook (<i>Communist States in the 20th Century</i>, Pearson 2015, Russia section) unless marked † (standard facts beyond the textbook, used where the textbook is thin, especially 1985–91). [TB fix] marks a corrected textbook error. Estimates such as famine and Cheka deaths are labelled as estimates. Past-question references come from the papers in <i>03 Past Papers/Unit 2 Russia</i>. Self-checked against the textbook text; not yet independently reviewed.</p>'
open('bank/body1.html','w').write(body)
n = len(CORE)+sum(len(s[3]) for s in SECTIONS); print('items',n)

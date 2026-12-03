"""Compact booklet generator (design A). Usage: python3 gen/gen.py gen/s12.py
Spec module defines B = dict(...). Body markup per subsection is a list of lines:
  'P: text'  paragraph            'H: text' h3
  'D: Term|definition'  key term  'B: label|text' cause->consequence (green/grey bar)
  'L: text' limits                'J: text' judgement   'T: text' confusion
  'I: text' interpretation        'U: a | b | c' bullet list
  'C: a > b > c' causal chain     'S: question|reason1|reason2|counter' tutor scaffold
"""
import sys, os, importlib.util, html
EXTRA = '''<style>
.examq{border:1.5px solid var(--navy);border-radius:2mm;padding:2mm 3.5mm;margin:2mm 0 3mm;background:#f7ecda;break-inside:avoid}
.examq .lab{color:var(--navy)} .examq p{margin:0;font-weight:bold;color:var(--navy);font-size:10.4pt}
.must{background:#f6e6b4;border:1px solid #e3c77a;border-left:6px solid #b8860b;border-radius:0 2mm 2mm 0;padding:2mm 3.5mm;margin:2.5mm 0 3mm;break-inside:avoid}
.must .lab{color:#8a6408} .must ul{margin:0;padding-left:4.5mm} .must li{margin-bottom:.6mm}
.closebook{border:2.5px dashed var(--sec);border-radius:2mm;padding:2.2mm 3.5mm;margin:3mm 0 4mm;break-inside:avoid;background:#f7ecda}
.srcbox{break-inside:avoid}
.closebook .lab{color:var(--sec)} .closebook p{margin:0 0 1mm} .lines{border-bottom:1px solid #d9c49e;height:6.5mm}
.scaffold{border:1.5px solid var(--jud);border-radius:0 2mm 2mm 0;border-left:4px solid var(--jud);padding:2.4mm 3.8mm;margin:3mm 0 4mm;break-inside:avoid}
.scaffold .lab{color:var(--jud)} .scaffold p{margin:0 0 1.4mm} .fill{color:#9a8466;font-style:italic}
.tl{margin:2mm 0 4mm;break-inside:auto} .tl div{display:flex;gap:4mm;padding:1.4mm 0;border-bottom:1px solid var(--rule);break-inside:avoid}
.tl b{flex:none;width:30mm;color:var(--sec)} .tl.big b{font-size:12pt} .tl.big span{font-size:11pt}
.keyev{border:2px solid var(--navy);border-radius:2mm;padding:2.6mm 4mm;margin:4mm 0;break-inside:avoid}
.keyev .lab{color:var(--navy)} .keyev table{font-size:9pt;line-height:12.4pt;margin:1mm 0 0}
</style>'''
LEG = ('<div class="legend"><span><i style="background:var(--def)"></i>Black bar: key term</span><span><i style="background:var(--ben)"></i>Grey bar: cause → consequence</span>'
       '<span><i style="background:var(--lim)"></i>Red bar: limits and counter-evidence</span><span><i style="background:var(--jud-bg);border:1px solid #111"></i>Tan box: what the judgement depends on</span>'
       '<span><i style="background:var(--trap)"></i>Gold: common confusion</span><span><i style="background:var(--src)"></i>Dark red: ★ Section A source area</span></div>')

def box(cls, lab, inner):
    return f'<div class="{cls}"><span class="lab">{lab}</span>{inner}</div>'

def render_lines(lines):
    o = []
    for ln in lines:
        k, t = ln[:2], ln[3:].strip()
        if k == 'P:': o.append(f'<p>{t}</p>')
        elif k == 'H:': o.append(f'<h3>{t}</h3>')
        elif k == 'D:':
            term, d = t.split('|', 1); o.append(box('def', 'Key term', f'<p><b>{term}</b>: {d}</p>'))
        elif k == 'B:':
            lab, d = t.split('|', 1) if '|' in t else ('Cause → consequence', t)
            o.append(box('bar ben', lab, ''.join(f'<p>{x.strip()}</p>' for x in d.split(' // '))))
        elif k == 'L:': o.append(box('bar lim', 'Limits and counter-evidence', ''.join(f'<p>{x.strip()}</p>' for x in t.split(' // '))))
        elif k == 'J:': o.append(box('bar jud', 'What the judgement depends on', ''.join(f'<p>{x.strip()}</p>' for x in t.split(' // '))))
        elif k == 'T:': o.append(box('trap', 'Common confusion', t))
        elif k == 'I:': o.append(box('interp', 'Interpretation (attributed, not settled fact)', t))
        elif k == 'U:': o.append('<ul>' + ''.join(f'<li>{x.strip()}</li>' for x in t.split(' | ')) + '</ul>')
        elif k == 'C:': o.append('<div class="chain">' + '<i>→</i>'.join(f'<span>{x.strip()}</span>' for x in t.split(' > ')) + '</div>')
        elif k == 'S:':
            q, r1, r2, c = [x.strip() for x in t.split('|')]
            o.append(box('scaffold', 'Write it in your tutor’s structure: finish the grey parts (8 minutes, closed book)',
                f'<p><b>Question:</b> {q}</p><p><b>One reason why</b> {r1}</p><p>– <b>For example,</b> <span class="fill">[your evidence…]</span></p><p><b>This was important as</b> <span class="fill">[link back to the question…]</span></p>'
                f'<p><b>Another reason why</b> {r2}</p><p>– <b>For example,</b> <span class="fill">[…]</span></p><p><b>This was important as</b> <span class="fill">[…]</span></p>'
                f'<p><b>However, its importance was limited as</b> {c}</p><p>– <b>For example,</b> <span class="fill">[…]</span></p><p><b>This was important as</b> <span class="fill">[… → your judgement]</span></p>'))
        else: raise ValueError(ln)
    return '\n'.join(o)

def build(B):
    h = [EXTRA]
    star = f'<br><span class="star">★ Section A source area:</span> “{B["source_area"]}”' if B.get('source_area') else ''
    h.append(f'<h1>{B["code"]} | {B["title"]}</h1><div class="meta">Textbook: <i>Communist States in the 20th Century</i> (Pearson, 2015), {B["pages"]} | Specification: {B["spec"]}{star}</div>')
    h.append(box('target', 'Your target · how to use this booklet', '<b>Read one subsection → do its “Close the book” box from memory → check. Learn the gold “Must know” boxes cold; they match the Evidence Bank.</b><br>' + B['target']))
    h.append(box('plainbox', 'The idea in plain English', B['plain']))
    h.append('<div class="cards">' + ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in B['cards']) + '</div>' + LEG)
    if B.get('timeline'):
        h.append('<h3>Key dates</h3><div class="tl">' + ''.join(f'<div><b>{d}</b><span>{e}</span></div>' for d, e in B['timeline']) + '</div>')
    for s in B['subs']:
        st = ' <span class="star">★</span>' if s.get('star') else ''
        h.append(f'<h2><span class="n">{s["n"]}</span> {s["title"]}{st}</h2>')
        q, src = s['examq']
        h.append(box('examq', 'The exam question this section answers', f'<p>{q}</p><span class="small">{src}</span>'))
        h.append(box('must', 'Must know: learn these cold (Evidence Bank refs)', '<ul>' + ''.join(f'<li>{m}</li>' for m in s['must']) + '</ul>'))
        h.append(f'<p class="plainline"><b>In plain English:</b> {s["plain"]}</p>')
        h.append(render_lines(s['body']))
        h.append(box('closebook', 'Close the book: 2 minutes, then check', ''.join(f'<p>{i+1}. {p}</p><div class="lines"></div>' for i, p in enumerate(s['close']))))
    if B.get('source_box'):
        h.append(box('srcbox', '★ Section A source area: how to use this booklet in Q1(a) and Q1(b)', ''.join(f'<p>{x}</p>' for x in B['source_box'])))
    if B.get('compare'):
        h.append('<h3>Compare across leaders</h3><table><thead><tr>' + ''.join(f'<th>{c}</th>' for c in B['compare'][0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in B['compare'][1:]) + '</tbody></table>')
    h.append(box('keyev', f'Key evidence from {B["code"]}: reuse these across topics (all in the Evidence Bank)', '<table class="plainfirst"><thead><tr><th style="width:9%">Ref</th><th style="width:46%">Evidence</th><th>Also proves…</th></tr></thead><tbody>' + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in B['keyev']) + '</tbody></table>'))
    h.append(f'<h2>Section {B["code"]} summary</h2><div class="sum"><div class="cols">' + ''.join(f'<p><b>{a}:</b> {b}</p>' for a, b in B['summary']) + '</div></div>')
    h.append('<h2>Recall: answer from memory, then check</h2><ol>' + ''.join(f'<li>{q}</li>' for q, a in B['recall']) + '</ol>')
    h.append('<h3>Real past questions on this section (in <i>03 Past Papers/Unit 2 Russia</i>)</h3><table class="plainfirst"><thead><tr><th style="width:24%">Paper</th><th>Question focus</th></tr></thead><tbody>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in B['pastq']) + '</tbody></table>')
    if B.get('tryit'):
        t = B['tryit']
        h.append(box('eg', f'Try it: {t["label"]}', f'<p class="q">{t["q"]}</p><p>{t["how"]}</p>'))
        if t.get('model'):
            h.append('<p class="small"><b>Model paragraph:</b> authored teaching example, not an official mark scheme. Highlights: <span class="a">point / inference</span> · <span class="k">evidence and context</span> · <span class="an">analysis or provenance</span> · <span class="ev">judgement</span>.</p>')
            h.append('<div class="ans"><p>' + ' '.join(f'<span class="{c}">{x}</span>' for c, x in t['model']) + '</p></div>')
    h.append('<h3>Recall answers</h3><ol class="small">' + ''.join(f'<li>{a}</li>' for q, a in B['recall']) + '</ol>')
    h.append(f'<p class="small"><b>Coverage:</b> {B["coverage"]} <b>Checks:</b> self-checked against the textbook and specification; awaiting ChatGPT review.</p>')
    return '\n'.join(h)

if __name__ == '__main__':
    p = sys.argv[1]
    spec = importlib.util.spec_from_file_location('s', p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    d = 'b' + m.B['code'].replace('.', '')
    os.makedirs(d, exist_ok=True)
    open(f'{d}/body1.html', 'w').write(build(m.B))
    print(d)

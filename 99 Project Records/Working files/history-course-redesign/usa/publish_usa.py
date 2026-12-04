"""Publish finished USA chapters: daily READ/TEST copies, build.json version, dashboard list and course home.
Run after rendering. Chapters are listed in CHAPTERS; only those whose PDFs exist are published."""
from pathlib import Path
import json, shutil, html, urllib.parse
ROOT = Path(__file__).resolve().parents[4]
UNIT = ROOT / '03 Unit 3 - USA Civil Rights 1865-2009'
SRC = UNIT / '99 Reading Views and Course Sources'
DAILY = UNIT / '01 Lessons and Practice'
DASH = ROOT / '99 Project Records/Working files/start-here-browser-20261107/dashboard-pages/usa.html'
WIN = 'file:///C:/Users/chinu/Documents/Codex/History%20IAL/'
CHAPTERS = [
 ('00', 'Source questions - using two sources together', None),
 ('01', 'Free at last 1865-77', 'Recall and reasoning'),
 ('02', 'The triumph of Jim Crow 1883-c1900', 'Recall and reasoning'),
 ('03', 'Roosevelt and race relations 1933-45', 'Recall and reasoning'),
 ('04', 'The pressure for change 1954-65', 'Recall and reasoning'),
 ('05', 'Landmark laws and a divided movement 1964-68', 'Recall and reasoning'),
 ('06', 'Race relations and Obama c2000-09', 'Recall and reasoning'),
 ('07', 'The five themes 1865-2009', 'Recall and reasoning'),
]
def link(p):
    return WIN + urllib.parse.quote(str(p.relative_to(ROOT)).replace('\\', '/'))
rows = []
for num, title, comp in CHAPTERS:
    read = SRC / (f'{title}.pdf' if num == '00' else f'{num} - {title}.pdf')
    if not read.exists():
        continue
    if num == '00':
        dread = DAILY / f'00 GUIDE - {title}.pdf'
        shutil.copy2(read, dread); rows.append((num, title, dread, None)); continue
    dread = DAILY / f'{num}a READ - {title}.pdf'
    shutil.copy2(read, dread)
    dtest = None
    c = SRC / f'{num} - {comp}.pdf'
    if c.exists():
        dtest = DAILY / f'{num}b TEST - Recall and reasoning.pdf'; shutil.copy2(c, dtest)
    rows.append((num, title, dread, dtest))
for b in SRC.glob('*.build.json'):
    d = json.loads(b.read_text()); d['format_version'] = '1.4.2'
    d.setdefault('visual_review', ''); d['visual_review'] = '99 Project Records/Working files/history-course-redesign/usa/USA-REVIEW.md'
    b.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')
(DAILY / 'READ ME.txt').write_text('USA Civil Rights teaching course (built 4 December 2026). Read the numbered READ booklet, then use its matching TEST companion. 00 GUIDE explains the Section A two-source question. Editable sources are in 99 Reading Views and Course Sources. Availability of a chapter is not evidence that it has been studied.\n', encoding='utf-8')
# dashboard table
trs = ''.join(f'<tr><td>{html.escape(n)} · {html.escape(t.replace("-", "–") if n!="00" else t)}</td><td><a href="{link(r)}">Read</a>' + (f' · <a href="{link(te)}">Test</a>' if te else '') + '</td></tr>' for n, t, r, te in rows)
block = f'<!--USA-COURSE--><h2>Teaching course</h2><p>Read a chapter, cover it and explain it, then use its TEST companion. Built 4 December 2026 from the specification, official papers, the OCR textbook and David\'s notes.</p><table><tr><th>Chapter</th><th>Open</th></tr>{trs}</table><!--/USA-COURSE-->'
d = DASH.read_text(encoding='utf-8')
import re
if '<!--USA-COURSE-->' in d:
    d = re.sub(r'<!--USA-COURSE-->.*?<!--/USA-COURSE-->', block, d, flags=re.S)
else:
    d = d.replace('<h2>Where everything belongs</h2>', block + '<h2>Where everything belongs</h2>', 1)
d = d.replace('<p class="intro">Official papers and guidance, plus the earlier OCR textbook for supporting historical content.</p>', '<p class="intro">A teaching course built on the IAL specification, with official papers and the OCR textbook for supporting content.</p>')
DASH.write_text(d, encoding='utf-8')
# course home
items = ''.join(f'<li><b>{html.escape(n)}</b> <a href="{link(SRC / ((t + ".html") if n=="00" else f"{n} - {t}.html"))}">{html.escape(t)}</a>' + (f' · <a href="{link(SRC / f"{n} - Recall and reasoning.html")}">Recall and reasoning</a>' if te else '') + '</li>' for n, t, r, te in rows)
(SRC / 'USA - Course home.html').write_text(f'<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"/><meta content="width=device-width,initial-scale=1" name="viewport"/><title>USA - Course home</title><link href="assets/history.css" rel="stylesheet"/><style>:root{{--page:#fbf3e4;--red:#d62828;--yel:#b8860b}}</style></head><body><div class="page"><section class="opener"><div class="kicker">USA Civil Rights 1865–2009 · WHI03/1D</div><h1>Course home</h1><p class="standfirst">Paper 3: Section A, one compulsory question using two sources together (25 marks); Section B, one essay from two, each spanning at least two key topics (25 marks). Two hours; 2 hours 30 minutes with your 25% extra time.</p><ol>{items}</ol></section></div></body></html>', encoding='utf-8')
print('published', [r[0] for r in rows])

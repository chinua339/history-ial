"""Build the Superpower Relations course home, daily READ/TEST copies and dashboard page.

Re-run after each chapter is released. Only chapters whose reading and companion PDFs both
exist are listed as available; the rest are shown as in preparation.
python build_superpowers_course.py
"""
from pathlib import Path
from urllib.parse import quote
import json
import re
import shutil

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[3]
UNIT = ROOT / '04 Unit 4 - Superpower Relations 1943-90'
SRC = UNIT / '99 Reading Views and Course Sources'
DAILY = UNIT / '01 Lessons and Practice'
DASH = ROOT / '99 Project Records/Working files/start-here-browser-20261107/dashboard-pages/superpowers.html'
WIN = 'file:///C:/Users/chinu/Documents/Codex/History%20IAL/'

CHAPTERS = [
    ('01', 'From allies to rivals 1941-45', 'From allies to rivals, 1941–45', 'Topic 1'),
    ('02', 'The division of Europe 1945-49', 'The division of Europe, 1945–49', 'Topic 1'),
    ('03', 'The Cold War goes global 1949-53', 'The Cold War goes global, 1949–53', 'Topic 1'),
    ('04', 'Explaining the Cold War - the historians\' debate', 'Explaining the Cold War: the historians\' debate', 'Topic 1'),
    ('05', 'Peaceful coexistence and the Iron Curtain 1953-64', 'Peaceful coexistence and the Iron Curtain, 1953–64', 'Topic 2'),
    ('06', 'The bomb, Cuba and the Sino-Soviet split 1953-64', 'The bomb, Cuba and the Sino-Soviet split, 1953–64', 'Topic 2'),
    ('07', 'Stalemate - the balance of terror and war by proxy 1964-79', 'Stalemate: the balance of terror and war by proxy, 1964–79', 'Topic 3'),
    ('08', 'Detente 1969-79', 'Détente, 1969–79', 'Topic 3'),
    ('09', 'Renewed confrontation 1979-85', 'Renewed confrontation, 1979–85', 'Topic 4'),
    ('10', 'The end of the Cold War 1985-90', 'The end of the Cold War, 1985–90', 'Topic 4'),
]
GUIDE = ('Section A - historians\' interpretations', 'Section A: historians\' interpretations')


def url(path):
    return WIN + quote(str(path.relative_to(ROOT)).replace('\\', '/'))


def pages(pdf):
    return len(PdfReader(pdf).pages)


def main():
    rows, home_items, manifest = [], [], []
    total = 0
    for no, stem, title, topic in CHAPTERS:
        read_pdf = SRC / f'{no} - {stem}.pdf'
        test_pdf = SRC / f'{no} - Recall and reasoning.pdf'
        if read_pdf.exists() and test_pdf.exists():
            rp, tp = pages(read_pdf), pages(test_pdf)
            total += rp + tp
            daily_read = DAILY / f'{no}a READ - {stem}.pdf'
            daily_test = DAILY / f'{no}b TEST - Recall and reasoning.pdf'
            shutil.copyfile(read_pdf, daily_read)
            shutil.copyfile(test_pdf, daily_test)
            rows.append(f'<tr><td><b>{no}</b> · {title}</td><td><a href="{url(daily_read)}">Read</a></td>'
                        f'<td><a href="{url(daily_test)}">Recall / essay</a></td></tr>')
            home_items.append(
                f'<li><span class="number">{no}</span><div><h2>{title}</h2><p class="meta">{topic}</p><p>'
                f'<a href="{url(read_pdf.with_suffix(".html"))}">Read the lesson</a> · '
                f'<a href="{url(read_pdf)}">PDF · {rp} pages</a> · '
                f'<a href="{url(test_pdf.with_suffix(".html"))}">Recall and reasoning</a> · '
                f'<a href="{url(test_pdf)}">PDF · {tp} pages</a></p></div></li>')
            manifest.append({'chapter': no, 'title': title, 'status': 'available',
                             'reading_pages': rp, 'companion_pages': tp})
        else:
            rows.append(f'<tr><td><b>{no}</b> · {title}</td><td colspan="2" class="muted">In preparation</td></tr>')
            home_items.append(f'<li><span class="number">{no}</span><div><h2>{title}</h2>'
                              f'<p class="meta pending">{topic} · in preparation</p></div></li>')
            manifest.append({'chapter': no, 'title': title, 'status': 'pending'})
    guide_pdf = SRC / f'{GUIDE[0]}.pdf'
    guide_html = ''
    guide_row = ''
    if guide_pdf.exists():
        gp = pages(guide_pdf)
        total += gp
        daily_guide = DAILY / f'00 GUIDE - {GUIDE[0]}.pdf'
        shutil.copyfile(guide_pdf, daily_guide)
        guide_html = (f'<section class="start"><h2>{GUIDE[1]}</h2><p>How to answer the compulsory Section A question: '
                      f'reading two historians, testing them with your own knowledge and reaching a judgement.</p>'
                      f'<p><a href="{url(guide_pdf.with_suffix(".html"))}">Read the guide</a> · '
                      f'<a href="{url(guide_pdf)}">PDF · {gp} pages</a></p></section>')
        guide_row = (f'<tr><td><b>00</b> · {GUIDE[1]} (method guide)</td><td colspan="2">'
                     f'<a href="{url(daily_guide)}">Read the guide</a></td></tr>')
        manifest.append({'chapter': '00', 'title': GUIDE[1], 'status': 'available', 'pages': gp})
    available = sum(1 for m in manifest if m['status'] == 'available' and m['chapter'] != '00')
    status = (f'{available} of {len(CHAPTERS)} chapters are available'
              + (' with the Section A guide' if guide_pdf.exists() else '') + f' ({total} pages).')

    css = url(SRC / 'assets/history.css')
    home = f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"/><meta content="width=device-width,initial-scale=1" name="viewport"/><title>Superpower Relations — teaching course</title><link href="{css}" rel="stylesheet"/><style>:root{{--page:#fbf3e4;--red:#d62828}}body{{font-size:19px}}.home{{max-width:1040px;margin:auto;padding:54px 44px 80px}}.home header{{border-top:5px solid #111;padding-top:25px}}.intro{{max-width:760px}}.course-list{{list-style:none;padding:0;margin:38px 0}}.course-list li{{display:grid;grid-template-columns:58px 1fr;gap:20px;border-top:1px solid #cbbda5;padding:22px 0}}.number{{font:700 22px InterW,sans-serif;color:var(--red)}}.course-list h2{{font-size:22px;margin:0 0 10px}}.course-list p,.meta{{font:15px/1.7 InterW,sans-serif;margin:0}}.pending{{color:#756a59}}.start{{border-left:3px solid var(--red);padding-left:24px;max-width:760px;margin-top:30px}}a{{text-underline-offset:3px}}@media(max-width:650px){{.home{{padding:28px 24px}}.course-list li{{grid-template-columns:36px 1fr;gap:12px}}.course-list h2{{font-size:20px}}h1{{font-size:34px}}}}</style></head><body><main class="home"><header><p class="kicker">Pearson Edexcel International A Level History · WHI04/1C</p><h1>The World Divided: Superpower Relations, 1943–90</h1><p class="standfirst intro">How a wartime alliance became a forty-year confrontation, and how it ended.</p></header><div class="intro"><p>Begin without assumed knowledge. Learn a natural section, cover it and explain it freely, then use the recall-and-reasoning companion. Typos are fine.</p><p class="meta">{status} Chapters 1–4 teach the Section A interpretations topic (1943–53); chapters 5–10 teach the Section B topics (1953–90).</p></div><section class="start"><h2>Where to begin</h2><p>Start with chapter 01, section 1: the world in 1943.</p><p><a href="{url(SRC / '01 - From allies to rivals 1941-45.html')}">Begin chapter 01 →</a></p></section>{guide_html}<ol class="course-list">{''.join(home_items)}</ol><p class="meta">Scope: Issue 6 specification, printed pp. 51–52. Main sources: the tutor's Superpower Relations notes, the official papers, mark schemes and examiner reports, and standard historical knowledge where the notes are silent; the textbook was not available. Corrections are recorded in each chapter's notes. Original teaching, not a Pearson publication or proof of exam readiness.</p></main></body></html>
'''
    (SRC / 'Superpowers - Course home.html').write_text(home, encoding='utf-8')

    readme = DAILY / 'READ ME.txt'
    readme.write_text('Read the numbered lesson (a), then use its matching recall and reasoning companion (b). '
                      f'{status} Editable sources are in 99 Reading Views and Course Sources. '
                      'Availability does not mean the unit has been studied.\n', encoding='utf-8')

    dash = DASH.read_text(encoding='utf-8')
    dash = re.sub(r'<p class="intro">.*?</p>',
                  f'<p class="intro">Teaching course: {status} Built on 4 December 2026 from the tutor notes, '
                  'official papers and standard historical knowledge (the core textbook was not available).</p>', dash, count=1)
    block = (f'<h2 id="sp-lessons">Lessons in order</h2><p><a href="{url(SRC / "Superpowers - Course home.html")}">Open the course home</a></p>'
             f'<table><thead><tr><th>Chapter</th><th>Reading</th><th>Practice</th></tr></thead><tbody>{guide_row}{"".join(rows)}</tbody></table>')
    if '<h2 id="sp-lessons">' in dash:
        dash = re.sub(r'<h2 id="sp-lessons">.*?</tbody></table>', lambda m: block, dash, count=1, flags=re.S)
    else:
        dash = dash.replace('<h2>Where everything belongs</h2>', block + '<h2>Where everything belongs</h2>', 1)
    DASH.write_text(dash, encoding='utf-8')

    (ROOT / '99 Project Records/Working files/history-course-redesign/superpowers_course_manifest.json').write_text(
        json.dumps({'course': 'WHI04/1C Superpower Relations 1943-90', 'format_version': '1.4.2',
                    'summary': status, 'chapters': manifest}, ensure_ascii=False, indent=2), encoding='utf-8')
    print(status)


if __name__ == '__main__':
    main()

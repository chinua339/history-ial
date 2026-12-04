"""Add the mark-scheme core facts (recall-quiz/core_src.py) to the four personal revision banks.

Britain and Russia: append only. Existing entries, prompts and wording are untouched.
USA and Superpowers: create the first bank (entries.json + HTML) from the same facts.
Run from the project root:  python3 "99 Project Records/Working files/core-facts-20261204/add_core_to_banks.py"
Idempotent: it always starts from the copies saved in before/.
"""
from pathlib import Path
from html import escape
from collections import OrderedDict
import importlib.util, json, re, shutil

ROOT = Path.cwd()
WORK = Path(__file__).parent
QUIZ = ROOT / '99 Project Records/Working files/recall-quiz'
spec = importlib.util.spec_from_file_location('core', QUIZ / 'core_src.py')
core = importlib.util.module_from_spec(spec); spec.loader.exec_module(core)

BANKS = {
    'Britain': ROOT / '01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank',
    'Russia': ROOT / '02 Unit 2 - Russia 1917-91/02 Revision Banks/01 My Russia Revision Bank',
    'USA': ROOT / '03 Unit 3 - USA Civil Rights 1865-2009/02 Revision Banks/01 My USA Revision Bank',
    'Superpowers': ROOT / '04 Unit 4 - Superpower Relations 1943-90/02 Revision Banks/01 My Superpowers Revision Bank',
}
PAPER = {'Britain': 'WHI01/1D', 'Russia': 'WHI02/1C', 'USA': 'WHI03/1D', 'Superpowers': 'WHI04/1C'}
LONG = {'Britain': 'Britain 1964-90', 'Russia': 'Russia 1917-91', 'USA': 'USA Civil Rights 1865-2009',
        'Superpowers': 'Superpower Relations 1943-90'}
DATE = '2026-12-04'
NOTE = ('Core facts added 4 December 2026 from recurring mark-scheme indicative content. '
        'Not yet studied: learn and test them; inclusion is not a mastery claim.')

def slug(t):
    return 'core-' + re.sub(r'[^a-z0-9]+', '-', t.lower().replace('’', '')).strip('-')

def entries_for(unit):
    out = []
    for cid, c in core.CARDS.items():
        if c['unit'] != unit: continue
        out.append(dict(id=cid, session=DATE, core=True,
                        discussion_basis='Core fact added by Claude from mark-scheme analysis; not yet studied',
                        section=slug(c['topic']), topic=c['topic'], date=c['date'], title=c['title'],
                        evidence=c['evidence'], use=c['use'], limit=c['limit'],
                        source=f'Recurs in {PAPER[unit]} mark-scheme indicative content (2016–25); checked against standard published facts. See recall-quiz/core_src.py.'))
    return out

def articles(entries):
    groups = OrderedDict()
    for e in entries: groups.setdefault(e['section'], []).append(e)
    html = ''
    for sec, es in groups.items():
        html += (f'<section class="topic core" id="{sec}"><header class="topic-opening"><h2>Core facts: {escape(es[0]["topic"])}</h2>'
                 f'<p class="ctx small">{escape(NOTE)}</p></header>')
        for e in es:
            html += (f'<article class="bank-entry" id="{e["id"]}"><div class="entry-date">{escape(e["date"])}</div>'
                     f'<h3>{e["id"]} | {escape(e["title"])}</h3><p><b>Evidence.</b> {escape(e["evidence"])}</p>'
                     f'<p><b>Use.</b> {escape(e["use"])}</p><p><b>Careful.</b> {escape(e["limit"])}</p></article>')
        html += '</section>'
    links = ' · '.join(f'<a href="#{sec}">Core: {escape(es[0]["topic"])}</a>' for sec, es in groups.items())
    return html, links

def backup(path):
    dst = WORK / 'before' / path.relative_to(ROOT)
    if not dst.exists() and path.exists():
        dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(path, dst)
    return dst

report = {}
# ---------- Britain and Russia: append only ----------
for unit in ['Britain', 'Russia']:
    folder = BANKS[unit]; name = f'My {unit} Revision Bank'
    for p in [folder / 'entries.json', folder / f'{name}.html']: backup(p)
    base = WORK / 'before' / folder.relative_to(ROOT)
    data = json.loads((base / 'entries.json').read_text(encoding='utf-8'))
    html = (base / f'{name}.html').read_text(encoding='utf-8')
    old_ids = [e['id'] for e in data['entries']]
    new = entries_for(unit)
    assert not set(old_ids) & {e['id'] for e in new}
    data['entries'].extend(new)
    data['updated'] = DATE
    data['core_note'] = (f'{len(old_ids)} entries come from study; {len(new)} core facts (ids {new[0]["id"]}–{new[-1]["id"]}) '
                         'were added on 4 December 2026 from recurring mark-scheme content and are not yet studied.')
    (folder / 'entries.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    add, links = articles(new)
    marker = html.rfind('<section class="topic reference"'); assert marker > 0
    html = html[:marker] + add + html[marker:]
    html, n = re.subn(r'(<p class="topic-list">.*?)(</p>)', lambda m: m[1] + ' · ' + links + m[2], html, count=1, flags=re.S); assert n == 1
    html, n = re.subn(r'<b>(\d+) cumulative entries\.</b>',
                      lambda m: f'<b>{m[1]} entries from our study, plus {len(new)} core facts from the mark schemes (marked “Core facts”, not yet studied).</b>',
                      html, count=1); assert n == 1
    html = re.sub(r'(My revision \| (?:Updated )?)\d+ November 2026', r'\g<1>4 December 2026', html, count=1)
    (folder / f'{name}.html').write_text(html, encoding='utf-8')
    report[unit] = dict(kept=len(old_ids), added=len(new), first=new[0]['id'], last=new[-1]['id'])

# ---------- USA and Superpowers: first bank ----------
template = (WORK / 'before' / BANKS['Britain'].relative_to(ROOT) / 'My Britain Revision Bank.html').read_text(encoding='utf-8')
style = re.search(r'<style>.*?</style>', template, re.S)[0]
for unit in ['USA', 'Superpowers']:
    folder = BANKS[unit]; name = f'My {unit} Revision Bank'
    folder.mkdir(parents=True, exist_ok=True)
    if not (folder / 'assets').exists():
        shutil.copytree(BANKS['Britain'] / 'assets', folder / 'assets')
    new = entries_for(unit)
    data = dict(updated=DATE, scope='Core facts only so far; add your own entries as you study.',
                update_note=NOTE, entries=new)
    (folder / 'entries.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    add, links = articles(new)
    page = (f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{name}</title><link rel="stylesheet" href="assets/history.css">{style}</head><body><main class="page">'
            f'<section class="opener intro"><div class="kicker">{LONG[unit]} | My revision | Started 4 December 2026</div>'
            f'<h1>My {unit}<br>Revision Bank</h1><p class="standfirst">Evidence and arguments to use in essays and source answers.</p>'
            f'<div class="summary"><p><b>{len(new)} core facts from the mark schemes.</b> These are the facts that recur in the official '
            f'indicative content for {PAPER[unit]} (2016–25). They are a starting point, not yet studied. Add your own entries as you work through the chapters.</p>'
            f'<p>Each entry gives the <b>evidence</b>, how to <b>use</b> it in an argument, and a <b>careful</b> note: a limit, or a slip in a mark scheme corrected.</p></div>'
            f'<h2>Find the evidence</h2><p class="topic-list">{links}</p></section>{add}'
            f'<section class="topic reference"><h2>Sources</h2><p>Selected from the indicative content of every {PAPER[unit]} mark scheme in the project '
            f'(text in 99 Project Records/Working files/archive-audit/text), and checked against standard published facts and the course chapters. '
            f'Figures marked “approx.” are rounded or estimates.</p></section></main></body></html>')
    (folder / f'{name}.html').write_text(page, encoding='utf-8')
    readme = folder.parent / 'READ ME.txt'
    if readme.exists():
        readme.write_text(f'Your {unit} revision bank is in "01 {name}". It starts with core facts from the mark schemes (4 December 2026); add your own entries as you study.\n', encoding='utf-8')
    report[unit] = dict(created=len(new))

(WORK / 'banks-report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(report))

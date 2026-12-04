"""Build the History IAL START HERE page from what is actually in the folder.

Run:  python build_start_page.py            (writes dashboard-pages/home.html)
The study reader (serve_study.py) also calls render() on every visit, and the
30-minute GitHub sync runs this script, so the page follows the folder.

Everything is discovered from the files: chapters, guides, revision banks,
past-paper indexes, answers, essay markers (.url files), exam guides, the
study log and the "Where study resumes" section of CURRENT-STATUS.md.
start-page.json holds only things that are not files (online tools, tutor
documents, exam dates) and fallback page numbers for the exam guide.
Standard library only. Output is deterministic, so an unchanged folder gives
an unchanged file (no needless sync commits).
"""
from pathlib import Path
from urllib.parse import quote
import html
import json
import re
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE / 'dashboard-pages' / 'home.html'
ROOT_PAGE = ROOT / '00 START HERE.html'   # the one start page at the top of the folder (double-click it)
CONFIG = HERE / 'start-page.json'
SHARED = ROOT / '05 Shared Guides and Study Log'
GUIDE = SHARED / '01 Exam Method' / 'History IAL - Exam question guide (every paper).pdf'
HOWTO = SHARED / '01 Exam Method' / 'History IAL - How to answer every question.pdf'
STATUS = ROOT / '99 Project Records' / 'Shared Handover' / 'CURRENT-STATUS.md'
SESSIONS = SHARED / '03 Study Session Log' / 'sessions.json'
SKIP_DIRS = {'assets', 'fonts', '.git'}

esc = lambda s: html.escape(str(s), quote=True)


GITHUB = 'https://github.com/chinua339/history-ial/'
PHONE = False   # True while rendering the phone version: links go to the files on GitHub
PHONE_OUT = HERE / 'phone' / 'History start page.html'
PHONE_URL_FILE = HERE / 'phone' / 'artifact-url.txt'


def phone_target(path):
    """On GitHub an HTML file shows as code, so point index pages at their folder instead."""
    path = Path(path)
    if path.name in ('00 START HERE.html', '00 Past papers index.html', 'Archive index.html',
                     '00 Archive index.html', '00 Project records.html'):
        if path.name == '00 START HERE.html' and path.parent.name.startswith('0') and 'Unit' in path.parent.name:
            return path.parent / '01 Lessons and Practice'
        return path.parent
    return path


def href(path):
    """Link relative to the folder root (the page is served at <root>/00 START HERE.html)."""
    if PHONE:
        path = phone_target(path)
        kind = 'blob' if path.suffix else 'tree'
        return GITHUB + kind + '/main/' + quote(Path(path).relative_to(ROOT).as_posix(), safe='/')
    return quote(Path(path).relative_to(ROOT).as_posix(), safe='/')


def link(path, label, cls=''):
    if PHONE and Path(path).suffix.lower() == '.html' and phone_target(path) == Path(path):
        return ''   # reading views only work on the laptop
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{href(path)}">{esc(label)}</a>'


def page_link(path, page, label, cls=''):
    """A link to one page of a PDF (the laptop reader opens at that page; GitHub can't)."""
    c = f' class="{cls}"' if cls else ''
    if PHONE:
        return f'<a{c} href="{href(path)}">{esc(label)} <small>p.&nbsp;{page}</small></a>'
    return f'<a{c} href="{href(path)}#page={page}">{esc(label)}</a>'


def ext_link(url, label, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{esc(url)}">{esc(label)}</a>'


def files(folder, suffixes=('.pdf', '.html')):
    if not folder.is_dir():
        return []
    return sorted((p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in suffixes
                   and not p.name.startswith('.') and '.build.' not in p.name), key=lambda p: p.name.lower())


def url_shortcuts(folder):
    """(title, url) for every .url shortcut under folder, de-duplicated by URL."""
    seen, found = set(), []
    if not folder.is_dir():
        return found
    for p in sorted(folder.rglob('*.url')):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        m = re.search(r'^URL=(\S+)', p.read_text(encoding='utf-8', errors='ignore'), re.M)
        if m and m.group(1) not in seen:
            seen.add(m.group(1))
            title = re.sub(r'^\d+\s*', '', p.stem).split(' - ')[0].strip()
            found.append((title[:1].upper() + title[1:], m.group(1)))
    return found


# ---------- chapters ----------
CH = re.compile(r'^(\d{2})([ab])\s+(READ|TEST)\s+-\s+(.+)$')
EXTRA = re.compile(r'^00\s+(GUIDE|MAP|STORY)\s+-\s+(.+)$')


def chapters(unit_dir):
    lessons = unit_dir / '01 Lessons and Practice'
    chs, extras = {}, []
    for p in files(lessons):
        m = CH.match(p.stem)
        if m:
            chs.setdefault(m.group(1), {})['read' if m.group(3) == 'READ' else 'test'] = p
            if m.group(3) == 'READ':
                chs[m.group(1)]['title'] = m.group(4)
            continue
        m = EXTRA.match(p.stem)
        if m:
            extras.append((m.group(1).title(), m.group(2), p))
    return [(n, chs[n]) for n in sorted(chs)], extras


# ---------- revision banks ----------
def bank_items(unit_dir):
    """One link per document: PDF if there is one, else the HTML reading view."""
    folder = unit_dir / '02 Revision Banks'
    by_stem = {}
    if folder.is_dir():
        for p in sorted(folder.rglob('*')):
            if (p.is_file() and p.suffix.lower() in ('.pdf', '.html') and '.build.' not in p.name
                    and not any(part in SKIP_DIRS for part in p.relative_to(folder).parts)):
                key = (p.parent, p.stem)
                if key not in by_stem or p.suffix.lower() == '.pdf':
                    by_stem[key] = p
    items = sorted(by_stem.values(), key=lambda p: (0 if 'My ' in p.stem else 1 if 'Recall' in p.stem else 2, p.as_posix().lower()))
    return items


def main_bank(items):
    for p in items:
        if p.stem.startswith('My ') and p.suffix == '.pdf':
            return p
    return items[0] if items else None


def recall_first(items):
    for p in items:
        if 'Recall first' in p.stem:
            return p
    return None


def answers_count(unit_dir):
    folder = unit_dir / '03 My Answers and Feedback'
    if not folder.is_dir():
        return 0
    return sum(1 for p in folder.iterdir() if re.match(r'\d{4}-\d{2}-\d{2}', p.name))


# ---------- exam guide page numbers ----------
_guide_cache = {}


def guide_pages(units):
    """Find the page where each paper's research section starts. Needs pdftotext; else uses start-page.json."""
    pages = {u['key']: u.get('guide_page', 1) for u in units}
    if not GUIDE.is_file():
        return pages
    stamp = GUIDE.stat().st_mtime
    if _guide_cache.get('stamp') == stamp:
        return _guide_cache['pages']
    tool = shutil.which('pdftotext')
    if tool:
        try:
            text = subprocess.run([tool, '-layout', str(GUIDE), '-'], capture_output=True, timeout=30,
                                  **({'creationflags': 0x08000000} if sys.platform == 'win32' else {})).stdout.decode('utf-8', 'ignore')
            texts = text.split('\f')
            for u in units:
                pattern = re.compile(r'^\s*\d+\s+' + re.escape(u['guide_section']), re.M)
                hit = next((n for n, page in enumerate(texts, 1) if pattern.search(page)), None)
                if hit:
                    pages[u['key']] = hit
        except (OSError, subprocess.SubprocessError):
            pass
    _guide_cache.update(stamp=stamp, pages=pages)
    return pages


# ---------- status and study log ----------
def md_inline(text):
    text = esc(text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    text = re.sub(r'`(.+?)`', r'\1', text)
    return text


def resume_points():
    if not STATUS.is_file():
        return []
    text = STATUS.read_text(encoding='utf-8', errors='ignore')
    m = re.search(r'^## Where study resumes\s*\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    if not m:
        return []
    return [md_inline(line[2:].strip()) for line in m.group(1).splitlines() if line.startswith('- ')]


def study_totals():
    try:
        sessions = json.loads(SESSIONS.read_text(encoding='utf-8'))['sessions']
    except (OSError, ValueError, KeyError):
        return None
    hours = sum(float(s.get('estimated_hours') or 0) for s in sessions)
    dates = sorted({s.get('date') for s in sessions if s.get('date')})
    if not dates:
        return None
    h, mins = int(hours), round((hours - int(hours)) * 60)
    from datetime import date
    last = date.fromisoformat(dates[-1])
    return f'{h} h {mins:02d} min logged over {len(dates)} study days, most recently {last.day} {last:%B}.'


# ---------- page ----------
CSS = """
:root{--page:#fbf3e4;--ink:#111;--muted:#5d5446;--rule:#dccbaa;--soft:#f5e9d2;--red:#d62828;--gold:#b8860b}
*{box-sizing:border-box}
html{background:var(--page)}
body{margin:0;background:var(--page);color:var(--ink);font:17px/1.55 Georgia,"Times New Roman",serif}
main{max-width:1080px;margin:0 auto;padding:40px 32px 64px}
h1,h2,h3,.kicker,.btn,.chip,nav,summary,.days,.tile b,footer{font-family:"Segoe UI",system-ui,Arial,sans-serif}
a{color:var(--ink);text-decoration-color:var(--red);text-underline-offset:3px}
a:hover{color:var(--red)}
header{border-top:6px solid var(--red);padding-top:18px}
.kicker{font-size:12.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--red)}
h1{font-size:44px;line-height:1.05;margin:8px 0 6px;letter-spacing:-.02em}
.sub{color:var(--muted);margin:0}
h2{font-size:22px;margin:44px 0 14px;padding-bottom:8px;border-bottom:1px solid var(--rule)}
h3{font-size:22px;margin:4px 0 2px}
.countdown{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:26px 0 6px}
.tile{border:1px solid var(--rule);border-radius:8px;padding:12px 14px;background:var(--soft)}
.tile b{display:block;font-size:15px}
.tile span{font-size:14px;color:var(--muted)}
.days{font-size:26px;font-weight:700;line-height:1.1;margin-top:4px}
.days small{font-size:13px;font-weight:600;color:var(--muted)}
.note{font-size:14.5px;color:var(--muted);margin:6px 0 0}
.resume{border-left:4px solid var(--red);background:var(--soft);padding:14px 20px;border-radius:0 8px 8px 0}
.resume ul{margin:6px 0 8px;padding-left:20px}.resume li{margin:4px 0}
.tools{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
.tool{border:1px solid var(--rule);border-radius:8px;padding:16px 18px}
.tool h3{font-size:18px}.tool p{margin:4px 0 10px;font-size:15.5px;color:var(--muted)}
.btn{display:inline-block;font-size:14.5px;font-weight:650;text-decoration:none;border:1.5px solid var(--ink);border-radius:6px;padding:6px 12px;margin:3px 6px 3px 0;background:var(--page)}
.btn:hover{background:var(--ink);color:var(--page)}
.btn.primary{background:var(--ink);color:var(--page)}.btn.primary:hover{background:var(--red);border-color:var(--red)}
.chip{display:inline-block;font-size:13.5px;font-weight:600;text-decoration:none;border-bottom:1.5px solid var(--red);margin:2px 12px 2px 0}
.units{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}
.unit{border:1px solid var(--rule);border-top:5px solid var(--ink);border-radius:8px;padding:18px 20px 12px}
.unit .meta{font-size:14.5px;color:var(--muted);margin:2px 0 10px}
.unit .row{margin:8px 0}
details{border-top:1px solid var(--rule);margin-top:10px;padding-top:8px}
summary{cursor:pointer;font-size:14.5px;font-weight:650;padding:2px 0}
summary::marker{color:var(--red)}
ol.ch{margin:8px 0 6px;padding-left:0;list-style:none;font-size:15.5px}
ol.ch li{display:flex;gap:10px;align-items:baseline;padding:5px 0;border-bottom:1px dotted var(--rule)}
ol.ch .n{font-family:"Segoe UI",Arial,sans-serif;font-weight:700;color:var(--red);min-width:22px;font-size:13.5px}
ol.ch .t{flex:1}
ol.ch .go{white-space:nowrap;font-family:"Segoe UI",Arial,sans-serif;font-size:13.5px;font-weight:600}
ol.ch .go a{margin-left:8px}
ul.plain{margin:6px 0;padding-left:18px;font-size:15.5px}ul.plain li{margin:4px 0}
.cols{display:grid;grid-template-columns:repeat(3,1fr);gap:8px 24px}
footer{margin-top:48px;border-top:1px solid var(--rule);padding-top:14px;font-size:13.5px;color:var(--muted)}
@media(max-width:820px){.countdown{grid-template-columns:repeat(2,1fr)}.units,.tools,.cols{grid-template-columns:1fr}}
@media(max-width:480px){main{padding:24px 16px 48px}h1{font-size:34px}.days{font-size:22px}ol.ch li{flex-wrap:wrap}}
"""

JS = """
(function(){var t=new Date();t.setHours(0,0,0,0);document.querySelectorAll('[data-date]').forEach(function(el){
var d=new Date(el.getAttribute('data-date')+'T00:00:00');var n=Math.round((d-t)/864e5);
el.innerHTML=n>1?n+' <small>days</small>':n===1?'Tomorrow':n===0?'Today':'<small>Done</small>';});})();
(function(){if(location.protocol!=='file:')return;var R=document.body.getAttribute('data-reader');
document.querySelectorAll('a[data-unit]').forEach(function(a){a.setAttribute('href',a.getAttribute('data-unit'));});
var go=function(){location.replace(R+'files/00%20START%20HERE.html');};
if(window.fetch&&R){fetch(R+'health',{mode:'no-cors',cache:'no-store'}).then(go).catch(function(){var b=document.getElementById('offline');if(b)b.hidden=false;});}})();
"""


def render():
    cfg = json.loads(CONFIG.read_text(encoding='utf-8'))
    units = cfg['units']
    pages = guide_pages(units)
    from datetime import date
    out = []
    w = out.append
    if PHONE:
        w('<title>History start page</title><meta name="claude:viewport-fit-sides" content="cover">'
          f'<style>{CSS}{PHONE_CSS}</style><main>')
        w('<p class="note phone">Phone version. Files open on GitHub (sign in to GitHub if asked). '
          'On the laptop, use 00 START HERE.html at the top of the History IAL folder.</p>')
    else:
        w('<!doctype html><html lang="en-GB"><head><meta charset="utf-8">'
          '<meta name="viewport" content="width=device-width,initial-scale=1">'
          f'<title>History IAL — Start here</title><style>{CSS}</style></head><body data-reader="{esc(reader_base())}"><main>')
    if not PHONE:
      w('<p id="offline" class="resume" hidden>The study reader isn\'t running, so PDFs open in your normal browser viewer. '
      'To start it, sign out and back in to Windows, or run Start-StudyBrowser.ps1 in 99 Project Records\\Working files\\start-here-browser-20261107.</p>')
    w('<header><div class="kicker">Pearson Edexcel International A Level History · January 2027</div>'
      '<h1>Start here</h1><p class="sub">Everything for your four History papers in one place.</p></header>')

    # Countdown
    w('<div class="countdown">')
    for u in units:
        d = date.fromisoformat(u['date'])
        w(f'<div class="tile"><b>{esc(u["name"])}</b><span>{d:%a} {d.day} {d:%b}</span>'
          f'<div class="days" data-date="{u["date"]}">{d.day} {d:%b}</div></div>')
    w('</div><p class="note">With your 25% extra time every paper is <b>2 h 30 min</b>: about 75 minutes for each 25-mark question.</p>')

    # Where you left off
    points, totals = resume_points(), study_totals()
    log_pdf = SHARED / '03 Study Session Log' / 'History Study Session Log.pdf'
    if points or totals:
        w('<h2>Pick up where you left off</h2><div class="resume">')
        if points:
            w('<ul>' + ''.join(f'<li>{p}</li>' for p in points) + '</ul>')
        if totals:
            w(f'<p class="note">{esc(totals)} ' + (link(log_pdf, 'Open the study log') if log_pdf.is_file() else '') + '</p>')
        w('</div>')

    # Tools
    w('<h2>Practise and check</h2><div class="tools">')
    markers = []
    for u in units:
        for title, url in url_shortcuts(ROOT / u['folder']):
            if 'marker' in title.lower():
                markers.append((u, url))
    for u, url in markers:
        w(f'<div class="tool"><h3>{esc(u["name"])} essay marker</h3><p>Type or photograph an answer to any past question. '
          f'It marks it against that question\'s mark scheme and examiner report and saves your scores.</p>'
          f'{ext_link(url, "Open the marker", "btn primary")}</div>')
    for t in cfg.get('tools', []):
        w(f'<div class="tool"><h3>{esc(t["title"])}</h3><p>{esc(t["text"])}</p>{ext_link(t["url"], "Open", "btn primary")}</div>')
    if GUIDE.is_file():
        w('<div class="tool"><h3>Exam research for each paper</h3><p>What each question asks, past-paper trends, '
          'grade boundaries and what to expect in January, paper by paper.</p>')
        w(link(GUIDE, 'Whole guide', 'btn primary'))
        for u in units:
            w(page_link(GUIDE, pages[u["key"]], "USA" if u["key"] == "usa" else u["key"].title(), 'btn'))
        w('</div>')
    if HOWTO.is_file():
        w('<div class="tool"><h3>How to answer every question</h3><p>A step-by-step plan for each of the eight question types, '
          'timed for 2 h 30 min, with a worked plan and a one-page checklist.</p>'
          f'{link(HOWTO, "Open the plans", "btn primary")}</div>')
    w('</div>')

    # Units
    w('<h2>Your four papers</h2><div class="units">')
    for u in units:
        udir = ROOT / u['folder']
        d = date.fromisoformat(u['date'])
        chs, extras = chapters(udir)
        banks = bank_items(udir)
        bank, recall = main_bank(banks), recall_first(banks)
        papers = udir / '04 Past Papers and Mark Schemes' / '00 Past papers index.html'
        answers = answers_count(udir)
        w(f'<section class="unit"><div class="kicker">Unit {u["number"]} · {esc(u["paper"])} · {d:%a} {d.day} {d:%B}</div>'
          f'<h3>{esc(u["name"])} {esc(u["years"])}</h3><p class="meta">{esc(u["format"])}</p><div class="row">')
        w(f'<a class="btn primary" href="{href(udir / "00 START HERE.html")}" data-unit="{href(udir / "01 Lessons and Practice")}/">Lessons</a>')
        if bank:
            w(link(bank, 'Revision bank', 'btn'))
        if papers.is_file():
            w(link(papers, 'Past papers', 'btn'))
        w('</div><div class="row">')
        if GUIDE.is_file():
            w(page_link(GUIDE, pages[u["key"]], 'Exam research', 'chip'))
        if recall:
            w(link(recall, 'Recall first', 'chip'))
        for title, url in url_shortcuts(udir):
            w(ext_link(url, title, 'chip'))
        w(link(udir / '03 My Answers and Feedback', f'My answers ({answers})' if answers else 'My answers', 'chip'))
        if u.get('tutor_doc'):
            w(ext_link(u['tutor_doc'], 'Tutor document', 'chip'))
        w('</div>')
        if chs or extras:
            w(f'<details><summary>{len(chs)} chapters' + (' and guides' if extras else '') + '</summary><ol class="ch">')
            for kind, title, p in extras:
                w(f'<li><span class="n">{kind[0]}</span><span class="t">{esc(title)}</span><span class="go">{link(p, "Open")}</span></li>')
            for n, c in chs:
                go = (link(c['read'], 'Read') if 'read' in c else '') + (link(c['test'], 'Test') if 'test' in c else '')
                w(f'<li><span class="n">{int(n)}</span><span class="t">{esc(c.get("title", "Chapter " + n))}</span><span class="go">{go}</span></li>')
            w('</ol></details>')
        more = [(p, p.stem) for p in banks if p not in (bank, recall)]
        more += [(p, p.stem) for p in files(udir / '05 Textbooks and Reading')]
        more += [(p, p.stem) for p in files(udir / '06 Specification and Exemplars')]
        if more:
            w('<details><summary>Textbooks, banks and exemplars</summary><ul class="plain">')
            w(''.join(f'<li>{link(p, label)}</li>' for p, label in more))
            w('</ul></details>')
        w('</section>')
    w('</div>')

    # Official documents and tutor
    spec = SHARED / '02 Specification and Official Guides'
    official = files(spec, ('.pdf', '.md'))
    archive = SHARED / '04 Full Exam Archive' / 'Archive index.html'
    w('<h2>Official documents and tutor</h2><div class="cols"><div><h3 style="font-size:16px">Official</h3><ul class="plain">')
    w(''.join(f'<li>{link(p, p.stem.replace("History IAL - ", ""))}</li>' for p in official))
    if archive.is_file():
        w(f'<li>{link(archive, "Every past paper (search)")}</li>')
    w('</ul></div><div><h3 style="font-size:16px">Tutor</h3><ul class="plain">')
    for u in units:
        if u.get('tutor_doc'):
            w(f'<li>{ext_link(u["tutor_doc"], u["name"] + " tutor document")}</li>')
    for t in cfg.get('tutor', []):
        w(f'<li>{ext_link(t["url"], t["title"])}</li>')
    w('</ul></div><div><h3 style="font-size:16px">Records</h3><ul class="plain">')
    log_html = SHARED / '03 Study Session Log' / 'History Study Session Log.html'
    for p, label in ((log_pdf, 'Study session log'), (log_html, 'Study log (reading view)'),
                     (SHARED / '00 START HERE.html', 'All shared guides'),
                     (ROOT / '90 Previous Versions' / '00 Archive index.html', 'Previous versions'),
                     (ROOT / '99 Project Records' / '00 Project records.html', 'Project records')):
        if p.is_file() or p.relative_to(ROOT).as_posix() == '05 Shared Guides and Study Log/00 START HERE.html':
            a = link(p, label)
            if a:
                w(f'<li>{a}</li>')
    w('</ul></div></div>')

    w('<footer>This page builds itself from the History IAL folder, so new chapters, banks, answers and guides '
      'appear here on their own.</footer>')
    if PHONE:
        w('</main><script>{' + JS.split('(function(){if(location.protocol')[0] + '}</script>')
    else:
        w(f'</main><script>{JS}</script></body></html>')
    return '\n'.join(out) + '\n'


PHONE_CSS = """
main{padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
*{min-width:0}body{overflow-x:clip}
.note.phone{margin:0 0 14px}
.btn small,.chip small{font-weight:500;opacity:.75}
:root[data-theme=dark]{--page:#1b1712;--ink:#f3ead9;--muted:#c2b49b;--rule:#4a4032;--soft:#2a231a;--red:#ff6b5e}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--page:#1b1712;--ink:#f3ead9;--muted:#c2b49b;--rule:#4a4032;--soft:#2a231a;--red:#ff6b5e}}
"""


def render_phone():
    """The phone version: same page, links to GitHub, written to phone/ for publishing as a private Artifact."""
    global PHONE
    PHONE = True
    try:
        return render()
    finally:
        PHONE = False


def reader_base():
    try:
        key = json.loads((HERE / 'browser.json').read_text(encoding='utf-8'))
        return f"http://127.0.0.1:{key['port']}/study-{key['key']}/"
    except (OSError, ValueError, KeyError):
        return ''


def build():
    text = render()
    changed = False
    for out in (OUT, ROOT_PAGE):
        old = out.read_text(encoding='utf-8') if out.is_file() else ''
        if text != old:
            out.write_text(text, encoding='utf-8', newline='\n')
            changed = True
    return changed


def build_phone():
    text = render_phone()
    PHONE_OUT.parent.mkdir(exist_ok=True)
    old = PHONE_OUT.read_text(encoding='utf-8') if PHONE_OUT.is_file() else ''
    if text != old:
        PHONE_OUT.write_text(text, encoding='utf-8', newline='\n')
        return True
    return False


if __name__ == '__main__':
    if '--phone' in sys.argv:
        print(('Updated ' if build_phone() else 'No change: ') + str(PHONE_OUT))
    else:
        changed = build()
        print(('Updated ' if changed else 'No change: ') + str(OUT))

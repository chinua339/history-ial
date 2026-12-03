"""Publish Russia chapters 10-13 (Claude Code, 1 December 2026).

Copies the checked release candidates into the course folder and daily READ/TEST copies,
updates the manifest, course home and browser dashboard, and verifies hashes and links.
Every file that is replaced or edited is first copied to previous-releases/.
"""
from pathlib import Path
from urllib.parse import quote, unquote, urlparse
import json, hashlib, shutil, datetime, re

sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
w = Path(__file__).resolve().parent
root = w.parents[2]
unit = root / '02 Unit 2 - Russia 1917-91'
course = unit / '99 Reading Views and Course Sources'
lessons = unit / '01 Lessons and Practice'
dash = root / '99 Project Records/Working files/start-here-browser-20261107/dashboard-pages/russia.html'
backup = w / 'previous-releases' / 'russia-before-ch10-13-release-20261201'
backup.mkdir(parents=True, exist_ok=True)

def keep(p):
    if p.exists():
        dest = backup / p.name
        if not dest.exists():
            shutil.copy2(p, dest)

def furl(p):
    return 'file:///' + quote(str(p).replace('\\', '/'), safe='/:')

published = []
for n in (10, 11, 12, 13):
    d = w / 'russia-release-candidates' / f'{n:02}'
    st = json.loads((d / 'review-status.json').read_text(encoding='utf-8'))
    qa = json.loads((d / 'text-retention.json').read_text(encoding='utf-8'))
    assert not any(r['failures'] for r in qa), n
    for r in qa:
        assert r['pdf_sha256'] == sha(d / r['file']), ('PDF changed since check', r['file'])
    # Source drafts must be the ones that were staged.
    for kind, h in st['source_sha256'].items():
        assert sha(w / 'codex-russia' / f'ch{n:02}-{kind}.html') == h, ('Draft changed after staging', n, kind)
    entry = {'number': n}
    for kind, stem in (('reading', st['reading']), ('companion', st['companion'])):
        html_src = (d / (stem + '.html')).read_text(encoding='utf-8')
        # Absolute file links in the published course, matching chapters 01-09.
        html_src = html_src.replace('href="Russia%20-%20Course%20home.html"', f'href="{furl(course / "Russia - Course home.html")}"')
        other = st['companion'] if kind == 'reading' else st['reading']
        html_src = re.sub(r'href="[^"]*' + re.escape(quote(other)).replace('%2C', '(?:%2C|,)') + r'\.html"',
                          f'href="{furl(course / (other + ".html"))}"', html_src)
        for ext in ('.html', '.pdf', '.build.json'):
            keep(course / (stem + ext))
        (course / (stem + '.html')).write_text(html_src, encoding='utf-8')
        shutil.copy2(d / (stem + '.pdf'), course / (stem + '.pdf'))
        b = json.loads((d / (stem + '.build.json')).read_text(encoding='utf-8'))
        b.update(staged_source=b['source'], staged_output=b['output'], source=str(course / (stem + '.html')),
                 output=str(course / (stem + '.pdf')), format_version='1.4.2',
                 visual_review=str(w / f'RUSSIA-CH{n}-REVIEW.md'))
        (course / (stem + '.build.json')).write_text(json.dumps(b, ensure_ascii=False, indent=2), encoding='utf-8')
        daily = lessons / (f'{n:02}a READ - {stem[5:]}.pdf' if kind == 'reading' else f'{n:02}b TEST - Recall and reasoning.pdf')
        keep(daily)
        shutil.copy2(d / (stem + '.pdf'), daily)
        assert sha(daily) == sha(course / (stem + '.pdf')) == sha(d / (stem + '.pdf'))
        pages = next(r['pages'] for r in qa if r['file'] == stem + '.pdf')
        entry[kind] = {'html': stem + '.html', 'pdf': stem + '.pdf', 'daily': daily.name, 'pages': pages, 'sha256': sha(daily)}
    st.update(status='Released after independent Claude-subagent content review, repairs, text retention and all-page visual review',
              released_at=datetime.datetime.now().isoformat(timespec='seconds'))
    (d / 'review-status.json').write_text(json.dumps(st, ensure_ascii=False, indent=2), encoding='utf-8')
    published.append(entry)

# Manifest
mp = w / 'russia_course_manifest.json'
keep(mp)
m = json.loads(mp.read_text(encoding='utf-8'))
for e in published:
    c = m['chapters'][e['number'] - 1]
    assert c['number'] == e['number']
    c.update(status='reviewed', html=e['reading']['html'], pdf=e['reading']['pdf'], companion=e['companion']['html'],
             pages=e['reading']['pages'], companion_pages=e['companion']['pages'],
             companion_method='Complete essay-plan walkthrough, method 1.4.2', format_version='1.4.2',
             format_updated='2026-12-01', pdf_sha256=e['reading']['sha256'], companion_pdf_sha256=e['companion']['sha256'],
             review=str(w / f'RUSSIA-CH{e["number"]}-REVIEW.md'))
reading = sum(c['pages'] for c in m['chapters'])
comp = sum(c['companion_pages'] for c in m['chapters'])
guide = m['source_guide']['pages']
m['status'] = 'All 13 chapters available, plus source-method guide'
m['previous_checkpoint_at'] = m.get('checkpoint_at')
m['checkpoint_at'] = '2026-12-01'
m['completion_release'] = {'date': '2026-12-01', 'chapters': [10, 11, 12, 13], 'method': '1.4.2',
                           'reading_pages': reading, 'companion_pages': comp, 'source_guide_pages': guide,
                           'total_pages': reading + comp + guide,
                           'scope': 'Chapters 10-13 content-reviewed by independent Claude subagents, repaired, text-retention checked and every page visually inspected. Not a Codex or tutor review.'}
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2), encoding='utf-8')

# Course home
hp = course / 'Russia - Course home.html'
keep(hp)
h = hp.read_text(encoding='utf-8')
for e in published:
    n = e['number']
    title = m['chapters'][n - 1]['title']
    old = f'<li><span class="number">{n}</span><div><h2>{title}</h2><p><span class="pending">Still to be rebuilt</span></p></div></li>'
    assert old in h, n
    new = (f'<li><span class="number">{n}</span><div><h2>{title}</h2><p>'
           f'<a href="{furl(course / e["reading"]["html"])}">Read the lesson</a> · '
           f'<a href="{furl(course / e["reading"]["pdf"])}">PDF · {e["reading"]["pages"]} pages</a> · '
           f'<a href="{furl(course / e["companion"]["html"])}">Recall and reasoning</a></p></div></li>')
    h = h.replace(old, new)
old_meta = 'Chapters 01–09 and the source guide are available in the developed-point format, updated 7 November 2026. Chapters 10–13 remain unfinished. Earlier versions are preserved.'
assert old_meta in h
h = h.replace(old_meta, 'All 13 chapters and the source guide are available. Chapters 10–13 were completed on 1 December 2026; chapters 01–09 use the developed-point format of 7 November 2026. Earlier versions are preserved.')
hp.write_text(h, encoding='utf-8')

# Browser dashboard (Russia unit page)
keep(dash)
t = dash.read_text(encoding='utf-8')
anchor = '</tbody></table><p><a href="' + furl(lessons / '00 GUIDE - Source questions - value and weight.pdf')
assert anchor in t
rows = ''
for e in published:
    n = e['number']
    rows += (f'<tr><td><b>{n}</b> · {e["reading"]["daily"][11:-4]}</td>'
             f'<td><a href="{furl(lessons / e["reading"]["daily"])}">Read</a></td>'
             f'<td><a href="{furl(lessons / e["companion"]["daily"])}">Recall / essay</a></td></tr>')
t = t.replace(anchor, rows + anchor, 1)
t = t.replace('Lessons 01–09 and the source guide now use developed points with connected explanation, updated 7 November 2026. Chapters 10–13 remain unfinished.',
              'All 13 lessons and the source guide are available. Lessons 10–13 were added on 1 December 2026.')
t = t.replace('<p class="pending">Chapters 10–13 remain to be added. Earlier booklets are retained below as supporting references.</p>',
              '<p class="pending">Earlier booklets are retained below as supporting references.</p>')
dash.write_text(t, encoding='utf-8')

# Link check across the new course files, course home and dashboard
broken, checked = [], 0
pages = [hp, dash] + [course / e[k]['html'] for e in published for k in ('reading', 'companion')]
for p in pages:
    for href in re.findall(r'href="([^"]+)"', p.read_text(encoding='utf-8')):
        u = urlparse(href)
        if u.scheme not in ('', 'file') or not u.path or href.startswith('#'):
            continue
        target = Path(unquote(u.path).lstrip('/')) if u.scheme == 'file' else p.parent / unquote(u.path)
        checked += 1
        if not target.exists():
            broken.append({'from': p.name, 'target': str(target)})
result = {'published': published, 'manifest_totals': m['completion_release'], 'links_checked': checked, 'broken_links': broken, 'backup': str(backup)}
(w / 'RUSSIA-10-13-PUBLISH.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'links_checked': checked, 'broken': broken, 'totals': m['completion_release']}, ensure_ascii=False, indent=2))
assert not broken

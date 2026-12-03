"""Stage, render and check Russia chapters 10-13 (Claude Code, 1 December 2026).

Builds release candidates in russia-release-candidates/NN from codex-russia/chNN-*.html,
using the current course assets and the canonical renderer, then renders review pages
and runs the text-retention check.
"""
from pathlib import Path
import argparse, subprocess, sys, json, shutil, hashlib

w = Path(__file__).resolve().parent
root = w.parents[2]
skill = root / '99 Project Records/Shared Handover/skills/teach-history-from-first-principles'
course = root / '02 Unit 2 - Russia 1917-91/99 Reading Views and Course Sources'
STEMS = {
    10: 'Culture and the boundaries of expression 1917-91',
    11: 'Work, housing and security 1917-91',
    12: 'Women and family 1917-91',
    13: 'Education and young people 1917-91',
}
HEAD = ('<!DOCTYPE html>\n<html lang="en-GB"><head><meta charset="utf-8"/>'
        '<meta content="width=device-width,initial-scale=1" name="viewport"/><title>{title}</title>'
        '<link href="assets/history.css" rel="stylesheet"/>'
        '<style>:root{{--page:#fbf3e4;--red:#d62828;--yel:#b8860b}}</style></head><body><div class="page">')

ap = argparse.ArgumentParser()
ap.add_argument('numbers', type=int, nargs='+')
args = ap.parse_args()
for n in args.numbers:
    num = f'{n:02}'
    out = w / 'russia-release-candidates' / num
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob('*.pdf'):
        old.unlink()
    shutil.copytree(course / 'assets', out / 'assets', dirs_exist_ok=True)
    readname = f'{num} - {STEMS[n]}'
    compname = f'{num} - Recall and reasoning'
    for kind, name in [('reading', readname), ('companion', compname)]:
        body = (w / 'codex-russia' / f'ch{num}-{kind}.html').read_text(encoding='utf-8-sig')
        other = compname if kind == 'reading' else readname
        label = 'Recall and reasoning' if kind == 'reading' else 'Return to the lesson'
        nav = (f'<nav class="reading-nav"><a href="Russia%20-%20Course%20home.html">Course home</a>'
               f'<a href="{other.replace(" ", "%20").replace(",", "%2C")}.html">{label}</a></nav>')
        html = out / (name + '.html')
        html.write_text(HEAD.format(title=name) + nav + body + '</div></body></html>', encoding='utf-8')
        subprocess.run([sys.executable, str(skill / 'scripts/render_history.py'), str(html), str(html.with_suffix('.pdf')),
                        '--left', 'Russia 1917–91 · A teaching course',
                        '--right', f'Chapter {num}' + (' - Recall and reasoning' if kind == 'companion' else '')], check=True)
    (out / 'review-status.json').write_text(json.dumps({
        'number': n, 'reading': readname, 'companion': compname,
        'status': 'Staged; awaiting all-page visual review',
        'source_sha256': {k: hashlib.sha256((w / 'codex-russia' / f'ch{num}-{k}.html').read_bytes()).hexdigest()
                          for k in ('reading', 'companion')},
        'format_version': '1.4.2'}, indent=2), encoding='utf-8')
    subprocess.run([sys.executable, str(w / 'render_review_pages.py'), str(out)], check=True)
    r = subprocess.run([sys.executable, str(w / 'check_text_retention.py'), str(out)], capture_output=True, text=True, encoding='utf-8')
    rep = json.loads((out / 'text-retention.json').read_text(encoding='utf-8'))
    print(num, [(x['file'], x['pages'], len(x['failures'])) for x in rep])

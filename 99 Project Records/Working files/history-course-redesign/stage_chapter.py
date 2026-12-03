"""Stage reviewed prose for independent PDF/page review; never marks it released."""
from pathlib import Path
import argparse, re, shutil, subprocess, json, sys, hashlib

root = Path(__file__).resolve().parents[2]
skill = root / '07 Shared Handover/skills/teach-history-from-first-principles'
ap = argparse.ArgumentParser()
ap.add_argument('source', type=Path)
ap.add_argument('--number', type=int, required=True)
ap.add_argument('--stem', required=True)
ap.add_argument('--companion-body', type=Path)
args = ap.parse_args()
source = args.source.resolve()
text = source.read_text(encoding='utf-8-sig')
marker = re.search(r'<section class="part pb">\s*<div class="kicker">After reading</div>', text)
if not marker:
    raise RuntimeError('Cannot identify separate recall section; inspect the source rather than dropping content.')
reading = text[:marker.start()] + '\n</div></body></html>'
head = text.split('<body>')[0] + '<body><div class="page">'
if args.companion_body:
    companion = head + args.companion_body.read_text(encoding='utf-8-sig') + '</div></body></html>'
else:
    companion = head + text[marker.start():]
    companion = companion.replace('Close the chapter and explain each of these in your own words. Then reopen it and check what you missed.',
        'Cover a manageable part of the reading and explain it freely before using these optional prompts. Typos and rough wording are fine. Check what is understood, mistaken or importantly missing; repair the missing connections, then move on when the core is secure. Return later to check retention.')
for name, value in [('reading', reading), ('companion', companion)]:
    if 'name="viewport"' not in value:
        value = value.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">')
    if name == 'reading': reading = value
    else: companion = value
num = f'{args.number:02}'
reading_name = f'{num} - {args.stem}'
companion_name = f'{num} - Recall and reasoning'
reading = reading.replace('<div class="page">', '<div class="page"><nav class="reading-nav"><a href="Britain - Course home.html">Course home</a><a href="' + companion_name + '.html">Recall and reasoning</a></nav>', 1)
companion = companion.replace('<div class="page">', '<div class="page"><nav class="reading-nav"><a href="' + reading_name + '.html">Return to the lesson</a></nav>', 1)
companion = re.sub(r'<title>.*?</title>', '<title>' + companion_name + '</title>', companion, count=1, flags=re.S)
out = root / 'work/history-course-redesign/release-candidates' / num
out.mkdir(parents=True, exist_ok=True)
shutil.copytree(skill / 'assets', out / 'assets', dirs_exist_ok=True)
for name, value in [(reading_name, reading), (companion_name, companion)]:
    path = out / (name + '.html')
    path.write_text(value, encoding='utf-8')
    subprocess.run([sys.executable, str(skill / 'scripts/render_history.py'), str(path), str(path.with_suffix('.pdf')), '--right', f'Chapter {num}' + (' - Recall and reasoning' if name == companion_name else '')], check=True)
version=re.search(r'version: "([^"]+)"',(skill/'SKILL.md').read_text(encoding='utf-8')).group(1)
(out / 'review-status.json').write_text(json.dumps({'status':'Awaiting independent final page review', 'source':str(source), 'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(), 'number':args.number, 'reading':reading_name, 'companion':companion_name, 'design_version':version}, indent=2), encoding='utf-8')
print('Staged only: ' + str(out))

"""Make START HERE file previews link to the existing local study reader."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.request import Request, urlopen
import importlib.util
import json
import re
import shutil

WORK = Path(__file__).resolve().parent
ROOT = WORK.parents[2]
spec = importlib.util.spec_from_file_location('study_reader', ROOT / '99 Project Records/Working files/start-here-browser-20261107/serve_study.py')
reader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reader)

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.links.append(dict(attrs).get('href', ''))

pages = [ROOT / '00 START HERE.html'] + sorted(ROOT.glob('0[1-5] */00 START HERE.html'))
assert len(pages) == 6
report = []
for path in pages:
    before = path.read_text(encoding='utf-8-sig')
    backup = WORK / 'before' / path.relative_to(ROOT)
    if backup.exists():
        raise RuntimeError(f'Already backed up: {backup}')
    backup.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, backup)
    after = reader.rewrite_links(before)
    after = after.replace('href="' + reader.BASE, 'href="' + reader.ORIGIN + reader.BASE)
    if '<base ' not in after:
        after = after.replace('</head>', '<base target="_blank"></head>')
    assert 'file:///' not in after
    # Write in place so the existing legacy hard links remain linked.
    path.write_bytes(after.encode('utf-8'))
    parser = Links()
    parser.feed(after)
    local = [u for u in parser.links if u.startswith(reader.ORIGIN)]
    for url in local:
        with urlopen(Request(url, method='HEAD'), timeout=10) as response:
            assert response.status == 200, (path, url, response.status)
    report.append({'page': str(path.relative_to(ROOT)), 'local_links_checked': len(local)})

legacy = ROOT / '00 Start Here/History IAL - Start here.html'
assert legacy.samefile(pages[0])
assert legacy.read_bytes() == pages[0].read_bytes()
result = {'pages': report, 'total_local_links_checked': sum(p['local_links_checked'] for p in report), 'legacy_hard_link_preserved': True}
(WORK / 'verification.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))

from pathlib import Path
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.parse import quote, urljoin
from urllib.error import HTTPError
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json

ROOT = Path('C:/Users/chinu/Documents/Codex/History IAL')
STAGE = Path(__file__).resolve().parent / 'browser-only-start'
READER = ROOT / '99 Project Records/Working files/start-here-browser-20261107'
manifest = json.loads((STAGE / 'manifest.json').read_text(encoding='utf-8'))
config = json.loads((READER / 'browser.json').read_text())
ORIGIN = f"http://127.0.0.1:{config['port']}"
BASE = ORIGIN + '/study-' + config['key'] + '/'

class Links(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.links = []
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.links.append(dict(attrs))

assert hashlib.sha256((READER / 'browser.json').read_bytes()).hexdigest() == manifest['config_sha256']
assert all(not (ROOT / rel).exists() for rel in manifest['moves'])
assert (READER / 'dashboard-pages/home.html').samefile(READER / 'dashboard-pages/legacy-home.html')
pages = []
local_links = set()
for rel in manifest['moves']:
    url = BASE + 'files/' + quote(rel, safe='/')
    with urlopen(url, timeout=10) as response:
        assert response.status == 200
        text = response.read().decode('utf-8')
    assert 'study-preview-notice' not in text and 'file:///' not in text
    links = Links(text).links
    assert links and all(a.get('target') == '_blank' for a in links)
    local_links.update(urljoin(url, a['href']) for a in links if a.get('href', '').startswith('/study-'))
    pages.append(rel)

def check_link(url):
    with urlopen(Request(url, method='HEAD'), timeout=15) as response:
        assert response.status == 200, (url, response.status)
    return url

with ThreadPoolExecutor(max_workers=8) as pool:
    checked = list(pool.map(check_link, sorted(local_links)))

with urlopen(BASE, timeout=10) as response:
    assert response.url == BASE + 'files/00%20START%20HERE.html'

back_links = []
for unit in ['01 Unit 1 - Britain 1964-90', '02 Unit 2 - Russia 1917-91']:
    pdf = next((ROOT / unit / '01 Lessons and Practice').glob('*.pdf'))
    url = BASE + 'files/' + quote(pdf.relative_to(ROOT).as_posix(), safe='/')
    with urlopen(url, timeout=10) as response:
        content = response.read().decode('utf-8')
    expected = '/study-' + config['key'] + '/files/' + quote(unit + '/00 START HERE.html', safe='/')
    assert f'href="{expected}"' in content, unit
    back_links.append(unit)

for headers in [{'Host': 'example.com'}, {'Origin': 'https://example.com'}]:
    try:
        urlopen(Request(BASE + 'files/00%20START%20HERE.html', headers=headers), timeout=5)
    except HTTPError as error:
        assert error.code == 403
    else:
        raise AssertionError('Expected existing request guard to reject request')

report = {'old_dashboard_addresses_work': pages, 'unique_local_links_returning_200': len(checked), 'pdf_unit_back_links_checked': back_links, 'visible_html_entries_removed': True, 'legacy_hard_link_preserved': True, 'browser_config_unchanged': True, 'root_redirect_unchanged': True, 'host_and_origin_guards_preserved': True}
(STAGE / 'verification.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))

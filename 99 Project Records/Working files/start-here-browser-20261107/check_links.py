from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from urllib.error import HTTPError
from urllib.parse import urljoin
from urllib.request import Request, urlopen
import json
import serve_study as app

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ('a', 'link', 'img', 'script'):
            ref = attrs.get('href') or attrs.get('src')
            if ref:
                self.refs.append(ref)

pages = [app.ROOT / '00 START HERE.html']
for unit in app.ROOT.glob('0[1-5] *'):
    pages.extend(p for p in unit.rglob('*.html') if 'assets' not in p.parts and '90 Earlier Study Materials' not in p.parts)
pages += [app.ROOT / '90 Previous Versions/00 Archive index.html', app.ROOT / '99 Project Records/00 Project records.html']
links = set()
for path in pages:
    address = app.ORIGIN + app.browser_url(path)
    with urlopen(address) as response:
        text = response.read().decode('utf-8')
    parser = Links()
    parser.feed(text)
    for ref in parser.refs:
        assert not ref.startswith('file:'), (path, ref)
        destination = urljoin(address, ref)
        if destination.startswith(app.ORIGIN):
            links.add(destination.split('#')[0])

def status(address, method='HEAD', headers=None):
    try:
        with urlopen(Request(address, method=method, headers=headers or {}), timeout=10) as response:
            return response.status
    except HTTPError as error:
        return error.code

with ThreadPoolExecutor(max_workers=8) as pool:
    results = list(pool.map(status, sorted(links)))
bad = [{'url': u, 'status': s} for u, s in zip(sorted(links), results) if s != 200]
sample = next((app.ROOT / '01 Unit 1 - Britain 1964-90/01 Lessons and Practice').glob('03a*.pdf'))
sample_url = app.ORIGIN + app.browser_url(sample) + '?raw=1'
with urlopen(Request(sample_url, headers={'Range': 'bytes=0-15'})) as response:
    assert response.status == 206
    assert response.read() == sample.read_bytes()[:16]
checks = {
    'outside_root_denied': status(app.ORIGIN + app.BASE + 'files/%2e%2e/AGENTS.md') == 404,
    'unknown_key_denied': status(app.ORIGIN + '/files/00%20START%20HERE.html') == 404,
    'other_host_denied': status(sample_url, headers={'Host': 'unrelated.example'}) == 403,
    'other_origin_denied': status(sample_url, headers={'Origin': 'https://unrelated.example'}) == 403,
    'writes_denied': status(sample_url, method='POST') == 501,
    'pdf_range_matches_original': True,
}
report = {'html_pages_checked': len(pages), 'unique_local_links_checked': len(links), 'failed_links': bad, 'checks': checks}
(app.WORK / 'verification.json').write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
assert not bad and all(checks.values())

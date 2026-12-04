"""Read-only, loopback-only browser view of the existing History study files."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit, parse_qs
import html
import json
import mimetypes
import re
import secrets

WORK = Path(__file__).resolve().parent
ROOT = WORK.parents[2]
CONFIG = WORK / 'browser.json'
if not CONFIG.exists():
    CONFIG.write_text(json.dumps({'port': 8765, 'key': secrets.token_hex(16)}, indent=2))
config = json.loads(CONFIG.read_text())
PORT = config['port']
BASE = '/study-' + config['key'] + '/'
ORIGIN = f'http://127.0.0.1:{PORT}'
MOUNTS = {'files': ROOT, 'old-britain': ROOT.parents[1] / 'Codex Archives' / 'History IAL - old Britain - 2026-11-05'}
MOUNTS.update({'pdfjs': WORK / 'pdfjs', 'reader-assets': WORK / 'reader-assets'})
# Public URLs are retained while the HTML sources live outside the study folders.
NAVIGATION_PAGES = {
    '00 START HERE.html': WORK / 'dashboard-pages' / 'home.html',
    '01 Unit 1 - Britain 1964-90/00 START HERE.html': WORK / 'dashboard-pages' / 'britain.html',
    '02 Unit 2 - Russia 1917-91/00 START HERE.html': WORK / 'dashboard-pages' / 'russia.html',
    '03 Unit 3 - USA Civil Rights 1865-2009/00 START HERE.html': WORK / 'dashboard-pages' / 'usa.html',
    '04 Unit 4 - Superpower Relations 1943-90/00 START HERE.html': WORK / 'dashboard-pages' / 'superpowers.html',
    '05 Shared Guides and Study Log/00 START HERE.html': WORK / 'dashboard-pages' / 'shared.html',
    '00 Start Here/History IAL - Start here.html': WORK / 'dashboard-pages' / 'home.html',
}
HOME_PAGE = (WORK / 'dashboard-pages' / 'home.html').resolve()
import sys
sys.path.insert(0, str(WORK))
CSS = 'body{margin:0;background:#fff8ea;color:#111;font:18px/1.6 Georgia,serif}main{max-width:1000px;margin:auto;padding:36px}h1{border-top:5px solid #ef233c;padding-top:20px;font:32px Segoe UI,sans-serif}a{color:#ac1730}li{margin:12px 0}pre{white-space:pre-wrap;overflow-wrap:anywhere}'

def page(title, body):
    return (f'<!doctype html><html lang="en-GB"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><style>{CSS}</style><main><nav><a href="{BASE}">Start Here</a></nav><h1>{html.escape(title)}</h1>{body}</main></html>').encode('utf-8')

def browser_url(path):
    path = path.resolve()
    for name, root in MOUNTS.items():
        try:
            rel = path.relative_to(root.resolve()).as_posix()
            return BASE + name + '/' + quote(rel if rel != '.' else '', safe='/')
        except ValueError:
            pass
    return BASE + 'unavailable'

def rewrite_links(text):
    def replace(match):
        raw = html.unescape(match.group(0))
        url = urlsplit(raw)
        local = unquote(url.path)
        if re.match(r'^/[A-Za-z]:', local):
            local = local[1:]
        result = browser_url(Path(local))
        if url.query:
            result += '?' + url.query
        if url.fragment:
            result += '#' + url.fragment
        return html.escape(result, quote=True)
    return re.sub(r'file:///[^\s<>"\']+', replace, text, flags=re.I)

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_HEAD(self):
        self.serve(False)

    def do_GET(self):
        self.serve(True)

    def reply(self, status, data, content_type='text/html; charset=utf-8', body=True, extra=None):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(data)))
        self.common_headers()
        for key, value in (extra or {}).items():
            self.send_header(key, value)
        self.end_headers()
        if body:
            self.wfile.write(data)

    def common_headers(self):
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('X-Frame-Options', 'SAMEORIGIN')

    def serve(self, body):
        try:
            if self.headers.get('Host') != f'127.0.0.1:{PORT}':
                return self.reply(403, b'Local study address required.', 'text/plain', body)
            if self.headers.get('Origin') not in (None, ORIGIN):
                return self.reply(403, b'Cross-origin requests are not supported.', 'text/plain', body)
            route = urlsplit(self.path).path
            if not route.startswith(BASE):
                return self.reply(404, b'Not found.', 'text/plain', body)
            rel = unquote(route[len(BASE):])
            if rel == 'health':
                return self.reply(200, b'{"service":"history-study-browser","read_only":true}', 'application/json', body)
            if not rel:
                return self.reply(302, b'', body=body, extra={'Location': browser_url(ROOT / '00 START HERE.html')})
            mount, _, tail = rel.partition('/')
            if mount not in MOUNTS or '\\' in tail or ':' in tail or any(p.startswith('.') for p in tail.split('/') if p):
                return self.reply(404, b'Not found.', 'text/plain', body)
            root = MOUNTS[mount].resolve()
            target = (root / tail).resolve()
            # Validate the requested path before resolving exact navigation aliases.
            if not target.is_relative_to(root):
                return self.reply(404, b'Not found.', 'text/plain', body)
            if mount == 'files' and tail in NAVIGATION_PAGES:
                target = NAVIGATION_PAGES[tail].resolve()
            if target == HOME_PAGE and not target.exists():
                try:
                    import build_start_page
                    build_start_page.build()
                except Exception:
                    pass
            if not target.is_relative_to(root) or not target.exists():
                return self.reply(404, page('File not found', '<p>This study file is not available at this address.</p>'), body=body)
            if target.is_dir():
                if not route.endswith('/'):
                    return self.reply(302, b'', body=body, extra={'Location': route + '/'})
                rows = []
                for child in sorted(target.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower())):
                    if child.name.startswith('.') or not child.resolve().is_relative_to(root):
                        continue
                    label = child.name + ('/' if child.is_dir() else '')
                    rows.append(f'<li><a href="{browser_url(child)}">{html.escape(label)}</a></li>')
                return self.reply(200, page(target.name, '<ul>' + ''.join(rows) + '</ul>'), body=body)
            if target.suffix.lower() in ('.html', '.htm'):
                markup = None
                if target == HOME_PAGE:
                    # Build the start page live from the folder, so it is always current.
                    try:
                        import build_start_page
                        markup = build_start_page.render()
                    except Exception:
                        markup = None
                markup = rewrite_links(markup if markup is not None else target.read_text(encoding='utf-8-sig'))
                if target in NAVIGATION_PAGES.values():
                    markup = re.sub(r'<a\b(?=\s)', '<a target="_blank" rel="noopener noreferrer"', markup, flags=re.I)
                data = markup.encode('utf-8')
                return self.reply(200, data, body=body)
            query = parse_qs(urlsplit(self.path).query)
            if target.suffix.lower() == '.pdf' and 'raw' not in query:
                template = (WORK / 'reader-assets/reader.html').read_text(encoding='utf-8')
                unit = ROOT / target.relative_to(ROOT).parts[0] if target.is_relative_to(ROOT) else ROOT
                back = unit / '00 START HERE.html'
                if not back.is_file() and back.relative_to(ROOT).as_posix() not in NAVIGATION_PAGES:
                    back = ROOT / '00 START HERE.html'
                values = {'__BASE__': BASE, '__TITLE__': target.stem, '__BACK__': browser_url(back), '__PDF_URL__': browser_url(target) + '?raw=1'}
                for key, value in values.items():
                    template = template.replace(key, html.escape(value, quote=True))
                return self.reply(200, template.encode('utf-8'), body=body)
            content_type = mimetypes.guess_type(target.name)[0] or 'application/octet-stream'
            if target.suffix.lower() == '.mjs':
                content_type = 'text/javascript; charset=utf-8'
            if target.suffix.lower() in ('.md', '.txt', '.py', '.ps1', '.url'):
                content_type = 'text/plain; charset=utf-8'
            size = target.stat().st_size
            start, end, status = 0, size - 1, 200
            requested = self.headers.get('Range')
            if requested:
                match = re.fullmatch(r'bytes=(\d*)-(\d*)', requested)
                if not match or not any(match.groups()):
                    return self.reply(416, b'', body=body, extra={'Content-Range': f'bytes */{size}'})
                first, last = match.groups()
                if first:
                    start, end = int(first), min(int(last), size - 1) if last else size - 1
                else:
                    start = max(0, size - int(last))
                if start > end or start >= size:
                    return self.reply(416, b'', body=body, extra={'Content-Range': f'bytes */{size}'})
                status = 206
            self.send_response(status)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(max(0, end - start + 1)))
            self.send_header('Accept-Ranges', 'bytes')
            if 'download' in query:
                self.send_header('Content-Disposition', "attachment; filename*=UTF-8''" + quote(target.name))
            if status == 206:
                self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
            self.common_headers()
            self.end_headers()
            if body:
                with target.open('rb') as source:
                    source.seek(start)
                    left = end - start + 1
                    while left > 0:
                        chunk = source.read(min(left, 1024 * 1024))
                        if not chunk:
                            break
                        self.wfile.write(chunk)
                        left -= len(chunk)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass
        except (OSError, UnicodeError, ValueError):
            self.reply(404, b'File unavailable.', 'text/plain', body)

if __name__ == '__main__':
    try:
        import build_start_page
        build_start_page.build()
    except Exception:
        pass
    print(ORIGIN + BASE, flush=True)
    ThreadingHTTPServer(('127.0.0.1', PORT), Handler).serve_forever()

from pathlib import Path
import json
import sys

STAGE = Path(__file__).resolve().parent / 'preview-notice'
ROOT = Path('C:/Users/chinu/Documents/Codex/History IAL')
URL = 'http://127.0.0.1:8765/study-898bbf4f848558ac20601641dac13fa2/'
HEAD = '''<!-- START HERE file-preview notice: 2026-12-01 -->
<style>#study-preview-notice{display:none}html.study-file-preview body>main{display:none}html.study-file-preview #study-preview-notice{display:block;max-width:850px;margin:48px auto;padding:28px;border-top:6px solid #ef233c;font-family:"Segoe UI",Arial,sans-serif}#study-preview-notice h1{font-size:32px}#study-preview-notice textarea{display:block;width:100%;min-height:92px;padding:12px;background:#fff8ea;border:1px solid #b9a98f;color:#111;font:16px/1.5 monospace;resize:vertical}</style>
<script>if(location.protocol==='codex-sandbox:'){document.documentElement.classList.add('study-file-preview');}</script>
'''
BODY = f'''<aside id="study-preview-notice" aria-label="Open the working study dashboard"><h1>This is the START HERE file preview</h1><p>This app's HTML preview blocks the study links. Use the browser tab titled <strong>History IAL — Start Here</strong>, with a globe icon and an address bar.</p><p>To reopen the working dashboard, copy this address into a new browser tab in this app:</p><textarea readonly aria-label="Study dashboard browser address">{URL}</textarea><p>If the address does not load after restarting your computer, send <strong>Open History START HERE</strong> in the project chat to start the reader.</p></aside>'''

if sys.argv[1] == 'stage':
    assert not STAGE.exists()
    paths = [ROOT / '00 START HERE.html'] + sorted(ROOT.glob('0[1-5] */00 START HERE.html'))
    assert len(paths) == 6
    manifest = []
    for p in paths:
        rel = p.relative_to(ROOT)
        before = p.read_bytes()
        text = before.decode('utf-8-sig')
        assert text.count('</head>') == 1 and text.count('<body>') == 1
        after = text.replace('</head>', HEAD + '</head>').replace('<body>', '<body>' + BODY)
        for folder, data in [('before', before), ('after', after.encode('utf-8'))]:
            dest = STAGE / folder / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
        manifest.append(str(rel))
    (STAGE / 'manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    print('Staged preview-only notice for six navigation pages; original links/content preserved.')
elif sys.argv[1] == 'apply':
    manifest = json.loads((STAGE / 'manifest.json').read_text(encoding='utf-8'))
    for rel in manifest:
        assert (ROOT / rel).read_bytes() == (STAGE / 'before' / rel).read_bytes(), rel
    for rel in manifest:
        (ROOT / rel).write_bytes((STAGE / 'after' / rel).read_bytes())
    assert (ROOT / '00 Start Here/History IAL - Start here.html').samefile(ROOT / '00 START HERE.html')
    print('Applied preview-only notice to six pages; legacy hard link preserved.')

from pathlib import Path
import ast
import hashlib
import json
import re
import shutil
import sys

ROOT = Path('C:/Users/chinu/Documents/Codex/History IAL').resolve()
READER_REL = Path('99 Project Records/Working files/start-here-browser-20261107')
READER = ROOT / READER_REL
STAGE = Path(__file__).resolve().parent / 'browser-only-start'
RECORD_REL = Path('99 Project Records/Working files/start-here-browser-only-20261201')
URL = 'http://127.0.0.1:8765/study-898bbf4f848558ac20601641dac13fa2/'
MOVES = {
    '00 START HERE.html': 'home.html',
    '01 Unit 1 - Britain 1964-90/00 START HERE.html': 'britain.html',
    '02 Unit 2 - Russia 1917-91/00 START HERE.html': 'russia.html',
    '03 Unit 3 - USA Civil Rights 1865-2009/00 START HERE.html': 'usa.html',
    '04 Unit 4 - Superpower Relations 1943-90/00 START HERE.html': 'superpowers.html',
    '05 Shared Guides and Study Log/00 START HERE.html': 'shared.html',
    '00 Start Here/History IAL - Start here.html': 'legacy-home.html',
}

def save_edit(rel, content):
    for folder, data in [('before', (ROOT / rel).read_bytes()), ('after', content.encode('utf-8'))]:
        p = STAGE / folder / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)

def once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)

if sys.argv[1] == 'stage':
    assert not STAGE.exists()
    STAGE.mkdir()
    assert not (READER / 'dashboard-pages').exists()
    for old, new in MOVES.items():
        source = ROOT / old
        original = source.read_bytes()
        backup = STAGE / 'before' / old
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(original)
        text = original.decode('utf-8-sig')
        text, n = re.subn(r'<!-- START HERE file-preview notice: 2026-12-01 -->.*?(?=</head>)', '', text, flags=re.S)
        assert n == 1
        text, n = re.subn(r'<aside id="study-preview-notice".*?</aside>', '', text, flags=re.S)
        assert n == 1
        dest = STAGE / 'pages' / new
        dest.parent.mkdir(exist_ok=True)
        dest.write_text(text, encoding='utf-8')

    server_rel = READER_REL / 'serve_study.py'
    server = (ROOT / server_rel).read_text(encoding='utf-8')
    aliases = dict(MOVES)
    aliases['00 Start Here/History IAL - Start here.html'] = 'home.html'
    declaration = "# Public URLs are retained while the HTML sources live outside the study folders.\nNAVIGATION_PAGES = {\n" + ''.join(f'    {k!r}: WORK / \'dashboard-pages\' / {v!r},\n' for k, v in aliases.items()) + '}\n'
    server = once(server, "CSS = 'body", declaration + "CSS = 'body")
    server = once(server,
        "            target = (root / tail).resolve()\n            if not target.is_relative_to(root) or not target.exists():",
        "            target = (root / tail).resolve()\n            # Validate the requested path before resolving exact navigation aliases.\n            if not target.is_relative_to(root):\n                return self.reply(404, b'Not found.', 'text/plain', body)\n            if mount == 'files' and tail in NAVIGATION_PAGES:\n                target = NAVIGATION_PAGES[tail].resolve()\n            if not target.is_relative_to(root) or not target.exists():")
    server = once(server,
        "                if target.name.casefold() in ('00 start here.html', 'history ial - start here.html'):",
        "                if target in NAVIGATION_PAGES.values():")
    server = once(server,
        "                if not back.is_file():",
        "                if not back.is_file() and back.relative_to(ROOT).as_posix() not in NAVIGATION_PAGES:")
    ast.parse(server)
    save_edit(server_rel, server)

    note = f'''## Browser-only START HERE — 1 December 2026

Chinua asked to remove the confusing standalone HTML START HERE entries and keep the browser version. The learner entry point is [{URL}]({URL}), opened as a **browser target**. `00 START HERE.md` contains the same link. Do not recreate or open START HERE HTML files in the root, unit folders or old `00 Start Here` folder.

The six active dashboard sources now live under `99 Project Records/Working files/start-here-browser-20261107/dashboard-pages/`: `home.html`, `britain.html`, `russia.html`, `usa.html`, `superpowers.html`, and `shared.html`. Edit these internal sources for future dashboard updates. The preserved legacy home hard link lives alongside them as `legacy-home.html`. The reader maps the former HTTP paths to these sources, so saved browser addresses and PDF course links remain valid. Earlier instructions naming visible START HERE HTML files are historical and superseded by this change. The reader launcher, stable address and separate-tab behaviour remain in use.

'''
    for name in ['AGENTS.md', 'CLAUDE.md']:
        text = (ROOT / name).read_text(encoding='utf-8-sig')
        save_edit(Path(name), note + text)
    guide = (ROOT / 'FOLDER GUIDE.md').read_text(encoding='utf-8-sig')
    guide = once(guide, 'Open **00 START HERE.html** for the original clickable dashboard in Chrome or Edge.', 'START HERE is now browser-only. The former HTML entry files have been moved into the reader’s internal `dashboard-pages` folder; use the browser link above. Existing browser addresses and course links still work.')
    save_edit(Path('FOLDER GUIDE.md'), guide)
    md = (ROOT / '00 START HERE.md').read_text(encoding='utf-8-sig')
    md = once(md, '# History IAL', '# History IAL — open in the browser')
    md = once(md, "Choose a unit, then", "This is the link to the browser dashboard. The separate HTML entry files have been removed from the study folders.\n\nChoose a unit, then")
    save_edit(Path('00 START HERE.md'), md)
    for name in ['HANDOVER.md', 'CURRENT-STATUS.md']:
        rel = Path('99 Project Records/Shared Handover') / name
        text = (ROOT / rel).read_text(encoding='utf-8-sig')
        save_edit(rel, note + 'This navigation change adds no study time or learner progress. Backups and verification: `99 Project Records/Working files/start-here-browser-only-20261201/`.\n\n' + text)
    manifest = {'moves': MOVES, 'edits': [str(p.relative_to(STAGE / 'after')) for p in (STAGE / 'after').rglob('*') if p.is_file()], 'config_sha256': hashlib.sha256((READER / 'browser.json').read_bytes()).hexdigest()}
    (STAGE / 'manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    print(json.dumps(manifest, indent=2))

elif sys.argv[1] == 'apply':
    manifest = json.loads((STAGE / 'manifest.json').read_text(encoding='utf-8'))
    for rel in list(manifest['moves']) + manifest['edits']:
        assert (ROOT / rel).read_bytes() == (STAGE / 'before' / rel).read_bytes(), rel
    destination = (READER / 'dashboard-pages').resolve()
    record = (ROOT / RECORD_REL).resolve()
    assert destination.is_relative_to(ROOT) and record.is_relative_to(ROOT)
    assert not destination.exists() and not record.exists()
    for old, new in manifest['moves'].items():
        assert (ROOT / old).resolve().is_relative_to(ROOT)
        assert (destination / new).resolve().is_relative_to(destination)
    shutil.copytree(STAGE, record)
    shutil.copy2(Path(__file__), record / 'browser-only-start.py')
    destination.mkdir()
    # Rename the existing files, including both home hard links; do not unlink them.
    for old, new in manifest['moves'].items():
        (ROOT / old).rename(destination / new)
    for new in manifest['moves'].values():
        (destination / new).write_bytes((STAGE / 'pages' / new).read_bytes())
    for rel in manifest['edits']:
        (ROOT / rel).write_bytes((STAGE / 'after' / rel).read_bytes())
    assert (destination / 'home.html').samefile(destination / 'legacy-home.html')
    assert hashlib.sha256((READER / 'browser.json').read_bytes()).hexdigest() == manifest['config_sha256']
    assert all(not (ROOT / old).exists() for old in manifest['moves'])
    print('Moved all seven visible HTML entry paths; preserved home hard link and stable config; installed exact browser aliases and updated instructions.')

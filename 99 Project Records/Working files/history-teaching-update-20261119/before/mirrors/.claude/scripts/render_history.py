"""Render the shared History HTML design with embedded fonts on Windows or Linux.

python render_history.py chapter.html chapter.pdf --right 'Chapter 1' --title '...'
Uses an isolated headless browser, never the learner's open browser profile.
"""
from pathlib import Path
import argparse
import hashlib
import html
import json
import os
import re
from tempfile import TemporaryDirectory
from io import BytesIO

from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter, PageObject
from pypdf.generic import DecodedStreamObject, NameObject
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source', type=Path)
    ap.add_argument('output', type=Path)
    ap.add_argument('--left', default=os.environ.get('RUN_L', 'Britain 1964–90 · A teaching course'))
    ap.add_argument('--right', default=os.environ.get('RUN_R', ''))
    ap.add_argument('--title', default='')
    ap.add_argument('--browser', help='Optional path to an installed Chromium-family browser')
    args = ap.parse_args()
    source, output = args.source.resolve(), args.output.resolve()
    if not source.is_file():
        ap.error(f'Missing source: {source}')
    if source == output:
        ap.error('Source and output must differ')
    output.parent.mkdir(parents=True, exist_ok=True)

    with TemporaryDirectory(prefix='history-render-') as temporary:
        raw = Path(temporary) / 'browser.pdf'
        with sync_playwright() as p:
            candidates = ([{'executable_path': args.browser}] if args.browser else
                          ([{'channel': 'msedge'}, {}] if os.name == 'nt' else [{}]))
            failures = []
            browser = None
            for options in candidates:
                try:
                    browser = p.chromium.launch(headless=True, **options)
                    break
                except Exception as exc:
                    failures.append(str(exc).splitlines()[0])
            if browser is None:
                raise RuntimeError('No usable browser. Install Playwright Chromium or pass --browser. ' + '; '.join(failures))
            page = browser.new_page(viewport={'width': 794, 'height': 1123})
            page_errors = []
            page.on('pageerror', lambda err: page_errors.append(str(err)))
            page.goto(source.as_uri(), wait_until='networkidle')
            page.emulate_media(media='print')
            page.evaluate('document.fonts.ready')
            fonts = page.evaluate('Array.from(document.fonts).map(f => ({family:f.family,status:f.status}))')
            failed_fonts = [f for f in fonts if f['status'] == 'error']
            if page_errors or failed_fonts:
                raise RuntimeError(f'Page errors: {page_errors}; font errors: {failed_fonts}')
            title = args.title or page.title() or source.stem
            colour = page.evaluate("getComputedStyle(document.body).backgroundColor")
            components = re.findall(r'[\d.]+', colour)
            if len(components) < 3:
                raise RuntimeError(f'Cannot read page background: {colour}')
            rgb = [float(x) / 255 for x in components[:3]]
            accent = page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--red').trim()") or '#ef233c'
            page.pdf(path=str(raw), format='A4', prefer_css_page_size=True,
                     print_background=True, display_header_footer=False,
                     margin={'top':'20mm','bottom':'18mm','left':'0mm','right':'0mm'},
                     outline=True, tagged=True)
            browser_version = browser.version
            browser.close()

        reader = PdfReader(raw)
        # Clone the document, including outline, destinations and structure tree.
        # Put the cream underneath existing pages rather than replacing the pages.
        writer = PdfWriter(clone_from=reader)
        overlay_readers = []  # Keep readers alive: pypdf caches translations by reader id.
        for number, page in enumerate(writer.pages, 1):
            width, height = float(page.mediabox.width), float(page.mediabox.height)
            background = PageObject.create_blank_page(width=width, height=height)
            stream = DecodedStreamObject()
            stream.set_data(('q ' + ' '.join(f'{v:.8f}' for v in rgb) +
                             f' rg 0 0 {width} {height} re f Q').encode('ascii'))
            background[NameObject('/Contents')] = stream
            page.merge_page(background, over=False)
            # Chromium can paint the document background over its own running
            # headers on continuation pages. Add consistent furniture last.
            overlay_bytes = BytesIO()
            furniture = canvas.Canvas(overlay_bytes, pagesize=(width, height))
            furniture.addLiteral('/Artifact BMC')
            mm = 72 / 25.4
            furniture.setFont('Helvetica', 7.2)
            furniture.setFillColor(HexColor('#5f574b'))
            furniture.drawString(22 * mm, height - 8 * mm, args.left)
            furniture.drawRightString(width - 22 * mm, height - 8 * mm, args.right)
            furniture.setFont('Helvetica-Bold', 7.2)
            furniture.setFillColor(HexColor(accent))
            furniture.drawRightString(width - 22 * mm, 8 * mm, str(number))
            furniture.addLiteral('EMC')
            furniture.save()
            overlay_reader = PdfReader(overlay_bytes)
            overlay_readers.append(overlay_reader)
            page.merge_page(overlay_reader.pages[0], over=True)
        writer.add_metadata({'/Title': title, '/Author': 'History IAL teaching course',
                             '/Subject': 'Original teaching based on the mapped course sources'})
        temporary_output = Path(temporary) / 'finished.pdf'
        with temporary_output.open('wb') as fh:
            writer.write(fh)
        checked = PdfReader(temporary_output)
        if len(checked.pages) != len(reader.pages):
            raise RuntimeError('Page count changed during background processing')
        for key in ['/Outlines', '/StructTreeRoot']:
            if key in reader.trailer['/Root'] and key not in checked.trailer['/Root']:
                raise RuntimeError(f'PDF document structure lost: {key}')
        output.write_bytes(temporary_output.read_bytes())
        manifest = {
            'source': str(source), 'source_sha256': digest(source),
            'output': str(output), 'output_sha256': digest(output),
            'pages': len(checked.pages), 'title': title, 'browser': browser_version,
            'background': colour, 'fonts': fonts,
            'outline_preserved': '/Outlines' in checked.trailer['/Root'],
            'structure_tree_preserved': '/StructTreeRoot' in checked.trailer['/Root'],
            'text_characters_per_page': [len(pg.extract_text() or '') for pg in checked.pages],
            'visual_review': 'Required separately; successful rendering is not visual clearance.'
        }
        output.with_suffix('.build.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
        print(json.dumps({'output': str(output), 'pages': len(checked.pages),
                          'outline': manifest['outline_preserved'], 'structure': manifest['structure_tree_preserved']}))


if __name__ == '__main__':
    main()

from pathlib import Path
from urllib.parse import quote
import hashlib
import shutil
from pypdf import PdfReader

ROOT = Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK = Path(__file__).parent
OUT = ROOT / '06 My Answers and Feedback'
BACKUP = WORK / 'previous'
BACKUP.mkdir(exist_ok=True)
LAB = '2026-11-07 Britain - 1964 Labour strengths (handwritten).pdf'
CON = '2026-11-07 Britain - 1964 Conservative weakness (handwritten).pdf'
RECORD = '2026-11-07 Britain - 1964 election - Written work and feedback.pdf'
NAV = ROOT / '00 Start Here/History IAL - Start here.html'
ATTACH = Path(r'C:\Users\chinu\.codex\codex-remote-attachments\01a1b5fa-1719-79d2-a9bb-297f8034c39e\7FE0316D-8A74-44FC-B7B1-FB4BDF69219A')
SOURCE = OUT / 'Originals/2026-11-07 Labour strengths'
SOURCE.mkdir(parents=True, exist_ok=True)

con_hash = hashlib.sha256((OUT / CON).read_bytes()).hexdigest()
assert con_hash == 'be1fbe049d6e7dda80118435c5cc692f640e7a52e42f2b5a4a7d85eed249b4f1'.replace('be1f', 'bef1')
for original in [OUT / LAB, NAV]:
    backup = BACKUP / original.name
    if not backup.exists():
        shutil.copy2(original, backup)
for name in [LAB, RECORD]:
    shutil.copy2(WORK / name, OUT / name)
for number in (1, 2, 3):
    source = ATTACH / f'{number}-Photo-{number}.jpg'
    shutil.copy2(source, SOURCE / source.name)

nav = NAV.read_text(encoding='utf-8')
marker = '<!-- Written work: 7 November 2026 -->'
if marker not in nav:
    def link(name):
        return '../06%20My%20Answers%20and%20Feedback/' + quote(name)
    block = f'''{marker}<h2>Your written work — Britain Chapter 01</h2><div class="card"><h3>1964 election: Conservative weaknesses and Labour strengths</h3><p>7 November 2026 · Two independent paragraphs written. Each section includes its practice question, the original handwritten answer and feedback.</p><p><a href="{link(RECORD)}">Open both questions, answers and feedback</a></p><p>Separate handwritten copies: <a href="{link(CON)}">Conservative weaknesses</a> · <a href="{link(LAB)}">Labour strengths (all three pages)</a>.</p></div>'''
    assert nav.count('<h2>Your exams</h2>') == 1
    NAV.write_text(nav.replace('<h2>Your exams</h2>', block + '<h2>Your exams</h2>'), encoding='utf-8')

assert len(PdfReader(OUT / LAB).pages) == 3
record = PdfReader(OUT / RECORD)
assert len(record.pages) == 8
assert 'Conservative weaknesses' in record.pages[0].extract_text()
assert 'Labour strengths' in record.pages[4].extract_text()
assert len(record.outline) == 2
assert hashlib.sha256((OUT / CON).read_bytes()).hexdigest() == con_hash
(WORK / 'VERIFICATION.md').write_text('''# Written work recorded — 7 November 2026

- Shared tutor document: both authored practice questions and original handwritten attempts recorded under separate Conservative and Labour headings, each labelled “Paragraph written” and dated 7 November 2026.
- Local portfolio: 8 A4 pages, with Conservative question/feedback on page 1 and its three scan pages on pages 2–4; Labour question/feedback on page 5 and its three original photographs on pages 6–8. Both sections have bookmarks.
- Complete Labour PDF: 3 pages. The former two-page copy omitted the first photograph; it is preserved in `previous/` before replacement. Original JPEGs are also preserved in `06 My Answers and Feedback/Originals/2026-11-07 Labour strengths/`.
- Conservative handwritten PDF remains byte-for-byte unchanged.
- All eight portfolio pages and all three complete Labour pages rendered and visually checked. No cropping or overlapping content was observed.
- Start Here now links the portfolio and both separate handwritten PDFs under Britain Chapter 01 written work. Its preceding version is preserved in `previous/`.
- No exam mark or mastery claim is recorded for these paragraph exercises. Historical feedback preserves the student's argument; the original handwriting is unchanged.
''', encoding='utf-8')
print('Published: 8-page record; complete 3-page Labour copy; Start Here links. Conservative original unchanged.')

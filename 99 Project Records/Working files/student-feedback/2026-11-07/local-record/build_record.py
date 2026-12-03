from pathlib import Path
from html import escape
import hashlib
import json
import shutil

from PIL import Image
from pypdf import PdfReader
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK = Path(__file__).parent
OUT = ROOT / '06 My Answers and Feedback'
ATTACH = Path(r'C:\Users\chinu\.codex\codex-remote-attachments\01a1b5fa-1719-79d2-a9bb-297f8034c39e\7FE0316D-8A74-44FC-B7B1-FB4BDF69219A')
TUTOR = 'https://docs.google.com/document/d/1aHCMaYna10q6Vj4VS2s4FfdwMaDMp3-_WTolH05q5Yw/edit?tab=t.0'
LAB_NAME = '2026-11-07 Britain - 1964 Labour strengths (handwritten).pdf'
CON_NAME = '2026-11-07 Britain - 1964 Conservative weakness (handwritten).pdf'
RECORD_NAME = '2026-11-07 Britain - 1964 election - Written work and feedback.pdf'

for family, filename in [('Body', 'georgia.ttf'), ('BodyBold', 'georgiab.ttf'), ('Head', 'arial.ttf'), ('HeadBold', 'arialbd.ttf')]:
    font = Path('C:/Windows/Fonts') / filename
    pdfmetrics.registerFont(TTFont(family, str(font)))
pdfmetrics.registerFontFamily('Body', normal='Body', bold='BodyBold')
W, H = A4
CREAM, RED, BLACK = map(HexColor, ['#fff8ea', '#ef233c', '#111111'])
styles = {
    'body': ParagraphStyle('body', fontName='Body', fontSize=11.3, leading=16, textColor=BLACK),
    'small': ParagraphStyle('small', fontName='Head', fontSize=9.4, leading=13, textColor=BLACK),
    'title': ParagraphStyle('title', fontName='HeadBold', fontSize=22, leading=27, textColor=BLACK),
    'heading': ParagraphStyle('heading', fontName='HeadBold', fontSize=12, leading=16, textColor=RED),
}

def base(c, page, label):
    c.setFillColor(CREAM)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(RED)
    c.rect(42, H-39, W-84, 3, stroke=0, fill=1)
    c.setFillColor(BLACK)
    c.setFont('Head', 9)
    c.drawString(42, 27, 'Britain 1964–90 | Chapter 01 | 7 November 2026')
    c.drawRightString(W-42, 27, str(page))
    c.setFont('Head', 9.5)
    c.drawString(42, H-58, label)

def para(c, text, y, kind='body', gap=9):
    p = Paragraph(text, styles[kind])
    _, h = p.wrap(W-84, H)
    if y-h < 53:
        raise ValueError(f'Content exceeds page: {text[:80]}')
    p.drawOn(c, 42, y-h)
    return y-h-gap

CON_Q = 'Explain why Conservative weaknesses contributed to Labour’s victory in 1964, and assess whether those weaknesses alone explain the result.'
LAB_Q = 'Explain how Labour’s recovery and Wilson’s leadership contributed to its victory in 1964.'
sections = [
    {
        'title': 'Conservative weaknesses', 'question': CON_Q, 'scope': 'Paragraph written: Conservative weaknesses',
        'verdict': 'A developed argument with valid evaluation. The reasoning is stronger than the factual accuracy.',
        'strength': 'Clear focus on lost Conservative support. Scandals are linked to damaged trust, and stop–go to difficulties planning investment. Rising living standards are used to qualify economic criticism and support the judgement that scandals mattered more.',
        'repairs': [
            '<b>Separate the scandals.</b> John Vassall was an Admiralty civil servant convicted of spying for the Soviet Union in 1962. John Profumo was Secretary of State for War; he lied to the Commons about his affair in March 1963 and resigned in June.',
            '<b>Keep the tax direction correct.</b> During the “stop”, higher taxes and interest rates restrained spending and imports. Tax cuts belonged to the “go”.',
            '<b>Support the judgement with explanation.</b> Falling Conservative vote share shows lost support. It does not by itself prove that scandals were the main cause.',
        ],
        'note': 'Approximate figures are sufficient when the meaning stays accurate: Conservatives about 49% to 43%; Labour around 44% at both elections. Evaluation can remain within Conservative weaknesses; this paragraph does not require a Labour comparison.',
        'images': [ROOT / f'work/student-feedback/2026-11-07/paragraph-{n}.png' for n in (1,2,3)],
        'file': CON_NAME,
    },
    {
        'title': 'Labour strengths', 'question': LAB_Q, 'scope': 'Paragraph written: Labour strengths',
        'verdict': 'A clear analytical argument linking party unity, Wilson’s image and modernisation to Labour’s credibility.',
        'strength': 'The answer explains why a united and modern-looking Labour Party could attract voters. Retaining Clause IV is used as a relevant limit because fears of nationalisation could still discourage support.',
        'repairs': [
            '<b>Give Gaitskell appropriate credit.</b> He reversed the unilateral nuclear-disarmament policy in 1961. Labour had recovered unity and was ahead in the polls by 1962. Wilson built on that recovery.',
            '<b>Explain modernisation concretely.</b> Planning and investment in science and technology were intended to modernise industry and improve competitiveness. State planning appealed to the left; efficiency and growth appealed to the right.',
            '<b>Correct the descriptions.</b> Wilson became Labour leader in 1963 and Prime Minister in 1964. His background was lower-middle-class. The contrast with Douglas-Home’s aristocratic image remains relevant.',
        ],
        'note': 'The strongest judgement gives Wilson credit for strengthening and communicating a recovery already underway under Gaitskell. Next reading: Chapter 02, sections 1–2, on the narrow majority and Cabinet management.',
        'images': [ATTACH / f'{n}-Photo-{n}.jpg' for n in (1,2,3)],
        'file': LAB_NAME,
    },
]

def image_page(c, image_path, page, label):
    base(c, page, label)
    iw, ih = Image.open(image_path).size
    scale = min((W-84)/iw, (H-124)/ih)
    dw, dh = iw*scale, ih*scale
    c.drawImage(str(image_path), (W-dw)/2, H-77-dh, width=dw, height=dh)
    c.showPage()

WORK.mkdir(parents=True, exist_ok=True)
c = canvas.Canvas(str(WORK / LAB_NAME), pagesize=A4)
c.setTitle('Britain 1964: Labour strengths — paragraph written 7 November 2026')
for n, image in enumerate(sections[1]['images'], 1):
    image_page(c, image, n, f'Labour strengths | Handwritten attempt {n} of 3')
c.save()

c = canvas.Canvas(str(WORK / RECORD_NAME), pagesize=A4)
c.setTitle('Britain 1964 election — written work and feedback — 7 November 2026')
c.setAuthor('History IAL')
page = 1
for si, section in enumerate(sections):
    base(c, page, 'Written work and feedback')
    c.bookmarkPage(f'section{si}')
    c.addOutlineEntry(section['title'], f'section{si}', level=0)
    y = para(c, escape(section['title']), H-78, 'title', 10)
    y = para(c, escape(section['scope']) + ' | 7 November 2026', y, 'small', 15)
    y = para(c, 'Practice question', y, 'heading', 4)
    y = para(c, escape(section['question']), y, 'body', 12)
    y = para(c, 'Feedback', y, 'heading', 4)
    y = para(c, '<b>' + escape(section['verdict']) + '</b>', y, 'body', 8)
    y = para(c, escape(section['strength']), y, 'body', 10)
    for repair in section['repairs']:
        y = para(c, repair, y, 'body', 8)
    y = para(c, escape(section['note']), y, 'small', 10)
    y = para(c, 'The original handwritten attempt follows on the next three pages. These are paragraph exercises, not complete answers to an official examination question; no exam mark is assigned.', y, 'small', 7)
    y = para(c, f'<link href="{TUTOR}" color="#ef233c">Shared tutor document</link>', y, 'small', 0)
    c.showPage()
    page += 1
    for n, image in enumerate(section['images'], 1):
        image_page(c, image, page, f'{section["title"]} | Handwritten attempt {n} of 3')
        page += 1
c.save()
assert len(PdfReader(WORK / LAB_NAME).pages) == 3
assert len(PdfReader(WORK / RECORD_NAME).pages) == 8
manifest = {
    'date': '2026-11-07', 'conservative_question': CON_Q, 'labour_question': LAB_Q,
    'outputs': {LAB_NAME: 3, RECORD_NAME: 8},
    'labour_sources': [{ 'name': p.name, 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in sections[1]['images']],
    'tutor_document': TUTOR,
    'note': 'The former local Labour PDF contained submitted photos 2 and 3 only. The complete replacement contains photos 1, 2 and 3, in order. Preserve the former PDF before publishing.'
}
(WORK / 'record-manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding='utf-8')
print(json.dumps(manifest['outputs']))

from pathlib import Path
import json
from html import escape

root = Path(__file__).resolve().parents[2]
manifest = json.loads((Path(__file__).parent / 'course_manifest.json').read_text(encoding='utf-8'))
out = root / '04 Revision Booklets/Britain/Rebuilt teaching course'
rows = []
for chapter in manifest['chapters']:
    number = f"{chapter['number']:02}"
    if chapter['status'] == 'reviewed':
        links = f'<a href="{escape(chapter["html"])}">Read the lesson</a> · <a href="{escape(chapter["pdf"])}">PDF · {chapter["pages"]} pages</a>'
        if chapter.get('companion'):
            links += f' · <a href="{escape(chapter["companion"])}">Recall and reasoning</a>'
        status = links
    else:
        status = '<span class="pending">In preparation</span>'
    rows.append(f'<li><span class="number">{number}</span><div><h2>{escape(chapter["title"])}</h2><p>{status}</p></div></li>')
html = '''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Britain — a complete teaching course</title><link rel="stylesheet" href="assets/history.css"><style>
body{font-size:19px}.home{max-width:1040px;margin:0 auto;padding:54px 44px 80px}.home header{border-top:5px solid #111;padding-top:25px}.home h1{max-width:850px}.intro{max-width:760px}.course-list{list-style:none;padding:0;margin:38px 0}.course-list li{display:grid;grid-template-columns:58px 1fr;gap:20px;border-top:1px solid #cbbda5;padding:22px 0}.number{font:700 22px InterW,sans-serif;color:var(--red)}.course-list h2{font-size:22px;margin:0 0 10px}.course-list p{font:15px/1.7 InterW,sans-serif;margin:0}.pending{color:#756a59}.reading-start{border-left:3px solid var(--red);padding-left:24px;max-width:760px;margin-top:30px}a{color:#ab1730;text-underline-offset:3px}.meta{font:14px/1.6 InterW,sans-serif;color:#5f574b}@media(max-width:650px){.home{padding:28px 24px}.course-list li{grid-template-columns:36px 1fr;gap:12px}.course-list h2{font-size:20px}h1{font-size:34px}}
</style></head><body><main class="home"><header><p class="kicker">Pearson Edexcel International A Level History · WHI01/1D</p><h1>Britain, 1964–90</h1><p class="standfirst intro">A connected teaching course: the setting, the story, the explanations and the evidence.</p></header>
<div class="intro"><p>Begin without assuming you remember the subject. Each chapter explains the people, institutions and terms as they enter the story, then connects events to their causes and consequences. Sections introduce the explanation in prose, then set out the main ideas in developed bullet points, with connecting explanation kept between them.</p><p class="meta">''' + escape(manifest['status']) + '''. The complete reading sequence and separate recall/essay companions are available below. The earlier booklets are preserved separately.</p></div>
<section class="reading-start"><h2>Where to begin</h2><p>Open chapter 01. Read the orientation and “How Britain was governed”, then cover it and explain it freely in our chat. I’ll check what you understand, identify important gaps and teach the missing connections. Typos are fine.</p><p>Work through a manageable subsection at a time. Move on when the core is secure; we’ll revisit it later to check that it stays with you.</p><p><a href="01 - The Britain Wilson inherited.html">Start reading chapter 01 →</a></p></section>
<section class="reading-start"><h2>The whole course on one map</h2><p>Four boards for seeing chapters in context: a timeline of every government and turning point, a cause-and-consequence flowchart, the key players, and the recurring essay questions with the factors to weigh.</p><p><a href="00 - Britain 1964-90 context map.pdf">Context map · PDF · 4 pages</a> · <a href="https://claude.ai/artifact/3xJVEcVrVDpjUovRX7V4AF">Live, editable version</a></p><p>Or read it as a story: sixteen connected scenes in order, with a filter to follow one thread such as Northern Ireland or the economy.</p><p><a href="00 - The Britain Story.html">The Britain Story</a> · <a href="https://claude.ai/artifact/EnGismyJQgtJD94w9rHsAV">Online version</a></p></section>
<ol class="course-list">''' + '\n'.join(rows) + '''</ol><p class="meta">Scope: official Issue 6 specification, printed pp. 21–22. Main historical sources: the supplied Stewart and Clayton textbooks, with source notes in each chapter. These are original teaching materials, not Pearson publications or a guarantee of readiness.</p></main></body></html>'''
(out/'Britain - Course home.html').write_text(html,encoding='utf-8')
print('Course home updated')

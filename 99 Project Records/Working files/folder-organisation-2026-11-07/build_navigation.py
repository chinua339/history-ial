from pathlib import Path
from urllib.parse import unquote,urlsplit,quote
from html import escape,unescape
import os,re,json,shutil,hashlib

ROOT=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK=ROOT/'99 Project Records/Working files/folder-organisation-2026-11-07'
plan=json.loads((WORK/'move-plan.json').read_text(encoding='utf-8'))
inventory=json.loads((WORK/'before-inventory.json').read_text(encoding='utf-8'))
moves=sorted(plan['moves'],key=lambda x:len(x['source']),reverse=True)
units={int(k):ROOT/v for k,v in plan['units'].items()}
SHARED=ROOT/plan['shared']
modified=[]

def mapped(path):
    path=Path(os.path.abspath(path))
    try: rel=path.relative_to(ROOT).as_posix()
    except ValueError: return path
    for m in moves:
        if rel==m['source'] or (m['directory'] and rel.startswith(m['source']+'/')):
            return ROOT/(m['destination']+rel[len(m['source']):])
    return path

def backup(path,oldrel=None):
    target=WORK/'previous-content'/(oldrel or path.relative_to(ROOT).as_posix())
    target.parent.mkdir(parents=True,exist_ok=True)
    if not target.exists(): shutil.copy2(path,target)

def href(path): return Path(path).as_uri()
def a(path,label): return f'<a href="{escape(href(path),quote=True)}">{escape(label)}</a>'

# Update local HTML links from their original containing location. Absolute file
# URIs work from both new folders and retained old chat/PDF compatibility paths.
def relocated_url(value,oldfile):
    raw=unescape(value); u=urlsplit(raw)
    if raw.startswith(('#','data:','javascript:','mailto:')): return value
    if u.scheme and u.scheme!='file': return value
    if u.scheme=='file':
        path=unquote(u.path)
        if re.match(r'^/[A-Za-z]:',path): path=path[1:]
        oldtarget=Path(path)
    elif re.match(r'^[A-Za-z]:[\\/]',raw): oldtarget=Path(unquote(raw))
    else: oldtarget=oldfile.parent/unquote(u.path)
    target=mapped(oldtarget)
    if not target.exists(): return value
    result=target.as_uri()
    if u.query: result+='?'+u.query
    if u.fragment: result+='#'+u.fragment
    return escape(result,quote=True)

attribute=re.compile(r'((?:href|src|poster)\s*=\s*)([\"\'])(.*?)\2',re.I|re.S)
for row in inventory:
    old=ROOT/row['path']; new=mapped(old)
    if old.suffix.lower()!='.html' or row['path'].startswith(('work/','07 Shared Handover/')): continue
    text=new.read_text(encoding='utf-8-sig')
    replacement=attribute.sub(lambda m:m.group(1)+m.group(2)+relocated_url(m.group(3),old)+m.group(2),text)
    # The full archive also stores absolute file URLs inside its data rows.
    for move in moves:
        original=(ROOT/move['source']).as_uri()
        target=(ROOT/move['destination']).as_uri()
        replacement=replacement.replace(original,target)
    if replacement!=text:
        backup(new,row['path']);new.write_text(replacement,encoding='utf-8');modified.append(new.relative_to(ROOT).as_posix())

CSS='''*{box-sizing:border-box}body{margin:0;background:#fff8ea;color:#111;font:18px/1.55 Georgia,serif}main{max-width:1100px;margin:auto;padding:48px 40px 70px}header{border-top:6px solid #ef233c;padding-top:22px;margin-bottom:32px}h1,h2,h3,nav,.eyebrow,.button,th,summary{font-family:"Segoe UI",Arial,sans-serif}h1{font-size:43px;line-height:1.12;margin:12px 0 18px;letter-spacing:-1px}h2{font-size:26px;line-height:1.25;margin:36px 0 14px}h3{font-size:21px;margin:0 0 10px}p{margin:10px 0 15px}a{color:#ac1730;text-underline-offset:3px}a:hover{color:#111}.eyebrow{font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.12em;color:#ad1932}.intro{max-width:820px}.muted{color:#5f574b;font-size:15px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:24px}.card{border:1px solid #cfbfa4;border-top:4px solid #111;padding:24px}.card h2{margin:5px 0 10px}.card p{font-size:17px}.card .button{font-size:16px;font-weight:650;display:inline-block;margin-top:6px}.focus{border-left:4px solid #ef233c;padding:8px 24px;margin:28px 0;background:#fbf0dc}.links{display:flex;gap:12px 24px;flex-wrap:wrap}.links a{font-family:"Segoe UI",Arial,sans-serif;font-size:16px;font-weight:600}.folder-list{display:grid;grid-template-columns:1fr 1fr;gap:14px 24px}.folder{border-bottom:1px solid #cfbfa4;padding:10px 0}.folder b{font-family:"Segoe UI",Arial,sans-serif;display:block}.folder span{display:block;font-size:15px;color:#5f574b}table{width:100%;border-collapse:collapse;font-size:17px}th{text-align:left;font-size:14px;border-bottom:2px solid #111}td,th{padding:13px 10px;vertical-align:top}td{border-bottom:1px solid #cfbfa4}td:first-child{width:65%}td a{white-space:nowrap}details{border-top:1px solid #cfbfa4;padding:14px 0}summary{cursor:pointer;font-weight:650}li{margin:8px 0}nav{font-size:15px;margin-bottom:24px}footer{border-top:1px solid #cfbfa4;margin-top:40px;padding-top:16px;font-size:14px;color:#5f574b}.pending{border-left:3px solid #b8860b;padding:4px 18px}@media(max-width:700px){main{padding:28px 18px}.grid,.folder-list{grid-template-columns:1fr}h1{font-size:34px}.card{padding:20px}table{font-size:15px}td,th{padding:10px 4px}.focus{padding-left:16px}.links{gap:12px 18px}}'''

def page(title,content,back=True):
    nav=f'<nav>{a(ROOT/"00 START HERE.html","All four units")}</nav>' if back else ''
    return f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><style>{CSS}</style></head><body><main>{nav}{content}<footer>History IAL · January 2027 · Folder organisation updated 7 November 2026</footer></main></body></html>'

def save(path,title,content,back=True):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists(): backup(path)
    path.write_text(page(title,content,back),encoding='utf-8')

meta={1:('Britain','1964–90','WHI01/1D','12 January 2027','All 16 chapters available, with separate recall and essay practice.'),2:('Russia','1917–91','WHI02/1C','15 January 2027','Lessons 01–09 are available. The course is incomplete; chapters 10–13 are not yet available in the rebuilt set.'),3:('USA Civil Rights','1865–2009','WHI03/1D','20 January 2027','Official papers and guidance, plus the earlier OCR textbook for supporting historical content.'),4:('Superpower Relations','1943–90','WHI04/1C','25 January 2027','Official papers, topic guidance and exemplars. The core textbook and teaching course are still to be added.')}

for n,unit in units.items():
    for folder in ['01 Lessons and Practice','02 Revision Banks','03 My Answers and Feedback','04 Past Papers and Mark Schemes','05 Textbooks and Reading','06 Specification and Exemplars']:
        (unit/folder).mkdir(parents=True,exist_ok=True)
    if n>=3:
        (unit/'01 Lessons and Practice/READ ME.txt').write_text('No teaching course has been added for this unit yet. Use 00 START HERE.html for the available official sources. This empty section does not mean the unit has been studied.\n',encoding='utf-8')
    if n>=2:
        (unit/'03 My Answers and Feedback/READ ME.txt').write_text('Save this unit\'s dated answers, original handwritten pages and feedback here. No completed work is inferred from the folder.\n',encoding='utf-8')
    if n>=3:
        (unit/'02 Revision Banks/READ ME.txt').write_text('Add this unit\'s revision bank here when it is created.\n',encoding='utf-8')
    if n==4:
        (unit/'05 Textbooks and Reading/READ ME.txt').write_text('The intended core textbook has not yet been supplied. Official topic guidance is in 06 Specification and Exemplars.\n',encoding='utf-8')
    title,dates,code,exam,status=meta[n]
    head=f'<header><div class="eyebrow">Unit {n} · {code}</div><h1>{title}<br>{dates}</h1><p class="intro">{status}</p><p class="muted">Exam: {exam} · 2 hours · 50 marks</p></header>'
    if n==1:
        head+=f'<div class="focus"><h3>Continue from today’s study</h3><p>7 November: background, the 1964 election and Wilson’s government to the 1966 election; two independent paragraphs written. Next: brief recall, then Chapter 03.</p><div class="links">{a(unit/"01 Lessons and Practice/03a READ - Modernisation and economic crisis 1964-70.pdf","Read Chapter 03")}{a(unit/"02 Revision Banks/01 My Britain Revision Bank/My Britain Revision Bank.pdf","My revision bank")}{a(SHARED/"03 Study Session Log/History Study Session Log.pdf","Session log")}</div></div>'
    folder_info=[('01 Lessons and Practice','Read the numbered lesson, then use its matching recall/practice file.'),('02 Revision Banks','Evidence for recall and essay arguments.'),('03 My Answers and Feedback','Dated written work, original answers and feedback.'),('04 Past Papers and Mark Schemes','Official papers organised by exam session.'),('05 Textbooks and Reading','Original source books and supporting reading.'),('06 Specification and Exemplars','Unit topic guidance and official exemplar answers.')]
    head+='<h2>Where everything belongs</h2><div class="folder-list">'+''.join(f'<div class="folder"><b>{escape(f)}</b><span>{escape(d)}</span></div>' for f,d in folder_info)+'</div>'
    if n<=2:
        lessons=unit/'01 Lessons and Practice'
        head+='<h2>Lessons in order</h2><table><thead><tr><th>Chapter</th><th>Reading</th><th>Practice</th></tr></thead><tbody>'
        for read in sorted(lessons.glob('*a READ*.pdf')):
            num=read.name[:2]; label=read.stem.split(' - ',1)[1]
            tests=list(lessons.glob(num+'b TEST*.pdf'))
            head+=f'<tr><td><b>{num}</b> · {escape(label)}</td><td>{a(read,"Read")}</td><td>{a(tests[0],"Recall / essay") if tests else "Not added"}</td></tr>'
        head+='</tbody></table>'
        for extra in sorted(lessons.glob('00*')):
            if extra.suffix in ['.pdf','.html']: head+=f'<p>{a(extra,extra.stem)}</p>'
        head+=f'<p class="muted">{a(unit/"99 Reading Views and Course Sources"/("Britain - Course home.html" if n==1 else "Russia - Course home.html"),"Original course reading view")}</p>'
        if n==2:
            head+='<p class="pending">Chapters 10–13 remain to be added. Earlier booklets are retained below as supporting references.</p>'
    head+='<h2>Revision and written work</h2>'
    files=sorted((unit/'02 Revision Banks').rglob('*.pdf'))+sorted((unit/'03 My Answers and Feedback').rglob('*.pdf'))
    head+='<ul>'+''.join(f'<li>{a(f,f.stem)}</li>' for f in files)+'</ul>' if files else '<p>No revision bank or written answers have been added for this unit yet.</p>'
    head+='<h2>Official papers and sources</h2><ul>'
    paper_index=unit/'04 Past Papers and Mark Schemes/00 Past papers index.html'
    head+=f'<li>{a(paper_index,"Browse question papers, mark schemes and examiner reports by session")}</li>'
    for folder in ['05 Textbooks and Reading','06 Specification and Exemplars']:
        for f in sorted((unit/folder).glob('*.pdf')): head+=f'<li>{a(f,f.stem)}</li>'
    head+='</ul>'
    if n==2:
        oldfiles=sorted((unit/'90 Earlier Study Materials').glob('*.pdf'))
        head+='<details><summary>Earlier Russia materials — supporting references</summary><p>The earlier booklets and their known review limitations are retained; they are not a complete replacement for the rebuilt course.</p><ul>'+''.join(f'<li>{a(f,f.stem)}</li>' for f in oldfiles)+'</ul></details>'
    if n==3: head+='<p class="pending">The OCR textbook has a different specification and endpoint. Use relevant historical content; follow the IAL guidance for assessment and the course scope.</p>'
    save(unit/'00 START HERE.html',f'Unit {n} — {title}',head)

    paper_body=f'<header><div class="eyebrow">{code} · Official exam archive</div><h1>{title}<br>Past papers</h1><p>{a(unit/"00 START HERE.html","Back to this unit")}</p></header><p>Open a session for its question paper, mark scheme and available examiner report. Notice-only reports and archive gaps remain identified in the full archive.</p><p>{a(SHARED/"04 Full Exam Archive/Archive index.html","Search the full archive and see its recorded gaps")}</p>'
    folders=sorted([p for p in paper_index.parent.iterdir() if p.is_dir()],key=lambda p:(p.name[-4:],p.name),reverse=True)
    for folder in folders:
        paper_body+=f'<details><summary>{escape(folder.name)}</summary><ul>'+''.join(f'<li>{a(f,f.stem)}</li>' for f in sorted(folder.glob('*.pdf')))+'</ul></details>'
    save(paper_index,f'{title} — Past papers',paper_body)

root_body='<header><div class="eyebrow">Pearson Edexcel International A Level History</div><h1>Your History study folder</h1><p class="intro">Choose a unit. Its lessons, revision, answers, papers and textbooks are together in one place.</p></header>'
root_body+=f'<div class="focus"><h3>Your latest study</h3><p>Britain · 7 November 2026 · approximately four hours · two independent paragraphs.</p><div class="links">{a(units[1]/"00 START HERE.html","Continue Britain")}{a(units[1]/"02 Revision Banks/01 My Britain Revision Bank/My Britain Revision Bank.pdf","My Britain Revision Bank")}{a(SHARED/"03 Study Session Log/History Study Session Log.pdf","Graphical session log")}</div></div><div class="grid">'
for n,unit in units.items():
    name,dates,code,exam,status=meta[n]
    root_body+=f'<section class="card"><div class="eyebrow">Unit {n} · {code}</div><h2>{name}</h2><p><b>{dates}</b> · {exam}</p><p>{status}</p><a class="button" href="{href(unit/"00 START HERE.html")}">Open Unit {n} →</a></section>'
root_body+='</div><h2>Shared guides and study records</h2><ul>'
for f,label in [(SHARED/'01 Exam Method/History IAL - How to answer every question.pdf','How to answer every question'),(SHARED/'02 Specification and Official Guides/History IAL - Your official specification extracts.pdf','Official specification extracts — all four units'),(SHARED/'04 Full Exam Archive/Archive index.html','Search the full exam archive'),(SHARED/'03 Study Session Log/History Study Session Log.pdf','Study session log'),(SHARED/'00 START HERE.html','All shared guides and records')]:
    root_body+=f'<li>{a(f,label)}</li>'
root_body+='<li><a href="https://docs.google.com/document/d/1aHCMaYna10q6Vj4VS2s4FfdwMaDMp3-_WTolH05q5Yw/edit?tab=t.0">Shared tutor document — Chinua IAL History</a></li></ul>'
root_body+=f'<details><summary>Previous versions and project records</summary><p>Older copies and supporting records are preserved separately from daily study.</p><ul><li>{a(ROOT/"90 Previous Versions/00 Archive index.html","Previous versions and original notes")}</li><li>{a(ROOT/"99 Project Records/00 Project records.html","Project records and handover")}</li></ul></details>'
save(ROOT/'00 START HERE.html','History IAL — Start Here',root_body,False)

shared_body='<header><div class="eyebrow">All four units</div><h1>Shared guides<br>and study records</h1><p>Exam method, official guidance and the ongoing study log.</p></header>'
for folder in sorted(p for p in SHARED.iterdir() if p.is_dir()):
    shared_body+=f'<h2>{escape(folder.name)}</h2><ul>'
    for f in sorted(folder.glob('*')):
        if f.suffix in ['.pdf','.html','.url'] and not f.name.startswith('00 START'): shared_body+=f'<li>{a(f,f.stem)}</li>'
    shared_body+='</ul>'
shared_body+='<p><a href="https://docs.google.com/document/d/1aHCMaYna10q6Vj4VS2s4FfdwMaDMp3-_WTolH05q5Yw/edit?tab=t.0">Open the shared tutor document</a></p>'
save(SHARED/'00 START HERE.html','History IAL — Shared guides',shared_body)

archive=ROOT/'90 Previous Versions'
archive_body='<header><div class="eyebrow">Preserved references</div><h1>Previous versions</h1><p>These are older copies and records. Use the unit folders for daily study.</p></header><ul>'
for folder in sorted(archive.iterdir()):
    if folder.is_dir(): archive_body+=f'<li>{a(folder,folder.name)}</li>'
archive_body+=f'<li>{a(units[2]/"90 Earlier Study Materials","Earlier Russia booklets")}</li>'
external=Path(r'C:\Users\chinu\Documents\Codex Archives\History IAL - old Britain - 2026-11-05')
if external.exists(): archive_body+=f'<li>{a(external,"Old Britain archive — preserved outside the study folder")}</li>'
archive_body+='</ul>'
save(archive/'00 Archive index.html','History IAL — Previous versions',archive_body)
records=ROOT/'99 Project Records'
records_body=f'<header><div class="eyebrow">Supporting files</div><h1>Project records</h1><p>Handover, source checks, course-production files and preserved working versions.</p></header><ul><li>{a(records/"Shared Handover/HANDOVER.md","Shared handover")}</li><li>{a(records/"Shared Handover/CURRENT-STATUS.md","Saved course status")}</li><li>{a(records/"Shared Handover","Shared instructions and review records")}</li><li>{a(records/"Working files","Working files and earlier builds")}</li><li>{a(WORK/"move-plan.json","Folder move record")}</li></ul><p>Study materials are in Units 1–4. This section preserves supporting files without mixing them into the lesson sequence.</p>'
save(records/'00 Project records.html','History IAL — Project records',records_body)

layout='''# Folder guide

Open **00 START HERE.html** for the clickable study dashboard.

- 01 Unit 1 - Britain 1964-90
- 02 Unit 2 - Russia 1917-91
- 03 Unit 3 - USA Civil Rights 1865-2009
- 04 Unit 4 - Superpower Relations 1943-90
- 05 Shared Guides and Study Log
- 90 Previous Versions
- 99 Project Records

Each unit uses the same sections: 01 Lessons and Practice; 02 Revision Banks; 03 My Answers and Feedback; 04 Past Papers and Mark Schemes; 05 Textbooks and Reading; 06 Specification and Exemplars. Britain and Russia also retain their reading views and course source files under 99. The earlier Russia booklets remain accessible under 90 within Russia.

Original textbooks, official PDFs, handwritten work and previous versions have been preserved. Old folder paths remain as hidden compatibility links so earlier chat links and PDF references still open. Use the visible unit folders for new work. The move plan and verification are in 99 Project Records/Working files/folder-organisation-2026-11-07.
'''
(ROOT/'FOLDER GUIDE.md').write_text(layout,encoding='utf-8')
(WORK/'rewritten-html.json').write_text(json.dumps(modified,indent=2),encoding='utf-8')
print(json.dumps({'updated_existing_html':len(modified),'unit_dashboards':4,'paper_indexes':4,'new_main_index':str(ROOT/'00 START HERE.html')},indent=2))

from pathlib import Path
import json,html,hashlib,re,shutil
from collections import Counter
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parent.parent
OUT=Path(r'C:\Users\chinu\Documents\Codex\2026-11-01\edexcel-functional-skills-ial-whi041c-component-2\outputs')
W=ROOT/'work/archive-audit'
archive=json.loads((ROOT/'03 Past Papers/Archive manifest.json').read_text(encoding='utf8'))
base=json.loads((ROOT/'00 Start Here/source-manifest.json').read_text(encoding='utf8'))
notices={x[0] for x in json.loads((W/'validation.json').read_text())['short_reports']}
for x in archive:
    if x['file'] in notices:x['report_note']='Unavailability notice; not substantive feedback'
    if x['session']=='June 2021':x['series_note']='Unseen assessment materials for teacher-assessed grades; not a normal examination sitting'
    if x['session']=='October 2020':x['series_note']='October sitting; summer 2020 cover dates may remain on reused papers'
    if x['unit']=='2C' and x['session']=='June 2025' and x['kind']=='Mark scheme':x['quality_note']='Generic Q1(a) level grid omitted in original; consult January 2025 grid or SAMs'
def key(x):
    s=x.get('session','January 0').split();return (x.get('unit',''),int(s[-1]),{'January':1,'June':6,'October':10}.get(s[0],0),x.get('kind',''))
archive.sort(key=key)
(ROOT/'03 Past Papers/Archive manifest.json').write_text(json.dumps(archive,indent=2,ensure_ascii=False),encoding='utf8')
sources={x['file']:x for x in base if not x['file'].startswith('03 Past Papers/')}
sources.update({x['file']:x for x in archive if x['status']=='downloaded'})
ziprel='01 Official Specification and Guides/Training/Pearson Effective Delivery and Assessment - 16IAH01.zip'
zipurl='https://qualifications.pearson.com/content/dam/pdf/International%20Advanced%20Level/history/2015/teaching-and-learning/16IAH01.zip'
for name in ['16IAH01 Presentation.pdf','S02 16IAH01 Delegate Booklet.pdf']:
    rel='01 Official Specification and Guides/Training/'+name;p=ROOT/rel
    sources[rel]={'file':rel,'url':zipurl,'archive_member':name,'pages':len(PdfReader(p).pages),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'accessed':'2026-11-01','note':'Extracted unchanged from official training ZIP; older supporting guidance'}
(ROOT/'00 Start Here/source-manifest.json').write_text(json.dumps(list(sources.values()),indent=2,ensure_ascii=False),encoding='utf8')
zipdata={'file':ziprel,'url':zipurl,'bytes':(ROOT/ziprel).stat().st_size,'sha256':hashlib.sha256((ROOT/ziprel).read_bytes()).hexdigest(),'accessed':'2026-11-01','note':'Original ZIP; testzip passed; only presentation and delegate booklet extracted. Contains older specification and other options.'}
(ROOT/'01 Official Specification and Guides/Training/Training provenance.json').write_text(json.dumps(zipdata,indent=2),encoding='utf8')
def local(rel,label=None,page=None):
    target=(ROOT/rel).as_uri()+(f'#page={page}' if page else '')
    return '<a href="'+html.escape(target,quote=True)+'">'+html.escape(label or Path(rel).name)+'</a>'
def official(x):return '<a href="'+html.escape(x['url'],quote=True)+'">Pearson original</a>'
css='''body{background:#f1e3c7;color:#29271f;font:17px/1.55 Calibri,Segoe UI,sans-serif;margin:0}main{max-width:1200px;margin:auto;padding:42px 30px}h1,h2{font-family:Georgia,serif}h1{font-size:44px;line-height:1.12}h2{margin:32px 0 12px}h3{color:#99492f}a{color:#8b3c28;text-underline-offset:3px}header{border-top:10px solid #99492f;padding-top:20px}.eyebrow{letter-spacing:.12em;font-size:13px;text-transform:uppercase;color:#555b3d}.card{background:#e4d1aa;padding:22px 26px;margin:20px 0;border-radius:5px}.stats{display:flex;gap:18px;flex-wrap:wrap}.stats div{padding:18px 24px;background:#29271f;color:#f1e3c7;flex:1;min-width:140px}.stats b{font:34px Georgia,serif;display:block}table{border-collapse:collapse;width:100%;font-size:15px}th,td{text-align:left;vertical-align:top;padding:11px;border-bottom:1px solid #bba47f}th{background:#555b3d;color:#f1e3c7}tbody tr:nth-child(even){background:#e9d9b9}.small{font-size:14px;color:#625747}.tag{font-size:13px;color:#8b3c28;font-weight:bold}.controls{display:flex;gap:12px;margin:20px 0;flex-wrap:wrap}input,select{font:17px Calibri;padding:11px;background:#e4d1aa;color:#29271f;border:1px solid #7d6d52;border-radius:3px}input{min-width:300px;flex:1}nav a{display:inline-block;margin-right:20px}code{overflow-wrap:anywhere}details{margin:14px 0}summary{cursor:pointer;font-weight:bold}button{font:inherit;background:#555b3d;color:#f1e3c7;border:0;padding:10px 16px;cursor:pointer}@media(max-width:700px){main{padding:24px 12px}h1{font-size:32px}table{font-size:13px}td,th{padding:7px}.scroll{overflow-x:auto}}'''
units={'1D':'Britain · WHI01/1D','2C':'Russia · WHI02/1C','3D':'USA · WHI03/1D','4C':'Superpowers · WHI04/1C'}
gaps=[('1D','January 2019','Examiner report'),('4C','January 2019','Examiner report'),('4C','October 2019','Mark scheme')]
rows=[]
for unit in units:
    sessions=sorted({x['session'] for x in archive if x['unit']==unit},key=lambda s:(int(s.split()[-1]),{'January':1,'June':6,'October':10}[s.split()[0]]))
    for session in sessions:
        items=[x for x in archive if x['unit']==unit and x['session']==session];cells=[]
        for kind in ['Question paper','Mark scheme','Examiner report']:
            a=[x for x in items if x['kind']==kind]
            if a:
                x=a[0]
                if x['status']=='downloaded':
                    cell=local(x['file'],kind)+f'<br><span class="small">{x["pages"]} pp. · {official(x)}</span>'
                    if x.get('report_note'):cell+='<br><span class="tag">Notice only — no report produced</span>'
                    if x.get('quality_note'):cell+='<br><span class="tag">Q1(a) grid omitted; use January 2025</span>'
                else:cell='<span class="tag">Restricted — not downloaded</span><br>'+official(x)
                if kind=='Mark scheme':
                    for z in items:
                        if z['kind']=='Provisional mark scheme':cell+='<br>'+local(z['file'],'Additional provisional scheme')
            elif (unit,session,kind) in gaps:cell='<span class="tag">Not located in public archive</span>'
            elif session=='June 2021' and kind=='Examiner report':cell='<span class="small">Not expected: unseen assessment materials</span>'
            else:cell='<span class="small">Not listed</span>'
            cells.append(cell)
        note=''
        if session=='June 2021':note='<br><span class="tag">Unseen assessment materials, not a normal sitting</span>'
        if session=='October 2020':note='<br><span class="small">Summer cover dates may remain</span>'
        search=html.escape(' '.join([units[unit],session]+['notice' if x.get('report_note') else x['status'] for x in items]),quote=True)
        rows.append(f'<tr class="paper-row" data-unit="{unit}" data-search="{search.lower()}"><td>{units[unit]}</td><td>{session}{note}</td>'+''.join('<td>'+x+'</td>' for x in cells)+'</tr>')

exrows=[]
exnotes={'Unit 1 - Depth':'Other-option comparisons; also use Britain June 2018 report pp. 4–7.',
 'Unit 2 - Breadth Study with Source Evaluation Section A':'Russia 10/10 Q1(a), pp. 8–11; Russia Level 2 Q1(b), pp. 12–14; China Level 4 Q1(b), pp. 18–22.',
 'Unit 2 - Breadth Study with Source Evaluation Section B':'Russia Level 2, pp. 2–5; other-option Level 4, pp. 12–18.',
 'Unit 3 - Thematic Study with Source Evaluation Section A':'USA Level 3, pp. 6–12; USA Level 4, pp. 13–18; Churchill Level 5, pp. 19–24.',
 'Unit 3 - Thematic Study with Source Evaluation Section B':'USA Level 2, pp. 2–7; same question mid-Level 5, pp. 19–24.',
 'Unit 4 International Study with Historical Interpretations Section A':'Superpowers mid-Level 4, pp. 12–16; mid-Level 2, pp. 28–32; same question high-Level 5, pp. 33–36.',
 'Unit 4 International Study with Historical Interpretations Section B':'Superpowers Level 5, pp. 3–6. Other-option examples follow.'}
for rel,x in sorted(sources.items()):
    if '/Exemplars/' in rel:
        note=next(v for k,v in exnotes.items() if k in rel)
        exrows.append('<tr><td>'+local(rel)+f'<br><span class="small">{x["pages"]} pp. · {official(x)}</span></td><td>{note}</td></tr>')
otherrows=[]
for rel,x in sorted(sources.items()):
    if rel.startswith('01 ') and '/Exemplars/' not in rel:
        otherrows.append('<tr><td>'+local(rel)+'</td><td>'+str(x['pages'])+'</td><td>'+official(x)+(' · ZIP member' if x.get('archive_member') else '')+'</td></tr>')

body=f'''<header><div class="eyebrow">History IAL / public source audit / 1 November 2026</div><h1>Your exam archive</h1><p>Britain, Russia, USA civil rights and Superpower Relations. All original PDFs are preserved in the shared local History IAL folder.</p><nav><a href="#papers">Papers by series</a><a href="#exemplars">Marked exemplars</a><a href="#guidance">Specification and guidance</a></nav></header>
<div class="stats"><div><b>78</b>question-paper files</div><div><b>77</b>final mark schemes</div><div><b>57</b>substantive reports</div><div><b>7</b>standalone exemplar packs</div></div>
<div class="card"><h2 style="margin-top:0">Start with the answer guide</h2><p>{local('04 Revision Booklets/History IAL - How to answer every question.pdf','Open the 15-page answer guide')} · {local('01 Official Specification and Guides/History IAL - Your official specification extracts.pdf','Open your exact specification extract')}</p><p>The guide explains all eight tasks, suggests flexible structures, flags common errors and gives precise exemplar page references.</p></div>
<details open><summary>What the collection does — and does not — contain</summary><p>231 downloaded exam PDF files: 78 question papers, 77 final mark schemes, 72 report files and four provisional June 2021 mark schemes. Fifteen report files are only notices that no report was produced; 57 contain substantive feedback. The four June 2021 papers are unseen assessment materials for teacher-assessed grades, not ordinary examination sittings. The other 74 question papers are normal-series files.</p><p>Twenty-four January/June 2026 files are publicly listed as restricted; they are indexed below but not downloaded. October 2026 materials for these options were not listed in the public index checked on 1 November. An unlisted or restricted item is not a completed collection.</p><p>Three older files remain unlocated: Britain January 2019 examiner report; Superpowers January 2019 examiner report; Superpowers October 2019 mark scheme. This is an availability finding, not evidence that no file was ever published.</p><p>Some early PDFs are scans, and some source booklets come before the question paper. Empty text extraction does not mean missing pages. October 2020 papers may retain summer cover dates because cancelled summer papers were reused. The Russia June 2025 mark scheme omits the generic Q1(a) grid; use January 2025 or the sample assessment grid alongside it.</p><p class="small">Basis: Pearson’s complete public History course-materials search result (999 items across all options; exhaustive query), filtered for your four options, with one Russia October 2016 mark scheme recovered by checking its generic filename and cover. Source URLs, file hashes and page counts are recorded in {local('03 Past Papers/Archive manifest.json','the archive manifest')}. The master {local('00 Start Here/source-manifest.json','source manifest')} lists {len(sources)} official source PDFs; the training ZIP is recorded separately.</p><p class="small"><a href="https://qualifications.pearson.com/en/qualifications/edexcel-international-advanced-levels/history-2015.coursematerials.html">Pearson course materials</a> · <a href="https://qualifications.pearson.com/en/support/support-topics/exams/past-papers.html">Pearson past-paper access and October 2020 notes</a> · <a href="https://qualifications.pearson.com/content/dam/pdf/Support/DD02688_Customer_Facing_Asset_V2g.pdf">Pearson 2021 assessment guidance</a></p></details>
<h2 id="papers">Papers, mark schemes and reports</h2><div class="controls"><label>Option <select id="unit"><option value="">All four</option>{''.join(f'<option value="{k}">{v}</option>' for k,v in units.items())}</select></label><input id="search" aria-label="Search archive" placeholder="Search a year, series, notice or restricted"><button id="reset">Reset</button></div><p id="count" class="small"></p><div class="scroll"><table><thead><tr><th>Option</th><th>Series</th><th>Question paper</th><th>Mark scheme</th><th>Examiner report</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
<h2 id="exemplars">Official marked exemplars</h2><p>Page references are PDF pages. Other-option answers illustrate assessment skills; their historical content is not added to your syllabus.</p><table><thead><tr><th>Pack</th><th>Useful places to start</th></tr></thead><tbody>{''.join(exrows)}</tbody></table><p>{local('03 Past Papers/Unit 1 Britain/June 2018/Examiner report.pdf','Britain June 2018 high-Level 4 answer',4)} — commentary p. 4, script across pp. 4–7. Reports from other sessions also contain candidate scripts where available.</p>
<h2 id="guidance">Specification, sample assessments and guidance</h2><table><thead><tr><th>Resource</th><th>Pages</th><th>Source</th></tr></thead><tbody>{''.join(otherrows)}</tbody></table><p>{local(ziprel,'Original Pearson training ZIP')} · <a href="{zipurl}">Pearson download</a>. The ZIP contains older documents and other options. Use the current Issue 6 specification as the scope authority.</p>
<footer><p>Files are shared between Codex and Claude through this local folder. App chat histories are separate. Full current textbooks remain to be acquired; see the setup brief and handover.</p></footer>
<script>const rows=[...document.querySelectorAll('.paper-row')],s=document.getElementById('search'),u=document.getElementById('unit');function filter(){{let n=0;const terms=s.value.toLowerCase().trim().split(/\s+/).filter(Boolean);for(const r of rows){{const show=(!u.value||r.dataset.unit===u.value)&&terms.every(t=>r.dataset.search.includes(t));r.hidden=!show;if(show)n++;}}document.getElementById('count').textContent=n+' of '+rows.length+' option/series rows shown';}}s.addEventListener('input',filter);u.addEventListener('change',filter);document.getElementById('reset').onclick=()=>{{s.value='';u.value='';filter();}};filter();</script>'''
archivehtml='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>History IAL - Exam archive</title><style>'+css+'</style></head><body><main>'+body+'</main></body></html>'
(ROOT/'03 Past Papers/Archive index.html').write_text(archivehtml,encoding='utf8')
(OUT/'History IAL - Exam archive.html').write_text(archivehtml,encoding='utf8')

start=ROOT/'00 Start Here/History IAL - Start here.html'
backup=ROOT/'00 Start Here/Archive';backup.mkdir(exist_ok=True)
if not (backup/'Start here - initial setup 2026-11-01.html').exists():shutil.copy2(start,backup/'Start here - initial setup 2026-11-01.html')
old=start.read_text(encoding='utf8');bookmatch=re.search(r'<div class="card"><h2>Books to obtain</h2>.*?</div>',old,re.S)
books=bookmatch.group(0) if bookmatch else '<p>See the setup brief for the identified books and ISBNs.</p>'
home=f'''<header><div class="eyebrow">Pearson Edexcel International A Level / January 2027</div><h1>Your History study folder</h1><p>Shared local workspace · updated 1 November 2026</p></header><div class="card"><h2 style="margin-top:0">Start here</h2><p>{local('04 Revision Booklets/History IAL - How to answer every question.pdf','How to answer every question — 15-page guide')}</p><p>{local('01 Official Specification and Guides/History IAL - Your official specification extracts.pdf','Your official specification — all four options')}</p><p>{local('03 Past Papers/Archive index.html','Search the full collected exam archive and exemplars')}</p><p>{local('00 Start Here/History IAL - Research and setup.pdf','Original research, textbooks and setup brief')}</p></div><div class="stats"><div><b>231</b>exam PDF files</div><div><b>7</b>exemplar packs</div><div><b>4</b>options mapped</div></div><p>2026 restricted files and three older archive gaps are clearly identified in the archive index. Fifteen examiner-report files are notices only. Full textbooks remain to be acquired; the new answer guide is ready, while full teaching booklets await a mapped pilot.</p><h2>Your exams</h2><table><tr><th>Option</th><th>Date</th></tr><tr><td>WHI01/1D Britain 1964–90</td><td>12 January 2027</td></tr><tr><td>WHI02/1C Russia 1917–91</td><td>15 January 2027</td></tr><tr><td>WHI03/1D USA civil rights 1865–2009</td><td>20 January 2027</td></tr><tr><td>WHI04/1C Superpowers 1943–90</td><td>25 January 2027</td></tr></table><p>Each paper: 2 hours, 50 marks, 25% of IAL. Centre clock-time administration is deferred at your request.</p>{books}<h2>Working together</h2><p>The master folder is <code>{html.escape(str(ROOT))}</code>. It is pinned in File Explorer Quick access and the Codex project. Claude was configured to use the same folder during setup; newly saved files are part of that shared record, not automatically copied into its conversation history.</p><p>Before editing, read {local('AGENTS.md','the shared instructions')} and {local('07 Shared Handover/HANDOVER.md','the current handover')}. Use one editor per file. New authored documents use charcoal, warm cream, rust and moss; official originals retain their source formatting.</p>'''
start.write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>History IAL - Start here</title><style>'+css+'</style></head><body><main>'+home+'</main></body></html>',encoding='utf8')

# Verify every source file still matches its recorded content.
bad=[]
for rel,x in sources.items():
    q=ROOT/rel
    if not q.exists() or hashlib.sha256(q.read_bytes()).hexdigest()!=x['sha256']:bad.append(rel)
if bad:raise RuntimeError('Source integrity failed: '+str(bad))
audit={'verified':'2026-11-01','exam_files':231,'question_papers':78,'normal_series_question_files':74,'unseen_assessment_2021_papers':4,'final_mark_schemes':77,'provisional_mark_schemes':4,'report_files':72,'substantive_reports':57,'notice_only_reports':15,'restricted_2026_files':24,'official_source_pdf_count':len(sources),'older_public_gaps':gaps,'source_integrity':'All source SHA-256 hashes match','visual_checks':{'Britain January 2020':'Cover code and option verified visually','Russia January 2020':'Source 1 and 2 present on PDF pp. 22–23; text extraction Fr om caused heuristic false flag','USA January 2019':'Scanned cover, sources pp. 2–3 and questions pp. 6/16 verified visually','USA June 2019':'Both sources present pp. 26–27; split text caused heuristic false flag','Superpowers January 2019':'Scanned cover, extracts p. 2 and questions pp. 4/14 verified visually'},'authored_outputs':{'answer_guide_pages':15,'specification_extract_pages':21,'rendering':'All pages rendered; contact sheets visually inspected, with full-size checks of source-area pages, selected guide pages and cover.'}}
(ROOT/'07 Shared Handover/Archive audit - 2026-11-01.json').write_text(json.dumps(audit,indent=2),encoding='utf8')
print(json.dumps({'official_source_PDFs':len(sources),'archive_rows':len(rows),'hash_check':'passed','outputs':[str(OUT/'History IAL - Exam archive.html')]},indent=2))

from pathlib import Path
from urllib.parse import quote
import json, html, shutil
ROOT=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
W=ROOT/'work/russia-full-check'
data=json.loads((W/'audit-findings.json').read_text(encoding='utf-8'))
def link(path,label):return f'<a href="{Path(path).as_uri()}">{html.escape(label)}</a>'
report=ROOT/'07 Shared Handover/Russia - Full independent check - 2026-11-02.html'
start=ROOT/'00 Start Here/History IAL - Start here.html'
source=ROOT/'02 Textbooks and Reading/Unit 2 Russia/Russia source map.html'
tb=ROOT/'02 Textbooks and Reading/Unit 2 Russia/Communist States in the 20th Century - Pearson 2015.pdf'
# Preserve navigation before making the requested update.
for p in [start,ROOT/'02 Textbooks and Reading/Unit 2 Russia/Book record.json',ROOT/'02 Textbooks and Reading/Textbooks to obtain.json',ROOT/'AGENTS.md']:
 backup=W/('before-'+p.name)
 if not backup.exists():shutil.copy2(p,backup)
s=start.read_text(encoding='utf-8')
s=s.replace('The Russia textbook has now been supplied and saved; the remaining core textbooks are still to be acquired. The answer guide is ready, while full teaching booklets await a mapped pilot.','The Russia textbook and both planned Britain textbooks are saved locally. The complete Russia teaching set has been independently reviewed; corrections are pending. USA and Superpowers core books remain to be acquired.')
s=s.replace('The Russia book has now been supplied by you and saved. The remaining titles are still to be obtained.','Russia and both Britain titles have been supplied and saved. USA and Superpowers remain to be obtained; the optional Britain supplement is not a required purchase.')
s=s.replace('Russia and Superpowers first. The old OCR Civil Rights PDF is supporting knowledge only. See the brief for coverage limits and digital-access notes.','This week: Russia plus Britain with your tutor. Superpowers is paused this week. The old OCR Civil Rights PDF is supporting knowledge only. See the current handover for priorities.')
s=s.replace('New authored documents use charcoal, warm cream, rust and moss; official originals retain their source formatting.','New authored documents use the selected Bold & clean design: cream, black and red, with gold for Must know and Common confusion. Official originals retain their source formatting.')
book_records=json.loads((ROOT/'02 Textbooks and Reading/Unit 1 Britain/Book records.json').read_text(encoding='utf-8'))
inventory=json.loads((ROOT/'02 Textbooks and Reading/Textbooks to obtain.json').read_text(encoding='utf-8'))
britain='<p><b>Britain received:</b> '+'; '.join(link(ROOT/x['file'],x['title']) for x in inventory if x.get('unit','').startswith('Britain'))+'. Both are the planned Pearson source books; detailed Britain coverage checking is next.</p>'
s=s.replace('<h2>Textbook collection</h2>','<h2>Textbook collection</h2>'+britain)
current='<div class="card" id="russia"><h2>Russia: current teaching set</h2><p><b>137 pages reviewed · 94 bank items · corrections pending.</b> Keep the teaching format, but use the '+link(report,'independent check')+' before memorising disputed facts. Claude will correct and rebuild the PDFs.</p><p>'+link(source,'Russia textbook-to-specification source map')+'</p><ul>'
for x in data['inputs']:current+='<li>'+link(ROOT/x['file'],Path(x['file']).name.removesuffix('.pdf'))+f' <span class="small">({x["pages"]} pages)</span></li>'
current+='</ul><p class="small">Current filenames above. Older drafts are preserved in Superseded folders; they are not the current study copies.</p></div>'
assert 'id="russia"' not in s
s=s.replace('<h2>Your exams</h2>',current+'<h2>Your exams</h2>')
# Follow the latest chosen palette without altering source PDFs.
for a,b in {'#f1e3c7':'#fbf3e4','#29271f':'#111111','#99492f':'#d62828','#8b3c28':'#a51d1d','#555b3d':'#111111','#e4d1aa':'#f1dfc6','#e9d9b9':'#f5e8d3'}.items():s=s.replace(a,b)
start.write_text(s,encoding='utf-8')

css='body{background:#fbf3e4;color:#111111;font:17px/1.5 system-ui,Segoe UI,sans-serif;margin:0}main{max-width:1100px;margin:auto;padding:36px 24px}header{border-top:10px solid #d62828}a,h2{color:#a51d1d}table{border-collapse:collapse;width:100%;font-size:15px}td,th{padding:12px;border-bottom:1px solid #baa687;text-align:left;vertical-align:top}th{background:#111111;color:#fbf3e4}.note{border-left:5px solid #d62828;background:#f1dfc6;padding:20px}.scroll{overflow:auto}'
sp=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Russia source map</title><style>'+css+'</style><main><header><h1>Russia: sources and coverage</h1></header>',
 '<p>'+link(tb,'Communist States in the 20th Century — Pearson 2015')+' · '+link(ROOT/'01 Official Specification and Guides/Specification - Issue 6.pdf','IAL Issue 6 specification')+' · '+link(ROOT/'03 Past Papers/Archive index.html','Official papers and exemplars')+'</p>',
 '<div class="note"><b>Independent review completed 2 November 2026; corrections pending.</b> The textbook is the historical source, not the IAL assessment authority. Use the '+link(report,'full correction and coverage report')+'. UK exam-preparation and interpretation questions in the textbook are not the WHI02/1C format.</div>',
 '<p>Printed textbook page +2 = PDF page. The later 1985–91 material is redistributed into the relevant themes. Source-area flags come from bold italics in the IAL specification, printed pp.28–29 (PDF pp.34–35).</p>',
 '<div class="scroll"><table><tr><th>IAL bullet / current booklet</th><th>Textbook printed pages</th><th>Remaining coverage work</th></tr>']
for code,pages,present,repair in data['coverage']:
 rec=next(x for x in data['inputs'] if Path(x['file']).name.startswith('Russia '+code+' '))
 startpage=int(pages.split('–')[0])+2
 sp.append('<tr><td>'+link(ROOT/rec['file'],Path(rec['file']).name.removesuffix('.pdf'))+'</td><td><a href="'+tb.as_uri()+'#page='+str(startpage)+'">'+html.escape(pages)+'</a></td><td>'+html.escape(repair)+'</td></tr>')
sp+=['</table></div><p>'+link(ROOT/'05 Recall and Workbooks/Russia Evidence Bank.pdf','Current Evidence Bank')+' · '+link(ROOT/'04 Revision Booklets/Russia/Russia answer guide.pdf','Current answer guide')+' · '+link(start,'Back to Start Here')+'</p><p>USA and Superpowers textbooks remain to be acquired. Both planned Britain books are already in Unit 1 Britain. No additional Britain purchase is required before checking the supplied books.</p></main></html>']
source.write_text(''.join(sp),encoding='utf-8')

p=ROOT/'02 Textbooks and Reading/Unit 2 Russia/Book record.json'
r=json.loads(p.read_text(encoding='utf-8'))
r['coverage_mapping']='Mapped to all 12 Russia IAL bullets in Russia source map.html, 2 November 2026. Full current authored set independently reviewed; corrections and late-period gaps remain. See 07 Shared Handover/Russia - Full independent check - 2026-11-02.html. This does not certify every textbook statistic.'
r['current_source_map']='02 Textbooks and Reading/Unit 2 Russia/Russia source map.html'
p.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for x in inventory:
 if x['unit']=='Russia':
  x['file']=str(tb.relative_to(ROOT))
  x['status']='User-supplied PDF received; full authored Russia set reviewed 2 November 2026. Corrections pending; see source map and shared review.'
(ROOT/'02 Textbooks and Reading/Textbooks to obtain.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

p=ROOT/'AGENTS.md';s=p.read_text(encoding='utf-8')
s=s.replace('Full course teaching booklets/workbooks still await accessible mapped textbooks and an agreed small pilot; do not launch full-scale course production from the exam-technique request alone.','The Russia method and design were subsequently approved, and Claude has completed the current Russia set. Codex independently reviewed all 15 PDFs (137 pages) on 2 November 2026; corrections and late-period gaps remain, so do not describe them as cleared. See the latest handover and Russia full-check report. The original pilot restriction is superseded for Russia; do not extend production to another course without the applicable source mapping and user instruction.')
s=s.replace('Provisional workload: 24 focused hours/week including tutoring, with 8 Russia, 7 Superpowers, 5 Britain, 4 USA. Review after the first week; protect sleep and gym. Learning pace determines adjustment, not a grade guarantee.','Current week (user decision, 2 November 2026): Russia plus Britain with the tutor; Superpowers paused this week. The earlier 24-hour split was provisional, not a fixed user commitment. Review pace after actual study; protect sleep and gym. Learning pace determines adjustment, not a grade guarantee.')
p.write_text(s,encoding='utf-8')
print('Updated Start Here, Russia source map, source records and stale phase/week instructions. Reviewed PDFs unchanged.')

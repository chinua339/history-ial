from pathlib import Path
import sys,json,hashlib,re
W=Path(__file__).parent
sys.path.insert(0,str(W/'vendor'))
from bs4 import BeautifulSoup
BACK=W.parent/'previous-releases'/'britain-before-developed-points-20261106'/'Britain'/'Rebuilt teaching course'
names=['12 - Victory and vulnerability','13 - Women work and family','14 - Education and opportunity 1964-90','15 - Crime punishment and the state 1964-90','16 - Culture media and social change 1964-90']+[f'{n} - Recall and reasoning' for n in range(12,17)]
repairs={
 '13 - Women work and family':'Removed redundant added lead labels where the original bold wording already supplied the same lead (Unpaid work, Occupational segregation, The double burden).',
 '14 - Education and opportunity 1964-90':'Removed the redundant added Distance learning label, retaining the original bold lead.',
 '15 - Crime punishment and the state 1964-90':'Set break-after:auto on the figure context note so the table and full source note remain together on page 2; reduced 17 to 16 pages. A cropped page-3 check confirmed the bullet dot was present, so no unnecessary marker alteration was made.',
 '16 - Culture media and social change 1964-90':'Kept source note 25 together with local break-inside:avoid, removing a four-word orphaned tail on page 25. Full source entry now starts page 25.',
 '14 - Recall and reasoning':'Kept the authored-question kicker and question together by starting the worked-plan section on page 3; page count remains 12.'
}
def norm(s):
 for e in s.select('[data-added-label]'):e.decompose()
 return re.sub(r'\s+',' ',s.body.get_text(' ',strip=True)).strip()
report={'reviewer':'/root/britain_12_16','date':'2026-11-06','scope':'Structural formatting of ten staged Britain documents; not a new historical-source audit. No active release or shared CSS was edited.','documents':[]}
for stem in names:
 f=W/'candidate'/f'{stem}.html'
 html=f.read_text(encoding='utf-8')
 s=BeautifulSoup(html,'html.parser')
 assert norm(BeautifulSoup(html,'html.parser'))==norm(BeautifulSoup((BACK/f.name).read_text(encoding='utf-8'),'html.parser')),f.name
 cp=W/'review'/stem/'checks.json'
 d=json.loads(cp.read_text(encoding='utf-8'))
 assert hashlib.sha256(f.read_bytes()).hexdigest()==d['html_sha256'],f.name
 assert hashlib.sha256(f.with_suffix('.pdf').read_bytes()).hexdigest()==d['pdf_sha256'],f.name
 assert d['source_text_preserved'] and not d['missing_blocks'] and not d['gloss_extraction_issues'],f.name
 contacts=len(list(cp.parent.glob('contact-*.jpg')))
 if stem!='16 - Recall and reasoning':
  d['visual_review']=f"Agent /root/britain_12_16 inspected all full-size pages 1-{d['pages']} and contact sheets 1-{contacts}. Final changed pages were rechecked after repairs. No clipping, overlap or detached headings. Context, connecting explanation, models and judgements remain in prose; distinct developed points are bullets. "+repairs.get(stem,'No additional layout repair required.')
  cp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 changed=[]
 for ul in s.select('ul.teaching-points'):
  h=ul.find_previous(['h2'])
  ht=h.get_text(' ',strip=True) if h else '(opening section)'
  if ht not in changed:changed.append(ht)
 report['documents'].append({'file':f.name,'pages':d['pages'],'full_size_pages_inspected':f"1-{d['pages']}",'contact_sheets_inspected':f'1-{contacts}','reviewer':'/root' if stem=='16 - Recall and reasoning' else '/root/britain_12_16','sections_changed':changed,'teaching_lists':len(s.select('ul.teaching-points')),'teaching_bullets':len(s.select('ul.teaching-points > li')),'repair':repairs.get(stem,'None'),'source_text_preserved_exact_whitespace_normalized':True,'html_sha256':d['html_sha256'],'pdf_sha256':d['pdf_sha256']})
report['prose_exceptions']=['Chapter opening explanations, definitions and context; connecting causal explanations and assessments that function as continuous reasoning rather than distinct enumerated points.','Full model introductions, paragraph/mini-judgements and complete conclusions; interpretive rationale and study instructions. Existing precise recall/evidence lists remain intact.','Source notes remain in their original format and order. New labels are explicitly marked data-added-label=true; all original body text remains unchanged in order.']
report['visual_method']='Every page viewed individually at the shared 1400px render, plus contact-sheet overview. Final contact sheets for readings 13-16 and companions 12-15 were also viewed in compact labelled strips after the individual checks. Root separately inspected all 13 pages and four contacts of chapter 16 companion. Checks apply to the recorded final hashes.'
report['final_page_total']=sum(d['pages'] for d in report['documents'])
(W/'britain_12_16_review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# Britain chapters 12–16 — developed-points formatting review','',report['scope'],'',report['visual_method'],'','## Files and inspected pages','']
for d in report['documents']:
 lines+=['### '+d['file'],'',f"- Full-size pages: {d['full_size_pages_inspected']}; contact sheets: {d['contact_sheets_inspected']}; reviewer: {d['reviewer']}.",f"- New teaching lists/points: {d['teaching_lists']}/{d['teaching_bullets']}.",'- Changed sections: '+ '; '.join(d['sections_changed'])+'.','- Repair: '+d['repair'], '- Original wording retained exactly after whitespace normalization and removal of added labels. HTML/PDF hashes match the final checks.','']
lines+=['## Appropriate prose exceptions','']+['- '+x for x in report['prose_exceptions']]+['',f"Final total: {report['final_page_total']} pages across ten staged PDFs. All source-retention, paragraph/list extraction and gloss checks pass. Root retains publication and independent release review responsibility.",'']
(W/'britain_12_16_review.md').write_text('\n'.join(lines),encoding='utf-8')
p=W/'britain_12_16_edit.py'
t=p.read_text(encoding='utf-8-sig')
needle='    e.finish()\n\n(W/'
replacement="    if chapter==14:\n        e.s.select('section.part.essay')[1]['style']='break-before:page'\n    e.finish()\n\n(W/"
assert needle in t
t=t.replace(needle,replacement)
p.write_text(t,encoding='utf-8')
print('PASS: ten exact original-text checks and final matching HTML/PDF hashes; nine visual fields written, root chapter16 companion field preserved; review report written.')

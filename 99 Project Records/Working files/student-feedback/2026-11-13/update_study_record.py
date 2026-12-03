from pathlib import Path
import copy, json, re, shutil, sys
sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parents[4]
WORK=Path(__file__).parent
LOG=ROOT/'05 Shared Guides and Study Log/03 Study Session Log'
REC=ROOT/'99 Project Records/Shared Handover'
data=json.loads((LOG/'sessions.json').read_text(encoding='utf-8'))
previous=copy.deepcopy(data['sessions'])
assert not any(s['date']=='2026-11-13' for s in previous)
for path in [LOG/'sessions.json',*LOG.glob('History Study Session Log.*'),REC/'HANDOVER.md',REC/'CURRENT-STATUS.md']:
    dest=WORK/'before-log-update'/path.relative_to(ROOT)
    assert not dest.exists()
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(path,dest)
submission=json.loads((WORK/'submission-files.json').read_text(encoding='utf-8'))
today={
 'id':'2026-11-13-01','date':'2026-11-13',
 'subject':'Britain WHI01/1D; brief Russia WHI02/1C recall',
 'mode':'Independent study','status':'Completed study reported and recorded',
 'estimated_hours':4,'independent_hours':4,'tutor_hours':0,
 'duration_basis':'User explicitly instructed: log 4 hours. The current chat was created at 16:10:41 UK time and the study-close request was at 20:36:45, an elapsed 4 hours 26 minutes. This is not a measured focused-study duration; break length, earlier warm-up duration and per-subject split are not inferred. Administrative closeout is excluded.',
 'exact_start':None,'exact_finish':None,'breaks_minutes':None,
 'chat_started_at':'2026-11-13T16:10:41+00:00','study_close_requested_at':'2026-11-13T20:36:45+00:00',
 'tutor_scope':None,
 'core_scope':[
  'Britain warm-up: economic policies, 1970 election, foreign-policy retreat and retained influence; brief Russia recall',
  'Heath Chapter 06 sections 1-2: aims, inherited economic problems, inflation and wage-price pressures',
  'Section 3: Industrial Relations Act 1971, NIRC, registration, closed shop, union resistance and enforcement difficulties',
  'Sections 4-5: Rolls-Royce, Upper Clyde work-in, 1972 miners\' strike, Barber boom and the prices-and-incomes U-turn',
  'Section 6: EEC entry, parliamentary support and opposition, sovereignty and trade implications',
  'Sections 7-8: oil crisis, miners\' overtime ban and strike, three-day week, February 1974 election and minority government',
  'Whole-chapter closed-book oral recall, targeted feedback and follow-up explanations',
  'Complete handwritten comparison essay: January 2023 WHI01/1D Question 1, Labour and Conservative policies 1964-74'
 ],
 'completed_work':[
  'First pass through Heath with section reading, oral recall, causal explanations and targeted repairs',
  'Whole-chapter recall after a break, followed by independent written application',
  'Eight-page handwritten full essay submitted; all pages visually read and assessed against the exact official question and matching mark scheme',
  'Follow-up discussed individual union-membership rights versus collective union power; the mark remained unchanged',
  'Exact question, task and all eight handwritten pages appended to the existing Chinua IAL History Google Doc',
  'Original scan preserved; descriptively named, smaller essay PDF prepared; email to David saved as an unsent draft with that PDF attached'
 ],
 'assessment':'Indicative examiner-style estimate: Level 4, 20/25, for the complete handwritten essay. Credit for sustained comparison, relevant knowledge and awareness of intentions versus practical policy convergence. Priorities: justify why differences outweigh implemented similarities, keep comparison on governments\' policies, and tighten significant factual examples. The January 2023 report is a notice that no report was published; substantive June 2018 commentary on the same policy-comparison issue was used as supporting examiner guidance, not as a matching January 2023 report. This is not an official exam-board mark or a mastery claim.',
 'full_essay_completed':True,'full_essays_completed':1,
 'exam_mark':20,'exam_mark_total':25,'exam_level':4,'mark_status':'Indicative practice estimate, not an official mark',
 'independent_paragraphs':0,
 'writing_count_note':'Four earlier standalone paragraph exercises remain recorded separately; this complete essay is counted once, not added again as separate paragraphs.',
 'source_practice_completed':False,'complete_independent_source_answer':False,
 'heath_government_studied':True,'heath_stage':'First pass and immediate recall/application; delayed retention remains to be tested',
 'extra_exam_time_percent':25,'essay_target_minutes':75,'actual_essay_minutes':None,
 'timing_note':'User intended closed-book writing and confirmed 25% extra exam time. The 75-minute allowance was a target, not a confirmed actual duration.',
 'question_reference':'Pearson Edexcel IAL History WHI01/1D, January 2023, Question 1 (25 marks)',
 'question':'Historians differ in their judgments about the policies of Labour and Conservative governments in the years 1964–74. ‘In the years 1964–74, the policies of the Labour and Conservative governments were similar rather than different.’ Assess this view using your own knowledge of the issue.',
 'answer_pdf':str(Path(submission['email_pdf']).relative_to(ROOT)),
 'original_scan':str(Path(submission['original_copy']).relative_to(ROOT)),
 'tutor_document':'https://docs.google.com/document/d/1aHCMaYna10q6Vj4VS2s4FfdwMaDMp3-_WTolH05q5Yw/edit',
 'email_status':'Draft saved to David Swift; no email sent. User must review and explicitly approve before sending.',
 'planned_next_date':'2026-11-14',
 'carry_forward':[
  'Heath: 1972 miners\' strike; Saltley Gate; pay/price standstill in November 1972, followed by controls in 1973. Do not swap the 1971 offer and 1972 settlement.',
  'NIRC means National Industrial Relations Court. Individual membership rights and unions\' collective power are distinct; the 1971 Act included individual protections.',
  'EEC entry was 1 January 1973; Pompidou was French President, not Prime Minister. Trade benefits are potential effects, not automatic proof of an improved balance of payments.',
  'Three-day week restricted commercial electricity use, not every person\'s working week. February 1974 produced a hung parliament; Wilson formed a minority government after Heath\'s coalition talks failed.',
  'Russia: democratisation concerns elections; glasnost concerns openness. Yeltsin was directly elected Russian President in June 1991; the USSR Congress elected Gorbachev President in March 1990. The 1921 factions ban prohibited organised rival groups within the party.'
 ],
 'next':'14 November: begin with closed-book delayed Heath recall, repair only material gaps, then use the essay feedback to strengthen comparison and overall judgement. Russia independent study remains Chapter 02 section 1, An uncertain succession, after Chapter 01 first pass; the stretch block was not begun. No further study is assigned tonight.',
 'evidence_entries_added':[],
 'publication_note':'Existing study-log JSON, HTML/PDF and shared continuation records updated; previous files preserved. Personal revision banks unchanged. Live Britain tutor Doc updated only with the requested question, task and handwriting. Email remains unsent.'
}
data['sessions'].append(today)
total=sum(s['estimated_hours'] for s in data['sessions'])
independent=sum(s.get('independent_hours',s['estimated_hours']) for s in data['sessions'])
tutor=sum(s.get('tutor_hours',0) for s in data['sessions'])
assert (total,independent,tutor,len(data['sessions']))==(21.5,17.5,4,7)
assert data['sessions'][:-1]==previous
(LOG/'sessions.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

record='''On **13 November 2026**, Chinua confirmed **4 hours of independent History study** and no tutor lesson. This chat began at **16:10:41 UK time**; he asked to finish at **20:36:45**, an elapsed **4 hours 26 minutes**. The logged four hours are his own estimate, not a measurement derived from that span. Break duration, earlier warm-up time, actual essay-writing duration and a subject split are not inferred. Administrative closeout is excluded. The cumulative record across seven dates is **approximately 21.5 hours: 17.5 independent and 4 tutor**.

**Britain: Chapter 06, Heath in power, 1970–74, first pass completed.** Warm-up revisited economic policy, the 1970 election, foreign-policy retreat and retained influence, with brief Russia recall. The chapter covered aims and inherited inflation/pay problems; the Industrial Relations Act and resistance; industrial rescues; the 1972 miners' strike; Barber's boom and the U-turn; EEC entry; the oil crisis, miners' dispute, three-day week and February 1974 election. Section reading/recall and causal discussion were followed by whole-chapter closed-book recall and targeted repairs. First-pass coverage and immediate recall do not establish secure mastery.

**Independent writing:** a complete **eight-page handwritten essay** on **January 2023 WHI01/1D Question 1 (25 marks)**: whether Labour and Conservative policies in 1964–74 were similar rather than different. All pages were visually read and assessed against the exact question and matching scheme. The indicative practice estimate was **Level 4, 20/25**, not an official mark. The January 2023 examiner report is a nonpublication notice; substantive June 2018 commentary on the same comparison issue was supporting guidance only. The user confirmed **25% extra exam time**: 75 minutes per essay was the target, not a reported duration. Four earlier standalone paragraph exercises remain separately counted; this is the **first complete written essay in this revision record**.

**Feedback priorities:** sustain direct comparison; justify why differences should outweigh practical policy convergence; focus on governments' policies and refine significant factual examples. Follow-up clarified that individual membership rights differ from collective union protections: the broad argument about restrictions on unions is defensible, but the claim that the 1971 Act lacked individual membership protection is inaccurate. The mark remains 20/25. Retain the correct 1972 strike/U-turn chronology, NIRC as a Court, and the distinction between likely EEC trade benefits and an automatic balance-of-payments improvement.

**Saved work:** original scan preserved and descriptively named email PDF in `01 Unit 1 - Britain 1964-90/03 My Answers and Feedback/2026-11-13 - Labour and Conservative policies 1964-74/`. The exact question, task and all eight handwritten pages were appended to the existing [Chinua IAL History Google Doc](https://docs.google.com/document/d/1aHCMaYna10q6Vj4VS2s4FfdwMaDMp3-_WTolH05q5Yw/edit). An email to David Swift was saved as a draft with the renamed PDF attached. **It has not been sent; Chinua must see it and explicitly approve sending.**

**Next study, 14 November:** delayed closed-book Heath recall, targeted gap repair and a short improvement to the essay's comparison/judgement. **Russia Chapter 02 section 1, “An uncertain succession”, remains unstarted.** The Chapter 01 first pass and ahead-of-sequence tutor coverage of Gorbachev/Yeltsin do not establish completion of intervening chapters. Retain democratisation versus glasnost, the different Gorbachev/Yeltsin elections, and the precise meaning of the 1921 factions ban. Today's study is finished.

Session `2026-11-13-01` is in the existing study-log JSON and HTML/PDF. Previous versions are preserved under `99 Project Records/Working files/student-feedback/2026-11-13/before-log-update/`. Personal revision banks are unchanged.
'''
status=(REC/'CURRENT-STATUS.md').read_text(encoding='utf-8')
status=status.replace('# Current project status — 12 November 2026','# Current project status — 13 November 2026',1)
status,count=re.subn(r'(?<=## Latest study record\n\n).*?(?=\n## Reviews and continuing production)',lambda _:record,status,count=1,flags=re.S)
assert count==1
(REC/'CURRENT-STATUS.md').write_text(status,encoding='utf-8')
handover=(REC/'HANDOVER.md').read_text(encoding='utf-8')
first,rest=handover.split('\n\n',1)
first=first.replace('updated 12 November 2026','updated 13 November 2026')
(REC/'HANDOVER.md').write_text(first+'\n\n## Study close — 13 November 2026\n\n'+record+'\n'+rest,encoding='utf-8')

html=(LOG/'History Study Session Log.html').read_text(encoding='utf-8')
assert 'id="session-2026-11-13"' not in html
html=html.replace('<strong>~17.5 h</strong>','<strong>~21.5 h</strong>',1)
html=html.replace('<strong>6</strong><span>Dated sessions recorded','<strong>7</strong><span>Dated sessions recorded',1)
html=html.replace('<strong>4</strong><span>Independent paragraphs','<strong>4 + 1</strong><span>Paragraph exercises + full essay',1)
chart='<svg class="chart" viewBox="0 0 650 418" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by date</title><desc id="chart-desc">Seven study dates, 7 to 13 November 2026. Total approximately 21.5 hours: 17.5 independent and 4 tutor. On 13 November, four independent hours, confirmed by Chinua.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111">'
for i,s in enumerate(data['sessions']):
    ih=s.get('independent_hours',s['estimated_hours']);th=s.get('tutor_hours',0);y=5+i*47
    chart+=f'<text x="0" y="{y+19}" font-size="15">{int(s["date"][-2:])} November</text><rect x="160" y="{y}" width="{ih*88:g}" height="27" fill="#ef233c"/>'
    if th:chart+=f'<rect x="{160+ih*88:g}" y="{y}" width="{th*88:g}" height="27" fill="#111111"/>'
    label=('~' if i==0 else '')+f'{s["estimated_hours"]:g} h'
    chart+=f'<text x="{172+(ih+th)*88:g}" y="{y+20}" font-size="16">{label}</text>'
chart+='<line x1="160" y1="333" x2="600" y2="333" stroke="#5f574b"/><g font-size="12">'
for n in range(6):chart+=f'<text x="{157+88*n}" y="352">{str(n) if n<5 else "5 h"}</text>'
chart+='</g><rect x="0" y="374" width="14" height="14" fill="#ef233c"/><text x="22" y="386" font-size="13">Independent: ~17.5 h</text><rect x="252" y="374" width="14" height="14" fill="#111111"/><text x="274" y="386" font-size="13">Tutor: 4 h</text><text x="0" y="412" font-size="11">User-reported study durations; chat elapsed time is recorded separately.</text></g></svg>'
html,count=re.subn(r'<svg class="chart".*?</svg>',lambda _:chart,html,count=1,flags=re.S)
assert count==1
html=html.replace('</style>','@media print{#session-2026-11-13{break-before:page}} </style>',1)
addition='''<section class="topic session-detail" id="session-2026-11-13"><div class="kicker">Session 07 | 13 November 2026</div><h1>Heath, 1970–74<br>and a complete essay</h1><p class="standfirst">4 hours of independent History study, confirmed by Chinua. No tutor lesson today.</p><p>The chat began at <b>16:10 UK time</b>; the request to finish came at <b>20:36</b>, about 4 hours 26 minutes later. The four logged hours are Chinua's estimate. Break duration, any earlier warm-up time, a subject split and actual essay-writing time were not separately reported. Administrative closeout is excluded.</p><p>Total across seven dates: <b>approximately 21.5 hours</b>, comprising <b>17.5 independent and 4 tutor hours</b>.</p><h2>Heath: first pass completed</h2><p>Warm-up revisited economic policies, the 1970 election, foreign-policy retreat and retained influence, alongside brief Russia recall.</p><p>Chapter 06 covered Heath's aims and inherited inflation/pay problems; the <b>Industrial Relations Act 1971</b> and resistance; Rolls-Royce and Upper Clyde; the <b>1972 miners' strike</b>; Barber's boom and the prices-and-incomes U-turn; <b>EEC entry</b>; the oil crisis, miners' dispute, three-day week and <b>February 1974 election</b>.</p><p>Section reading and oral recall developed causes and consequences. A whole-chapter closed-book blurt after a break was followed by targeted repairs and independent writing. This is a first pass with immediate recall/application, not a claim of secure retention.</p><h2>First complete written essay</h2><p><b>Pearson Edexcel IAL WHI01/1D, January 2023, Question 1 — 25 marks.</b></p><p>“In the years 1964–74, the policies of the Labour and Conservative governments were similar rather than different.” Assess this view using your own knowledge of the issue.</p><p>An <b>eight-page handwritten answer</b> compared economic policy, industrial relations and Europe, and reached an overall judgement. All pages were visually read and marked against the exact question and matching scheme.</p><p><b>Indicative practice estimate: Level 4, 20/25.</b> The January 2023 examiner-report file is a notice that no report was published. Substantive June 2018 commentary on the same comparison issue supplied supporting examiner guidance. This is not an official exam-board mark.</p><p>The user confirmed <b>25% extra exam time</b>. The 75-minute essay allowance was a target; actual writing duration remains unreported. Four earlier standalone paragraph exercises remain separately counted, alongside this one complete essay.</p><h2>What to improve next</h2><p><b>Comparison and judgement:</b> explain why differences outweigh similarities in policies actually implemented, and distinguish initial intentions from practical convergence. Keep the comparison focused on governments' policies.</p><p><b>Precise evidence:</b> retain the 1972 miners' strike and November 1972 standstill, followed by 1973 controls. NIRC means National Industrial Relations <i>Court</i>. The 1971 Act protected individual membership rights while restricting unions' collective power; these are distinct issues. Potential EEC trade benefits do not automatically prove an improved balance of payments.</p><h2>Saved and shared</h2><p>The original scan and a descriptively named, smaller PDF are saved in the Britain answers folder. The exact question, task and all eight handwritten pages are in the existing <i>Chinua IAL History</i> Google Doc. An email to David is saved as a <b>draft with the PDF attached; it has not been sent</b>. Chinua must review it and explicitly approve before sending.</p><h2>Next session: 14 November</h2><p>Begin with <b>delayed closed-book Heath recall</b>, repair only material gaps, then improve the essay's comparison and overall judgement. Today's study is finished.</p><p><b>Russia Chapter 02 section 1, “An uncertain succession”, remains unstarted.</b> Retain the Chapter 01 first-pass checkpoint and do not treat the tutor's later-period Gorbachev/Yeltsin coverage as completion of intervening chapters. Keep democratisation distinct from glasnost, the different presidential elections clear, and the factions ban precise. Personal revision banks are unchanged.</p></section>'''
html=html.replace('</main>',addition+'</main>',1)
(LOG/'History Study Session Log.html').write_text(html,encoding='utf-8')
summary={'date':'2026-11-13','hours_today':4,'independent_today':4,'tutor_today':0,'hours_total':total,'independent_total':independent,'tutor_total':tutor,'sessions':7,'heath_first_pass':True,'full_essays':1,'standalone_paragraphs':4,'estimated_mark':'Level 4 - 20/25','email_sent':False,'pdf_pending':True}
(WORK/'session-update.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary))

from pathlib import Path
import copy, json, re, shutil

ROOT = Path(__file__).resolve().parents[4]
WORK = Path(__file__).parent
LOG = ROOT / '05 Shared Guides and Study Log/03 Study Session Log'
SHARED = ROOT / '99 Project Records/Shared Handover'
data = json.loads((LOG / 'sessions.json').read_text(encoding='utf-8'))
previous = copy.deepcopy(data['sessions'])
assert not any(s['date'] == '2026-11-17' for s in previous)
targets = [LOG/'sessions.json', *LOG.glob('History Study Session Log.*'),
           SHARED/'CURRENT-STATUS.md', SHARED/'HANDOVER.md', ROOT/'00 START HERE.html']
for src in targets:
    dst = WORK/'before-closeout'/src.relative_to(ROOT)
    assert not dst.exists(), dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)

session = {
    'id':'2026-11-17-01', 'date':'2026-11-17', 'subject':'Russia WHI02/1C; no Britain today',
    'mode':'Independent study with assistant feedback, plus tutor lesson',
    'status':'Main study finished at user request; brief closing recall and consolidation requested, answers pending',
    'estimated_hours':2, 'independent_hours':0.5, 'tutor_hours':1.5,
    'duration_basis':'User explicitly confirmed 1.5 hours tutor and 30 minutes independent study, with no Britain today. Counted once; no extra time inferred for the closing recap, chat, planned evening work or administration.',
    'exact_start':None, 'exact_finish':None, 'breaks_minutes':None,
    'tutor_scope':'Russia education: the user confirmed the lesson topic. Live tutor document read on 17 November; the education section and essay discussion were present. Chat support covered the early Soviet period through Stalin, Khrushchev through Gorbachev, the Dalton Plan, vocational training, unequal opportunity and the 1917-85 education essay question. No exact tutor/assistant topic split or tutor mark inferred.',
    'core_scope':[
        'Russia Chapter 03 delayed recall: Khrushchev appointments, Malenkov demotion, Beria, KGB/socialist legality, and the Secret Speech',
        'Education: state takeover, literacy, early experiments, Stalinist expansion and control, post-war developments, vocational reforms and higher education',
        'Education essay discussion: three supporting and three challenging arguments on whether policy improved lives in 1917-85'
    ],
    'completed_work':[
        'Recalled Khrushchev becoming First Secretary in 1953 and using Party appointments to build Central Committee support; Malenkov losing the premiership in 1955 while remaining in the Presidium; Secret Speech at the Twentieth Congress in 1956',
        'Clarified Beria events in 1953, KGB creation in 1954 and the 1939-52 Party Congress gap. User accurately explained tighter Party control of the security police, greater safety for officials and continued surveillance/repression of ordinary people',
        'Assisted repairs covered the Secret Speech defending Party/Leninist rule, the 1953 amnesty chiefly benefiting ordinary short-sentence prisoners, Malenkov being replaced by Bulganin, and the separate MVD/KGB institutional changes',
        'Education explanations covered Narkompros, the 1919 literacy campaign, the Dalton Plan, resources and attendance, Stalinist discipline and ideology, 1956 fee abolition, 1958 reforms, elite/rural inequality and later education reform',
        'Clarified eight years of compulsory schooling as duration, usually ages 7-15, not an average leaving age of eight',
        'Supplied three arguments for and three against the textbook education question, with dated evidence. This was assisted planning support, not a completed independent essay or new marked answer'
    ],
    'assessment':'Recall and discussion with targeted repairs. The police-control distinction was accurately explained back. No mastery score, full-chapter completion, new essay mark or confirmed independent education retention. The closing rapid-fire check is pending.',
    'full_essay_completed':False, 'full_essays_completed':0, 'independent_paragraphs':0,
    'source_practice_completed':False, 'complete_source_answer':False, 'complete_independent_source_answer':False,
    'essay_plan_completed':False,
    'writing_count_note':'Assisted education arguments were provided; no new completed student essay or independent full plan evidenced.',
    'question_reference':'Supplied Pearson Communist States textbook, printed p.112, 20-mark practice question; not matched to an official IAL sitting or question-specific mark scheme.',
    'question':'How accurate is it to say that government education policy succeeded in improving the lives of people in the USSR in the years 1917-85?',
    'closing_recall':{'status':'requested, not yet answered','scope':'Brief prior Russia rapid-fire check and consolidation of education; no further substantial work tonight','result':None},
    'carry_forward':[
        'Russia Chapter 03 section 4 remains unfinished: practical de-Stalinisation and the wider thaw have not been completed as a taught/read-and-recalled section.',
        'Secret Speech limits: preserve one-party Communist rule while condemning Stalin abuses; a short independent explanation-back remains unconfirmed.',
        'Britain Chapter 07 remains unstarted in the recorded independent course; no Britain was completed on 17 November.',
        'Education discussion is ahead-of-sequence tutor support, not completion or release of Russia Chapter 13. Delayed recall and application remain to be tested.',
        'October 2019 Q1(a) final paragraph repair remains deferred.',
        'For the 1917-85 education question, exclude the later 1987-88 Gorbachev examples.'
    ],
    'next':'Finish only the requested short closing recall/consolidation, then stop. Next study session: prioritise the unstarted Britain Chapter 07 after brief targeted recall, and resume Russia Chapter 03 section 4 as time permits. No new fixed schedule or availability assumed.',
    'evidence_entries_added':[],
    'publication_note':'Existing study record and shared continuation notes updated. Earlier sessions, including the reconciled 20 minutes on 14 November, preserved. Tutor document read only; personal evidence banks and course PDFs unchanged.'
}
data['sessions'].append(session)
totals = {k:round(sum(s.get(field, s['estimated_hours'] if field=='independent_hours' else 0) for s in data['sessions'])*60)
          for k,field in [('total_minutes','estimated_hours'),('independent_minutes','independent_hours'),('tutor_minutes','tutor_hours')]}
assert totals == {'total_minutes':1730,'independent_minutes':1340,'tutor_minutes':390}, totals
assert data['sessions'][:-1] == previous
(LOG/'sessions.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

html_path=LOG/'History Study Session Log.html'
html=html_path.read_text(encoding='utf-8')
html,n=re.subn(r'<strong>[^<]+</strong><span>Estimated time logged', '<strong>~28 h 50 min</strong><span>Estimated time logged',html,count=1)
assert n==1
html,n=re.subn(r'<strong>\d+</strong><span>Dated sessions recorded','<strong>11</strong><span>Dated sessions recorded',html,count=1)
assert n==1
chart='<svg class="chart" viewBox="0 0 650 418" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by date</title><desc id="chart-desc">Eleven recorded dates, 7 to 17 November 2026. Approximately 28 hours 50 minutes: 22 hours 20 minutes independent and 6 hours 30 minutes tutor. Includes the reconciled 20 minutes on 14 November.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111">'
for i,s in enumerate(data['sessions']):
    independent=s.get('independent_hours',s['estimated_hours']); tutor=s.get('tutor_hours',0); y=5+i*29
    chart+=f'<text x="0" y="{y+17}" font-size="13">{int(s["date"][-2:])} November</text><rect x="160" y="{y}" width="{independent*88:g}" height="22" fill="#ef233c"/>'
    if tutor: chart+=f'<rect x="{160+independent*88:g}" y="{y}" width="{tutor*88:g}" height="22" fill="#111111"/>'
    mins=round(s['estimated_hours']*60); label='20 min' if mins==20 else f'{s["estimated_hours"]:g} h'
    chart+=f'<text x="{172+(independent+tutor)*88:g}" y="{y+17}" font-size="14">{label}</text>'
chart+='<line x1="160" y1="333" x2="600" y2="333" stroke="#5f574b"/><g font-size="12">'
for i in range(6): chart+=f'<text x="{157+88*i}" y="352">{i if i<5 else "5 h"}</text>'
chart+='</g><rect x="0" y="374" width="14" height="14" fill="#ef233c"/><text x="22" y="386" font-size="13">Independent: ~22 h 20 min</text><rect x="300" y="374" width="14" height="14" fill="#111111"/><text x="322" y="386" font-size="13">Tutor: 6 h 30 min</text><text x="0" y="412" font-size="11">User-reported time; planned work is not logged as completed.</text></g></svg>'
html,n=re.subn(r'<svg class="chart".*?</svg>',lambda _:chart,html,count=1,flags=re.S); assert n==1
html=html.replace('</style>','@media print{#session-2026-11-17{break-before:page}} </style>',1)
entry='''<section class="topic session-detail" id="session-2026-11-17"><div class="kicker">Session 11 | 17 November 2026</div><h1>Russia recall<br>and education</h1><p class="standfirst">30 minutes independent study plus 1.5 hours with the tutor: 2 hours total. No Britain today.</p><p>Cumulative record: <b>approximately 28 hours 50 minutes</b> across eleven dates: <b>22 hours 20 minutes independent and 6 hours 30 minutes tutor</b>. This preserves the previously reconciled 20 minutes on 14 November. The planned 4-4.5-hour day and evening Britain block were not completed.</p><h2>Prior Russia: recall and repair</h2><p>Recalled Khrushchev's Party appointments, Malenkov's 1955 demotion while remaining in the Presidium, and the 1956 Secret Speech. Follow-up clarified Beria's 1953 removal, the KGB in 1954 and the 1939-52 Party Congress gap.</p><p>Chinua accurately explained that tighter Party control of the security police made senior officials safer while surveillance and repression of ordinary people continued. Further repairs covered the Secret Speech's defence of Communist rule, the limited scope of the 1953 amnesty, Bulganin replacing Malenkov, and the distinct MVD/KGB changes.</p><h2>Tutor topic: education</h2><p>Education was the confirmed tutor topic. Chat explanations followed the story from Narkompros and the 1919 literacy campaign through the Dalton Plan, Stalinist expansion and control, Khrushchev's vocational reforms, Brezhnev and later reform. The live tutor document was read; exact tutor/assistant topic shares are not inferred.</p><p>Clarifications addressed unpopular vocational requirements, advantages retained by elite and urban families, and <b>eight years of compulsory schooling</b> meaning duration (usually ages 7-15), not leaving school aged eight.</p><p>For the textbook question on improving lives in <b>1917-85</b>, three supporting and three challenging arguments were supplied with evidence. This was assisted planning support, <b>not a completed independent essay or new mark</b>. Later 1987-88 examples are outside that question.</p><h2>Stopping point</h2><p>Main study is finished. Only the requested brief prior-Russia rapid-fire check and education consolidation remain; <b>answers are pending</b>. No additional time is added for this closeout.</p><p><b>Britain Chapter 07 remains unstarted.</b> Russia Chapter 03 section 4's practical de-Stalinisation and wider thaw remain unfinished. The education discussion does not establish mastery or completion of the unreleased Chapter 13. The October 2019 Q1(a) paragraph repair remains deferred.</p></section>'''
assert 'id="session-2026-11-17"' not in html
html=html.replace('</main></body></html>',entry+'</main></body></html>',1)
html_path.write_text(html,encoding='utf-8')

latest='17 November 2026 · Russia recall and education with the tutor. 30 minutes independent + 1.5 hours tutor; no Britain today. Total logged: approximately 28 hours 50 minutes. Main study finished; brief closing recall pending.'
path=ROOT/'00 START HERE.html'; text=path.read_text(encoding='utf-8')
text,n=re.subn(r'(<h3>Your latest study</h3><p>).*?(</p>)',lambda m:m[1]+latest+m[2],text,count=1,flags=re.S); assert n==1
path.write_text(text,encoding='utf-8')

closeout='''## Study closeout — Tuesday 17 November 2026

**Main study finished at Chinua's request. Only a brief prior-Russia rapid-fire check and education consolidation are requested before stopping; answers are pending. Do not restart the planned evening work.**

**Confirmed time: 30 minutes independent + 1.5 hours tutor = 2 hours; no Britain today.** The current study JSON already includes a reconciled **20 minutes independent on 14 November**. Preserve that entry: the total after today is **approximately 28 hours 50 minutes across eleven dates (22 hours 20 minutes independent; 6 hours 30 minutes tutor)**. Earlier handover totals of 26.5 hours omitted that reconciled entry. Exact clock times and breaks are not inferred. The ambitious earlier schedule is superseded, not completed work.

**Russia recall:** Khrushchev's Party appointments, Malenkov's 1955 loss of the premiership while remaining in the Presidium, Beria in 1953, the KGB in 1954, the 1939-52 Party Congress gap and the 1956 Secret Speech. Chinua correctly explained tighter Party control of the police, greater elite safety, and continuing surveillance/repression of ordinary people. Assisted repairs distinguished the amnesty's mainly ordinary short-sentence beneficiaries, Bulganin replacing Malenkov, the MVD/KGB chronology, and the speech's protection of Party/Leninist rule. Independent explanation-back of that last motive remains unconfirmed.

**Tutor topic and chat support: education.** The live Russia tutor Google Doc was read on 17 November and has the education section and essay discussion. Covered in chat: Narkompros and literacy, early experiments/Dalton Plan, shortages, Stalinist expansion and ideological control, fees, Khrushchev's 1958 vocational reforms, elite/rural inequality, Brezhnev and later educational reform. Clarified eight years of compulsory schooling as duration (usually ages 7-15), not a leaving age of eight. No exact tutor/assistant topic split is assumed.

**Writing:** supplied three arguments for and three against the textbook question on education improving lives, 1917-85, with dates and evidence. This is a 20-mark textbook practice exercise (printed p.112), not a matched official IAL question/mark scheme. No new complete student essay, independent full plan, source answer or mark is evidenced. Do not use post-1985 Gorbachev reforms for that question.

**Carry forward:** Britain Chapter 07 is still unstarted; Russia Chapter 03 section 4's practical de-Stalinisation and wider thaw remain unfinished. Education is ahead-of-sequence tutor support, not completion/release of Chapter 13 or established retention. The October 2019 Q1(a) paragraph repair stays deferred. After the requested closing check, stop; a future session can prioritise Britain and resume Russia from the actual stopping point. No fixed next-day timetable or availability is assumed.

'''
hp=SHARED/'HANDOVER.md'; old=hp.read_text(encoding='utf-8')
old=re.sub(r'^> Current continuation authority:.*\n\n','',old,count=1)
old=old.replace('## In-session plan — Tuesday 17 November 2026','## Earlier in-session plan — Tuesday 17 November 2026 (historical; superseded)',1)
hp.write_text('> Current continuation authority: [CURRENT-STATUS.md](CURRENT-STATUS.md). Main study on 17 November is finished; only the requested brief closing check is pending. Older plans below are historical.\n\n'+closeout+old,encoding='utf-8')
sp=SHARED/'CURRENT-STATUS.md'; old=sp.read_text(encoding='utf-8')
old=re.sub(r'^# .*\n','# Current project status — 17 November main study closed; brief recall pending\n',old,count=1)
begin=old.index('## Active session — Tuesday 17 November 2026'); end=old.index('## Previous stopping point — Monday 16 November 2026',begin)
old=old[:begin]+closeout+old[end:]
sp.write_text(old,encoding='utf-8')
(WORK/'session-update.json').write_text(json.dumps({'date':'2026-11-17','hours_today':2,'independent_today':0.5,'tutor_today':1.5,**totals,'recorded_dates':11,'prior_sessions_unchanged':True,'closing_recall':'pending','pdf_pending':True},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'saved':True,**totals,'recorded_dates':11,'prior_sessions_preserved':data['sessions'][:-1]==previous}))

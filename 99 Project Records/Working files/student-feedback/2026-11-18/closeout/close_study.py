from pathlib import Path
from html import escape
import copy, json, re, shutil

ROOT = Path.cwd()
WORK = Path(__file__).parent
LOG = ROOT/'05 Shared Guides and Study Log/03 Study Session Log'
BANK = ROOT/'01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank'
SHARED = ROOT/'99 Project Records/Shared Handover'
data = json.loads((LOG/'sessions.json').read_text(encoding='utf-8'))
previous = copy.deepcopy(data['sessions'])
assert not any(s['date']=='2026-11-18' for s in previous)
bank = json.loads((BANK/'entries.json').read_text(encoding='utf-8'))
old_entries = copy.deepcopy(bank['entries'])
assert len(old_entries)==101

targets = [LOG/'sessions.json', *LOG.glob('History Study Session Log.*'), BANK/'entries.json',
           *BANK.glob('My Britain Revision Bank.*'), SHARED/'CURRENT-STATUS.md', SHARED/'HANDOVER.md', ROOT/'00 START HERE.html']
for src in targets:
    dst=WORK/'before'/src.relative_to(ROOT)
    assert not dst.exists(), dst
    dst.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(src,dst)

rows = [
('1974–75','Renegotiating EEC membership',
 'Callaghan led negotiations from April 1974. The changes included a budget-correction mechanism, arrangements for New Zealand dairy exports and regional aid. The Commons approved the renegotiated terms in April 1975.',
 'Explain how renegotiation allowed Wilson to recommend continued membership while showing that Labour had sought better terms.',
 'These were limited adjustments within membership, not a general exemption from the common external tariff. New Zealand dairy arrangements should not be described as tariff cuts on all its exports.'),
('1975','Keeping a divided Labour Party together',
 'Wilson temporarily suspended collective Cabinet responsibility on the referendum, allowing ministers to campaign on opposite sides. Jenkins and Conservative former Prime Minister Heath supported Yes; Foot and Tony Benn supported No. Wilson supported Yes with a relatively low profile.',
 'Show Wilson prioritising party management: dissenting ministers could campaign without resigning, while the electorate decided the membership question.',
 'Short-term party unity did not remove the underlying disagreement over Europe. Cabinet support did not mean that most Labour MPs supported the renegotiated terms.'),
('5 June 1975','A decisive referendum result',
 'The referendum produced 67.2% for remaining in the EEC, on a 64.5% turnout. The Commons had approved the terms in April, although fewer than half of Labour MPs supported the motion.',
 'Use the result as a major success for Wilson’s second government: it secured continued membership and temporarily contained Labour’s divisions.',
 'The national vote was not a vote solely for Labour, and it did not convert all Labour opponents. Distinguish the public result from the division among Labour MPs.'),
('March–April 1976','From Wilson to Callaghan',
 'Wilson announced his retirement in March 1976; Callaghan became Prime Minister in April. The Labour leadership contest required three ballots, with Callaghan defeating Foot by 176 votes to 137 in the final ballot.',
 'Explain the transition to a calm, personable leader whose experience and manner could appeal beyond Labour’s usual supporters.',
 'The final margin was 39 votes, not three. A reassuring leadership style could not by itself resolve inflation, borrowing or Labour’s fragile parliamentary position.'),
('1974–77','Crosland and the limits on spending',
 'Anthony Crosland was Environment Secretary in 1974–76 and Foreign Secretary in 1976–77. His 1975 warning that “the party is over” concerned limits on local-authority spending. Denis Healey remained Chancellor.',
 'Use Crosland’s warning to show that pressure to restrain public expenditure existed before the 1976 IMF settlement.',
 'Do not place the warning after the IMF loan or confuse Crosland with the Chancellor. A warning about spending limits was not the abandonment of every Labour social objective.'),
('1976','Why sterling came under pressure',
 'Sterling had floated since June 1972. High inflation, heavy public-sector borrowing and the trade deficit weakened confidence in 1976. Selling sterling drove down its value; dearer imports could then add to inflation. Inflation had peaked near 27% in 1975 and remained around 15–16% late in 1976.',
 'Explain the causal chain from economic weaknesses to lost confidence, currency selling and pressure to seek external assistance.',
 'The 83% top marginal income-tax rate was not, by itself, the explanation for the crisis. Floating did not prevent a currency crisis or remove the inflationary consequences of depreciation.'),
('December 1976','The IMF agreement and borrowing targets',
 'Britain agreed a $3.9 billion IMF facility in December 1976; formal IMF approval followed on 3 January 1977. The package aimed to reduce public-sector borrowing from about 9% of GDP in 1976–77 to 6% in 1977–78 and 5¼% in 1978–79.',
 'Show how external assistance was connected to tighter control of the government’s finances and constraints on Labour’s policy choices.',
 'The borrowing requirement is the annual gap between public expenditure and revenue, not the whole accumulated national debt. Distinguish the facility agreed from the amount eventually drawn.'),
('1977–79 plans','What the spending reductions meant',
 'The December 1976 package reduced planned public expenditure by £1 billion in 1977–78 and £1.5 billion in 1978–79, measured at 1976 prices.',
 'Explain why Labour supporters could see the settlement as a threat to public services and spending ambitions, creating tensions within the party.',
 'These were reductions against previous plans, not proof that every service was cut or that total cash expenditure fell. Possible social costs need specific evidence before being claimed as achieved outcomes.'),
('September 1976','Callaghan questioned spending-led recovery',
 'At Labour’s 1976 conference, Callaghan challenged the idea that governments could reliably escape recession by increasing spending or cutting taxes, arguing that the inflation generated could worsen later unemployment.',
 'Use the speech to explain a shift in economic priorities towards controlling inflation and borrowing, before the final IMF settlement.',
 'This challenged reliance on demand stimulus; it did not instantly end state intervention, the welfare state or every form of economic management.'),
('1976–77','Humiliation and stabilisation',
 'The IMF settlement exposed Britain’s dependence on outside support and imposed scrutiny of its finances. It also helped restore confidence. IMF records show that about two-thirds of the agreed facility was drawn: SDR 2.25 billion out of SDR 3.36 billion.',
 'Weigh the political humiliation and policy constraints against the assistance’s role in stabilising confidence, rather than treating the episode as an unqualified failure.',
 'Drawing less than the full facility does not make the original crisis imaginary. The fuller account of recovery in 1977–78 is the next taught section, not completed study here.')
]
new=[]
source='01 Unit 1 - Britain 1964-90/99 Reading Views and Course Sources/07 - Wilson and Callaghan 1974-79.html'
for date,title,evidence,use,limit in rows:
    new.append(dict(id=f'B{102+len(new)}',session='2026-11-18',section='europe-imf',date=date,title=title,evidence=evidence,use=use,limit=limit,source=source))
bank['entries'].extend(new)
bank['updated']='2026-11-18'
bank['coverage']='Chapters 01–06 and Chapter 07 sections 1–6, through the 1976 IMF crisis; includes the Social Contract discussion through 1978. Sections 7–10 remain pending.'
bank['update_note']='Added the referendum, succession and IMF material studied on 18 November. Assisted corrections are included; no independent mastery or extra study hours are inferred.'
assert bank['entries'][:101]==old_entries
(BANK/'entries.json').write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
html=(BANK/'My Britain Revision Bank.html').read_text(encoding='utf-8')
html,n=re.subn(r'<div class="summary">.*?</div>','<div class="summary"><p><b>111 cumulative entries.</b> Chapters 01–06 and Chapter 07 sections 1–6, through the 1976 IMF crisis, including the Social Contract discussion through 1978. Sections 7–10 will be added after study.</p></div>',html,count=1,flags=re.S); assert n==1
addition='<section class="topic" id="europe-imf"><div class="topic-opening"><h2>Europe, Callaghan and the IMF</h2><p class="small">Added 18 November 2026 from Chapter 07 sections 4–6 and discussion. Evidence, use and limits.</p></div>'
for entry in new:
    addition+=f'<article class="bank-entry" id="{entry["id"]}"><div class="entry-date">{escape(entry["date"])}</div><h3>{entry["id"]} | {escape(entry["title"])}</h3><p><b>Evidence.</b> {escape(entry["evidence"])}</p><p><b>Use.</b> {escape(entry["use"])}</p><p><b>Limit.</b> {escape(entry["limit"])}</p></article>'
addition+='</section>'
marker=html.rfind('<section'); assert marker>0
html=html[:marker]+addition+html[marker:]
html,n=re.subn(r'(<p class="topic-list">.*?)(</p>)',lambda m:m[1]+' · <a href="#europe-imf">Europe, Callaghan and the IMF</a>'+m[2],html,count=1,flags=re.S); assert n==1
sources='<p>The final 18 November additions extend the bank through Chapter 07 section 6. The IMF amounts and conditions were checked against contemporary Federal Reserve reporting and the IMF’s own lending record.</p><ul><li><a href="https://www.federalreserve.gov/monetarypolicy/files/FOMC19761221gbsup19761217.pdf">December 1976 package: contemporary Federal Reserve report, pp.42–43</a></li><li><a href="https://www.imf.org/external/np/fin/tad/extarr2.aspx?date1key=2025-11-30&amp;memberKey1=1010">IMF lending arrangements with the United Kingdom</a></li><li><a href="https://www.govinfo.gov/content/pkg/GPO-CRECB-1977-pt4/pdf/GPO-CRECB-1977-pt4-8-2.pdf">Contemporary record on Crosland, 1977</a></li></ul>'
assert '<p>The existing Essential Evidence Bank remains' in html
html=html.replace('<p>The existing Essential Evidence Bank remains',sources+'<p>The existing Essential Evidence Bank remains',1)
(BANK/'My Britain Revision Bank.html').write_text(html,encoding='utf-8')

session={
 'id':'2026-11-18-01','date':'2026-11-18','subject':'Britain WHI01/1D; cumulative Britain and Russia quiz resources',
 'mode':'Independent study with assistant feedback and mobile recall resources',
 'status':'Finished at user request; no further study assigned tonight',
 'estimated_hours':2,'independent_hours':2,'tutor_hours':0,
 'duration_basis':'User explicitly requested logging two hours for this session. No exact clock times, breaks or subject split supplied. No tutor time reported for this session. Counted once; the proposed 90-minute plan and administrative work are not added separately.',
 'exact_start':None,'exact_finish':None,'breaks_minutes':None,
 'core_scope':['Heath: policies, industrial conflict, economy, EEC and the 1974 election','Britain Chapter 07 sections 1–6: 1974 elections, leadership, Social Contract, 1975 referendum, 1976 succession and IMF crisis','Phone-friendly cumulative Britain and Russia multiple-choice resources; learner scores unavailable'],
 'completed_work':[
  'Recalled Heath’s government and repaired EEC entry, the 1973–74 strike/oil sequence, the court route in the dockers’ release, and the February 1974 outcome. Confirmed the user’s 7%-to-6% figure concerned Bank Rate in April 1971; the assistant’s earlier income-tax interpretation was wrong.',
  'Studied and recalled Chapter 07 sections 1–3: Labour’s return, Wilson’s leadership and Cabinet, repeal of the Industrial Relations Act, ACAS, worker rights, and the Social Contract’s voluntary bargain.',
  'Clarified the £6 weekly pay-increase ceiling from August 1975, the 1977–78 10% guideline applying to both sectors, and the November 1977–January 1978 firefighters’ dispute. Distinguished top marginal tax rates, pay ceilings and inflation figures.',
  'Studied and recalled section 4: renegotiation, party divisions and suspended collective Cabinet responsibility; 5 June 1975 referendum, 67.2% Yes, short-term party unity and continuing differences.',
  'Studied and recalled section 5: Wilson’s March 1976 retirement, Callaghan becoming Prime Minister in April, the final 176–137 leadership ballot and Callaghan’s reassuring leadership style.',
  'Studied and recalled section 6: Crosland’s roles and 1975 warning, inflation/borrowing/trade pressures, sterling selling, the $3.9 billion IMF facility, spending and borrowing conditions, and a balanced judgement on humiliation and restored confidence.',
  'Provided a 30-question Britain mobile quiz and a 24-question Russia years/key-facts quiz from previously studied material. The user approved the tap format and clarified the Russia focus. No learner answers or scores were received.',
  'Expanded the personal Britain bank from 60 to 101 earlier in this session, then to 111 at closeout, incorporating material through Chapter 07 section 6. Previous files and records preserved.'
 ],
 'assessment':'Substantial unprompted recall followed by targeted assisted repairs. Core causal understanding was often sound, especially the Social Contract and the confidence-to-sterling-to-IMF chain. Corrected facts have not all been independently retested. Multiple-choice automation is not learner performance; no mastery score is assigned.',
 'full_essay_completed':False,'full_essays_completed':0,'independent_paragraphs':0,
 'source_practice_completed':False,'complete_source_answer':False,'complete_independent_source_answer':False,'essay_plan_completed':False,
 'writing_count_note':'No new complete independent essay, paragraph, source answer or marked attempt. The earlier proposed Heath/Labour comparison paragraph was deferred.',
 'carry_forward':[
  'Britain Chapter 07 section 7, The Lib–Lab Pact and recovery, 1977–78, is next. Sections 8–10, the Winter of Discontent and the fall/1979 election remain unst udied in this sequence.'.replace('unst udied','unstudied'),
  'The intention to reach Thatcher in 1979 remains unfinished; do not start her policies as if this transition were completed.',
  'Russia Chapter 03 section 4 remains unfinished; mobile recall does not complete new teaching. The October 2019 Q1(a) paragraph repair remains deferred.',
  'No quiz scores or completed learner quiz attempts are recorded. The Russia years/key-facts quiz supersedes the initially misinterpreted reasoning-only focus.'
 ],
 'next':'Stop now. Next study session resume Britain Chapter 07 section 7, then continue the remaining sections towards the 1979 transition. Use brief delayed recall of the significant repairs when appropriate; no fixed next-session duration assumed.',
 'evidence_entries_added':[f'B{i}' for i in range(61,112)],
 'publication_note':'Study JSON, HTML/PDF, dashboard and shared continuation notes updated. Personal Britain bank extended to 111 entries. No course chapter or live tutor document changed at closeout.'
}
data['sessions'].append(session)
totals={k:round(sum(s.get(field,s['estimated_hours'] if field=='independent_hours' else 0) for s in data['sessions'])*60) for k,field in [('total_minutes','estimated_hours'),('independent_minutes','independent_hours'),('tutor_minutes','tutor_hours')]}
assert totals=={'total_minutes':1850,'independent_minutes':1460,'tutor_minutes':390},totals
assert data['sessions'][:-1]==previous
(LOG/'sessions.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
html=(LOG/'History Study Session Log.html').read_text(encoding='utf-8')
html,n=re.subn(r'<strong>[^<]+</strong><span>Estimated time logged','<strong>~30 h 50 min</strong><span>Estimated time logged',html,count=1); assert n==1
html,n=re.subn(r'<strong>\d+</strong><span>Dated sessions recorded','<strong>12</strong><span>Dated sessions recorded',html,count=1); assert n==1
chart='<svg class="chart" viewBox="0 0 650 418" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by date</title><desc id="chart-desc">Twelve recorded dates, 7 to 18 November 2026. Approximately 30 hours 50 minutes: 24 hours 20 minutes independent and 6 hours 30 minutes tutor.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111">'
for i,s in enumerate(data['sessions']):
    independent=s.get('independent_hours',s['estimated_hours']); tutor=s.get('tutor_hours',0); y=5+i*26
    chart+=f'<text x="0" y="{y+17}" font-size="13">{int(s["date"][-2:])} November</text><rect x="160" y="{y}" width="{independent*88:g}" height="22" fill="#ef233c"/>'
    if tutor: chart+=f'<rect x="{160+independent*88:g}" y="{y}" width="{tutor*88:g}" height="22" fill="#111111"/>'
    label='20 min' if round(s['estimated_hours']*60)==20 else f'{s["estimated_hours"]:g} h'
    chart+=f'<text x="{172+(independent+tutor)*88:g}" y="{y+17}" font-size="14">{label}</text>'
chart+='<line x1="160" y1="333" x2="600" y2="333" stroke="#5f574b"/><g font-size="12">'
for i in range(6): chart+=f'<text x="{157+88*i}" y="352">{i if i<5 else "5 h"}</text>'
chart+='</g><rect x="0" y="374" width="14" height="14" fill="#ef233c"/><text x="22" y="386" font-size="13">Independent: ~24 h 20 min</text><rect x="300" y="374" width="14" height="14" fill="#111111"/><text x="322" y="386" font-size="13">Tutor: 6 h 30 min</text><text x="0" y="412" font-size="11">User-reported time; planned work is not logged as completed.</text></g></svg>'
html,n=re.subn(r'<svg class="chart".*?</svg>',lambda _:chart,html,count=1,flags=re.S); assert n==1
html=html.replace('</style>','@media print{#session-2026-11-18{break-before:page}} </style>',1)
entry='''<section class="topic session-detail" id="session-2026-11-18"><div class="kicker">Session 12 | 18 November 2026</div><h1>Britain: Heath recall<br>to the IMF crisis</h1><p class="standfirst">2 hours of independent study with assistant feedback. Finished at Chinua’s request.</p><p>Cumulative record: <b>approximately 30 hours 50 minutes</b> across twelve dates: <b>24 hours 20 minutes independent and 6 hours 30 minutes tutor</b>. No subject-time split, exact clock times or breaks were supplied. Planned work and closeout administration are not counted separately.</p><h2>Heath: recall and repair</h2><p>Recalled government intervention, industrial relations, miners’ disputes, the economy, EEC entry and the 1974 election. Repairs distinguished the 1971–73 EEC sequence, the 1973 oil shock and 1974 strike, and the legal route to the dockers’ release. The user’s 7%-to-6% figure correctly concerned Bank Rate in April 1971; the assistant’s initial income-tax interpretation was corrected.</p><h2>Britain Chapter 07: sections 1–6</h2><p>Covered the 1974 elections, Wilson’s later leadership, Cabinet roles and the Social Contract: union concessions, ACAS, workers’ rights and the limits of voluntary wage restraint. Clarified the £6 weekly increase ceiling from August 1975, the later 10% guideline in both sectors, inflation and the firefighters’ dispute.</p><p>Continued through the <b>1975 EEC referendum</b>, Labour’s divisions and Wilson’s party management; <b>Wilson’s retirement and Callaghan’s succession in 1976</b>; and the <b>sterling crisis and IMF agreement</b>. Repairs included 67.2% Yes, the 176–137 leadership ballot, Crosland’s roles and 1975 warning, annual borrowing versus national debt, and spending reductions against earlier plans.</p><p>The IMF discussion linked inflation, borrowing and trade pressures to lost confidence and sterling selling. It weighed political humiliation and policy constraints against stabilisation, including the fact that about two-thirds of the agreed facility was drawn. These were assisted repairs, not a claim that every detail is independently retained.</p><h2>Mobile recall and the evidence bank</h2><p>Provided a 30-question cumulative Britain quiz and a 24-question Russia quiz focused on years and key facts, with large tap targets and immediate feedback. The user approved the format; <b>no learner answers or scores were received</b>. Automated checks are not learner results. The personal Britain bank now has <b>111 entries</b>, through Chapter 07 section 6.</p><h2>Stopping point and next session</h2><p><b>Stop here. Next: Chapter 07 section 7, “The Lib–Lab Pact and recovery, 1977–78”.</b> The remaining sections, the Winter of Discontent and the 1979 transition to Thatcher have not yet been completed. Russia Chapter 03 section 4 remains unfinished.</p><p>No new complete independent essay, paragraph or source answer was produced or marked. The proposed Heath/Labour comparison paragraph remains deferred. No further study is assigned tonight.</p></section>'''
assert 'id="session-2026-11-18"' not in html
assert '</main></body></html>' in html
html=html.replace('</main></body></html>',entry+'</main></body></html>',1)
(LOG/'History Study Session Log.html').write_text(html,encoding='utf-8')

closeout='''## Study closeout — Wednesday 18 November 2026

**Study is finished at Chinua’s request. Confirmed time: 2 hours for this independent session. Do not assign further work tonight.** No tutor time, exact clock times, breaks or subject split were reported for this session. Count the two hours once; the proposed 90-minute plan and administrative work are not extra completed time. The cumulative record is **approximately 30 hours 50 minutes over twelve dates: 24 hours 20 minutes independent and 6 hours 30 minutes tutor**. Earlier sessions, including the reconciled 20 minutes on 14 November, are preserved.

**Actual Britain coverage:** substantial Heath recall followed by Chapter 07 sections 1–6: the 1974 return and elections, Wilson’s leadership and Cabinet, the Social Contract (including pay-policy examples through 1978), the 1975 EEC referendum, Callaghan’s 1976 succession, and the 1976 sterling crisis/IMF agreement. The user supplied substantial blurts and causal explanations; corrections were assisted, not all independently retested. No mastery score is inferred.

**Useful repairs to revisit briefly:** EEC entry in January 1973; the 1973–74 oil/overtime/strike sequence; the February 1974 outcome; the £6 weekly increase ceiling from August 1975 and the 10% guideline in both sectors in 1977–78; 67.2% Yes on 5 June 1975 and suspended collective Cabinet responsibility; Wilson retired in March and Callaghan took over in April 1976, final ballot 176–137. Crosland was Environment Secretary in 1974–76 and Foreign Secretary in 1976–77; his “party is over” warning was in 1975, before the IMF settlement. The user was correct that 7% to 6% referred to Bank Rate in April 1971; the assistant’s earlier tax interpretation was wrong.

**IMF section:** the user understood the confidence → sterling selling → external assistance chain. Clarified inflation, borrowing and the trade gap rather than attributing the crisis simply to the 83% top tax rate; $3.9 billion agreed in December 1976; annual public-sector borrowing, not accumulated national debt; spending reductions against previous plans; Callaghan’s September 1976 challenge to reliance on demand stimulus; political humiliation and policy constraints balanced against restored confidence. The course’s roughly two-thirds drawn figure was confirmed against IMF lending records (SDR 2.25 billion drawn / 3.36 billion agreed). The details have not had a further independent recall test.

**Mobile quizzes:** 30-question Britain cumulative quiz and 24-question Russia years/key-facts quiz provided. Chinua approved large tap targets with immediate correct/incorrect feedback; the Russia focus correction supersedes the initially supplied reasoning-only quiz. No user choices, scores or completed attempts were received. Automated results must never be logged as learner performance. Russia teaching remains at Chapter 03 section 4; the quizzes do not complete new course content.

**Personal Britain bank:** now 111 entries, covering Chapters 01–06 and Chapter 07 sections 1–6, including the Social Contract discussion through 1978. Added B61–B101 earlier today and B102–B111 at closeout. The latter cover the referendum, succession, Crosland and IMF evidence. Files are in `01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank/`. Previous files are preserved; closeout and PDF checks are in `99 Project Records/Working files/student-feedback/2026-11-18/closeout/`. No course chapter or live tutor document was changed at closeout.

**Next session: Britain Chapter 07 section 7, “The Lib–Lab Pact and recovery, 1977–78”.** Then continue sections 8–10 towards the Winter of Discontent and the 1979 transition to Thatcher. Do not restart Heath or treat Thatcher’s policies as already studied. The goal of reaching 1979 remains unfinished. No new full independent essay, paragraph or source answer was completed or marked today; the Heath/Labour comparison paragraph and October 2019 Russia Q1(a) repair remain deferred. No fixed next-session duration is assumed.

---

The checkpoints below are historical and are superseded by this closeout for current stopping point, hours and bank coverage.

'''
hp=SHARED/'HANDOVER.md'; old=hp.read_text(encoding='utf-8')
old=re.sub(r'^> Current continuation authority:.*\n\n','',old,count=1)
hp.write_text('> Current continuation authority: [CURRENT-STATUS.md](CURRENT-STATUS.md). Study on 18 November is closed; Britain Chapter 07 section 7 is next. Older checkpoints below are historical.\n\n'+closeout+old,encoding='utf-8')
sp=SHARED/'CURRENT-STATUS.md'; old=sp.read_text(encoding='utf-8')
old=re.sub(r'^# .*\n\n','',old,count=1)
sp.write_text('# Current project status — 18 November study closed; Britain Chapter 07 section 7 next\n\n'+closeout+old,encoding='utf-8')
path=ROOT/'00 START HERE.html'; html=path.read_text(encoding='utf-8')
latest='18 November 2026 · 2 hours logged. Heath recall and Britain Chapter 07 sections 1–6, through the 1976 IMF crisis; mobile Britain/Russia quiz resources. Study finished. Next: Chapter 07 section 7, the Lib–Lab Pact and recovery. Total logged: approximately 30 hours 50 minutes.'
html,n=re.subn(r'(<h3>Your latest study</h3><p>).*?(</p>)',lambda m:m[1]+latest+m[2],html,count=1,flags=re.S); assert n==1
path.write_text(html,encoding='utf-8')
report={'date':'2026-11-18','hours_today':2,**totals,'recorded_dates':12,'prior_sessions_unchanged':True,'bank_entries':111,'prior_101_bank_entries_unchanged':True,'new_bank_ids':[e['id'] for e in new],'next':'Britain Chapter 07 section 7','study_status':'closed','pdf_pending':True}
(WORK/'session-update.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report))

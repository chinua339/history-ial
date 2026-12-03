from pathlib import Path
import json, re, shutil, sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(__file__).resolve().parents[4]
WORK = Path(__file__).parent
LOG = ROOT / '05 Shared Guides and Study Log/03 Study Session Log'
REC = ROOT / '99 Project Records/Shared Handover'
backup = WORK / 'before-duration-update'
for p in [LOG/'sessions.json', *LOG.glob('History Study Session Log.*'), REC/'HANDOVER.md', REC/'CURRENT-STATUS.md']:
    dest = backup / p.relative_to(ROOT)
    assert not dest.exists(), f'Already backed up: {dest}'
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(p, dest)

data = json.loads((LOG/'sessions.json').read_text(encoding='utf-8'))
sessions = data['sessions']
today = next(s for s in sessions if s['id'] == '2026-11-10-01')
assert today['estimated_hours'] is None
today.update({
    'mode': 'Independent revision and tutor lesson',
    'status': 'Completed study reported and recorded; further study not assumed',
    'estimated_hours': 2.5,
    'independent_hours': 1,
    'tutor_hours': 1.5,
    'duration_basis': 'User confirmed 1 hour independent revision of the work covered and 1.5 hours with the tutor. No per-subject split, clock times or breaks inferred.',
    'tutor_scope': 'Russia source evaluation: June 2024 WHI02/1C Q1(b), 15 marks, Ognev on education in the 1920s. Provenance and content evaluation, supported by the Dalton Plan and the abolition of corporal punishment. User drafted evaluation; assistant assessed it and composed a full answer in chat.',
    'next': 'Resume Russia Chapter 01 section 5, Terror and the price of opposition. Full terror and later party-state centralisation sections remain to be studied. The intended 10-mark value question was not attempted; tutor work instead addressed a 15-mark weight question.',
    'fifteen_mark_source_practice': True,
    'independent_full_source_answer_completed': False,
    'publication_note': 'Confirmed duration replaces the earlier interim estimate. Study-log JSON, HTML and PDF and shared handover/status updated. Personal revision banks and live tutor documents unchanged.'
})
today['core_scope'] += [
    'Tutor lesson: Ognev source on education in the 1920s, provenance and content weight',
    'Paper 2 assessment scope: nominated source areas and essay coverage'
]
today['completed_work'] += [
    'Drafted provenance and content evaluation of the Ognev source with tutor/assistant support',
    'Received feedback and a full assistant-composed 15-mark source answer in chat',
    'Clarified how precise contextual knowledge tests source claims and how nominated source areas differ from essay scope'
]
today['assessment'] += ' Source practice connected independent learning to the Dalton Plan and changing discipline to the abolition of corporal punishment. Feedback qualified claims that an experienced contemporary author must be accurate and that one fictional classroom episode represents all schools. Assisted practice is not an independent timed answer or awarded mark.'
today['source_method_preference'] = 'Tutor approved clear, direct prose: make a point about weight, support it from the source, use precise context to test it, and explain what a historian can conclude. Preserve this style.'
total = sum(s['estimated_hours'] or 0 for s in sessions)
independent = sum(s.get('independent_hours', s['estimated_hours']) or 0 for s in sessions)
tutor = sum(s.get('tutor_hours', 0) or 0 for s in sessions)
assert (total, independent, tutor) == (13, 10.5, 2.5), (total, independent, tutor)
assert len(sessions) == 4
(LOG/'sessions.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

record = '''On **10 November 2026**, Chinua confirmed **1 hour of independent revision plus 1.5 hours with his tutor: 2.5 hours today**. This replaces the earlier unconfirmed duration in the before-tutor checkpoint, without adding a duplicate session. Total recorded across four dates is **approximately 13 hours: 10.5 independent and 2.5 tutor**. No subject-by-subject time split, clock times or breaks are inferred.

**Independent revision:** delayed Britain Chapter 04 recall covered the six reforms, Jenkins, campaigners, opposition and legal versus social change. Repairs addressed divorce rules, Family Planning Act provision, abortion grounds and geographical scope. Russia opening recall improved the February/October distinction and reviewed parties, government institutions, the Constituent Assembly, the Left SR coalition and Brest-Litovsk. **Chapter 01 section 4, the Civil War, was studied and recalled:** Red resources and central territory, Trotsky and former imperial officers, War Communism, White divisions, other opponents, foreign intervention and lasting centralisation. Priority repairs remain railway mobility, fear producing compliance rather than necessarily loyalty, and changing Allied aims after November 1918. Cheka establishment in December 1917 was introduced; the full terror section was not completed.

**Tutor work:** June 2024 Russia **Q1(b), 15 marks**, on the weight of Ognev's evidence about education in the 1920s. Chinua drafted provenance and content evaluation; feedback and a full assistant-composed answer were supplied in chat. Context included the Dalton Plan and the abolition of corporal punishment. Repairs distinguished expertise from guaranteed accuracy, a fictional child's viewpoint from a genuine diary, and an individual classroom confrontation from evidence of national behaviour. The tutor approved the clear, direct style: a point about weight, source evidence, precise contextual testing and what a historian can conclude. The nominated source areas and wider essay scope were also explained.

**Assessment limits:** assisted source practice is not a completed independent timed answer. No new independent paragraph, full essay or numerical exam mark is recorded; the cumulative independent paragraph count remains **three**. The intended 10-mark value question was not attempted. Immediate recall and discussion do not establish secure retention or mastery of the broader education topic.

**Next Russia:** resume **Chapter 01 section 5, “Terror and the price of opposition.”** Detailed terror and later party-state centralisation still need teaching; a mention of the Politburo is not completion. Britain Chapter 04 has now had delayed recall; use independent application when appropriate.

Session `2026-11-10-01` in `05 Shared Guides and Study Log/03 Study Session Log/sessions.json` and its HTML/PDF log now include the confirmed durations and tutor work. The earlier checkpoint and pre-update files are preserved under `99 Project Records/Working files/student-feedback/2026-11-10/`. Personal banks remain **Britain 60 / Russia 20 entries**; no new entries were added in this update. Live tutor documents were read for the lesson but not edited.
'''
status = (REC/'CURRENT-STATUS.md').read_text(encoding='utf-8')
status, count = re.subn(r'(?<=## Latest study record\n\n).*?(?=\n## Reviews and continuing production)', lambda m:record, status, count=1, flags=re.S)
assert count == 1
(REC/'CURRENT-STATUS.md').write_text(status, encoding='utf-8')
handover = (REC/'HANDOVER.md').read_text(encoding='utf-8')
first, rest = handover.split('\n\n', 1)
(REC/'HANDOVER.md').write_text(first+'\n\n## Confirmed study and tutor record — 10 November 2026\n\n'+record+'\n'+rest, encoding='utf-8')

html = (LOG/'History Study Session Log.html').read_text(encoding='utf-8')
html = html.replace('<strong>~10.5 h</strong>', '<strong>~13 h</strong>', 1).replace('<strong>3</strong><span>Dated sessions recorded', '<strong>4</strong><span>Dated sessions recorded', 1)
chart = '''<svg class="chart" viewBox="0 0 650 277" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by date</title><desc id="chart-desc">7 November about 4 hours independent; 8 November 3.5 hours independent; 9 November 2 hours independent plus 1 hour tutor; 10 November 1 hour independent plus 1.5 hours tutor. Total about 13 hours.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111">'''
for i, (label, ih, th, total_label) in enumerate([('7 November',4,0,'~4 h'),('8 November',3.5,0,'3.5 h'),('9 November',2,1,'3 h'),('10 November',1,1.5,'2.5 h')]):
    y = 5 + i*47
    chart += f'<text x="0" y="{y+19}" font-size="15">{label}</text><rect x="160" y="{y}" width="{ih*88:g}" height="27" fill="#ef233c"/>'
    if th:
        chart += f'<rect x="{160+ih*88:g}" y="{y}" width="{th*88:g}" height="27" fill="#111111"/>'
    chart += f'<text x="{172+(ih+th)*88:g}" y="{y+20}" font-size="16">{total_label}</text>'
chart += '<line x1="160" y1="192" x2="600" y2="192" stroke="#5f574b"/><g font-size="12">'
for n in range(6):
    chart += f'<text x="{157+88*n}" y="211">{str(n) if n<5 else "5 h"}</text>'
chart += '</g><rect x="0" y="233" width="14" height="14" fill="#ef233c"/><text x="22" y="245" font-size="13">Independent: ~10.5 h</text><rect x="252" y="233" width="14" height="14" fill="#111111"/><text x="274" y="245" font-size="13">Tutor: 2.5 h</text><text x="0" y="271" font-size="11">User-reported durations. No exact clock times or subject allocation inferred.</text></g></svg>'
html, count = re.subn(r'<svg class="chart".*?</svg>', lambda m:chart, html, count=1, flags=re.S)
assert count == 1
html = html.replace('</style>', '@media print{#session-2026-11-10{break-before:page}} </style>', 1)
addition = '''<section class="topic session-detail" id="session-2026-11-10"><div class="kicker">Session 04 | 10 November 2026</div><h1>Recall, Civil War<br>and source evaluation</h1><p class="standfirst">1 hour independent revision + 1.5 hours with the tutor = 2.5 hours today.</p><p>Chinua confirmed these durations after the lesson. They replace the earlier unconfirmed plan. No division of the independent hour between Britain and Russia is assumed.</p><h2>Independent revision</h2><p><b>Britain Chapter 04:</b> delayed recall of the six reforms, Jenkins, campaigners, opposition and legal versus social change. Feedback repaired divorce rules, family-planning provision and abortion grounds and scope.</p><p><b>Russia Chapter 01:</b> opening recall reviewed the February and October revolutions, parties, Congress of Soviets, Sovnarkom, the Constituent Assembly, the Left SR coalition and Brest-Litovsk. The February/October distinction was clearer than in the previous session.</p><p><b>Section 4, the Civil War:</b> studied and recalled Red resources and central territory, War Communism, Trotsky and former imperial officers, White divisions, other opponents, foreign intervention and lasting centralisation. Clarifications covered railway mobility, Cheka repression producing compliance rather than necessarily loyalty, and changing Allied aims after November 1918.</p><h2>Tutor lesson: Ognev source</h2><p>June 2024 Russia Q1(b), a <b>15-mark weight question</b> about education in the 1920s. Chinua drafted provenance and content evaluation. The Dalton Plan and the abolition of corporal punishment supplied precise context for testing the source.</p><p>Feedback distinguished an experienced educator from a necessarily accurate author, a fictional child's viewpoint from a genuine diary, and one classroom confrontation from evidence of national behaviour. A full answer based on the draft was composed by the assistant in chat.</p><h2>Writing method and assessment</h2><p>The tutor approved the clear, direct style: make a point about weight, support it from the source, use relevant context to test it, and explain what a historian can conclude. Paper 2's nominated source areas and wider essay coverage were also explained.</p><p>This was <b>assisted source practice</b>, with no independent timed full answer or numerical mark. The intended 10-mark value question was not attempted. No new independent paragraph was added; the cumulative count remains three. Immediate recall does not establish secure retention.</p><h2>Next study</h2><p><b>Russia:</b> Chapter 01 section 5, <i>Terror and the price of opposition</i>. The detailed terror and later party-state centralisation sections remain to be studied. <b>Britain:</b> Chapter 04 has now had delayed recall; independent application can follow.</p><p>Total recorded across four dates: <b>approximately 13 hours</b> (10.5 independent + 2.5 tutor). Personal revision banks remain at Britain 60 and Russia 20 entries. The live tutor documents were not edited in this update.</p></section>'''
assert 'id="session-2026-11-10"' not in html
html = html.replace('</main>', addition+'</main>', 1)
(LOG/'History Study Session Log.html').write_text(html, encoding='utf-8')
(WORK/'session-update.json').write_text(json.dumps({'date':'2026-11-10','hours_today':2.5,'independent_today':1,'tutor_today':1.5,'total_hours':total,'independent_total':independent,'tutor_total':tutor,'independent_paragraphs':3,'pdf_pending':True},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'today':2.5,'total':total,'sessions':len(sessions),'prior_records_preserved':True}))

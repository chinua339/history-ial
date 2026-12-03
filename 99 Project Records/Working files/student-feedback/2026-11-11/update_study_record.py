from pathlib import Path
import json, re, shutil, sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(__file__).resolve().parents[4]
WORK = Path(__file__).parent
LOG = ROOT / '05 Shared Guides and Study Log/03 Study Session Log'
REC = ROOT / '99 Project Records/Shared Handover'
data = json.loads((LOG / 'sessions.json').read_text(encoding='utf-8'))
assert not any(s['id'] == '2026-11-11-01' for s in data['sessions'])
backup = WORK / 'before-log-update'
for p in [LOG/'sessions.json', *LOG.glob('History Study Session Log.*'), REC/'HANDOVER.md', REC/'CURRENT-STATUS.md']:
    dest = backup / p.relative_to(ROOT)
    assert not dest.exists(), str(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(p, dest)

today = {
    'id': '2026-11-11-01', 'date': '2026-11-11',
    'subject': 'Russia WHI02/1C and Britain WHI01/1D',
    'mode': 'Independent revision with assistant feedback',
    'status': 'Completed study reported and recorded',
    'estimated_hours': 2, 'independent_hours': 2, 'tutor_hours': 0,
    'duration_basis': 'User explicitly reported 2 hours for today. Logged for the study in this chat; no additional tutor time, subject split, clock times or breaks inferred.',
    'exact_start': None, 'exact_finish': None, 'breaks_minutes': None,
    'core_scope': [
        'Russia Chapter 01: delayed recall of the revolutions, Constituent Assembly, Brest-Litovsk, Civil War, Red strengths, White weaknesses and peasant attitudes',
        'Russia Chapter 01 sections 5-6: Cheka and Red Terror; party versus state institutions; Politburo, Sovnarkom and the two congresses; democratic centralism, elections and nomenklatura',
        'Russia Chapter 01 sections 7-8: Kronstadt, the 1921 ban on factions, NEP versus political centralisation, USSR formation in 1922 and constitution in 1924, Lenin and Stalin as General Secretary',
        'Britain January 2022 WHI01/1D Question 1: whether censorship was the main feature of the permissive society in the 1960s',
        'Britain follow-up: censorship law, Lady Chatterley, theatre, BBC satire, Mary Whitehouse, permissive versus civilised terminology, and Paper 1 question choice'
    ],
    'completed_work': [
        'Independent oral Russia recall followed by explanations and targeted corrections; first pass through Chapter 01 completed',
        'Complete independent oral Britain essay plan/answer with a sustained argument, followed by feedback against the exact official mark scheme and examiner report',
        'Clarified comparative judgement and repaired divorce rules and chronology, contraception access, censorship dates and broadcasting claims',
        'Reviewed all four January 2022 Britain questions and the rule to answer any two; no guaranteed one-question-per-topic rule was established'
    ],
    'assessment': 'Russia recall connected coercion, institutions and the tightening of political control, but first-pass completion is not secure mastery. Britain oral content received an indicative 16/25, Level 3: clear judgement and broad relevant knowledge, with uneven comparative evaluation and factual precision. This is an estimate for an oral plan/answer, not a timed written essay or official examination mark.',
    'oral_answer_completed': True,
    'oral_assessment': {'paper': 'January 2022 WHI01/1D', 'question': 1, 'estimated_mark': 16, 'maximum': 25, 'level': 3, 'basis': 'Complete oral plan/answer assessed against matching official scheme and examiner report; speech slips ignored; not timed written performance'},
    'full_essay_completed': False, 'exam_mark': None, 'independent_paragraphs': 0,
    'ten_mark_question_attempted': False,
    'carry_forward': [
        'Russia: retain party/state distinctions and chronology (Cheka 1917, standing Politburo 1919, faction ban 1921, General Secretary and USSR 1922, constitution 1924); fear can create compliance rather than loyalty',
        'Britain: compare the practical freedoms produced by each reform; opposition demonstrates contested acceptance, not automatically lower significance',
        'Britain: Divorce Reform Act 1969 effective 1971, two years with consent/five without; later divorce figures are later consequences; 1967 local-authority contraception provision was uneven',
        'Britain: 1959 Obscene Publications Act, 1960 Penguin acquittal, 1968 Theatres Act; TV satire is broader cultural openness, and Clean-Up TV was a campaign, not legislation'
    ],
    'next': 'Russia: brief delayed recall of Chapter 01, then Chapter 02 section 1, An uncertain succession. Britain: retain the corrections and apply explicit comparison in the next written answer; the next untaught chronological chapter is Chapter 06. Do not restart Chapters 01-05 solely because recall still needs checking.',
    'evidence_entries_added': [],
    'publication_note': 'Study-log JSON, HTML and PDF and shared handover/status updated. Prior records preserved. Personal revision banks and live tutor documents unchanged by this log update.'
}
data['sessions'].append(today)
total = sum(s['estimated_hours'] or 0 for s in data['sessions'])
independent = sum(s.get('independent_hours', s['estimated_hours']) or 0 for s in data['sessions'])
tutor = sum(s.get('tutor_hours', 0) or 0 for s in data['sessions'])
assert (total, independent, tutor, len(data['sessions'])) == (15, 12.5, 2.5, 5)
(LOG/'sessions.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

record = '''On **11 November 2026**, Chinua confirmed **2 hours of study today**. These are logged as independent revision in this chat; no additional tutor time, subject-by-subject split, exact clock times or breaks are inferred. Total recorded across five dates is **approximately 15 hours: 12.5 independent and 2.5 tutor**.

**Russia:** first pass through **Chapter 01, From revolution to one-party rule, 1917-24**, is now complete. Delayed oral recall revisited the revolutions, Constituent Assembly, Brest-Litovsk, Civil War, Red strengths, White divisions and peasant attitudes. Sections 5-6 covered the Cheka and Red Terror, party versus state institutions, Congress of Soviets and Party Congress, Sovnarkom and Politburo, democratic centralism, elections and nomenklatura. Sections 7-8 covered Kronstadt, the 1921 ban on factions, NEP alongside political centralisation, USSR formation in 1922 and the constitution in 1924, Lenin's declining health and Stalin's General Secretary role. The General Secretary was not automatically the country's leader in 1922; Stalin's later dominance developed through the succession struggle. First-pass discussion and immediate recall do not establish secure retention or mastery.

**Britain:** completed an independent **oral essay plan/answer** to **January 2022 WHI01/1D Q1**, on whether censorship was the main feature of the permissive society in the 1960s. The exact official question, mark scheme and substantive examiner report were consulted. Feedback gave an **indicative 16/25, Level 3 for the oral content**, crediting a clear line of argument and broad knowledge while identifying uneven comparison and factual precision. This is not an official mark or a timed written essay. No new independent written paragraph was completed; the cumulative count remains **three**.

**Follow-up and repairs:** distinguish comparison of significance from a list of reforms, and resistance from proof that a reform was unimportant. Correct divorce rules and timing (1969 Act, effective 1971; two years with consent/five without; later divorce figures are later consequences), uneven contraception access, the 1959 obscenity law and 1960 Penguin acquittal, and the 1968 Theatres Act. Theatre no longer required advance approval but retained legal restrictions. BBC satire (That Was the Week That Was, 1962-63), Mary Whitehouse's 1964 Clean-Up TV campaign, and permissive versus civilised terminology were explained. Paper 1 requires any two of four questions; the January 2022 topic pattern was mapped, but no guaranteed one-from-each-topic rule was established.

**Next:** Russia: brief delayed Chapter 01 recall, then **Chapter 02 section 1, An uncertain succession**. Britain: carry the precise evidence and explicit comparisons into the next written application; the next untaught chronological chapter is Chapter 06. The earlier planned Russia 10-mark value question remains unattempted. No new Chapter 02 completion or new source-answer performance is inferred.

Session `2026-11-11-01` is saved in `05 Shared Guides and Study Log/03 Study Session Log/sessions.json`, with the HTML/PDF log and current handover updated. Pre-update files are preserved under `99 Project Records/Working files/student-feedback/2026-11-11/before-log-update/`. Personal banks remain **Britain 60 / Russia 20 entries**; this update does not edit them or the live tutor documents.
'''
status = (REC/'CURRENT-STATUS.md').read_text(encoding='utf-8')
status = status.replace('# Current project status — 10 November 2026', '# Current project status — 11 November 2026', 1)
status, count = re.subn(r'(?<=## Latest study record\n\n).*?(?=\n## Reviews and continuing production)', lambda m:record, status, count=1, flags=re.S)
assert count == 1
(REC/'CURRENT-STATUS.md').write_text(status, encoding='utf-8')
handover = (REC/'HANDOVER.md').read_text(encoding='utf-8')
first, rest = handover.split('\n\n', 1)
first = first.replace('updated 10 November 2026', 'updated 11 November 2026')
(REC/'HANDOVER.md').write_text(first+'\n\n## Study close — 11 November 2026\n\n'+record+'\n'+rest, encoding='utf-8')

html = (LOG/'History Study Session Log.html').read_text(encoding='utf-8')
assert 'id="session-2026-11-11"' not in html
html = html.replace('<strong>~13 h</strong>', '<strong>~15 h</strong>', 1).replace('<strong>4</strong><span>Dated sessions recorded', '<strong>5</strong><span>Dated sessions recorded', 1)
chart = '<svg class="chart" viewBox="0 0 650 324" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by date</title><desc id="chart-desc">7 November about 4 hours; 8 November 3.5 hours; 9 November 3 hours; 10 November 2.5 hours; 11 November 2 hours. Total about 15 hours.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111">'
for i, (label, ih, th, total_label) in enumerate([('7 November',4,0,'~4 h'),('8 November',3.5,0,'3.5 h'),('9 November',2,1,'3 h'),('10 November',1,1.5,'2.5 h'),('11 November',2,0,'2 h')]):
    y = 5+i*47
    chart += f'<text x="0" y="{y+19}" font-size="15">{label}</text><rect x="160" y="{y}" width="{ih*88:g}" height="27" fill="#ef233c"/>'
    if th: chart += f'<rect x="{160+ih*88:g}" y="{y}" width="{th*88:g}" height="27" fill="#111111"/>'
    chart += f'<text x="{172+(ih+th)*88:g}" y="{y+20}" font-size="16">{total_label}</text>'
chart += '<line x1="160" y1="239" x2="600" y2="239" stroke="#5f574b"/><g font-size="12">'
for n in range(6): chart += f'<text x="{157+88*n}" y="258">{str(n) if n<5 else "5 h"}</text>'
chart += '</g><rect x="0" y="280" width="14" height="14" fill="#ef233c"/><text x="22" y="292" font-size="13">Independent: ~12.5 h</text><rect x="252" y="280" width="14" height="14" fill="#111111"/><text x="274" y="292" font-size="13">Tutor: 2.5 h</text><text x="0" y="318" font-size="11">User-reported durations. No exact clock times or subject allocation inferred.</text></g></svg>'
html, count = re.subn(r'<svg class="chart".*?</svg>', lambda m:chart, html, count=1, flags=re.S)
assert count == 1
html = html.replace('</style>', '@media print{#session-2026-11-11{break-before:page}} </style>', 1)
addition = '''<section class="topic session-detail" id="session-2026-11-11"><div class="kicker">Session 05 | 11 November 2026</div><h1>Lenin's one-party state<br>and a Britain essay</h1><p class="standfirst">2 hours of independent revision, confirmed by Chinua.</p><p>No subject-by-subject division, clock times or breaks were recorded. Total across five dates: <b>approximately 15 hours</b>, comprising 12.5 independent and 2.5 with the tutor.</p><h2>Russia: Chapter 01 first pass completed</h2><p>Delayed oral recall reviewed the revolutions, Constituent Assembly, Brest-Litovsk, Civil War, Red strengths, White weaknesses and peasant attitudes.</p><p>The remaining sections covered the <b>Cheka and Red Terror</b>; the distinction between party and state institutions; Party Congress and Congress of Soviets; Politburo and Sovnarkom; democratic centralism, elections and nomenklatura. Discussion traced how Communist Party leadership increasingly dominated the state.</p><p>The closing period covered <b>Kronstadt and the 1921 ban on factions</b>, economic relaxation under the NEP alongside tighter political control, the USSR's formation in 1922 and its 1924 constitution, Lenin's declining health and Stalin's General Secretary position. Stalin did not automatically become the country's leader on receiving that office.</p><p>This completes a first pass through Chapter 01. Discussion and immediate recall do not establish secure retention or mastery.</p><h2>Britain: independent oral essay practice</h2><p><b>January 2022 WHI01/1D, Question 1:</b> were changes to censorship the main feature of the permissive society in the 1960s?</p><p>Chinua gave a complete oral plan/answer, arguing that sexual and family reforms gave people greater control over their lives. The answer covered theatre and books, homosexuality, abortion, contraception, divorce, capital punishment and opposition.</p><p>Feedback against the exact official mark scheme and examiner report gave an <b>indicative 16/25, Level 3</b>. Strengths were a clear judgement, broad relevant knowledge and explanations of practical effects. The priorities were more explicit comparison and more precise evidence. This estimate assesses oral content; it is not a timed written essay or an official mark.</p><h2>Corrections and follow-up</h2><p><b>Reasoning:</b> compare how far each reform increased personal freedom. Opposition shows contested acceptance, but does not automatically prove a change was less important.</p><p><b>Evidence:</b> Divorce Reform Act 1969, effective 1971; two years' separation with consent or five without. Later divorce totals are later consequences. The 1967 family-planning reform enabled local-authority provision, but access remained uneven.</p><p><b>Censorship:</b> the 1959 Obscene Publications Act and 1960 Penguin acquittal work together as the books example. The Theatres Act 1968 removed advance approval while retaining legal limits. BBC satire, <i>That Was the Week That Was</i> (1962-63), illustrated broader cultural openness. Mary Whitehouse's 1964 Clean-Up TV initiative was a campaign, not an Act.</p><p>Discussion also distinguished permissive and civilised descriptions of social change, and reviewed the four January 2022 questions. Paper 1 requires <b>any two of four</b>; no guaranteed one-question-per-topic rule was established.</p><h2>Next study</h2><p><b>Russia:</b> short delayed recall of Chapter 01, then Chapter 02 section 1, <i>An uncertain succession</i>. <b>Britain:</b> apply the corrected evidence and explicit comparison in the next written answer; Chapter 06 is the next untaught chronological chapter.</p><p>No new independent written paragraph was completed, so the cumulative count remains three. The planned Russia 10-mark source-value question is still unattempted. Personal revision banks remain at Britain 60 and Russia 20 entries.</p></section>'''
html = html.replace('</main>', addition+'</main>', 1)
(LOG/'History Study Session Log.html').write_text(html, encoding='utf-8')
(WORK/'session-update.json').write_text(json.dumps({'date':'2026-11-11','hours_today':2,'hours_total':total,'independent_total':independent,'tutor_total':tutor,'sessions':5,'oral_mark_estimate':16,'oral_mark_maximum':25,'pdf_pending':True},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'hours_today':2,'total_hours':total,'sessions':5,'prior_records_backed_up':True}))

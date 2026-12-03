from pathlib import Path
import copy, hashlib, json, re, shutil

ROOT = Path(__file__).resolve().parents[4]
WORK = Path(__file__).parent
LOG = ROOT / '05 Shared Guides and Study Log/03 Study Session Log'
ANSWER = '02 Unit 2 - Russia 1917-91/03 My Answers and Feedback/2026-11-15 - October 2019 Q1a Lenin centralisation'
data = json.loads((LOG / 'sessions.json').read_text(encoding='utf-8'))
previous = copy.deepcopy(data['sessions'])
assert not any(s['date'] == '2026-11-15' for s in previous), 'Amend any existing entry instead of duplicating it.'
assert sum(s['estimated_hours'] for s in previous) == 21.5

for path in [LOG / 'sessions.json', *LOG.glob('History Study Session Log.*')]:
    dest = WORK / 'before-log-update' / path.relative_to(ROOT)
    assert not dest.exists(), f'Backup already exists: {dest}'
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, dest)

today = {
    'id': '2026-11-15-01', 'date': '2026-11-15',
    'subject': 'Russia WHI02/1C',
    'mode': 'Independent revision with assistant feedback',
    'status': 'Completed study reported and recorded; session closed',
    'estimated_hours': 2.5, 'independent_hours': 2.5, 'tutor_hours': 0,
    'duration_basis': 'User confirmed approximately 2.5 hours of History today and no tutor lesson. This is one total for the session, including the recall, source answer and feedback discussed; no extra time is added for the separate Claude assessment/model. No per-activity split, exact clock times or break duration inferred.',
    'exact_start': None, 'exact_finish': None, 'breaks_minutes': None,
    'core_scope': [
        'Russia Chapters 01-02 recall: Lenin and the one-party state; party versus state institutions; centralisation and limits on Lenin\'s personal control',
        'Stalin\'s succession struggle, alliances and consolidation; terror, mass operations, army and police targets, troikas, forced labour and economic control',
        'Clarification of nomenklatura, supreme institutions, the USSR\'s formation in 1922 and its 1924 Constitution',
        'October 2019 WHI02/1C Q1(a): value of the 1924 Constitution for growing centralisation under Lenin'
    ],
    'completed_work': [
        'Oral recall, explanations and targeted repairs across Russia Chapters 01-02; immediate recall is not evidence of secure mastery',
        'Submitted a complete three-page handwritten 10-mark source-value answer, choosing to work without notes but receiving limited factual clarification during the attempt',
        'Received feedback against the exact question, source, mark scheme and substantive examiner report; discussed source value, constitutional powers and practical party control',
        'Clarified the intended NEP comparison as a broader example of reduced economic control, not a claim that NEP granted republican autonomy; the uncertain handwritten factions-ban date was not treated as an established error',
        'Reviewed the official indicative content and an authored model; Claude also assessed the same answer and supplied a separately attributed model, preserved in the answer folder'
    ],
    'assessment': 'Provisional practice estimate: 6/10, upper Level 2, with some Level 3 qualities. Contextual support and provenance evaluation were not consistently secure enough for Level 3 overall. Some lower-right line endings in photograph 2 are clipped. Claude independently reached the same estimate before reading the existing assessment; these remain two assessments of one answer, not two completed answers. No fixed deductions, official mark or grade prediction.',
    'full_essay_completed': False, 'exam_mark': 6, 'exam_mark_total': 10, 'exam_level': 2,
    'mark_status': 'Provisional practice estimate; photograph 2 partly clipped',
    'independent_paragraphs': 0, 'ten_mark_question_attempted': True,
    'source_practice_completed': True, 'complete_source_answer': True,
    'complete_independent_source_answer': False,
    'attempt_conditions': 'Without notes, with limited factual clarification about the pre-1922 republics and the 1922/1924 chronology during the attempt; not wholly unaided.',
    'source_answer_target_minutes': 30, 'extra_exam_time_percent': 25,
    'actual_source_answer_minutes': None,
    'timing_note': 'Thirty minutes including 25% extra time was recommended, not a confirmed actual writing duration.',
    'question_reference': 'Pearson Edexcel IAL History WHI02/1C, October 2019, Question 1(a), 10 marks',
    'question': 'Why is Source 1 valuable to the historian for an enquiry into the growing centralisation of power under Lenin?',
    'answer_folder': ANSWER,
    'assessment_files': [ANSWER + '/ASSESSMENT.md', ANSWER + '/CLAUDE-ASSESSMENT.md'],
    'authored_model_file': ANSWER + '/CLAUDE-MODEL-ANSWER.md',
    'carry_forward': [
        'Use the Constitution as evidence of the formal allocation of powers; official or primary status and readable presentation do not automatically establish practical accuracy.',
        'Link precise context to a source inference. The Constitution formalised Union war/peace powers; it did not create central foreign-policy authority for the first time.',
        'NEP is a valid broader comparison of economic relaxation, but its connection to republican sovereignty is indirect. Limited private enterprise coexisted with central control of major industry, banking and foreign trade.',
        'Distinguish formal Union institutions and republican rights from the Communist Party\'s practical central control; nomenklatura connects appointments with loyalty and control.',
        'Retain the corrected political-control chronology and distinguish individual opposition cases from the wider 1937-38 mass operations.'
    ],
    'next': 'Session finished. Resume from the current Russia stopping point; a short repair of the final source-content paragraph remains suggested, not completed. No further study assigned tonight.',
    'evidence_entries_added': [],
    'publication_note': 'One dated session added to the existing JSON and HTML/PDF log. Earlier sessions preserved. Handovers, answer files, personal revision banks and live tutor documents are not edited by this log update.'
}
data['sessions'].append(today)
total = sum(s['estimated_hours'] for s in data['sessions'])
independent = sum(s.get('independent_hours', s['estimated_hours']) for s in data['sessions'])
tutor = sum(s.get('tutor_hours', 0) for s in data['sessions'])
assert (total, independent, tutor, len(data['sessions'])) == (24, 20, 4, 8)
assert data['sessions'][:-1] == previous
(LOG / 'sessions.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

html = (LOG / 'History Study Session Log.html').read_text(encoding='utf-8')
assert 'id="session-2026-11-15"' not in html
html = html.replace('<strong>~21.5 h</strong>', '<strong>~24 h</strong>', 1)
html = html.replace('<strong>7</strong><span>Dated sessions recorded', '<strong>8</strong><span>Dated sessions recorded', 1)
chart = '<svg class="chart" viewBox="0 0 650 418" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by date</title><desc id="chart-desc">Eight recorded study dates, 7 to 15 November 2026. Total approximately 24 hours: 20 independent and 4 tutor. On 15 November, approximately 2.5 independent hours, confirmed by Chinua. No entry is inferred for 14 November.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111">'
for i, s in enumerate(data['sessions']):
    ih = s.get('independent_hours', s['estimated_hours']); th = s.get('tutor_hours', 0); y = 5 + i * 41
    chart += f'<text x="0" y="{y+19}" font-size="15">{int(s["date"][-2:])} November</text><rect x="160" y="{y}" width="{ih*88:g}" height="27" fill="#ef233c"/>'
    if th: chart += f'<rect x="{160+ih*88:g}" y="{y}" width="{th*88:g}" height="27" fill="#111111"/>'
    label = ('~' if i == 0 or s['date'] == '2026-11-15' else '') + f'{s["estimated_hours"]:g} h'
    chart += f'<text x="{172+(ih+th)*88:g}" y="{y+20}" font-size="16">{label}</text>'
chart += '<line x1="160" y1="333" x2="600" y2="333" stroke="#5f574b"/><g font-size="12">'
for n in range(6): chart += f'<text x="{157+88*n}" y="352">{str(n) if n < 5 else "5 h"}</text>'
chart += '</g><rect x="0" y="374" width="14" height="14" fill="#ef233c"/><text x="22" y="386" font-size="13">Independent: ~20 h</text><rect x="252" y="374" width="14" height="14" fill="#111111"/><text x="274" y="386" font-size="13">Tutor: 4 h</text><text x="0" y="412" font-size="11">User-reported durations; no activity split or extra time inferred.</text></g></svg>'
html, count = re.subn(r'<svg class="chart".*?</svg>', lambda _: chart, html, count=1, flags=re.S)
assert count == 1
html = html.replace('</style>', '@media print{#session-2026-11-15{break-before:page}} </style>', 1)
addition = '''<section class="topic session-detail" id="session-2026-11-15"><div class="kicker">Session 08 | 15 November 2026</div><h1>Russia political control<br>and source practice</h1><p class="standfirst">Approximately 2.5 hours of History study, confirmed by Chinua. No tutor lesson today.</p><p>This is one session total. The recall, written answer, feedback and model discussion are not counted again as separate hours. Exact clock times, breaks, activity splits and actual writing duration were not reported.</p><p>Total across eight recorded dates: <b>approximately 24 hours</b>, comprising <b>20 independent and 4 tutor hours</b>. There is no new entry inferred for 14 November.</p><h2>Russia Chapters 01-02: recall and repair</h2><p>Lenin's one-party state, party and state institutions, centralisation and limits on his personal control; Stalin's succession struggle and consolidation; terror, mass operations, army and police targets, troikas, forced labour and economic control.</p><p>Discussion also clarified <b>nomenklatura</b>, supreme institutions, the USSR's formation in 1922 and the 1924 Constitution. Immediate recall and assisted corrections are not a claim of secure mastery.</p><h2>Complete 10-mark source answer</h2><p><b>October 2019 WHI02/1C Q1(a):</b> Why is Source 1 valuable to the historian for an enquiry into the growing centralisation of power under Lenin?</p><p>Chinua submitted <b>three handwritten pages</b>. He chose <b>without notes</b>, but received limited factual clarification about the pre-1922 republics and the 1922/1924 chronology during the attempt. This was not wholly unaided. The suggested 30-minute allowance included 25% extra time; actual writing time is unconfirmed.</p><p><b>Provisional estimate: 6/10, upper Level 2.</b> The exact question, source, matching mark scheme and substantive examiner report were used. Some lower-right line endings in photograph 2 are clipped. Claude separately reached the same estimate before reading the existing assessment: these are two assessments of one answer, not two completed answers.</p><h2>Feedback and model discussion</h2><p>Strengths included the focus on value, selection of war/peace powers and the sovereignty clause, an attempt to apply Brest-Litovsk and recognition of the Constitution's official status. The main repair is accurate context tied directly to the inference being made.</p><p>The Constitution establishes the <b>formal allocation of powers</b>; official or primary status and readable presentation do not automatically demonstrate practical accuracy. Central foreign-policy authority already existed before 1924: the Constitution formalised Union powers.</p><p>The final paragraph concerns <b>limits on state power</b>, not limitations of source reliability. Chinua clarified that NEP was a broader comparison of reduced economic control, not a claim that it granted republican autonomy. This comparison is valid but indirect; a stronger source link would explain limited private enterprise alongside central control of major industry, banking and foreign trade.</p><p>The ambiguous handwritten factions-ban date was not retained as a confirmed error. Official indicative content and an <b>authored model</b> were discussed. Claude's separate assessment and model remain saved beside the original answer and Codex assessment.</p><h2>Stopping point</h2><p>Today's session is finished. A short repair of the final source-content paragraph remains suggested, <b>not completed</b>. Resume from the current Russia stopping point next time; no new test or further work is assigned tonight.</p></section>'''
html = html.replace('</main>', addition + '</main>', 1)
(LOG / 'History Study Session Log.html').write_text(html, encoding='utf-8')
summary = {'date': '2026-11-15', 'hours_today': 2.5, 'independent_today': 2.5, 'tutor_today': 0, 'hours_total': total, 'independent_total': independent, 'tutor_total': tutor, 'sessions': 8, 'recorded_dates': 8, 'estimated_mark': '6/10, upper Level 2', 'pdf_pending': True, 'prior_sessions_unchanged': True}
(WORK / 'session-update.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
print(json.dumps(summary))

from pathlib import Path
from html import escape
import copy
import hashlib
import json
import re
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(__file__).resolve().parents[4]
WORK = Path(__file__).parent
LOG = ROOT / '05 Shared Guides and Study Log/03 Study Session Log'
assert ROOT.name == 'History IAL'
data = json.loads((LOG / 'sessions.json').read_text(encoding='utf-8'))
previous = copy.deepcopy(data['sessions'])
assert not any(s['date'] == '2026-11-16' for s in previous), 'Amend, rather than duplicate, an existing session.'
assert sum(s['estimated_hours'] for s in previous) == 24

targets = [LOG / 'sessions.json', *LOG.glob('History Study Session Log.*'),
           ROOT / '00 START HERE.html', ROOT / '02 Unit 2 - Russia 1917-91/00 START HERE.html']
for path in targets:
    destination = WORK / 'before-log-update' / path.relative_to(ROOT)
    assert not destination.exists(), str(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, destination)

today = {
    'id': '2026-11-16-01', 'date': '2026-11-16',
    'subject': 'Britain WHI01/1D and Russia WHI02/1C',
    'mode': 'Independent study with assistant feedback, plus tutor lesson',
    'status': 'Main study ended at user request; brief closing dates check requested and pending',
    'estimated_hours': 2.5, 'independent_hours': 1.5, 'tutor_hours': 1,
    'duration_basis': 'User explicitly requested logging one and a half hours independent work plus one hour tutor for 16 November. These are the confirmed totals for the day; no additional time is inferred from the earlier plan, chat duration, individual tasks or administration. No subject split, exact start/finish or breaks were reported.',
    'exact_start': None, 'exact_finish': None, 'breaks_minutes': None,
    'tutor_scope': 'David reviewed the previously completed January 2023 Britain Q1 essay comparing Labour and Conservative policies in 1964-74. Chinua reported that he was fairly happy with it, advised continuing the revision approach and explained that mark-scheme content is indicative rather than a compulsory evidence checklist. No new tutor mark was reported.',
    'core_scope': [
        'Britain: delayed broad recall of Wilson and Heath, 1964-74, including economic policy, industrial relations, education, EEC entry and overseas commitments',
        'Russia Chapter 02: Stalin, 1928-53, recall and an essay plan/conclusion on removing opponents versus other methods of control',
        'Party and state institutions, 1936 Constitution and Article 126, electoral changes, nomenklatura, patronage, infrequent Party Congresses, wartime and post-war control',
        'Russia Chapter 03 sections 1-3: collective leadership in 1953, Beria and Khrushchev\'s rise; opening discussion of the 1956 Secret Speech'
    ],
    'completed_work': [
        'Britain recall connected Wilson and Heath; feedback clarified intended versus implemented intervention, strike chronology, Industrial Relations Act, Rhodesia, defence names and school-milk scope',
        'Russia delayed recall and repairs included troikas, Shakhty, mass operations, named show-trial victims, Chechen deportations, GKO and Stavka, Zhukov and the Leningrad Affair',
        'Produced a Russia June 2024 Q2 essay plan from memory and a student-written conclusion; received assisted feedback on the judgement and a separate model revision. No complete new essay was submitted or marked',
        'Explained the Constitution\'s limited direct contribution to control, formal Party leadership under Article 126, universal/equal/direct/secret voting, candidate control versus nomenklatura and the 1939-52 Party Congress gap',
        'Read and recalled Chapter 03 sections 1-3: Party versus state institutions, collective leadership, Beria\'s amnesty and Doctors\' Plot reversal, his removal, socialist legality/KGB, and Khrushchev\'s patronage',
        'Final blurt began the Secret Speech: Twentieth Congress in 1956, terror against Party members and wartime criticism. The rest of section 4 has not been completed'
    ],
    'assessment': 'Recall and historical understanding only, with assisted explanations and repairs. No new essay/source mark or mastery claim. Final feedback distinguishes regional Party appointments from government elections; Malenkov lost the premiership in February 1955 but remained in the Presidium; the Secret Speech criticised repression while continuing to condemn the former opposition\'s politics and did not rehabilitate Bukharin, Zinoviev, Kamenev or Trotsky as a group.',
    'full_essay_completed': False, 'full_essays_completed': 0,
    'independent_paragraphs': 0,
    'writing_count_note': 'The memory essay plan and its conclusion are one incomplete essay exercise, not an additional full essay or a separately counted standalone paragraph. The model conclusion is assisted work.',
    'source_practice_completed': False, 'complete_source_answer': False,
    'complete_independent_source_answer': False,
    'essay_plan_completed': True, 'essay_plan_conditions': 'User confirmed the plan was made from memory without notes; subsequent feedback and model wording were assisted.',
    'question_reference': 'Pearson Edexcel IAL History WHI02/1C, June 2024, Question 2 (25 marks)',
    'question': 'How accurate is it to say that, in the years 1928-53, the removal of opponents in government and party was the main reason why Stalin was able to maintain control over the Soviet Union?',
    'closing_dates_check': {'status': 'requested, not yet answered', 'result': None},
    'carry_forward': [
        'Khrushchev used appointments to regional Party leaderships to build support in the Central Committee; distinguish appointments from elections and Party posts from state-government posts.',
        'Malenkov lost the premiership in February 1955 and Bulganin replaced him; Malenkov remained in the Presidium.',
        'The 1956 Secret Speech criticised Stalin\'s repression and questioned physical annihilation of defeated opponents, but retained condemnation of opposition politics. Do not describe it as rehabilitation of Bukharin, Zinoviev, Kamenev or Trotsky.',
        'Khrushchev sought to restore Party authority and protect the Soviet system, not abandon Lenin or one-party government.',
        'October 2019 Q1(a) final content-paragraph repair remains unfinished and deferred; no new source answer completed today.'
    ],
    'next': 'After the requested brief dates check, stop for the day. Next session: short delayed recall of the final repairs, then continue Chapter 03 section 4 on the Secret Speech\'s scope, motives and practical de-Stalinisation. Do not restart Chapters 01-02 or claim Chapter 03 complete.',
    'evidence_entries_added': [],
    'publication_note': 'Existing study-log JSON/HTML/PDF and shared handover updated; root latest-study summary and Russia next-lesson pointer refreshed. Earlier session entries preserved. No live tutor-document or personal-bank content edited in this close-out.'
}
data['sessions'].append(today)
totals = {
    'total_hours': sum(s['estimated_hours'] for s in data['sessions']),
    'independent_hours': sum(s.get('independent_hours', s['estimated_hours']) for s in data['sessions']),
    'tutor_hours': sum(s.get('tutor_hours', 0) for s in data['sessions']),
    'recorded_dates': len({s['date'] for s in data['sessions']})
}
assert totals == {'total_hours': 26.5, 'independent_hours': 21.5, 'tutor_hours': 5, 'recorded_dates': 9}
assert data['sessions'][:-1] == previous
(LOG / 'sessions.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

html_path = LOG / 'History Study Session Log.html'
html = html_path.read_text(encoding='utf-8')
assert 'id="session-2026-11-16"' not in html
html = html.replace('<strong>~24 h</strong>', '<strong>~26.5 h</strong>', 1)
html = html.replace('<strong>8</strong><span>Dated sessions recorded', '<strong>9</strong><span>Dated sessions recorded', 1)
chart = '<svg class="chart" viewBox="0 0 650 418" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by date</title><desc id="chart-desc">Nine recorded study dates, 7 to 16 November 2026. Total approximately 26.5 hours: 21.5 independent and 5 tutor. On 16 November, 1.5 independent hours plus 1 tutor hour, confirmed by Chinua. No entry is inferred for 14 November.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111">'
for i, session in enumerate(data['sessions']):
    independent = session.get('independent_hours', session['estimated_hours'])
    tutor = session.get('tutor_hours', 0)
    y = 5 + i * 35
    chart += f'<text x="0" y="{y+18}" font-size="14">{int(session["date"][-2:])} November</text><rect x="160" y="{y}" width="{independent*88:g}" height="24" fill="#ef233c"/>'
    if tutor:
        chart += f'<rect x="{160+independent*88:g}" y="{y}" width="{tutor*88:g}" height="24" fill="#111111"/>'
    label = ('~' if session['date'] in ['2026-11-07', '2026-11-15'] else '') + f'{session["estimated_hours"]:g} h'
    chart += f'<text x="{172+(independent+tutor)*88:g}" y="{y+18}" font-size="15">{label}</text>'
chart += '<line x1="160" y1="333" x2="600" y2="333" stroke="#5f574b"/><g font-size="12">'
for number in range(6):
    chart += f'<text x="{157+88*number}" y="352">{number if number < 5 else "5 h"}</text>'
chart += '</g><rect x="0" y="374" width="14" height="14" fill="#ef233c"/><text x="22" y="386" font-size="13">Independent: ~21.5 h</text><rect x="252" y="374" width="14" height="14" fill="#111111"/><text x="274" y="386" font-size="13">Tutor: 5 h</text><text x="0" y="412" font-size="11">User-reported durations; no activity split or extra time inferred.</text></g></svg>'
html, count = re.subn(r'<svg class="chart".*?</svg>', lambda _: chart, html, count=1, flags=re.S)
assert count == 1
html = html.replace('</style>', '@media print{#session-2026-11-16{break-before:page}} </style>', 1)
entry = '''<section class="topic session-detail" id="session-2026-11-16"><div class="kicker">Session 09 | 16 November 2026</div><h1>Britain consolidation<br>and Russia after Stalin</h1><p class="standfirst">1.5 hours independent study plus 1 hour with the tutor: 2.5 hours in total, confirmed by Chinua.</p><p>Total across nine recorded dates: <b>approximately 26.5 hours</b>, comprising <b>21.5 independent and 5 tutor hours</b>. Exact clock times, breaks and subject splits were not reported. The original two-hour evening plan is not a completed-time measurement.</p><h2>Tutor lesson and Britain consolidation</h2><p>David reviewed the existing January 2023 Britain essay comparing Labour and Conservative policies in 1964-74. Chinua reported that he was fairly happy with the essay, advised continuing the revision approach, and stressed that mark-scheme examples are indicative rather than a compulsory checklist. No new mark was reported.</p><p>Independent delayed recall covered Wilson and Heath: economic policy, industrial relations, education, EEC entry and Britain's overseas commitments. Repairs clarified Heath's initial intentions versus the Rolls-Royce rescue and pay controls, the 1972 and 1974 miners' strikes, the Industrial Relations Act, Rhodesian sanctions, Polaris and school-milk scope.</p><h2>Stalin: recall and essay reasoning</h2><p>Russia Chapter 02 recall covered show trials and named victims, wider mass operations, troikas and camps, Shakhty, patronage, propaganda, wartime authority and High Stalinism. Follow-up clarified Chechen deportations in 1944, Stalin's leadership of both GKO and Stavka, Zhukov and the Leningrad Affair.</p><p>Chinua produced a <b>June 2024 Russia Q2 plan from memory</b> and his own conclusion about removing opponents versus other methods of control. Feedback distinguished elite opponents from repression across society, and the Constitution's claim to legitimacy from practical control. A separate model conclusion was supplied. This was an essay plan with assisted feedback, not a completed or marked new essay.</p><p>Institutional explanations covered the Supreme Soviet, Article 126, voting changes, the 1939-52 gap between Party Congresses, nomenklatura and appointments, the Secretariat, Central Committee and Presidium. The nominated source areas were distinguished from the full essay syllabus.</p><h2>Chapter 03: first reading and recall</h2><p><b>Sections 1-3:</b> collective leadership in 1953; Malenkov's government, Khrushchev's Party organisation and Beria's MVD; Beria's amnesty and Doctors' Plot reversal; his June arrest and December execution; the KGB in 1954 and socialist legality; Khrushchev's rise through Party patronage.</p><p>The final blurt began <b>section 4's Secret Speech</b>: the Twentieth Party Congress in 1956, criticism of terror and wartime leadership. The rest of de-Stalinisation has not been completed. Recall and immediate assisted repairs do not establish secure retention.</p><h2>Final repairs to retain</h2><ul><li>Khrushchev influenced appointments to <b>regional Party leaderships</b>, building support in the Central Committee; these were not simply elections to regional governments.</li><li><b>Malenkov lost the premiership in February 1955</b> and Bulganin replaced him. Malenkov remained in the Presidium.</li><li>The Secret Speech criticised repression and questioned the physical annihilation of defeated opponents, while continuing to condemn opposition politics. It did not rehabilitate Bukharin, Zinoviev, Kamenev and Trotsky as a group.</li><li>Khrushchev aimed to protect Party authority and the Soviet system while attacking Stalin's personal abuses.</li></ul><h2>Stopping point and next session</h2><p>Chinua requested <b>a brief closing dates check, then an end to study</b>. That check is requested but not yet answered in this record; no result is claimed.</p><p>Next time: brief delayed recall of the final repairs, then continue <b>Chapter 03 section 4</b>, covering the Secret Speech's limits, motives and practical de-Stalinisation. Do not restart Lenin or Stalin's rule from the beginning. The October 2019 Q1(a) paragraph repair remains deferred and unfinished.</p></section>'''
html = html.replace('</main></body></html>', entry + '</main></body></html>', 1)
html_path.write_text(html, encoding='utf-8')

root_path = ROOT / '00 START HERE.html'
root_html = root_path.read_text(encoding='utf-8')
latest_study = "16 November 2026 · Britain essay consolidation; Russia Chapter 03 through Khrushchev's rise and the opening of the Secret Speech. 1.5 hours independent study + 1 hour tutor. Total logged: approximately 26.5 hours."
root_html, count = re.subn(r'(<h3>Your latest study</h3><p>).*?(</p>)', lambda match: match[1] + latest_study + match[2], root_html, count=1, flags=re.S)
assert count == 1
root_path.write_text(root_html, encoding='utf-8')
ru_path = ROOT / '02 Unit 2 - Russia 1917-91/00 START HERE.html'
ru_html = ru_path.read_text(encoding='utf-8')
old_pointer = 'Next lesson: Chapter 01, section 4 after Brest-Litovsk, beginning the Civil War.'
assert old_pointer in ru_html
ru_html = ru_html.replace(old_pointer, 'Next lesson: continue Chapter 03, section 4 on the Secret Speech and de-Stalinisation, after brief recall of the final repairs from 16 November.', 1)
ru_path.write_text(ru_html, encoding='utf-8')

saved = json.loads((LOG / 'sessions.json').read_text(encoding='utf-8'))
assert saved['sessions'][:-1] == previous
assert saved['sessions'][-1] == today
summary = {'date': '2026-11-16', 'hours_today': 2.5, 'independent_today': 1.5, 'tutor_today': 1, **totals,
           'prior_sessions_unchanged': True, 'closing_dates_check': 'pending', 'pdf_pending': True,
           'files_changed': [str(p.relative_to(ROOT)) for p in [LOG / 'sessions.json', html_path, root_path, ru_path]]}
(WORK / 'session-update.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(summary, ensure_ascii=False))

from pathlib import Path
from html import escape
import copy
import json
import re
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(__file__).resolve().parents[3]
WORK = Path(__file__).resolve().parent
LOG = ROOT / '05 Shared Guides and Study Log/03 Study Session Log'
SHARED = ROOT / '99 Project Records/Shared Handover'
data = json.loads((LOG / 'sessions.json').read_text(encoding='utf-8'))
previous = copy.deepcopy(data)
assert data['sessions'][-1]['date'] == '2026-11-19'
for src in [LOG / 'sessions.json', *LOG.glob('History Study Session Log.*'), SHARED / 'CURRENT-STATUS.md', SHARED / 'HANDOVER.md']:
    dst = WORK / 'before' / src.relative_to(ROOT)
    assert not dst.exists(), dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)

nov19 = data['sessions'][-1]
nov19['estimated_hours'] = 3.5
nov19['tutor_hours'] = 1.5
nov19['mode'] = 'Independent study with assistant feedback; separate tutor lesson'
nov19['duration_basis'] = 'Two independent hours confirmed in the original session, plus the separate tutor lesson already recorded on the daily progress page: attendance confirmed, 90 minutes from the 15:30–17:00 Europe/London calendar slot. Reconciled on 1 December; each component is counted once. No exact independent start/finish, breaks or within-session allocation supplied.'
nov19['publication_note'] += ' On 1 December, the previously omitted 90-minute tutor lesson was reconciled from the current daily progress page and calendar; original record preserved in the dated backup.'

def session(day, independent, tutor, subject, work, basis, paragraphs=0):
    return {
        'id': f'2026-11-{day:02d}-01', 'date': f'2026-11-{day:02d}',
        'subject': subject, 'mode': 'Tutor lesson' if tutor else 'Independent study with assistant feedback',
        'status': 'Completed; added retrospectively on 1 December 2026',
        'estimated_hours': independent + tutor, 'independent_hours': independent, 'tutor_hours': tutor,
        'duration_basis': basis, 'exact_start': None, 'exact_finish': None, 'breaks_minutes': None,
        'core_scope': [], 'completed_work': work,
        'assessment': 'Time and previously recorded activity only; no new mark or mastery claim.',
        'full_essay_completed': False, 'full_essays_completed': 0, 'independent_paragraphs': paragraphs,
        'source_practice_completed': False, 'complete_source_answer': False,
        'complete_independent_source_answer': False, 'essay_plan_completed': False, 'exam_mark': None,
        'writing_count_note': 'One independent Wilson paragraph, already evidenced in the 20 November handover; no complete essay.' if paragraphs else 'No additional independent writing count inferred from tutor attendance.',
        'carry_forward': [], 'next': 'Use CURRENT-STATUS.md for the current study continuation.',
        'evidence_entries_added': [],
        'publication_note': 'Added to the existing local session JSON and HTML/PDF from the daily progress record and current user confirmation. No extra time for administration.'
    }

data['sessions'].append(session(20, 1, 0, 'Britain WHI01/1D', [
    'Wrote the Wilson 1974–76 paragraph for January 2019 Question 2, received focused feedback and an EEC clarification, and attempted short recall on the miners’ settlement, devaluation and the 1964 election. These activities were already saved in the handover; the one-hour total was later confirmed on the daily progress page.'
], 'One hour of independent History explicitly recorded for 20 November on the current daily progress page. No tutor lesson scheduled. Added once to the local log; the earlier unconfirmed-duration note is superseded.', 1))

for day, hours, slot in [(23, 1, '14:00–15:00'), (24, 1.5, '15:30–17:00'), (26, 1.5, '15:30–17:00')]:
    data['sessions'].append(session(day, 0, hours, 'History IAL — tutor lesson with David', [
        'Attended the scheduled History tutor lesson. On 1 December Chinua confirmed that all lessons in 23–29 November took place on their scheduled days for their scheduled durations, with no independent study that week. Exact lesson coverage is not inferred from attendance.'
    ], f'User confirmed on 1 December that the lesson took place for its scheduled length. iCloud calendar checked: {day} November, {slot} Europe/London, {int(hours * 60)} minutes. Already recorded on the daily progress page; imported once into this separate local session log.'))

totals = {
    'total_minutes': round(sum(s['estimated_hours'] for s in data['sessions']) * 60),
    'independent_minutes': round(sum(s.get('independent_hours', s['estimated_hours']) for s in data['sessions']) * 60),
    'tutor_minutes': round(sum(s.get('tutor_hours', 0) for s in data['sessions']) * 60)
}
assert totals == {'total_minutes': 2360, 'independent_minutes': 1640, 'tutor_minutes': 720}, totals
assert len({s['id'] for s in data['sessions']}) == len(data['sessions']) == 17
assert data['sessions'][:12] == previous['sessions'][:12]
assert sum(s['tutor_hours'] for s in data['sessions'] if '2026-11-23' <= s['date'] <= '2026-11-29') == 4
assert sum(s['independent_hours'] for s in data['sessions'] if '2026-11-23' <= s['date'] <= '2026-11-29') == 0
(LOG / 'sessions.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

markup = (LOG / 'History Study Session Log.html').read_text(encoding='utf-8')
for old, new in [
    ('<strong>~32 h 50 min</strong><span>Estimated time logged', '<strong>~39 h 20 min</strong><span>Estimated time logged'),
    ('<strong>13</strong><span>Dated sessions recorded', '<strong>17</strong><span>Dated sessions recorded'),
    ('<strong>4 + 1</strong><span>Paragraph exercises + full essay', '<strong>5 + 1</strong><span>Paragraph exercises + full essay'),
    ('<div class="kicker">Next session | Friday 20 November 2026</div>', '<div class="kicker">Earlier plan | 20 November 2026 | Superseded</div>'),
    ('A short paragraph followed by Northern Ireland. This is a plan, not logged study time.', 'Earlier plan, retained as history. The actual 20 November work and current continuation are recorded in the update at the end of this log.')
]:
    assert old in markup, old
    markup = markup.replace(old, new, 1)

old_duration = '<p class="standfirst">2 hours of independent study, confirmed by Chinua. Finished for today.</p><p>Cumulative record: <b>approximately 32 hours 50 minutes</b> over thirteen dates: <b>26 hours 20 minutes independent</b> and <b>6 hours 30 minutes tutor</b>. Today’s two hours are counted once. No tutor duration or exact clock times were supplied for this entry.</p>'
new_duration = '<p class="standfirst">2 hours independent study plus 1.5 hours with David: 3.5 hours total.</p><p>Cumulative record through 19 November: <b>approximately 34 hours 20 minutes</b> over thirteen dates: <b>26 hours 20 minutes independent</b> and <b>8 hours tutor</b>. The separate 90-minute tutor lesson was reconciled on 1 December from the daily progress record and scheduled 15:30–17:00 slot. Each component is counted once.</p>'
assert old_duration in markup
markup = markup.replace(old_duration, new_duration, 1)

height = 17 * 22 + 91
chart = f'<svg class="chart" viewBox="0 0 650 {height}" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by date</title><desc id="chart-desc">Seventeen recorded study dates, 7–26 November. Updated through 29 November 2026: 39 hours 20 minutes total; 27 hours 20 minutes independent and 12 hours tutor. Week 23–29 November: 4 hours tutor and no independent study.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111">'
for i, s in enumerate(data['sessions']):
    independent = s.get('independent_hours', s['estimated_hours'])
    tutor = s.get('tutor_hours', 0)
    y = 4 + i * 22
    chart += f'<text x="0" y="{y+14}" font-size="13">{int(s["date"][-2:])} November</text><rect x="160" y="{y}" width="{independent*88:g}" height="18" fill="#ef233c"/>'
    if tutor:
        chart += f'<rect x="{160+independent*88:g}" y="{y}" width="{tutor*88:g}" height="18" fill="#111111"/>'
    label = '20 min' if round(s['estimated_hours']*60) == 20 else f'{s["estimated_hours"]:g} h'
    chart += f'<text x="{172+(independent+tutor)*88:g}" y="{y+14}" font-size="13">{label}</text>'
axis = 17 * 22 + 7
chart += f'<line x1="160" y1="{axis}" x2="600" y2="{axis}" stroke="#5f574b"/><g font-size="12">'
for i in range(6):
    chart += f'<text x="{157+88*i}" y="{axis+17}">{i if i < 5 else "5 h"}</text>'
chart += f'</g><rect x="0" y="{axis+30}" width="14" height="14" fill="#ef233c"/><text x="22" y="{axis+42}" font-size="13">Independent: ~27 h 20 min</text><rect x="300" y="{axis+30}" width="14" height="14" fill="#111111"/><text x="322" y="{axis+42}" font-size="13">Tutor: 12 h</text><text x="0" y="{axis+62}" font-size="11">23–29 November: 0 independent; 4 tutor hours. No study on 25 or 27–29.</text><text x="0" y="{axis+78}" font-size="11">This local log starts on 7 November; the daily progress page starts earlier.</text></g></svg>'
markup, n = re.subn(r'<svg class="chart".*?</svg>', lambda _: chart, markup, count=1, flags=re.S)
assert n == 1
markup = markup.replace('</style>', '@media print{#update-2026-12-01{break-before:page}} </style>', 1)

entry = '''<section class="topic session-detail" id="update-2026-12-01"><div class="kicker">Updated 1 December 2026 | Record through 29 November</div><h1>Last week: tutor lessons</h1><p class="standfirst">23–29 November: 4 hours of tuition and no independent study.</p><p>Chinua confirmed that last week’s lessons took place on their scheduled days and for their scheduled lengths. The calendar agrees with the durations already in the daily progress record.</p><table><thead><tr><th>Date</th><th>Scheduled lesson (London)</th><th>Tutor time</th><th>Independent</th></tr></thead><tbody><tr><td>Monday 23 November</td><td>14:00–15:00</td><td>1 h</td><td>0 h</td></tr><tr><td>Tuesday 24 November</td><td>15:30–17:00</td><td>1 h 30 min</td><td>0 h</td></tr><tr><td>Thursday 26 November</td><td>15:30–17:00</td><td>1 h 30 min</td><td>0 h</td></tr><tr><td><b>Week total</b></td><td>23–29 November</td><td><b>4 h</b></td><td><b>0 h</b></td></tr></tbody></table><p>No independent study is added for the rest of that week. Lesson attendance does not by itself establish exact topics covered or independent exam performance.</p><h2>Other recorded hours brought across</h2><p><b>19 November:</b> the existing 2 independent hours are retained; the separate 90-minute tutor lesson is now included once. <b>20 November:</b> the 1 independent hour already confirmed on the daily progress page is now included. That session contained the Wilson paragraph, feedback/EEC clarification and short recall, as recorded in the handover.</p><p>The local log now totals <b>approximately 39 h 20 min</b>: <b>27 h 20 min independent</b> plus <b>12 h tuition</b>, over <b>17 study dates</b> from 7 November. Earlier dates on the daily progress page fall outside this local log’s starting point. This update closes the record through 29 November; this week is separate.</p><h2>Where to continue</h2><p>Independent Britain study resumes at <b>Chapter 08, section 1, “A divided society”</b>. Russia remains at <b>Chapter 03, section 4</b>. The old Callaghan-paragraph plan is superseded by the recorded Wilson work; no compulsory rewrite is added.</p></section>'''
markup = markup.replace('</main></body></html>', entry + '</main></body></html>', 1)
(LOG / 'History Study Session Log.html').write_text(markup, encoding='utf-8')

note = '''## Study session log reconciled — 1 December 2026

Chinua confirmed **no independent study during 23–29 November**, with all tutor lessons attended on the scheduled days for the scheduled durations: **23 November 14:00–15:00 (1 hour), 24 November 15:30–17:00 (1.5 hours), and 26 November 15:30–17:00 (1.5 hours)**, Europe/London. Week total: **4 tutor hours, 0 independent hours**. Calendar and live daily progress page checked; its existing entries were not duplicated or changed.

The local study log had stopped on 19 November. It now includes these three lessons, plus the separately recorded 19 November tutor lesson (90 minutes) and 20 November independent study (1 hour). The 20 November Wilson paragraph was already evidenced in this handover and adds one paragraph exercise, not a full essay. Updated JSON, HTML/chart and PDF cover **7–29 November: approximately 39 h 20 min total, comprising 27 h 20 min independent and 12 h tuition, over 17 study dates**. The daily progress page includes earlier November dates outside this local log's starting point, so its grand total is higher. This week's 30 November entry remains separate from this update. Previous files are preserved under `99 Project Records/Working files/study-log-update-20261201/before/`.

Study continuation is unchanged: **Britain Chapter 08 section 1**, with Russia at Chapter 03 section 4. No further topic coverage, mark or mastery is inferred from attendance. This administrative update adds no study time of its own.

'''
for name in ['HANDOVER.md', 'CURRENT-STATUS.md']:
    path = SHARED / name
    prior = path.read_text(encoding='utf-8')
    if name == 'CURRENT-STATUS.md':
        text = '# Current project status — 1 December 2026\n\n' + note + prior
    else:
        text = '> Current continuation authority: [CURRENT-STATUS.md](CURRENT-STATUS.md).\n\n' + note + prior
    path.write_text(text, encoding='utf-8')

report = {**totals, 'study_dates': 17, 'coverage_start': '2026-11-07', 'coverage_end': '2026-11-29',
          'last_week_independent_minutes': 0, 'last_week_tutor_minutes': 240,
          'previous_sessions_before_19_nov_unchanged': True, 'duplicate_ids': False,
          'pdf_pending': True}
(WORK / 'verification.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
print(json.dumps(report))

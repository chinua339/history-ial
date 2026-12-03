from pathlib import Path
from html import escape
import copy
import json
import re
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path.cwd()
WORK = Path(__file__).parent
LOG = ROOT / '05 Shared Guides and Study Log/03 Study Session Log'
SHARED = ROOT / '99 Project Records/Shared Handover'
data = json.loads((LOG / 'sessions.json').read_text(encoding='utf-8'))
previous = copy.deepcopy(data['sessions'])
assert not any(s['date'] == '2026-11-19' for s in previous), 'Date already logged; do not duplicate.'

targets = [LOG / 'sessions.json', *LOG.glob('History Study Session Log.*'),
           SHARED / 'CURRENT-STATUS.md', SHARED / 'HANDOVER.md',
           ROOT / '00 START HERE.html', ROOT / '01 Unit 1 - Britain 1964-90/00 START HERE.html']
for src in targets:
    dst = WORK / 'before' / src.relative_to(ROOT)
    assert not dst.exists(), dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)

session = {
    'id': '2026-11-19-01', 'date': '2026-11-19', 'subject': 'Britain WHI01/1D',
    'mode': 'Independent study with assistant feedback',
    'status': 'Finished at user request; no further study assigned tonight',
    'estimated_hours': 2, 'independent_hours': 2, 'tutor_hours': 0,
    'duration_basis': 'User explicitly requested logging two hours of individual study for the work in this chat. Counted once. No exact start/finish, breaks or within-session allocation supplied. No tutor duration is added: a separate tutor lesson occurred earlier, but its time has not been confirmed here. Logging and resource administration are not extra study time.',
    'exact_start': None, 'exact_finish': None, 'breaks_minutes': None,
    'core_scope': [
        'Review of the January 2019 WHI01/1D Question 2 economic-management essay feedback, 1970–79',
        'Connected recap of Chapter 07, Wilson and Callaghan 1974–79, through Labour’s fall and the terminal-decline interpretation',
        'Cumulative prime-minister and election recall, 1964–79, including majorities and selected vote shares',
        'Written economic recall in three blocks: Wilson 1964–70, Heath 1970–74, and Wilson/Callaghan 1974–79',
        'Short conceptual checks and targeted factual/causal repairs'
    ],
    'completed_work': [
        'Reviewed actual mistakes from the user’s earlier Heath and Callaghan essay sections: economic outcomes versus policy reversals or political reputation; chronology, inflation, pay restraint and IMF figures. The Wilson paragraph remained an assistant-supplied model.',
        'Connected the Social Contract, 1975 referendum, Callaghan’s succession, IMF crisis, Lib–Lab Pact and recovery, Winter of Discontent, devolution and the 1979 election.',
        'Attempted the previously unstarted cumulative written recall, covering prime ministers, elections, majorities, selected shares, and key economic events and figures from 1964 onwards. Answers were assessed after each attempt.',
        'Volunteered additional 1960s social-reform and foreign-policy recall, with corrections where useful; obvious typing slips were not treated as misconceptions.',
        'Addressed five of six conceptual prompts. Explained reduced purchasing power, possible benefits of industrial rescues, and evidence against irreversible collapse. The pact-versus-coalition prompt was omitted and explained in feedback.',
        'Received targeted repairs to confidence versus majority, the Scottish referendum threshold and March 1979 confidence vote, pay-restraint mechanisms, and the meaning of terminal decline. Stopped for the day; the short paragraph was deferred to tomorrow.'
    ],
    'assessment': 'Broad recall and developing historical judgement support moving forward with short cumulative repairs. Some dates, figures and political mechanisms remain insecure. The attempts followed same-session recap and feedback, so corrections are not established delayed retention. No numerical mark or automatic mastery judgement.',
    'brief_extensions': ['1960s permissive-society laws, education, foreign policy and Conservative scandals recalled alongside the economic timeline'],
    'full_essay_completed': False, 'full_essays_completed': 0, 'independent_paragraphs': 0,
    'source_practice_completed': False, 'complete_source_answer': False,
    'complete_independent_source_answer': False, 'essay_plan_completed': False, 'exam_mark': None,
    'writing_count_note': 'No new independent essay paragraph or full essay was written in this two-hour consolidation. Earlier tutor-lesson Heath/Callaghan drafting was reviewed, not counted again as new independent writing. The supplied Wilson model is not student work.',
    'carry_forward': [
        'Revisit selected later election shares and the 1973 oil/overtime → January 1974 restrictions → February strike/election sequence after a delay.',
        'Retain the 1978 tightening from 10% to 5%, Callaghan’s 1976 conference speech, and annual borrowing targets versus reductions to spending plans.',
        'Scotland voted Yes among votes cast but failed the 40%-of-electorate threshold; the confidence defeat was in March 1979, followed by the May election.',
        'Do not mark “inflation below 8% in 1978” false: monthly RPI reached 7.4% in June; the annual average was 8.3%. The 5% policy rate belongs to October 1977 and rose in 1978.',
        'Russia Chapter 03 section 4 and the October 2019 Q1(a) paragraph repair remain deferred. Chapter 08 Northern Ireland is the next new Britain topic.',
        'Britain Chapter 07 sections 7–9 bank additions remain pending; no evidence-bank refresh is claimed by this logging task.'
    ],
    'next': 'Friday 20 November: prioritise Britain. Brief delayed recall of selected actual repairs (about 5–10 minutes), then one independent Callaghan paragraph for the existing January 2019 economic-management question (about 10–15 minutes). Continue Chapter 08 sections 1–2, A divided society and From civil rights to violence, 1967–69, using read-cover-blurt at a manageable pace, then a short recap. If time is short, stop after section 1. This is a flexible sequence, not confirmed study time; no full essay or automatic Thatcher/Russia switch.',
    'evidence_entries_added': [],
    'publication_note': 'Session JSON, matching HTML/PDF, shared handover/status and START HERE continuation text updated. Previous versions preserved. No lesson, bank or live tutor document edited.'
}
data['sessions'].append(session)
totals = {k: round(sum(s.get(field, s['estimated_hours'] if field == 'independent_hours' else 0)
                       for s in data['sessions']) * 60)
          for k, field in [('total_minutes', 'estimated_hours'), ('independent_minutes', 'independent_hours'), ('tutor_minutes', 'tutor_hours')]}
assert totals == {'total_minutes': 1970, 'independent_minutes': 1580, 'tutor_minutes': 390}, totals
assert data['sessions'][:-1] == previous
(LOG / 'sessions.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

html = (LOG / 'History Study Session Log.html').read_text(encoding='utf-8')
old_history = html[html.index('<h2 style="break-before:page">'):html.index('</main></body></html>')]
html, n = re.subn(r'<strong>[^<]+</strong><span>Estimated time logged', '<strong>~32 h 50 min</strong><span>Estimated time logged', html, count=1)
assert n == 1
html, n = re.subn(r'<strong>\d+</strong><span>Dated sessions recorded', '<strong>13</strong><span>Dated sessions recorded', html, count=1)
assert n == 1
chart = '<svg class="chart" viewBox="0 0 650 444" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by date</title><desc id="chart-desc">Thirteen recorded dates, 7 to 19 November 2026. Approximately 32 hours 50 minutes: 26 hours 20 minutes independent and 6 hours 30 minutes tutor.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111">'
for i, s in enumerate(data['sessions']):
    independent = s.get('independent_hours', s['estimated_hours'])
    tutor = s.get('tutor_hours', 0)
    y = 5 + i * 26
    chart += f'<text x="0" y="{y+17}" font-size="13">{int(s["date"][-2:])} November</text><rect x="160" y="{y}" width="{independent*88:g}" height="22" fill="#ef233c"/>'
    if tutor:
        chart += f'<rect x="{160+independent*88:g}" y="{y}" width="{tutor*88:g}" height="22" fill="#111111"/>'
    label = '20 min' if round(s['estimated_hours']*60) == 20 else f'{s["estimated_hours"]:g} h'
    chart += f'<text x="{172+(independent+tutor)*88:g}" y="{y+17}" font-size="14">{label}</text>'
chart += '<line x1="160" y1="359" x2="600" y2="359" stroke="#5f574b"/><g font-size="12">'
for i in range(6):
    chart += f'<text x="{157+88*i}" y="378">{i if i < 5 else "5 h"}</text>'
chart += '</g><rect x="0" y="400" width="14" height="14" fill="#ef233c"/><text x="22" y="412" font-size="13">Independent: ~26 h 20 min</text><rect x="300" y="400" width="14" height="14" fill="#111111"/><text x="322" y="412" font-size="13">Tutor: 6 h 30 min</text><text x="0" y="438" font-size="11">User-reported time; planned work is not logged as completed.</text></g></svg>'
html, n = re.subn(r'<svg class="chart".*?</svg>', lambda _: chart, html, count=1, flags=re.S)
assert n == 1
html = html.replace('</style>', '@media print{#session-2026-11-19,#plan-2026-11-20{break-before:page}} </style>', 1)
entry = '''<section class="topic session-detail" id="session-2026-11-19"><div class="kicker">Session 13 | 19 November 2026</div><h1>Britain: cumulative recall<br>and economic judgement</h1><p class="standfirst">2 hours of independent study, confirmed by Chinua. Finished for today.</p><p>Cumulative record: <b>approximately 32 hours 50 minutes</b> over thirteen dates: <b>26 hours 20 minutes independent</b> and <b>6 hours 30 minutes tutor</b>. Today’s two hours are counted once. No tutor duration or exact clock times were supplied for this entry.</p><h2>What we did</h2><ul><li>Reviewed mistakes from the existing 1970–79 economic-management essay: judging outcomes, weighing policy reversals, and correcting chronology and figures.</li><li>Recapped Wilson and Callaghan, 1974–79: the Social Contract, referendum, IMF, Lib–Lab Pact, recovery, Winter of Discontent and Labour’s fall.</li><li>Completed the previously unstarted written recall stage: prime ministers, elections, majorities, selected vote shares and economic timelines from 1964 to 1979.</li><li>Reviewed volunteered 1960s social-reform and foreign-policy recall.</li><li>Attempted the short conceptual checks and received targeted feedback. The pact question was omitted and explained; the real-wages and industrial-rescue arguments were sound.</li></ul><h2>What to retain</h2><p>Revisit the 1973–74 crisis sequence; the 1978 pay-limit tightening from 10% to 5%; borrowing versus spending cuts; and Scotland’s referendum threshold followed by the March 1979 confidence defeat. Keep economic outcomes central to judgements. The earlier $3.9 billion loan and Conservative majority of 43 were recalled correctly.</p><p>Inflation did fall below 8% during 1978; that answer was valid. The 5% policy rate belongs to October 1977 and rose again in 1978.</p><h2>What this establishes</h2><p>A useful foundation and developing judgement, with specific repairs still needed. Same-session corrections do not establish delayed retention. No new independent paragraph or full essay was written: earlier Heath and Callaghan work was reviewed; the Wilson model remains supplied work. The short paragraph was deferred to tomorrow.</p></section>
<section class="topic session-detail" id="plan-2026-11-20"><div class="kicker">Next session | Friday 20 November 2026</div><h1>Britain first:<br>apply, then move forward</h1><p class="standfirst">A short paragraph followed by Northern Ireland. This is a plan, not logged study time.</p><h2>1. Brief delayed recall</h2><p>Allow around 5–10 minutes for a small selection of today’s actual repairs: the 1973–74 sequence, later election figures, pay restraint and the Scottish referendum/confidence sequence. Attempt before seeing answers. Do not restart every timeline or require perfect recall before moving on.</p><h2>2. One independent paragraph</h2><p>Allow around 10–15 minutes to write a Callaghan paragraph for the existing January 2019 WHI01/1D Question 2 on economic management, 1970–79. Write from memory before receiving a model. Judge economic outcomes, explain the evidence and reach a supported paragraph judgement. Review only the significant repairs; no full essay is required.</p><h2>3. Begin Northern Ireland</h2><p>Open <b>Chapter 08, Northern Ireland 1964–79</b>. Start with section 1, <b>“A divided society”</b>, then section 2, <b>“From civil rights to violence, 1967–69”</b>, if there is time. Use read → cover → blurt → targeted repair, keeping the pace manageable. If time is short, stop after section 1 rather than rushing.</p><h2>4. Close with the connection</h2><p>Briefly explain how the divisions and civil-rights demands connect to the escalation into violence. Record actual coverage and user-confirmed time afterwards.</p><p><b>Why Britain?</b> Today’s corrections can now be applied in writing, while Northern Ireland fills the remaining pre-1979 topic before Thatcher. Russia stays for a later session; its continuation remains Chapter 03 section 4. No fixed clock times or total availability are assumed.</p></section>'''
assert 'id="session-2026-11-19"' not in html
html = html.replace('</main></body></html>', entry + '</main></body></html>', 1)
assert old_history in html
(LOG / 'History Study Session Log.html').write_text(html, encoding='utf-8')

plan = '''## Confirmed study log and plan — 19 November 2026

**Study is finished. Chinua confirmed 2 hours of independent study and authorised choosing Britain or Russia for tomorrow.** Logged once as `2026-11-19-01` in the existing session log. No tutor duration, exact clock times, breaks or within-session split was supplied; no tutor hours are added. Earlier statements that today’s independent duration was unconfirmed are superseded. Cumulative total: **approximately 32 hours 50 minutes over thirteen dates: 26 hours 20 minutes independent and 6 hours 30 minutes tutor**.

Recorded work: review of the actual economic-management essay mistakes; connected Chapter 07 recap; the previously unstarted cumulative PM/election/economic recall; volunteered social/foreign-policy recall; conceptual checks and targeted corrections. No new independent essay paragraph was written in this consolidation; the earlier tutor-lesson Heath/Callaghan sections were reviewed and the Wilson paragraph remains an assistant model. No new mark or mastery claim.

### Friday 20 November — Britain first

1. Brief delayed recall (around 5–10 minutes) from a small selection of actual repairs: 1973–74 crisis sequence, later election figures, 10%-to-5% tightening and devolution/confidence chronology. Ask before showing answers; do not repeat all sound material.
2. One independent Callaghan paragraph (around 10–15 minutes) for the existing January 2019 WHI01/1D Q2, “Governments were successful in managing the economic problems facing Britain in the years 1970–79.” Let him write before a model. Assess economic outcomes, causal links, evidence and a supported paragraph judgement. This is a paragraph exercise, not a complete marked essay. Avoid a long rewrite loop.
3. Begin Britain Chapter 08, section 1 “A divided society”, then section 2 “From civil rights to violence, 1967–69” if time permits. Use read-cover-blurt in manageable sections. Stop after section 1 if time is short; do not compress the essential explanation to finish two sections.
4. Briefly connect divisions/civil-rights demands to escalation. Record only observed coverage and subsequently confirmed time.

Britain is chosen to apply today’s learning in writing and fill Northern Ireland before Thatcher. This is a flexible sequence: no total availability, tutor appointment, clock timetable or completed tomorrow-hours is inferred. The latest live Britain tutor document was read for context; no edit was made. Russia remains for later at Chapter 03 section 4, with the earlier source-answer repair deferred. No work is assigned tonight.

The session JSON/HTML/PDF, shared handovers and START HERE continuation text are updated; previous files are preserved under `99 Project Records/Working files/student-feedback/2026-11-19/study-closeout/before/`. No teaching chapter or personal evidence bank is changed by this logging task.

'''
status = SHARED / 'CURRENT-STATUS.md'
old = status.read_text(encoding='utf-8')
old = re.sub(r'^# .*\n\n', '', old, count=1)
status.write_text('# Current project status — 2 hours logged; Britain plan for 20 November\n\n' + plan + old, encoding='utf-8')
handover = SHARED / 'HANDOVER.md'
old = handover.read_text(encoding='utf-8')
old = re.sub(r'^> Current continuation authority:.*\n\n', '', old, count=1)
handover.write_text('> Current continuation authority: [CURRENT-STATUS.md](CURRENT-STATUS.md). Study on 19 November is closed with 2 independent hours logged. Tomorrow: short Britain recall, one paragraph, then Chapter 08 Northern Ireland. Russia remains for later.\n\n' + plan + old, encoding='utf-8')

home = ROOT / '00 START HERE.html'
text = home.read_text(encoding='utf-8')
latest = '19 November 2026 · 2 independent hours logged. Britain essay-mistake review, Chapter 07 recap and cumulative recall through 1979 completed. Study finished. Tomorrow: brief Britain recall, one paragraph, then Chapter 08 Northern Ireland. Total logged: approximately 32 hours 50 minutes.'
text, n = re.subn(r'(<h3>Your latest study</h3><p>).*?(</p>)', lambda m: m[1] + latest + m[2], text, count=1, flags=re.S)
assert n == 1
home.write_text(text, encoding='utf-8')
home = ROOT / '01 Unit 1 - Britain 1964-90/00 START HERE.html'
text = home.read_text(encoding='utf-8')
text, n = re.subn(r'(<h3>Continue from today’s study</h3><p>).*?(</p>)', lambda m: m[1] + '19 November: 2 independent hours logged. Chapter 07 recap, essay-mistake repair and cumulative Britain recall through 1979 completed. Next session: brief delayed recall, one independent paragraph, then Chapter 08 Northern Ireland, starting with “A divided society”.' + m[2], text, count=1, flags=re.S)
assert n == 1
text, n = re.subn(r'(<div class="links">)<a href="[^"]+">Review Chapter 04</a>', lambda m: m[1] + '<a href="' + (ROOT / '01 Unit 1 - Britain 1964-90/01 Lessons and Practice/08a READ - Northern Ireland 1964-79.pdf').as_uri() + '">Read Chapter 08</a>', text, count=1)
assert n == 1
home.write_text(text, encoding='utf-8')

report = {'date': '2026-11-19', 'independent_hours_added': 2, 'tutor_hours_added': 0,
          **totals, 'recorded_dates': len(data['sessions']), 'previous_sessions_unchanged': True,
          'previous_html_session_content_unchanged': True, 'next_subject': 'Britain',
          'next_date': '2026-11-20', 'pdf_pending': True}
(WORK / 'verification.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
print(json.dumps(report))

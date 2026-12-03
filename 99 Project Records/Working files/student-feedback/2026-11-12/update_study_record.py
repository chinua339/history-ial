from pathlib import Path
import copy, hashlib, json, re, shutil, sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(__file__).resolve().parents[4]
WORK = Path(__file__).parent
LOG = ROOT / '05 Shared Guides and Study Log/03 Study Session Log'
REC = ROOT / '99 Project Records/Shared Handover'
data = json.loads((LOG / 'sessions.json').read_text(encoding='utf-8'))
previous = copy.deepcopy(data['sessions'])
assert not any(s['date'] == '2026-11-12' for s in previous)
for path in [LOG/'sessions.json', *LOG.glob('History Study Session Log.*'), REC/'HANDOVER.md', REC/'CURRENT-STATUS.md']:
    dest = WORK / 'before-log-update' / path.relative_to(ROOT)
    assert not dest.exists()
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, dest)

today = {
    'id': '2026-11-12-01', 'date': '2026-11-12',
    'subject': 'Russia WHI02/1C and Britain WHI01/1D',
    'mode': 'Independent study and tutor lesson',
    'status': 'Completed study reported and recorded',
    'estimated_hours': 2.5, 'independent_hours': 1, 'tutor_hours': 1.5,
    'duration_basis': 'User explicitly confirmed 1 hour independent and 1.5 hours tutor. No per-subject split, exact clock times or break duration inferred.',
    'exact_start': None, 'exact_finish': None, 'breaks_minutes': None,
    'tutor_scope': 'Russia political theme: Gorbachev in office, his reforms and their consequences, Yeltsin\'s election, competing authority, New Union Treaty, August coup and USSR collapse; Guardian source practice on the significance of Yeltsin\'s election.',
    'core_scope': [
        'Russia overview of the leadership sequence through Gorbachev and Yeltsin; inherited economic and political problems',
        'Perestroika, glasnost and democratisation: intentions, concrete reforms and consequences',
        'USSR versus Russian republican institutions and elections; Yeltsin\'s June 1991 Russian presidency and competing legitimacy',
        'Proposed New Union Treaty, August 1991 coup, Yeltsin\'s resistance and December dissolution of the USSR',
        'Source-value practice: Guardian report on Yeltsin\'s election, provenance and content, international reactions and Gorbachev\'s weakened position',
        'Britain censorship recap: 1959 Obscene Publications Act, 1960 Lady Chatterley/Penguin case, 1968 Theatres Act and broadcasting satire',
        'June 2025 WHI01/1D Q1: one handwritten economics argument on Labour\'s 1970 defeat, followed by feedback and mark-scheme discussion',
        'Oral development of alternative explanations: In Place of Strife, TUC settlement, Fair Deal at Work, Heath\'s preparation, Selsdon Park and Conservative policies'
    ],
    'completed_work': [
        'Tutor lesson followed by extended oral Russia recall and clarification of chronology, reforms, elections and the coup',
        'Draft provenance and content points for the Yeltsin source, with feedback; not a complete independently timed source answer',
        'One handwritten Britain economics argument submitted across two photographs and assessed against the exact June 2025 question, scheme and examiner report',
        'Reviewed the scheme\'s supporting and qualifying arguments and discussed trade-union and Conservative-strength explanations orally'
    ],
    'assessment': 'Britain argument connected economic restrictions and devaluation to broken promises, loss of confidence and electoral dissatisfaction. Repairs distinguished Callaghan at devaluation from Jenkins afterwards, postponement from cancellation of the school-leaving-age rise, and economic success from electoral popularity. Sensible rounding of vote shares to 48% and 43%, a five-percentage-point fall, is acceptable. No whole-essay numerical mark. Russia work is ahead-of-sequence tutor coverage and consolidation, not completion of the intervening independent course chapters.',
    'full_essay_completed': False, 'exam_mark': None, 'independent_paragraphs': 1,
    'source_practice_completed': True,
    'complete_independent_source_answer': False,
    'heath_government_studied': False,
    'planned_next_date': '2026-11-13',
    'carry_forward': [
        'Russia: Chernenko between Andropov and Gorbachev; Yeltsin\'s Russian presidential election was June 1991, distinct from 1989 elections to the USSR Congress',
        'Russia: distinguish party leadership, Union presidency and republican elected authority; reform sought to renew the Soviet system but weakened central control',
        'Russia: public resistance and divisions in the armed forces helped defeat the coup; troops were not literally incapable of firing on civilians',
        'Source value: being contemporary, foreign or a news report does not automatically make an account accurate or unbiased',
        'Britain: Callaghan was Chancellor at devaluation in 1967; Jenkins followed; school-leaving-age increase was postponed; Selsdon conference was January-February 1970'
    ],
    'next': 'Tomorrow, 13 November: begin Britain Chapter 06, Heath in power, from sections 1-2. The assistant supplied an opening explanation, but the user explicitly said this was not studied and is for tomorrow. Russia independent sequence remains Chapter 02 section 1 after Chapter 01 first pass; today\'s late-period tutor work does not advance that sequence.',
    'evidence_entries_added': [],
    'publication_note': 'Study-log JSON, HTML/PDF and shared continuation records updated. Previous records preserved; personal banks and live tutor documents not edited.'
}
data['sessions'].append(today)
total = sum(s['estimated_hours'] for s in data['sessions'])
independent = sum(s.get('independent_hours', s['estimated_hours']) for s in data['sessions'])
tutor = sum(s.get('tutor_hours', 0) for s in data['sessions'])
assert (total, independent, tutor, len(data['sessions'])) == (17.5, 13.5, 4, 6)
assert data['sessions'][:-1] == previous
(LOG/'sessions.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

record = '''On **12 November 2026**, Chinua confirmed **1 hour independent study and 1.5 hours with the tutor: 2.5 hours today**. No per-subject time split, clock times or breaks are inferred. The cumulative record across six dates is **approximately 17.5 hours: 13.5 independent and 4 tutor**.

**Russia tutor lesson and consolidation:** Gorbachev's inherited problems, perestroika, glasnost and democratisation; the leadership sequence; USSR versus republican authority and elections; the significance of Yeltsin's June 1991 election as Russian President; the proposed New Union Treaty, August coup and Soviet collapse. Extended oral recall and targeted clarification followed. The Guardian source practice developed provenance and content points on international reactions to Yeltsin and Gorbachev's weakened position. This was partial source practice with support, not a complete independently timed answer or awarded mark. Late-period tutor coverage does not mean the intervening independent course chapters have been studied.

**Britain independent work:** brief censorship consolidation; one handwritten economics argument for **June 2025 WHI01/1D Q1**, on economic mismanagement and Labour's 1970 defeat, submitted in two photographs. Feedback used the exact official question, mark scheme and substantive examiner report. Follow-up covered economic competence versus electoral popularity, In Place of Strife and the TUC settlement, Fair Deal at Work, Heath's preparation and Selsdon Park. The written argument count increases by one to **four**; no complete written essay or numerical mark was awarded.

**Key repairs:** Callaghan was Chancellor at the 1967 devaluation and Jenkins took over afterwards; the school-leaving-age increase was postponed, not scrapped; rounding Labour's vote share from 48% to 43% is acceptable; Selsdon was January-February 1970. Russia corrections distinguished Chernenko from Gorbachev, the 1989 USSR elections from Yeltsin's June 1991 Russian presidential election, and public/military resistance to the coup from a claim that troops could not fire on civilians. Contemporary provenance does not itself guarantee accuracy or objectivity.

**Heath's government was not studied today.** Although an opening explanation was supplied, Chinua explicitly deferred it. **Tomorrow, 13 November: start Britain Chapter 06, sections 1-2.** Russia independent study remains at the start of Chapter 02 after the Chapter 01 first pass; do not jump that sequence because of today's tutor lesson. Reading, discussion and immediate recall are not mastery claims.

Session `2026-11-12-01` is recorded in the study-log JSON and HTML/PDF. Previous versions are under `99 Project Records/Working files/student-feedback/2026-11-12/before-log-update/`. Personal revision banks and live tutor documents were not changed by this logging task.
'''
status = (REC/'CURRENT-STATUS.md').read_text(encoding='utf-8')
status = status.replace('# Current project status — 11 November 2026', '# Current project status — 12 November 2026', 1)
status, count = re.subn(r'(?<=## Latest study record\n\n).*?(?=\n## Reviews and continuing production)', lambda _:record, status, count=1, flags=re.S)
assert count == 1
(REC/'CURRENT-STATUS.md').write_text(status, encoding='utf-8')
handover = (REC/'HANDOVER.md').read_text(encoding='utf-8')
first, rest = handover.split('\n\n', 1)
first = first.replace('updated 11 November 2026', 'updated 12 November 2026')
(REC/'HANDOVER.md').write_text(first+'\n\n## Study close — 12 November 2026\n\n'+record+'\n'+rest, encoding='utf-8')

html = (LOG/'History Study Session Log.html').read_text(encoding='utf-8')
assert 'id="session-2026-11-12"' not in html
html = html.replace('<strong>~15 h</strong>', '<strong>~17.5 h</strong>', 1)
html = html.replace('<strong>5</strong><span>Dated sessions recorded', '<strong>6</strong><span>Dated sessions recorded', 1)
html = html.replace('<strong>3</strong><span>Independent paragraphs', '<strong>4</strong><span>Independent paragraphs', 1)
chart = '<svg class="chart" viewBox="0 0 650 371" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by date</title><desc id="chart-desc">Six study dates, 7 to 12 November 2026. Total approximately 17.5 hours: 13.5 independent and 4 tutor. On 12 November, 1 independent hour and 1.5 tutor hours.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111">'
for i, session in enumerate(data['sessions']):
    ih = session.get('independent_hours', session['estimated_hours'])
    th = session.get('tutor_hours', 0)
    day = int(session['date'][-2:])
    y = 5+i*47
    chart += f'<text x="0" y="{y+19}" font-size="15">{day} November</text><rect x="160" y="{y}" width="{ih*88:g}" height="27" fill="#ef233c"/>'
    if th: chart += f'<rect x="{160+ih*88:g}" y="{y}" width="{th*88:g}" height="27" fill="#111111"/>'
    label = ('~' if i == 0 else '') + f"{session['estimated_hours']:g} h"
    chart += f'<text x="{172+(ih+th)*88:g}" y="{y+20}" font-size="16">{label}</text>'
chart += '<line x1="160" y1="286" x2="600" y2="286" stroke="#5f574b"/><g font-size="12">'
for n in range(6): chart += f'<text x="{157+88*n}" y="305">{str(n) if n<5 else "5 h"}</text>'
chart += '</g><rect x="0" y="327" width="14" height="14" fill="#ef233c"/><text x="22" y="339" font-size="13">Independent: ~13.5 h</text><rect x="252" y="327" width="14" height="14" fill="#111111"/><text x="274" y="339" font-size="13">Tutor: 4 h</text><text x="0" y="365" font-size="11">User-reported durations. No exact clock times or subject allocation inferred.</text></g></svg>'
html, count = re.subn(r'<svg class="chart".*?</svg>', lambda _:chart, html, count=1, flags=re.S)
assert count == 1
html = html.replace('</style>', '@media print{#session-2026-11-12{break-before:page}} </style>', 1)
addition = '''<section class="topic session-detail" id="session-2026-11-12"><div class="kicker">Session 06 | 12 November 2026</div><h1>Gorbachev and Yeltsin<br>Labour's 1970 defeat</h1><p class="standfirst">1 hour independent study and 1.5 hours with the tutor: 2.5 hours today, confirmed by Chinua.</p><p>Total across six dates: <b>approximately 17.5 hours</b>, comprising 13.5 independent and 4 tutor hours. No time split between subjects, exact clock times or breaks was recorded.</p><h2>Russia: tutor lesson and consolidation</h2><p>Gorbachev's inherited economic and political problems; <b>perestroika, glasnost and democratisation</b>; the succession of Soviet leaders; party leadership, Union government and republican authority.</p><p>Yeltsin's <b>June 1991 election as Russian President</b> and the competing source of authority it created; the proposed New Union Treaty; the <b>August coup</b>, Yeltsin's resistance and the USSR's collapse. Extended oral recall and follow-up explanations connected reforms to their unintended consequences.</p><p>Source practice used a <b>Guardian report on Yeltsin's election</b>. Draft provenance and content points considered international reactions, US relations and Gorbachev's weakened position. Feedback distinguished contemporary reporting from guaranteed accuracy or objectivity. This was partial practice with support, not a complete independently timed source answer.</p><h2>Britain: recall and written application</h2><p>Brief censorship recap: the <b>1959 Obscene Publications Act</b>, the <b>1960 Lady Chatterley/Penguin case</b>, the <b>1968 Theatres Act</b> and television satire.</p><p>One handwritten economics argument for <b>June 2025 WHI01/1D Q1</b>, submitted across two photographs, explained how economic management contributed to Labour's 1970 defeat. Feedback checked the exact official question, mark scheme and examiner report. The independent written-paragraph count is now four; no complete written essay or numerical mark was awarded.</p><p>Follow-up discussion covered <i>In Place of Strife</i>, the TUC settlement, <i>Fair Deal at Work</i>, Heath's preparation, Selsdon Park and Conservative promises on taxes and intervention. The mark scheme's possible arguments were reviewed.</p><h2>What to carry forward</h2><p><b>Britain:</b> Callaghan was Chancellor at devaluation in 1967; Jenkins followed. The school-leaving-age increase was postponed, not cancelled. Rounding Labour's vote from 48% to 43%, a five-percentage-point fall, is acceptable. Selsdon was January-February 1970. Distinguish economically effective policies from electorally popular ones.</p><p><b>Russia:</b> retain Chernenko in the leadership sequence; distinguish the 1989 USSR elections from Yeltsin's June 1991 Russian presidential election. Public resistance and divisions in the armed forces helped defeat the coup; troops were not literally unable to shoot citizens.</p><h2>Tomorrow: Heath, from the beginning</h2><p><b>Heath's government was not studied today.</b> An opening explanation was supplied, but Chinua explicitly deferred it to <b>13 November</b>. Start Chapter 06, sections 1-2: aims and inherited problems.</p><p>Russia's independent sequence remains Chapter 02 section 1 after the Chapter 01 first pass. Today's later-period tutor lesson does not establish completion of intervening chapters or secure mastery. Personal revision banks and live tutor documents were not changed by this log update.</p></section>'''
html = html.replace('</main>', addition+'</main>', 1)
(LOG/'History Study Session Log.html').write_text(html, encoding='utf-8')
(WORK/'session-update.json').write_text(json.dumps({'date':'2026-11-12','hours_today':2.5,'independent_today':1,'tutor_today':1.5,'hours_total':total,'independent_total':independent,'tutor_total':tutor,'sessions':6,'heath_studied':False,'pdf_pending':True},indent=2)+'\n', encoding='utf-8')
print(json.dumps({'hours_today':2.5,'total_hours':total,'sessions':6,'previous_sessions_preserved':True,'heath_studied':False}))

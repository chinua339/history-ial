from pathlib import Path
import json
import shutil

ROOT = Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK = ROOT / '99 Project Records/Working files/student-feedback/2026-11-10'
BACKUP = WORK / 'before-tutor-checkpoint'
BACKUP.mkdir(parents=True, exist_ok=True)
paths = {
    'sessions': ROOT / '05 Shared Guides and Study Log/03 Study Session Log/sessions.json',
    'handover': ROOT / '99 Project Records/Shared Handover/HANDOVER.md',
    'status': ROOT / '99 Project Records/Shared Handover/CURRENT-STATUS.md',
}
for name, path in paths.items():
    target = BACKUP / path.name
    if not target.exists():
        shutil.copy2(path, target)

entry = {
    'id': '2026-11-10-01',
    'date': '2026-11-10',
    'subject': 'Britain WHI01/1D and Russia WHI02/1C',
    'mode': 'Independent study before tutor lesson',
    'status': 'Paused before tutor; continuation intended afterwards',
    'estimated_hours': None,
    'independent_hours': None,
    'tutor_hours': None,
    'planned_hours': 1,
    'duration_basis': 'About an hour was the opening plan, not a confirmed completed duration. Tutor lesson and later study are not yet recorded as completed.',
    'exact_start': None, 'exact_finish': None, 'breaks_minutes': None,
    'core_scope': [
        'Delayed Britain Chapter 04 recall: all six social reforms, Jenkins, pressures, opposition, legal versus social change',
        'Delayed Russia Chapter 01 sections 1-3 and Brest-Litovsk recall, with repairs',
        'Russia Chapter 01 section 4: Civil War opponents, reasons for Red survival, and consequences for centralisation',
        'Clarification of local soviets, Congress of Soviets, Sovnarkom, Bolshevik Party and Constituent Assembly; coalition versus one-party state',
        'Trotsky, former imperial officers, political commissars, mixed motives and coercion'
    ],
    'completed_work': [
        'Independent oral Britain recall with feedback',
        'Independent oral Russia opening recall with feedback',
        'Independent oral Civil War recall with feedback',
        'Specification and supporting topic guide consulted to focus Civil War learning on Communist control and centralisation'
    ],
    'assessment': 'Civil War recall connected territory/resources, War Communism, Trotsky, specialist officers, White divisions and conditional support to Red survival. February/October chronology was corrected independently compared with the previous session. Immediate recall is not a claim of secure mastery; no exam mark.',
    'carry_forward': [
        'Britain: divorce two years with consent/five without; Family Planning Act through local health authorities; statutory abortion grounds and geographical limits',
        'Russia: Socialist Revolutionary, vanguard party, dual power; Peace Decree October 1917 distinct from March 1918 treaty',
        'Civil War: central railway connections enabled movement between fronts; Whites had resources and foreign supplies too',
        'Cheka established December 1917 before main Civil War; intimidation can produce compliance without genuine loyalty',
        'Allied aims changed: restoring the German front applied before November 1918; later intervention also pursued anti-Bolshevik and strategic goals',
        'Do not describe every White officer as seeking military rule, every Menshevik/SR as a White soldier, or all opponents as one coalition',
        'Detailed section 5 terror and section 6 party-state centralisation remain untaught; Politburo was mentioned, not fully assessed'
    ],
    'next': 'After tutor lesson, establish what was actually covered; resume Chapter 01 section 5, Terror and the price of opposition. A suitable 10-mark value question remains intended but was not set or attempted.',
    'full_essay_completed': False, 'exam_mark': None, 'independent_paragraphs': 0,
    'ten_mark_question_attempted': False,
    'tutor_scope': 'Upcoming at the pause; no coverage or duration yet confirmed',
    'evidence_entries_added': [],
    'publication_note': 'Interim checkpoint in sessions.json and handover/status. Study-log HTML/PDF and personal banks are unchanged pending the intended later continuation and confirmed duration.'
}
data = json.loads(paths['sessions'].read_text(encoding='utf-8-sig'))
existing = [i for i, s in enumerate(data['sessions']) if s['id'] == entry['id']]
if existing:
    raise RuntimeError('10 November session already exists; inspect it before updating.')
data['sessions'].append(entry)
paths['sessions'].write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
(WORK / 'before-tutor-checkpoint.json').write_text(json.dumps(entry, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

note = '''## Before-tutor study checkpoint — 10 November 2026

Chinua paused independent study before his tutor lesson and intends to continue afterwards. **About one hour was planned, but actual completed duration is unconfirmed.** Do not add one hour to the previous total merely from that plan. No tutor time or coverage for today is yet confirmed. Confirmed duration remains approximately 10.5 hours through 9 November; today's study is additional but unquantified.

**Britain:** delayed Chapter 04 blurt recalled all six reforms and explained Jenkins, campaigners, opposition and legal versus social change. Feedback repaired divorce rules (two years with consent/five without), Family Planning Act/local-authority provision, abortion grounds and scope. Smaller corrections covered 21 or over/England and Wales, murder-only abolition, 1960 Penguin acquittal, ITV ending the BBC television monopoly in 1955, and the chapter's abortion-death figure referring to 1966. No new independent writing.

**Russia:** delayed recall now distinguished February from October and government coalition from party membership. Repairs addressed Socialist Revolutionary terminology, vanguard party, dual power and the Peace Decree/treaty distinction. Follow-up explained Congress/Sovnarkom/party/Assembly, the Left SR coalition ending in March 1918, and a one-party government versus a developing one-party state. Cheka establishment in December 1917 was introduced.

**Chapter 01 section 4 was studied and recalled:** Reds/Whites and other opponents; central territory and resources; War Communism; Trotsky's organisation and former imperial officers; political commissars; conditional support; White divisions and foreign intervention; main White defeats by end 1920 with later fighting; lasting centralisation. Final recall made the main causal connections. Priority repairs: railway links/moving forces and the Whites still possessing resources; Cheka repression secured compliance rather than necessarily loyalty, and its establishment preceded the main war; Allied motives changed after the November 1918 end of the world war. Do not generalise that every White officer wanted military rule or every socialist opponent fought with the Whites.

**Next:** first establish actual tutor coverage, then resume **Chapter 01 section 5, “Terror and the price of opposition.”** The full terror and party-state centralisation sections have not been studied; mentioning the Politburo does not establish completion. The intended suitable **10-mark value question was neither set nor attempted**. No new paragraph, complete essay, examination mark or mastery claim.

**Casualty figures:** not a new memorisation requirement for this section. Prioritise specific institutions, actions, dates and mechanisms; do not conflate fighting deaths, famine/disease and terror victims or use an unsupported single Red Terror total.

Interim record is in `05 Shared Guides and Study Log/03 Study Session Log/sessions.json` (id `2026-11-10-01`) and `99 Project Records/Working files/student-feedback/2026-11-10/before-tutor-checkpoint.json`. Amend that session after the intended continuation rather than duplicating it. Study-log HTML/PDF and personal banks remain unchanged at this interim pause; consolidate them after actual coverage/time is confirmed. Russia bank remains 20 entries and Britain 60; later additions are pending. Tutor documents were read where relevant but not edited.

'''
handover = paths['handover'].read_text(encoding='utf-8-sig')
first, rest = handover.split('\n', 1)
first = first.replace('updated 9 November 2026', 'updated 10 November 2026')
paths['handover'].write_text(first + '\n\n' + note + rest.lstrip('\n'), encoding='utf-8')
status = paths['status'].read_text(encoding='utf-8-sig')
status = status.replace('# Current project status — 9 November 2026', '# Current project status — 10 November 2026', 1)
start = status.index('## Latest study record')
end = status.index('## Reviews and continuing production', start)
status = status[:start] + '## Latest study record\n\n' + note.split('\n', 1)[1].lstrip('\n') + status[end:]
paths['status'].write_text(status, encoding='utf-8')

assert len(data['sessions']) == 4
assert sum(s.get('estimated_hours') or 0 for s in data['sessions']) == 10.5
assert all(p.exists() for p in paths.values())
print(json.dumps({'saved': entry['id'], 'actual_hours': None, 'confirmed_prior_hours': 10.5, 'next': 'Russia Chapter 01 section 5; 10-mark question not attempted', 'backup': str(BACKUP)}))

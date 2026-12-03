import copy
import json
import shutil
from pathlib import Path

root = Path.cwd()
work = root / '99 Project Records/Working files/student-feedback/2026-11-16'
logdir = root / '05 Shared Guides and Study Log/03 Study Session Log'
backup = work / 'before-dates-result'
backup.mkdir(exist_ok=True)
for name in ['sessions.json', 'History Study Session Log.html', 'History Study Session Log.pdf', 'History Study Session Log.build.json']:
    target = backup / name
    assert not target.exists(), target
    shutil.copy2(logdir / name, target)

path = logdir / 'sessions.json'
data = json.loads(path.read_text(encoding='utf-8'))
old = copy.deepcopy(data)
session = next(s for s in data['sessions'] if s['id'] == '2026-11-16-01')
session['status'] = 'Finished for the day; closing dates check completed'
session['closing_dates_check'] = {
    'status': 'completed',
    'result': 'All five requested year answers correct. Months were optional and were not supplied. Immediate recall only; no claim of delayed retention or wider mastery.',
    'answers': {
        'Stalin death': 1953,
        'Beria arrest': 1953,
        'Beria execution': 1953,
        'Khrushchev becomes First Secretary': 1953,
        'KGB established': 1954,
        'Secret Speech': 1956
    },
    'terminology_repair': 'Socialist legality, not socialist legitimacy: more predictable legal procedures and limits on arbitrary police power.'
}
session['next'] = session['next'].replace('After the requested brief dates check, stop for the day.', 'Finished for the day; no further study tonight.')
session['carry_forward'].append('Use the term socialist legality: more predictable legal procedures and limits on arbitrary police power.')
assert data['sessions'][:-1] == old['sessions'][:-1]
assert session['estimated_hours'] == 2.5
assert sum(s['estimated_hours'] for s in data['sessions']) == 26.5
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

path = logdir / 'History Study Session Log.html'
html = path.read_text(encoding='utf-8')
before = '<p>Chinua requested <b>a brief closing dates check, then an end to study</b>. That check is requested but not yet answered in this record; no result is claimed.</p>'
after = '<p><b>Closing dates check completed:</b> all five requested year answers were correct: Stalin\'s death 1953; Beria\'s arrest and execution 1953; Khrushchev becoming First Secretary 1953; the KGB 1954; and the Secret Speech 1956. Months were optional and not supplied. This was immediate recall, not evidence of delayed retention.</p><p>The term was corrected to <b>socialist legality</b>: more predictable legal procedures and limits on arbitrary police power. <b>Study is finished for today.</b> No additional time is added.</p>'
assert html.count(before) == 1
path.write_text(html.replace(before, after), encoding='utf-8')

for filename in ['session-update.json', 'verification.json']:
    path = work / filename
    item = json.loads(path.read_text(encoding='utf-8'))
    item['closing_dates_check'] = 'completed; all five requested year answers correct; socialist legality terminology repaired'
    if filename == 'session-update.json':
        item['pdf_pending'] = True
    path.write_text(json.dumps(item, indent=2) + '\n', encoding='utf-8')

print('Closing result saved; all prior sessions and hours unchanged.')

import copy
import json
import shutil
from pathlib import Path

root = Path.cwd()
work = root / '99 Project Records/Working files/student-feedback/2026-11-16'
logdir = root / '05 Shared Guides and Study Log/03 Study Session Log'
backup = work / 'before-tomorrow-plan'
backup.mkdir(exist_ok=True)
for name in ['sessions.json', 'History Study Session Log.html', 'History Study Session Log.pdf', 'History Study Session Log.build.json']:
    assert not (backup / name).exists()
    shutil.copy2(logdir / name, backup / name)

path = logdir / 'sessions.json'
data = json.loads(path.read_text(encoding='utf-8'))
old = copy.deepcopy(data)
s = data['sessions'][-1]
assert s['id'] == '2026-11-16-01'
s['next'] = 'Finished for tonight. Tuesday 17 November: a brief Russia block (suggested 20-25 minutes), then most time on Britain (suggested 60-90 minutes). Start with delayed recall of the 1953-56 leadership sequence and actual repairs, then continue Chapter 03 section 4 on the Secret Speech. After a short break, use targeted Wilson/Heath recall, then start Britain Chapter 07 sections 1-3 on governing in 1974, Wilson and the Social Contract. Read, cover and recall manageable sections; finish with a short comparison paragraph if the relevant material is covered. These are flexible planned blocks, not confirmed availability or completed hours.'
s['next_session_plan'] = {
    'date': '2026-11-17',
    'basis': 'User requested brief Russia work followed by more Britain work.',
    'russia': '20-25 minutes suggested: 5 minutes delayed recall; continue Chapter 03 section 4 and briefly explain the motives, changes and limits of de-Stalinisation.',
    'break': '5-10 minutes suggested.',
    'britain': '60-90 minutes suggested: 10-15 minutes targeted Wilson/Heath recall; begin Chapter 07 sections 1-3 in manageable reading/recall sections; a short Heath versus Social Contract comparison paragraph if covered.',
    'pacing': 'Prioritise Britain for any additional time. Do not rush to finish all three sections or repeat the entire 1964-74 course.',
    'hours_logged': 0,
    'clock_start': None
}
assert old['sessions'][:-1] == data['sessions'][:-1]
assert sum(x['estimated_hours'] for x in data['sessions']) == 26.5
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

path = logdir / 'History Study Session Log.html'
html = path.read_text(encoding='utf-8')
before = '<p>Next time: brief delayed recall of the final repairs, then continue <b>Chapter 03 section 4</b>, covering the Secret Speech\'s limits, motives and practical de-Stalinisation. Do not restart Lenin or Stalin\'s rule from the beginning. The October 2019 Q1(a) paragraph repair remains deferred and unfinished.</p>'
after = '<p><b>Plan for Tuesday 17 November:</b> brief Russia first (suggested 20-25 minutes): delayed recall, then continue Chapter 03 section 4 on the Secret Speech. After a short break, give most time to <b>Britain</b> (suggested 60-90 minutes): targeted Wilson/Heath recall, then begin Chapter 07 sections 1-3 on Labour in 1974 and the Social Contract. Use reading, covered recall and targeted repair; finish with a short comparison paragraph if the relevant material is covered.</p><p>These are flexible planned blocks, not completed hours. Do not restart the earlier course or rush to finish every section. The October 2019 Q1(a) paragraph repair remains deferred.</p>'
assert html.count(before) == 1
path.write_text(html.replace(before, after), encoding='utf-8')
print('17 November plan saved; actual study totals unchanged.')

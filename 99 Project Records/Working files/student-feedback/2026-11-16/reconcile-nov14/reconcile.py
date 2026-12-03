from pathlib import Path
import json,copy,re,shutil
r=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
l=r/'05 Shared Guides and Study Log/03 Study Session Log'
w=Path(__file__).parent
for name in ['sessions.json','History Study Session Log.html','History Study Session Log.pdf','History Study Session Log.build.json']:
    assert not (w/name).exists()
    shutil.copy2(l/name,w/name)
p=l/'sessions.json'; d=json.loads(p.read_text(encoding='utf-8')); old=copy.deepcopy(d['sessions'])
assert not any(s['date']=='2026-11-14' for s in old)
s={'id':'2026-11-14-01','date':'2026-11-14','subject':'History IAL; topic not reported','mode':'Independent study','status':'Retrospective user-confirmed duration','estimated_hours':20/60,'independent_hours':20/60,'tutor_hours':0,'duration_minutes':20,'duration_basis':'Chinua reported 20 minutes independent History and no tutor for Saturday 14 November, then confirmed the summary on 15 November. Added during requested reconciliation; no subject split, topic, clock times or output inferred.','exact_start':None,'exact_finish':None,'breaks_minutes':None,'core_scope':[],'completed_work':[],'source_message_id':'Sentinel_a73c0678fcdc8191bc6e3d3f4534733d','confirmation_message_id':'Sentinel_08b3c6cc8c9c8191b7ff4dddfaf734c7'}
d['sessions'].append(s);d['sessions'].sort(key=lambda s:s['date'])
assert [s for s in d['sessions'] if s['date']!='2026-11-14']==old
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=l/'History Study Session Log.html'; h=p.read_text(encoding='utf-8')
h=h.replace('<strong>~26.5 h</strong>','<strong>~26 h 50 min</strong>',1).replace('<strong>9</strong><span>Dated sessions recorded','<strong>10</strong><span>Dated sessions recorded',1)
chart='<svg class="chart" viewBox="0 0 650 453" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by date</title><desc id="chart-desc">Ten recorded dates, 7 to 16 November 2026. Total approximately 26 hours 50 minutes: 21 hours 50 minutes independent and 5 tutor hours. Includes confirmed 20 minutes independent History on 14 November. The existing 10 November duration is unchanged pending reconciliation.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111">'
for i,s in enumerate(d['sessions']):
    a=s.get('independent_hours',s['estimated_hours']); b=s.get('tutor_hours',0); y=5+i*35
    chart+=f'<text x="0" y="{y+18}" font-size="14">{int(s["date"][-2:])} November</text><rect x="160" y="{y}" width="{a*88:g}" height="24" fill="#ef233c"/>'
    if b: chart+=f'<rect x="{160+a*88:g}" y="{y}" width="{b*88:g}" height="24" fill="#111111"/>'
    label='20 min' if s['date']=='2026-11-14' else f'{s["estimated_hours"]:g} h'
    chart+=f'<text x="{172+(a+b)*88:g}" y="{y+18}" font-size="15">{label}</text>'
chart+='<line x1="160" y1="368" x2="600" y2="368" stroke="#5f574b"/>'
for n in range(6):chart+=f'<text x="{157+88*n}" y="387" font-size="12">{n if n<5 else "5 h"}</text>'
chart+='<rect x="0" y="409" width="14" height="14" fill="#ef233c"/><text x="22" y="421" font-size="13">Independent: ~21 h 50 min</text><rect x="300" y="409" width="14" height="14" fill="#111111"/><text x="322" y="421" font-size="13">Tutor: 5 h</text><text x="0" y="447" font-size="11">User-reported durations; no activity split or extra time inferred.</text></g></svg>'
h,n=re.subn(r'<svg class="chart".*?</svg>',lambda m:chart,h,count=1,flags=re.S);assert n==1
marker='<section class="topic session-detail" id="session-2026-11-15">'
if marker not in h:
    m=re.search(r'<section[^>]*id="session-2026-11-15"[^>]*>',h); assert m; marker=m.group()
section='<section class="topic session-detail" id="session-2026-11-14"><h2>14 November 2026 | Independent History</h2><p><b>20 minutes independent study; no tuition.</b> Retrospectively reported by Chinua on 15 November and explicitly confirmed. Topic and completed output were not supplied, so none is inferred.</p></section>'
h=h.replace(marker,section+marker,1)
p.write_text(h,encoding='utf-8')
print('Added November 14 only. All prior JSON entries preserved exactly. Total: 26h50m.')

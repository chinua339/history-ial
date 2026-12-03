from pathlib import Path
import copy, json, shutil

ROOT=Path(__file__).resolve().parents[4]
WORK=Path(__file__).parent
LOG=ROOT/'05 Shared Guides and Study Log/03 Study Session Log'
SHARED=ROOT/'99 Project Records/Shared Handover'
for p in [LOG/'sessions.json',*LOG.glob('History Study Session Log.*'),SHARED/'CURRENT-STATUS.md',SHARED/'HANDOVER.md',ROOT/'00 START HERE.html']:
    dst=WORK/'before-closing-recall'/p.relative_to(ROOT)
    assert not dst.exists(),dst
    dst.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(p,dst)

p=LOG/'sessions.json'; data=json.loads(p.read_text(encoding='utf-8')); old=copy.deepcopy(data)
s=next(s for s in data['sessions'] if s['id']=='2026-11-17-01')
s['status']='Finished for the day; requested closing recall and education recap completed'
s['closing_recall']={
    'status':'completed',
    'result':'Correctly recalled the 1921 factions ban, troikas as three-person sentencing bodies imposing execution or labour-camp imprisonment, patronage creating loyalty, Malenkov losing the premiership while staying in the Presidium, and the Secret Speech targeting Stalin while leaving Lenin and Communist Party rule unchallenged. No numerical mastery score.',
    'declined_detail':'Chinua chose not to recall Bulganin as Malenkov successor and prioritised the institutional change. This name is useful precision, not compulsory in every account of Malenkov demotion.',
    'repair':'The Presidium was the name given to the Politburo in 1952, the small senior Party leadership body, not a new name for the whole Bolshevik Party.',
    'education_consolidation':'A short recap of early experiments/literacy, Stalinist expansion/control, Khrushchev reforms and later inequality was supplied. No separate independent education-recall result inferred.'
}
s['assessment']='Recall and discussion with targeted repairs. Police-control and Secret Speech limits correctly explained back. Closing check recovered the central ideas; one institutional naming repair distinguishes the Presidium/Politburo from the whole Party. No full-chapter completion, essay mark or claim of secure delayed retention.'
s['carry_forward']=[x for x in s['carry_forward'] if not x.startswith('Secret Speech limits:')]
s['carry_forward'].append('Presidium was the 1952 name for the Politburo, not the whole Party. Secret Speech distinction was correctly recalled at closeout; no further repetition tonight.')
s['next']=s['next'].replace('Finish only the requested short closing recall/consolidation, then stop.','Finished for today; no further study tonight.')
assert [x for x in data['sessions'] if x['id']!='2026-11-17-01']==[x for x in old['sessions'] if x['id']!='2026-11-17-01']
assert s['estimated_hours']==2
p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

p=LOG/'History Study Session Log.html'; h=p.read_text(encoding='utf-8')
before='<p>Main study is finished. Only the requested brief prior-Russia rapid-fire check and education consolidation remain; <b>answers are pending</b>. No additional time is added for this closeout.</p>'
after='<p><b>Closing recall and education recap completed.</b> Correct: the 1921 factions ban, troika punishments, patronage, Malenkov\'s demotion and the Secret Speech\'s limits. Bulganin\'s name was declined as lower priority. <b>One repair:</b> Presidium was the new name for the Politburo in 1952, not the whole Party. <b>Finished for today;</b> no extra time added.</p>'
assert h.count(before)==1; p.write_text(h.replace(before,after),encoding='utf-8')

repair='**Closing check completed:** correctly recalled the 1921 factions ban, troika punishments, patronage creating loyalty, Malenkov remaining in the Presidium after demotion, and the Secret Speech attacking Stalin while protecting Lenin and Party rule. Chinua declined Bulganin\'s name as lower priority; do not treat it as a compulsory detail in every account. **One worthwhile repair:** Presidium was the name given to the Politburo in 1952, not the whole Party. The education recap was supplied, not independently tested. No extra time or mastery score. Study is finished; no further work tonight.\n\n'
for name in ['CURRENT-STATUS.md','HANDOVER.md']:
    p=SHARED/name; t=p.read_text(encoding='utf-8')
    t=t.replace('17 November main study closed; brief recall pending','17 November finished; closing recall completed',1)
    t=t.replace('Main study on 17 November is finished; only the requested brief closing check is pending.','Study on 17 November is finished, including the requested closing check.',1)
    t=t.replace("**Main study finished at Chinua's request. Only a brief prior-Russia rapid-fire check and education consolidation are requested before stopping; answers are pending. Do not restart the planned evening work.**","**Study finished at Chinua's request, including the closing recall and education recap. Do not restart the planned evening work or assign more study tonight.**",1)
    t=t.replace('Independent explanation-back of that last motive remains unconfirmed.','The closing answer correctly distinguished attacks on Stalin from any challenge to Lenin or Communist Party rule.',1)
    t=t.replace('**Tutor topic and chat support: education.**',repair+'**Tutor topic and chat support: education.**',1)
    t=t.replace('After the requested closing check, stop; a future session can prioritise Britain and resume Russia from the actual stopping point.','Study has stopped; a future session can prioritise Britain and resume Russia from the actual stopping point.',1)
    p.write_text(t,encoding='utf-8')
p=ROOT/'00 START HERE.html'; t=p.read_text(encoding='utf-8'); assert 'Main study finished; brief closing recall pending.' in t
p.write_text(t.replace('Main study finished; brief closing recall pending.','Finished for today; closing recall and education recap completed.',1),encoding='utf-8')
p=WORK/'session-update.json'; x=json.loads(p.read_text(encoding='utf-8')); x.update(closing_recall='completed; central recall sound; Presidium/Politburo naming repaired',pdf_pending=True); p.write_text(json.dumps(x,indent=2)+'\n',encoding='utf-8')
print('Closing recall saved. Hours and earlier sessions unchanged.')

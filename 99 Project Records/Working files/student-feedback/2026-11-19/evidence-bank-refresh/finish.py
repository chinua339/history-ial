from pathlib import Path
import json,shutil,re
WORK=Path(__file__).parent;ROOT=Path.cwd();SHARED=ROOT/'99 Project Records/Shared Handover'
v=json.loads((WORK/'verification.json').read_text(encoding='utf-8'))
v['Britain-bank']['visual_review']='All changed pages 1,2,21,32–35 inspected; no clipping or overlap. Other body pages pixel-identical to preserved baseline.'
v['Britain-recall']['visual_review']='All final eight pages checked. Removed forced names-section break to repair a sparse spill; final pages7–8 inspected again. Mobile presentation checked.'
v['Russia-bank']['visual_review']='Reviewer checked pages1,8–19; final corrected cover date checked by producer. Other body pages pixel-identical. No clipping or overlap.'
v['Russia-recall']['visual_review']='Reviewer checked all eight pages and mobile screenshot; no clipping, overlap or orphaned headings.'
(WORK/'verification.json').write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
m=json.loads((WORK/'update-manifest.json').read_text(encoding='utf-8'))
for nation in ['Britain','Russia']:
    m[nation]['pdf_pending']=False
    m[nation]['bank_pdf_pages']=v[nation+'-bank']['pages']
    m[nation]['recall_pdf_pages']=v[nation+'-recall']['pages']
(WORK/'update-manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
note='''## Evidence-bank refresh — 19 November 2026

At Chinua’s request, reviewed the study chats and updated both personal evidence banks with selected key events, year-level dates, names and usable facts. **Britain: 115 detailed entries; Russia: 55. Each has a separate “Recall first” companion with 39 selected prompts, short answers and significance, plus key-name guides (Britain sixteen groups; Russia thirteen).** Browser versions reveal answers on tapping; both printable recall companions have eight pages. The detailed PDFs are 35 Britain pages and 19 Russia pages. Root and unit START HERE pages link them.

Britain extends the existing coverage through Chapter 07 section 6, with missing censorship/Whitehouse/TW3/milk examples and TSR-2’s year clarified. Russia now includes the studied Lenin/Stalin and early Khrushchev material; tutor-discussed education and the Gorbachev/Yeltsin overview are explicitly labelled separately. These resources record material used, not proof of secure recall or completed later chapters. Years are the default for recall; retain months where needed to distinguish the two 1974 elections or conventional 1917 revolution names.

Files remain in each unit’s `02 Revision Banks/01 My [Britain/Russia] Revision Bank/`. The companions are `Britain - Recall first.html/.pdf` and `Russia - Recall first.html/.pdf`; recall selections are also stored in `recall.json`. Previous versions and specific chat/source/visual review boundaries are preserved under `99 Project Records/Working files/student-feedback/2026-11-19/evidence-bank-refresh/`. No whole-course bank, main lesson, original source or live tutor Doc was edited. Rechecked the output PDFs and browser controls.

**Study hours and stopping points are unchanged:** 30 hours 50 minutes over twelve recorded dates; Britain next is Chapter 07 section 7, the Lib–Lab Pact and recovery; Russia Chapter 03 section 4 remains unfinished. No new study session, mastery score or quiz score is inferred from this update. The 18 November closeout below remains the actual last study record; its bank counts are now historical.

'''
for filename in ['CURRENT-STATUS.md','HANDOVER.md']:
    path=SHARED/filename;dst=WORK/'before'/path.relative_to(ROOT);dst.parent.mkdir(parents=True,exist_ok=True)
    assert not dst.exists();shutil.copy2(path,dst)
    old=path.read_text(encoding='utf-8')
    if filename=='CURRENT-STATUS.md':
        old=re.sub(r'^# .*\n\n','',old,count=1)
        updated='# Current project status — banks refreshed 19 November; Britain Chapter 07 section 7 next\n\n'+note+old
    else:
        old=re.sub(r'^> Current continuation authority:.*\n\n','',old,count=1)
        updated='> Current continuation authority: [CURRENT-STATUS.md](CURRENT-STATUS.md). Banks refreshed on 19 November; last study closed on 18 November. Britain Chapter 07 section 7 is next.\n\n'+note+old
    path.write_text(updated,encoding='utf-8')
print('Banks, recall companions, navigation and continuation records saved; study time unchanged.')

from pathlib import Path
from html import escape
from collections import OrderedDict
import json,re,shutil,hashlib
from content import *

ROOT=Path.cwd(); WORK=Path(__file__).parent
FOLDERS={
 'Britain':ROOT/'01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank',
 'Russia':ROOT/'02 Unit 2 - Russia 1917-91/02 Revision Banks/01 My Russia Revision Bank'}
TITLES={'censorship-recall':'Censorship: the examples we used','heath-social':'Heath: a social-policy example',
 'lenin-control':'Lenin: survival and centralisation','stalin':'Stalin: institutions, terror and control',
 'khrushchev':'After Stalin: early Khrushchev','education':'Education: material discussed with the tutor',
 'overview':'Later politics: overview already discussed'}
SOURCES={
 'lenin-control':'Current Chapter 01, sections 4–8; Pearson Communist States, printed pp.12–20.',
 'stalin':'Current Chapter 02 and its corrections/source notes; Pearson Communist States, printed pp.20–31 and 70–73.',
 'khrushchev':'Current Chapter 03, sections 1–3 and opening Secret Speech discussion; Pearson Communist States, printed pp.31–35.',
 'education':'Pearson Communist States, printed pp.105–111; actual 17 November education discussion.',
 'overview':'12 November political-overview discussion; current Chapter 04 and its corrected source notes. Overview, not completed independent chapter study.',
 'censorship-recall':'Current Britain Chapter 04; Clayton printed pp.30, 57 and 79; 11–12 November censorship discussion.',
 'heath-social':'Current Britain Chapter 06; Stewart printed p.127; Hansard 14 June and 18 November 1971.'}

def backup(src):
    dst=WORK/'before'/src.relative_to(ROOT)
    if dst.exists(): return
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)

report={}
for nation,folder in FOLDERS.items():
    name=f'My {nation} Revision Bank'
    for src in [folder/'entries.json',*folder.glob(name+'.*')]: backup(src)
    baseline=WORK/'before'/folder.relative_to(ROOT)
    data=json.loads((baseline/'entries.json').read_text(encoding='utf-8'))
    old_count=len(data['entries']); assert old_count==(111 if nation=='Britain' else 20)
    html=(baseline/(name+'.html')).read_text(encoding='utf-8')
    if nation=='Britain':
        e=data['entries'][70]; previous=e['evidence']
        e['date']='1965; 1968'
        e['evidence']=e['evidence'].replace('The TSR-2 project was cancelled,','The TSR-2 project was cancelled in 1965,')
        html=html.replace(escape(previous),escape(e['evidence']),1)
        # The old date is unique to this article; edit only within B71.
        html,n=re.subn(r'(<article class="bank-entry" id="B71"><div class="entry-date">).*?(</div>)',lambda m:m[1]+'1965; 1968'+m[2],html,count=1);assert n==1
    else:
        e=data['entries'][19]; previous=e['limit']
        e['limit']='This describes the position in early 1918. Later entries now cover the Civil War, terror and centralisation; limited national backing did not disappear at the moment of takeover.'
        html=html.replace(escape(previous),escape(e['limit']),1)
        # Stable anchors let the new recall prompts link straight to their evidence.
        html=re.sub(r'<article class="bank-entry">(.*?<h3>(R\d+) \|)',lambda m:f'<article class="bank-entry" id="{m[2]}">'+m[1],html,flags=re.S)
    new=[]
    for group,date,title,evidence,use,limit in (BRITAIN_NEW if nation=='Britain' else RUSSIA_NEW):
        eid=('B' if nation=='Britain' else 'R')+str(old_count+len(new)+1)
        new.append(dict(id=eid,session='2026-11-19',discussion_basis='Previously studied/discussed; selected from reviewed chats, not new learner work',section=group,date=date,title=title,evidence=evidence,use=use,limit=limit,source=SOURCES[group]))
    data['entries'].extend(new);data['updated']='2026-11-19'
    data['scope']=('Chapters 01–06 and Chapter 07 sections 1–6, including Social Contract discussion through 1978.' if nation=='Britain' else 'First-pass Chapters 01–02; early Chapter 03 and Secret Speech discussion; separately labelled tutor-discussed education and later-politics overview.')
    if 'coverage' in data:data['coverage']=data['scope']
    data['update_note']='Chat-based selective update. The Recall first companion prioritises years, names, events and significance. Inclusion is not a mastery claim; no study hours added.'
    recall=BRITAIN_RECALL if nation=='Britain' else RUSSIA_RECALL
    people=BRITAIN_PEOPLE if nation=='Britain' else RUSSIA_PEOPLE
    recdata={'updated':'2026-11-19','scope':data['scope'],'method':'Recall the year and fact, then explain why it matters. Use expanded evidence for further detail. Months retained only where the sequence needs them.',
             'prompts':[dict(id=f'{nation[0]}Q{i+1:02}',question=q,answer=a,significance=s,evidence_ids=ids.split()) for i,(q,a,s,ids) in enumerate(recall)],
             'people':[dict(name=n,role=r) for n,r in people]}
    valid={x['id'] for x in data['entries']}
    assert all(e in valid for p in recdata['prompts'] for e in p['evidence_ids'])
    (folder/'entries.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (folder/'recall.json').write_text(json.dumps(recdata,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    html=re.sub(r'Updated \d+ November 2026','Updated 19 November 2026',html,count=1,flags=re.I)
    if nation=='Russia': html=html.replace('Russia 1917-91 | My revision | 9 November 2026','Russia 1917-91 | My revision | 19 November 2026',1)
    summary=f'<div class="summary"><p><b>{len(data["entries"])} cumulative entries.</b> {escape(data["scope"])}</p><p><b>Start with the key recall selection:</b> <a href="{nation}%20-%20Recall%20first.html">tap to reveal the answers</a> · <a href="{nation}%20-%20Recall%20first.pdf">printable recall pages</a>. Learn the years, names and facts first, then explain their significance.</p></div>'
    html,n=re.subn(r'<div class="summary">.*?</div>',lambda _:summary,html,count=1,flags=re.S);assert n==1
    groups=OrderedDict()
    for e in new:groups.setdefault(e['section'],[]).append(e)
    addition=''
    for group,entries in groups.items():
        note=('Previously discussed with the tutor; does not complete the corresponding course chapter.' if group in ['education','overview'] else 'Selected from our study and corrected discussion.')
        addition+=f'<section class="topic" id="{group}"><div class="topic-opening"><h2>{TITLES[group]}</h2><p class="small">{note}</p></div>'
        for e in entries:
            addition+=f'<article class="bank-entry" id="{e["id"]}"><div class="entry-date">{escape(e["date"])}</div><h3>{e["id"]} | {escape(e["title"])}</h3><p><b>Evidence.</b> {escape(e["evidence"])}</p><p><b>Use.</b> {escape(e["use"])}</p><p><b>Limit.</b> {escape(e["limit"])}</p></article>'
        addition+='</section>'
    marker=html.rfind('<section');assert marker>0
    html=html[:marker]+addition+html[marker:]
    links=' · '.join(f'<a href="#{g}">{TITLES[g]}</a>' for g in groups)
    html,n=re.subn(r'(<p class="topic-list">.*?)(</p>)',lambda m:m[1]+' · '+links+m[2],html,count=1,flags=re.S)
    if n==0: html=html.replace(summary,summary+f'<p class="topic-list">{links}</p>',1)
    if nation=='Russia':
        html=re.sub(r'<p><b>Next:</b>.*?</p>','<p><b>Next independent teaching:</b> Chapter 03 section 4, practical de-Stalinisation and the wider thaw. The education and Gorbachev/Yeltsin sections above preserve tutor discussion without implying completion or mastery of those chapters.</p>',html,count=1,flags=re.S)
    extra='<p>19 November update: selected from actual study-chat messages and corrected against the current course and supplied textbooks. The earlier source notes describe the original opening entries; the new groups extend the bank.</p><ul>'
    extra+=''.join(f'<li>{escape(SOURCES[g])}</li>' for g in groups)
    if nation=='Britain':
        extra+='<li><a href="https://www.ravensbourne.ac.uk/bbc-motion-graphics-archive/was-week-was-1962">BBC archive: TW3 and David Frost</a>.</li><li><a href="https://api.parliament.uk/historic-hansard/commons/1971/jun/14/education-milk-bill">Hansard: Education (Milk) Bill, 1971</a>.</li>'
    extra+='</ul>'
    html=html.replace('</main>',extra+'</main>',1)
    (folder/(name+'.html')).write_text(html,encoding='utf-8')

    # A short companion, not a replacement for the explanatory bank.
    colour='#fff8ea' if nation=='Britain' else '#fbf3e4'; red='#ef233c' if nation=='Britain' else '#d62828'
    css='''
    :root{--page:PAGE;--red:RED}body{background:var(--page)}.page{padding:0 22mm}.recall-intro{font-size:12pt;line-height:1.4}.recall-intro h1{font-size:28pt;margin:2mm 0 5mm}.recall-intro .kicker{color:var(--red)}
    .recall-item{break-inside:avoid;border-top:1px solid var(--rule);padding:2.6mm 0 2.3mm;font-size:11.6pt;line-height:1.35}.recall-item summary{font-family:InterW,sans-serif;font-weight:700;line-height:1.35;cursor:pointer}.recall-item p{margin:1.6mm 0 0}.recall-item .why{font-size:10.6pt}.refs{font-family:InterW,sans-serif;font-size:8.8pt;color:var(--soft)}.topic-heading{font-size:16pt;margin:7mm 0 3mm;break-after:avoid}.person{break-inside:avoid;border-top:1px solid var(--rule);padding:2.5mm 0;font-size:11.5pt;line-height:1.4}.person b{font-family:InterW,sans-serif}.person p{margin:1mm 0}.small-note{font-size:10.5pt}.controls{display:flex;gap:12px;margin:20px 0;flex-wrap:wrap}.controls button{font:600 16px InterW,sans-serif;min-height:48px;padding:10px 18px;background:var(--page);border:2px solid var(--red);color:var(--ink);cursor:pointer}.scope-note{border-left:3px solid var(--red);padding-left:4mm;margin:3mm 0 5mm}.no-print{display:block}
    @media print{.controls,.no-print{display:none!important}.recall-item summary{list-style:none}.recall-item summary::-webkit-details-marker{display:none}.people{break-before:page}a{color:var(--ink);text-decoration:none}}
    @media screen{.page{max-width:900px;padding:32px}.recall-intro{font-size:19px}.recall-intro h1{font-size:38px}.recall-item{font-size:18px;padding:18px 0}.recall-item summary{min-height:48px;padding:10px 4px}.recall-item p{margin-top:12px}.recall-item .why{font-size:17px}.refs{font-size:14px}.person{font-size:18px;padding:14px 0}.small-note{font-size:16px}.topic-heading{font-size:25px}}
    @media screen and (max-width:600px){.page{padding:24px 18px}.recall-intro h1{font-size:32px}.controls button{flex:1}}
    '''.replace('PAGE',colour).replace('RED',red)
    if nation=='Britain': css=css.replace('.people{break-before:page}','')
    core=f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{nation} — Recall first</title><link rel="stylesheet" href="assets/history.css"><style>{css}</style></head><body><main class="page"><header class="recall-intro"><p class="kicker">My {nation} evidence bank · 19 November 2026</p><h1>Recall first</h1><p><b>Years · key people · events · facts that explain something.</b></p><p>Answer aloud before revealing each answer. Recall the year and fact, then add one sentence on why it matters. A short accurate answer is enough; you do not need to memorise this wording.</p><p class="small-note">Years are the default. Keep month labels where they distinguish events, such as the February and October revolutions or the two 1974 elections. The detailed bank retains extra precision for reference.</p><p class="scope-note small-note">{escape(data["scope"])} '+('The later politics and education groups preserve tutor discussion; they are not claims that those full chapters are completed.' if nation=='Russia' else 'The remaining Chapter 07 sections and Thatcher’s policies are still ahead.')+f'</p><p class="no-print"><a href="{name.replace(" ","%20")}.html">Open the detailed evidence bank</a> · <a href="{nation}%20-%20Recall%20first.pdf">Printable version</a></p></header><div class="controls"><button id="show-all" type="button">Show all answers</button><button id="hide-all" type="button">Hide all answers</button></div><section>'
    for i,p in enumerate(recdata['prompts']):
        if nation=='Russia' and i in [0,25,33]:
            heading={0:'Political control: Lenin to early Khrushchev',25:'Education: tutor-discussed evidence',33:'Later politics: the overview we discussed'}[i]
            core+=f'<h2 class="topic-heading">{heading}</h2>'
        if nation=='Britain' and i in [0,12,19,24,31]:
            heading={0:'Wilson, elections and the economy',12:'The permissive society',19:'Britain’s world role and 1970',24:'Heath in power',31:'Labour after 1974'}[i]
            core+=f'<h2 class="topic-heading">{heading}</h2>'
        ref_links=' · '.join(f'<a href="{name.replace(" ","%20")}.html#{e}">{e}</a>' for e in p['evidence_ids'])
        core+=f'<details class="recall-item" id="{p["id"]}" open><summary>{i+1}. {escape(p["question"])}</summary><div class="answer"><p><b>{escape(p["answer"])}</b></p><p class="why">{escape(p["significance"])}</p><p class="refs">More detail: {ref_links}</p></div></details>'
    core+='</section><section class="people"><h2 class="topic-heading">People: connect the name to the role</h2><p class="small-note">Cover the explanation and say why each person belongs in this story. Learn changing jobs in context.</p>'
    for person in recdata['people']:core+=f'<div class="person"><b>{escape(person["name"])}</b><p>{escape(person["role"])}</p></div>'
    core+='</section><p class="small-note">Selection from our study chats, checked against the current lessons and textbook evidence. The detailed bank supplies explanation, limits and source notes. This is a revision selection, not a compulsory exam checklist.</p></main><script>const items=[...document.querySelectorAll("details.recall-item")];const setOpen=v=>items.forEach(d=>d.open=v);setOpen(false);document.getElementById("show-all").onclick=()=>setOpen(true);document.getElementById("hide-all").onclick=()=>setOpen(false);window.addEventListener("beforeprint",()=>setOpen(true));window.addEventListener("afterprint",()=>setOpen(false));</script></body></html>'
    (folder/f'{nation} - Recall first.html').write_text(core,encoding='utf-8')
    report[nation]={'before':old_count,'after':len(data['entries']),'added':[e['id'] for e in new],'recall_prompts':len(recall),'people_groups':len(people),'edited_old_entries':['B71: added TSR-2 year1965'] if nation=='Britain' else ['R20: removed stale next-study statement'],'pdf_pending':True}

for rel in ['00 START HERE.html','01 Unit 1 - Britain 1964-90/00 START HERE.html','02 Unit 2 - Russia 1917-91/00 START HERE.html']:
    path=ROOT/rel; backup(path); html=(WORK/'before'/rel).read_text(encoding='utf-8')
    for nation,folder in FOLDERS.items():
        anchor=f'My {nation} Revision Bank</a>'
        if anchor in html:
            link=f' <a href="{(folder/f"{nation} - Recall first.html").as_uri()}">{nation}: recall first</a>'
            html=html.replace(anchor,anchor+link,1)
    path.write_text(html,encoding='utf-8')
(WORK/'update-manifest.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report))

import re,json,sys
D='brit'
qs=json.load(open('build/qs.json'))
def old_report(s):
    t=open(f'{D}/{s}__Examiner_report.txt',encoding='utf-8',errors='ignore').read()
    t=re.sub(r'[ \t]+',' ',t)
    i=max(t.rfind('Option 1D'),t.rfind('WHI01 1D Britain 1964-90'))
    sec=t[i:].split('Pearson Education Limited')[0]
    items=[re.sub(r'\s+',' ',x).strip() for x in re.split(r'[•]',sec)]
    res={}; cur=None
    for it in items:
        m=re.search(r'[Qq]uestion\s*([1-4])',it)
        if m: cur=int(m.group(1))
        if cur and not it.startswith('The example below') and len(it)>30:
            it=re.sub(r'\s*The example below.*$','',it)
            res.setdefault(cur,[]).append(it)
    return {k:' '.join(v) for k,v in res.items()}
import os
for q in qs:
    s=q['id'].split('-Q')[0]
    if not q['report'] and os.path.exists(f'{D}/{s}__Examiner_report.txt'):
        q['report']=old_report(s).get(q['num'],'')
    q['report']=re.split(r'Points to consider',q['report'])[0].strip()
    c=q['claim'].lower()
    if 'main reason' in c or 'led to' in c: t='cause'
    elif re.search(r'rather than|more success|greater success|more significant feature .* than|similar',c): t='compare'
    elif re.search(r'most significant|main achievement|most important|main problem|main issue|main feature|main impact|main effect|main consequence|more important issue|most significant|the main',c): t='significance'
    else: t='extent'
    q['type']=t
    q['claim']=q['claim'].strip("’‘' ").replace('’.','.')
    if not q['judgement']: q['judgement']='reach a judgement on whether '+q['claim']
json.dump(qs,open('build/qs2.json','w'),indent=1,ensure_ascii=False)
for q in qs: print(q['id'],q['type'],len(q['report']),'|',q['claim'][:90])

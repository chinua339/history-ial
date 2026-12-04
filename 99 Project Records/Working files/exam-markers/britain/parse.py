import re,glob,json,os,sys
D=sys.argv[1]
def clean(t): return re.sub(r'[ \t]+',' ',t)
def lines(f): return [clean(l).strip() for l in open(f,encoding='utf-8',errors='ignore').read().splitlines()]
out=[]
sess=sorted(set(os.path.basename(f).split('__')[0] for f in glob.glob(D+'/*.txt')))
for s in sess:
    qp=D+f'/{s}__Question_paper.txt'; ms=D+f'/{s}__Mark_scheme.txt'; er=D+f'/{s}__Examiner_report.txt'
    L=[l for l in lines(qp) if l and not re.search(r'DO NOT WRITE|\. \. \.|^\*P|Chosen|Put a cross|change your|mind, put|Turn over',l)]
    txt=' '.join(L)
    qs={}
    for m in re.finditer(r'(?:EITHER|OR) ([1-4]) (Historians.*?)Assess this view using your own knowledge of the issue',txt):
        body=m.group(2).strip()
        mm=re.match(r'(Historians.*?\.)\s*(.*)$',body)
        qs[int(m.group(1))]={'context':mm.group(1),'claim':mm.group(2).strip()}
    M=lines(ms); mt='\n'.join(M)
    blocks=re.split(r'\nQuestion\s+Indicative content\n',mt)[1:]
    for i,b in enumerate(blocks,1):
        b=b.split('Pearson Education Limited')[0]
        b=re.sub(r'^\d\s*\n','',b)
        b=re.sub(r'^\s*\d+\s+','',b)
        jm=re.search(r'expected to reach a judgement (?:on|about|as to) (.*?\.)\n?(?=The evidence|$)',b.replace('\n',' ')+' ',re.S)
        flat=b.replace('\n',' ')
        jm=re.search(r'expected to (reach a judgement.*?)(?= The evidence)',flat)
        parts=re.split(r'The evidence (?:supporting|countering)',flat)
        def bullets(p):
            p=p.split('Relevant points may include:')[-1].split('Other relevant material')[0]
            return [re.sub(r'\s+',' ',x).strip() for x in re.split(r'[•]',p) if len(x.strip())>8]
        sup=bullets(parts[1]) if len(parts)>1 else []
        con=bullets(parts[2]) if len(parts)>2 else []
        if i in qs: qs[i].update(judgement=jm.group(1) if jm else '',support=sup,counter=con)
    rep={}
    if os.path.exists(er):
        E='\n'.join(lines(er))
        segs=re.split(r'\n(?:Question|Q)\s*([1-4])\s*\n',E)
        for j in range(1,len(segs)-1,2):
            t=segs[j+1]
            t=t.split('Pearson Education Limited')[0]
            rep[int(segs[j])]=re.sub(r'\s+',' ',t).strip()
    for n,q in sorted(qs.items()):
        q.update(id=f'{s}-Q{n}',session=s.replace('_',' '),num=n,report=rep.get(n,''))
        out.append(q)
json.dump(out,open(sys.argv[2],'w'),indent=1,ensure_ascii=False)
print(len(out), sum(1 for q in out if q.get('support')), sum(1 for q in out if q['report']))

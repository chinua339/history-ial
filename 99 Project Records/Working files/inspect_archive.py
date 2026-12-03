from pathlib import Path
from pypdf import PdfReader
import json,re,collections
ROOT=Path(__file__).resolve().parent.parent
W=ROOT/'work/archive-audit'
manifest=json.loads((ROOT/'03 Past Papers/Archive manifest.json').read_text())
stats=collections.Counter();notices=[];issues=[]
for unit in ['1D','2C','3D','4C']:
    questions=[];reports=[];seen=set()
    for item in manifest:
        if item['unit']!=unit or item['status']!='downloaded':continue
        stats[(unit,item['kind'])]+=1
        p=ROOT/item['file'];cache=W/'text'/unit/item['session']/(item['kind']+'.txt')
        if cache.exists():
            pages=re.split(r'\n--- PDF PAGE \d+ ---\n',cache.read_text(encoding='utf8'))[1:]
        else:
            r=PdfReader(p);pages=[p.extract_text() or '' for p in r.pages]
        if item['kind']=='Question paper':
            questions.append('\n## '+item['session'])
            for i,t in enumerate(pages):
                if i==0:continue
                if ('25 marks' in t or '(25)' in t or '(10)' in t or '(15)' in t) and ('Source' in t or 'Extract' in t or '?' in t or 'Assess' in t or 'How' in t or 'To what' in t):
                    t=re.sub(r'\.{3,}','',t)
                    t=re.sub(r'(?m)^\s*(?:DO NOT WRITE.*|BLANK PAGE|\*P\d+.*|Turn over.*|Answer.*space.*|Indicate.*|TOTAL.*|Use this.*)\n?','',t)
                    t='\n'.join(x.strip() for x in t.splitlines() if x.strip())
                    questions.append('PDF p'+str(i+1)+'\n'+t)
            code=f'WHI0{unit[0]}/1{unit[1]}'
            if code not in '\n'.join(pages[:6]):issues.append((item['file'],'Check paper code in first six pages'))
            if unit!='1D' and not any(re.search(r'(Source|Extract)\s+1',t) and len(t)>600 and ('From ' in t or 'from ' in t) for t in pages):issues.append((item['file'],'Source booklet might be absent'))
        if item['kind']=='Examiner report':
            if len(pages)<=2:
                notices.append((item['file'],' '.join(pages)[:650]))
            reports.append('\n## '+item['session']+' ('+str(len(pages))+' PDF pages)')
            # Read all machine-readable report text; keep unique advice paragraphs and introductions.
            for i,t in enumerate(pages):
                if i<2:continue
                if 'Paper Summary' in t or 'Introduction' in t or 'Points to consider' in t:
                    texts=[t]
                else:
                    texts=re.split(r'\n\s*\n|(?<=[.!?])\s+(?=[A-Z])',t)
                    texts=[s for s in texts if any(k in s.lower() for k in ['candidate','response','answer','level ','judgement','judgment','provenance','criteria','compar','source','interpret'])]
                for s in texts:
                    norm=re.sub(r'\s+',' ',s).strip()
                    key=re.sub(r'\d+','N',norm.lower())
                    if key in seen:continue
                    seen.add(key)
                    reports.append('PDF p'+str(i+1)+': '+norm)
    (W/f'{unit}-question-review.txt').write_text('\n'.join(questions),encoding='utf8')
    (W/f'{unit}-report-review.txt').write_text('\n'.join(reports),encoding='utf8')
print('COUNTS',dict(stats))
print('COVER/SOURCE CHECK',issues)
print('SHORT REPORTS',notices)
(W/'validation.json').write_text(json.dumps({'counts':{str(k):v for k,v in stats.items()},'issues':issues,'short_reports':notices},indent=2),encoding='utf8')

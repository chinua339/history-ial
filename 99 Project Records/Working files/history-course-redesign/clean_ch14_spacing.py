from pathlib import Path
import re,json,hashlib
w=Path(__file__).parent
images={str(p.relative_to(w/'release-candidates/14')):hashlib.sha256(p.read_bytes()).hexdigest() for p in (w/'release-candidates/14').glob('pages-*/*.png')}
(w/'release-candidates/14/pre-spacing-image-hashes.json').write_text(json.dumps(images,indent=2),encoding='utf-8')
for rel in ['codex-drafts/ch14-education.html','codex-companions/ch14-body.html']:
    p=w/rel;s=p.read_text(encoding='utf-8');parts=re.split(r'(<[^>]*>)',s)
    for i in range(0,len(parts),2):
        t=parts[i]
        t=re.sub(r'(\b\d{3}0)\s*s(?=[a-z])',r'\1s ',t)
        t=re.sub(r'(\b\d{3}0)\s*s\b',r'\1s',t)
        t=re.sub(r',(?=[A-Za-z])',', ',t)
        t=re.sub(r',(?=\d{1,2}(?!\d))',', ',t)
        t=re.sub(r',(?=(?:19|20)\d{2})',', ',t)
        t=re.sub(r':(?=[A-Za-z0-9$])',': ',t)
        t=re.sub(r'\bPDF(?=\d)','PDF ',t)
        parts[i]=t
    s=''.join(parts)
    if 'companions/' in rel:s=s.replace('<section class="part essay pb">','<section class="part essay">',1)
    p.write_text(s,encoding='utf-8')

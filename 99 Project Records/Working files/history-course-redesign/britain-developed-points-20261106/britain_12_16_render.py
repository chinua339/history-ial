from pathlib import Path
import sys
from review_document import process
base=Path(__file__).parent/'candidate'
if sys.argv[1]=='reading':
    fs=[p for p in sorted(base.glob('*.html')) if p.name[:2] in ('14','15','16') and 'Recall' not in p.name]
else:
    fs=[base/f'{i:02} - Recall and reasoning.html' for i in range(12,17)]
for f in fs:
    try:process(f)
    except Exception as ex:print('FAILED',f.name,str(ex),flush=True)

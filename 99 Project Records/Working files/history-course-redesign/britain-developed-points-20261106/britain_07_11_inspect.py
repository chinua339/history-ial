from pathlib import Path
import sys
work=Path(__file__).parent
sys.path.insert(0,str(work/'vendor'))
from bs4 import BeautifulSoup
num=sys.argv[1]
comp='companion' in sys.argv
f=next(p for p in (work/'candidate').glob(num+' - *.html') if ('Recall' in p.name)==comp)
soup=BeautifulSoup(f.read_text(encoding='utf-8'),'html.parser')
paras=soup.find_all('p')
limit=int(sys.argv[-1]) if sys.argv[-1].isdigit() and len(sys.argv)>2 else 999
start=int(sys.argv[-2]) if len(sys.argv)>3 and sys.argv[-2].isdigit() else 0
print(f.name)
for e in soup.find_all(['h2','h3','p']):
    if e.find_parent(class_='endnotes'):continue
    if e.name!='p': print('\n###',e.get_text(' ',strip=True))
    else:
        i=paras.index(e)
        if start<=i<=limit: print(f'P{i}:',e.get_text(' ',strip=True))

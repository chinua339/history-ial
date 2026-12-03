import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'vendor'))
from bs4 import BeautifulSoup
base=Path(__file__).parent/'candidate'
for n in sys.argv[1:]:
    files=sorted(base.glob(n+' - *.html'))
    for f in files:
        soup=BeautifulSoup(f.read_text(encoding='utf-8'),'html.parser')
        if 'Recall' in f.name: continue
        print('\nFILE',f.name)
        for i,t in enumerate(soup.body.find_all(['h2','h3','p'])):
            if t.find_parent(['aside','nav']): continue
            text=t.get_text(' ',strip=True)
            print(f'{i:03d} [{t.name} {" ".join(t.get("class",[]))}] {text}')

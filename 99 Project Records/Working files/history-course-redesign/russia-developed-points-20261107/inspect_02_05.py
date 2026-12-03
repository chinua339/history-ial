import sys
from format_helpers import load
sys.stdout.reconfigure(encoding='utf-8')
soup=load(sys.argv[1])
paragraphs=soup.find_all('p')
if len(sys.argv)>2 and sys.argv[2]=='other':
    for node in soup.select('h1,h2,h3,aside,li,td,th,figcaption'):
        if node.find_parent(['li','aside','td','th']): continue
        print(node.name, node.get('class',[]),node.get_text(' ',strip=True))
else:
    start=int(sys.argv[2]) if len(sys.argv)>2 else 0
    end=int(sys.argv[3]) if len(sys.argv)>3 else len(paragraphs)
    for i in range(start,min(end,len(paragraphs))):
        p=paragraphs[i];h=p.find_previous(['h1','h2','h3'])
        print(f'P{i:03d} [{h.get_text(" ",strip=True) if h else ""}] parent={p.parent.name} class={p.parent.get("class",[])}\n{p.get_text(" ",strip=True)}\n')

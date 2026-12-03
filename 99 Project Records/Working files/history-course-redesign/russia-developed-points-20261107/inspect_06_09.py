from format_helpers import *
import sys
soup=load(sys.argv[1])
ps=soup.find_all('p')
for el in soup.select('h1,h2,h3,p,li,th,td'):
    if el.name=='p':
        print(f'P{ps.index(el):03d}: {el.get_text(" ",strip=True)}')
    elif el.name=='li' and el.find('p'):
        continue
    else:
        print(f'{el.name.upper()}: {el.get_text(" ",strip=True)}')
    print()

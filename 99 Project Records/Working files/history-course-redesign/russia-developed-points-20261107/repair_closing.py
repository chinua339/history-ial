from bs4 import BeautifulSoup
from format_helpers import STAGED,WORK,plain,load
import json
repairs=json.loads((WORK/'layout-repairs.json').read_text(encoding='utf-8'))
def apply(name,fn,reason):
    path=STAGED/name;s=BeautifulSoup(path.read_text(encoding='utf-8'),'html.parser')
    fn(s)
    assert plain(s,True)==plain(load(name)), name
    path.write_text(str(s),encoding='utf-8')
    repairs.append({'file':name,'repair':reason})
def fifth(s):
    labels=[x for x in s.select('[data-format-lead]') if x.get_text().strip() in ('The Left.','The Right.')]
    assert len(labels)==2
    for x in labels:x.decompose()
apply('05 - War Communism and the NEP 1917-28.html',fifth,'Remove two added labels which repeated the original bold opening words The Left and The Right.')
def ninth(s):
    h=next(h for h in s.find_all(['h2','h3']) if '1938–53' in h.get_text())
    node=next(n for n in h.find_all(string=True) if '1938–53' in str(n))
    a,b=str(node).split('1938–53');span=s.new_tag('span',style='white-space:nowrap');span.string='1938–53'
    node.replace_with(a,span,b)
apply('09 - Police, terror and dissent 1917-91.html',ninth,'Keep the heading date range 1938–53 together.')
def question_break(s):
    sec=s.select('section.part.pb')[1];sec['class']=[c for c in sec['class'] if c!='pb']
apply('09 - Recall and reasoning.html',question_break,'Let the second question follow the preceding alternative routes without a forced almost-empty page.')
def closing(s):
    final=s.select('section.part')[-1];previous=final.find_previous_sibling('section')
    ul=previous.find_all('ul',recursive=False)[-1];h=ul.find_previous_sibling('h3')
    assert h.get_text(strip=True)=='Other defensible routes'
    group=s.new_tag('div',attrs={'class':'closing-practice','style':'break-inside:avoid'})
    previous.insert_after(group)
    group.append(h.extract());group.append(ul.extract());group.append(final.extract())
for n in ('07','08'):
    apply(f'{n} - Recall and reasoning.html',closing,'Keep the closing alternative arguments and independent practice together as one useful practice section.')
(WORK/'layout-repairs.json').write_text(json.dumps(repairs,indent=2),encoding='utf-8')
print('Closing repairs applied with complete original-text retention.')

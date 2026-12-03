from pathlib import Path
from bs4 import BeautifulSoup,NavigableString
from format_helpers import STAGED,WORK,plain,load
import json,shutil
repairs=[]
def apply(name,mutate,reason):
    file=STAGED/name;soup=BeautifulSoup(file.read_text(encoding='utf-8'),'html.parser');before=plain(soup)
    dest=WORK/'before-layout-repairs'/name;dest.parent.mkdir(exist_ok=True)
    if not dest.exists():shutil.copy2(file,dest)
    mutate(soup)
    assert plain(soup)==before,name
    assert plain(soup,True)==plain(load(name)),name
    file.write_text(str(soup),encoding='utf-8');repairs.append({'file':name,'repair':reason})

def style(soup,rule):
    tag=soup.new_tag('style',attrs={'data-layout-repair':'true'});tag.string=rule;soup.head.append(tag)

apply('02 - How Stalin built personal rule 1928-53.html',lambda s:style(s,'.endnotes{break-inside:avoid}'),'Keep source notes together instead of one final three-line note spilling onto its own page.')
def recall(s):
    item=s.select('ol.check>li')[-1];item['style']='break-inside:avoid'
apply('03 - Recall and reasoning.html',recall,'Keep the final ordered recall prompt together across pages2–3.')
def date(s):
    heading=next(h for h in s.select('h2') if '1929–33' in h.text)
    node=next(t for t in heading.contents if isinstance(t,NavigableString) and '1929–33' in t)
    before,after=str(node).split('1929–33');span=s.new_tag('span',attrs={'style':'white-space:nowrap'});span.string='1929–33'
    node.replace_with(NavigableString(before));heading.append(span)
    if after:heading.append(NavigableString(after))
apply("06 - Stalin's economic transformation 1928-53.html",date,'Keep the 1929–33 heading date range on one line.')
def second(s):
    sect=s.select('section.part.pb')[1];sect['class']=[c for c in sect['class'] if c!='pb']
apply('07 - Recall and reasoning.html',second,'Allow the second worked question to follow the short final alternative-route bullet instead of a near-empty spill page.')
def last(s):
    sect=s.select('section.part')[-1];sect['class']=sect.get('class',[])+['wide'];sect['style']='break-inside:avoid'
apply('08 - Recall and reasoning.html',last,'Use the existing wide layout for the short final independent task, keeping it complete with its heading and unchanged font size.')
(WORK/'layout-repairs.json').write_text(json.dumps(repairs,indent=2),encoding='utf-8')
print(json.dumps(repairs,indent=2))

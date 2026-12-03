from pathlib import Path
import sys
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'vendor'))
from bs4 import BeautifulSoup, NavigableString
archive=W.parent/'previous-releases/britain-before-developed-points-20261106/Britain/Rebuilt teaching course'

def load(name):return BeautifulSoup((archive/name).read_text(encoding='utf-8-sig'),'html.parser')
def replace_parts(s,p,parts):
    raw=p.decode_contents(); starts=[0]
    for marker,kind,label in parts[1:]:
        pos=raw.find(marker,starts[-1]+1)
        assert pos>=0,(marker,raw)
        starts.append(pos)
    starts.append(len(raw))
    items=[];ul=None
    for j,(_,kind,label) in enumerate(parts):
        frag=raw[starts[j]:starts[j+1]].strip()
        if kind=='p':
            ul=None;t=s.new_tag('p');items.append(t)
        else:
            if ul is None:ul=s.new_tag('ul',attrs={'class':'teaching-points'});items.append(ul)
            t=s.new_tag('li');ul.append(t)
            if label:
                b=s.new_tag('b',attrs={'class':'point-lead','data-added-label':'true'});b.string=label+'.';t.append(b);t.append(' ')
        sub=BeautifulSoup(frag,'html.parser')
        for child in list(sub.contents):t.append(child.extract())
    for item in items:p.insert_before(item)
    p.decompose()

def group(s,ps):
    ul=s.new_tag('ul',attrs={'class':'teaching-points'});ps[0].insert_before(ul)
    for p in ps:
        li=s.new_tag('li');ul.append(li)
        for child in list(p.contents):li.append(child.extract())
        p.decompose()

name='01 - The Britain Wilson inherited.html';s=load(name);ps=s.find_all('p')
# Each split is at a complete sentence and keeps the original wording and order.
spec={
3:[('', 'p',''),('At a <b>general election','li','Elections and seats')],
4:[('', 'li','Forming a government'),('The size of a <b>majority','li','Why the majority matters')],
5:[('', 'li','The Prime Minister and Cabinet'),('Ministers usually sit','li','The two chambers of Parliament')],
12:[('','p',''),('Wages rose','li','Living standards'),('The textbook gives','li','Evidence of prosperity'),('Historians call','p','')],
13:[('','li','The political effect')],
16:[('','p',''),('Britain’s output','li','Growth compared with competitors'),('So Britain was','p','')],
17:[('','p',''),('The political right','li','The right’s explanation'),('The left blamed','li','The left’s explanation'),('Both sides agreed','p','')],
18:[('','p',''),('It includes trade','li','What the balance of payments covers'),('When the payments','li','Why a deficit creates pressure'),('None of these','p','')],
19:[('','p',''),('A deficit put','li','Why people sold pounds'),('To stop the price','li','How the pound was defended'),('Many in government','p','')],
20:[('','p',''),('It could <b>restrain','li','Restraining growth'),('It could <b>borrow','li','Borrowing'),('Or it could','li','Devaluation')],
21:[('','p',''),('When governments wanted','li','The “go” phase'),('Because governments','li','The “stop” phase'),('Businesses found','p','')],
22:[('','p',''),('In 1962 the Conservatives','li','Planning for growth'),('Then, wanting growth','li','Maudling’s expansion'),('But imports soared','li','The cost of the boom'),('Whoever won','p','')],
24:[('','p',''),('But the Suez crisis','li','The limits of power'),('Under Macmillan','li','A changing world role')],
25:[('','p',''),('In 1961 Britain','li','The application to Europe'),('Then, in January','li','De Gaulle’s veto'),('The centrepiece','p','')],
27:[('','p',''),('Then came tax','li','Tax rises'),('In March 1962','li','The Orpington warning')],
28:[('','p',''),('On 13 July','li','The Cabinet reshuffle'),('The new ministers','p','')],
29:[('','p',''),('The stage show','li','New outlets for satire'),('Nobody can measure','p','')],
30:[('','p',''),('In 1962 John','li','The Vassall case'),('In 1963 came','li','The Profumo affair'),('The lie mattered','p','')],
31:[('','p',''),('There was no election','li','Choosing the new leader'),('He was a decent','li','Douglas-Home’s background and image')],
33:[('','p',''),('Labour contained','li','Divisions within Labour'),('Its leader, Hugh','li','The argument over Clause IV'),('In 1960 the party','li','The argument over nuclear weapons'),('These quarrels mattered','p','')],
35:[('','p',''),('He came from','li','Wilson’s background'),('He sat between','li','Party unity and communication')],
36:[('','p',''),('At Labour’s conference','li','The “white heat” message')],
37:[('','p',''),('Inside the party','li','Uniting Labour'),('Outside it','li','Appealing to voters'),('Wilson’s biographer','p','')],
39:[('','p',''),('It partly worked','li','The Conservative recovery'),('They warned','li','The attack on Labour')],
40:[('','li','The risk of price reform')],
41:[('','li','Labour’s campaign')],
42:[('','p',''),('Look closely at the votes','li','The national voting pattern'),('National totals cannot','li','What the figures can show'),('Under first past','li','How votes became seats')],
48:[('','p',''),('Douglas-Home campaigned','li','Reasons for hesitation'),('Labour’s national','p','')]
}
for i,parts in spec.items():replace_parts(s,ps[i],parts)
group(s,[ps[i] for i in [45,46,47]])
group(s,[ps[i] for i in [52,53,54]])
for ul in s.select('ul.settlement-points'):ul['class']=['teaching-points']
# Merge adjacent teaching lists into one group; retain all intervening prose/figures.
for ul in list(s.select('ul.teaching-points')):
    if not ul.parent:continue
    nxt=ul.next_sibling
    while isinstance(nxt,NavigableString) and not str(nxt).strip():nxt=nxt.next_sibling
    if getattr(nxt,'name',None)=='ul' and 'teaching-points' in nxt.get('class',[]):
        for li in list(nxt.find_all('li',recursive=False)):ul.append(li.extract())
        nxt.decompose()
(W/'candidate'/name).write_text(str(s),encoding='utf-8')

name='01 - Recall and reasoning.html';s=load(name)
for sec in s.select('section.paragraph-plan'):
    ps=sec.find_all('p',recursive=False)
    first=[p for p in ps if p.get_text(' ',strip=True).startswith(('Point.','Explanation.'))]
    if first:group(s,first)
    ev=[p for p in ps if p.parent and p.get_text(' ',strip=True).startswith('Evaluation.')]
    for p in ev:group(s,[p])
(W/'candidate'/name).write_text(str(s),encoding='utf-8')
print('Chapter 01 reading and companion revised in candidate.')

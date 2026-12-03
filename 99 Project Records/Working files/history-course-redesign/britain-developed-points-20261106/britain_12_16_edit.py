"""Bounded structural edit: every original body word remains in order."""
import sys,re,json
from pathlib import Path
W=Path(__file__).parent
sys.path.insert(0,str(W/'vendor'))
from bs4 import BeautifulSoup,Tag,NavigableString
BACK=W.parent/'previous-releases'/'britain-before-developed-points-20261106'/'Britain'/'Rebuilt teaching course'
OUT=W/'candidate'
report={}

def norm(soup):
    copy=BeautifulSoup(str(soup),'html.parser')
    for e in copy.select('[data-added-label]'): e.decompose()
    return re.sub(r'\s+',' ',copy.body.get_text(' ',strip=True)).strip()

class Edit:
    def __init__(self,f):
        self.f=f
        self.s=BeautifulSoup((BACK/f).read_text(encoding='utf-8'),'html.parser')
        self.before=norm(self.s)
        self.els=self.s.body.find_all(['h2','h3','p'])
        self.changes=[]
    def lead(self,node,label):
        first=next((c for c in node.contents if not isinstance(c,NavigableString) or c.strip()),None)
        if isinstance(first,Tag) and first.name=='b' and first.get_text(' ',strip=True).casefold()==str(label).casefold():
            return
        if label:
            b=self.s.new_tag('b',attrs={'class':'point-lead','data-added-label':'true'})
            b.string=label+'.'
            node.insert(0,NavigableString(' '));node.insert(0,b)
    def bullet(self,index,label=None):
        p=self.els[index]
        assert p.name=='p',(self.f,index,p)
        p.name='li';p['data-new-point']='true';self.lead(p,label)
        self.changes.append({'paragraph':index,'lead':label})
    def bullets(self,points):
        for i,label in points.items():self.bullet(i,label)
    def split(self,index,parts):
        """Parts (start HTML anchor or None for start, kind p/li, optional new label)."""
        p=self.els[index];raw=p.decode_contents()
        assert p.name=='p',(self.f,index)
        starts=[0 if a is None else raw.index(a) for a,_,_ in parts]
        assert starts==sorted(set(starts)) and starts[0]==0,(self.f,index,starts)
        for j,(_,kind,label) in enumerate(parts):
            end=starts[j+1] if j+1<len(starts) else len(raw)
            chunk=raw[starts[j]:end].strip()
            n=self.s.new_tag(kind)
            frag=BeautifulSoup(chunk,'html.parser')
            for c in list(frag.contents):n.append(c.extract())
            if kind=='li':n['data-new-point']='true';self.lead(n,label)
            p.insert_before(n)
        p.decompose();self.changes.append({'paragraph':index,'split':[(k,l) for _,k,l in parts]})
    def finish(self):
        # Group only adjacent purposefully selected points. Context and judgement
        # remain in their original positions between lists.
        for li in list(self.s.select('li[data-new-point]')):
            if not li.has_attr('data-new-point'):continue
            ul=self.s.new_tag('ul',attrs={'class':'teaching-points'})
            li.insert_before(ul)
            cur=li
            while cur is not None and isinstance(cur,Tag) and cur.name=='li' and cur.has_attr('data-new-point'):
                nxt=cur.next_sibling
                while isinstance(nxt,NavigableString) and not nxt.strip():nxt=nxt.next_sibling
                del cur['data-new-point'];ul.append(cur.extract());cur=nxt
        assert norm(self.s)==self.before,f'Text changed: {self.f}'
        (OUT/self.f).write_text(str(self.s),encoding='utf-8')
        report[self.f]={'changes':self.changes,'new_lists':len(self.s.select('ul.teaching-points')),'new_points':len(self.s.select('ul.teaching-points > li'))}

e=Edit('12 - Victory and vulnerability.html')
e.bullets({5:'Divided opposition',6:'The available alternatives',13:'Control within Labour',14:'Leadership divisions',20:'Voters and leadership',26:'Evidence of determined leadership',30:'Uneven recovery',31:'Comparison with the 1970s',34:'Support and the size of victory',40:'Limits to Labour’s recovery',41:'The opposition in 1987',44:'Who benefited',45:'Falling unemployment',48:'Different views of firmness',53:'The Westland affair',55:'Inflation and borrowing costs',64:'The household effect',65:'Who voters blamed',68:'Electoral pressure on MPs',73:'The ERM',74:'Lawson’s resignation',75:'Britain entered the ERM',76:'Howe’s resignation',82:'The warning in 1989',84:'The first ballot',85:'Loss of Cabinet backing',86:'Withdrawal and succession'})
e.split(17,[(None,'p',None),('But by-elections','li','Limits of by-election results'),('The Alliance also','li','Organisation and constituency victories')])
e.split(19,[(None,'p',None),('<b>Unilateral</b>','li','What unilateral disarmament meant'),('It did not simply','li','Nuclear weapons and NATO')])
e.split(43,[(None,'p',None),('For many people','li','Growth and consumption'),('Share sales','li','Ownership policies')])
e.split(61,[(None,'p',None),('The basic charge','li','A charge per adult'),('It began in Scotland','li','Introduction')])
e.split(63,[(None,'p',None),('A rich adult','li','Unequal burden on incomes'),('Rebates and exemptions','li','Rebates and exemptions')])
e.split(67,[(None,'p',None),('Organised non-payment','li','Non-payment and protest'),('Most opponents','li','The wider opposition')])
e.split(90,[(None,'li','Electoral danger'),('Europe helps','li','Ministerial cooperation'),('Her governing style','li','Leadership and removal')])
e.finish()

e=Edit('13 - Women work and family.html')
e.bullets({5:'Paid employment before 1964',6:'Unpaid work',18:'Limits of the 1960s image',23:'Making a legal option usable',24:'Recognition of domestic contributions',25:'The rise in divorce',28:'Abortion reform',33:'Settlement and political pressure',36:'Connected demands',37:'Writing and organisation',38:'Differences within the movement',39:'The Grunwick strike',44:'A legal route to challenge',45:'Equal pay and the pay gap',48:'Recruitment and advancement',49:'Equal value from 1984',57:'Income, qualifications and independence',58:'Domestic technology',62:'Occupational segregation',63:None,68:'Wider participation in higher education',69:'Access and expectations',70:'Turning qualifications into work',75:'Thatcher’s breakthrough',76:'Women in Parliament',77:'Greenham Common',78:'Women Against Pit Closures',81:'Continuing inequalities'})
e.split(12,[(None,'li','Education and training'),('Within marriage','li','Family size and employment'),('In sexual relationships','li','Freedom within relationships')])
e.split(14,[(None,'p',None),('The 1967 family-planning','li','Wider provision after 1967'),('In England and Wales','li','Free services in 1974–75'),('These were stages','p',None)])
e.split(51,[(None,'p',None),('These included','li','Protection and eligibility'),('Women in insecure','li','Who could miss out')])
e.split(80,[(None,'p',None),('These developments interacted.','li','How the changes reinforced one another')])
e.finish()

e=Edit('14 - Education and opportunity 1964-90.html')
e.bullets({5:'Different secondary routes',6:'Selection at eleven',7:'The argument over grammar schools',8:'Comprehensive education',13:'Circular 10/65',14:'Local implementation',15:'Resources and national influence',17:'Remaining inequalities',22:'Policy reversals',23:'The scale of expansion',25:'A longer time in school',30:'The Robbins principle',31:'Universities and modernisation',32:'The polytechnic route',34:'Student grants',39:'Wilson and Jennie Lee',40:'Distance learning',41:'Open entry',42:'Study alongside adult responsibilities',43:'Limits to access',48:'Callaghan’s standards debate',58:'School management and funding',59:'Choice, competition and resources',61:'Implementation after 1988',65:'The 1981 funding decisions',66:'Different measures of expansion',68:'Institutional control after 1988',69:'Maintenance loans',74:'Continuing inequalities',75:'Changing state priorities'})
e.split(21,[(None,'p',None),('Circular 10/70','li','Local discretion after 1970'),('Authorities continued','li','Reorganisation continued')])
e.split(51,[(None,'p',None),('It supported assessment','li','Assessment and provision'),('A <b>statement of special','li','What a statement meant'),('Its background included','p',None)])
e.split(54,[(None,'p',None),('GCSE courses began','li','Introducing the GCSE'),('The reform brought','li','A common framework')])
e.finish()

e=Edit('15 - Crime punishment and the state 1964-90.html')
e.bullets({5:'What police records count',6:'The recorded trend',8:'The importance of property crime',9:'The British Crime Survey',14:'Insurance and reporting',15:'Economic insecurity',16:'Arguments about authority',17:'Media and public perceptions',23:'Custodial and non-custodial penalties',28:'Suspension and permanent abolition',34:'Suspended sentences',35:'Parole',37:'Prison corporal punishment',38:'Majority jury verdicts',43:'Community service and prison pressures',44:'The short, sharp shock',45:'Different directions in parole',46:'Hanging was not restored',47:'Preventing opportunities for crime',52:'Complaints and accountability',53:'Brixton in 1981',54:'The Scarman response',55:'Repeal of the sus law',56:'Powers and safeguards under PACE',57:'Phased implementation',58:'The Guildford Four'})
e.split(21,[(None,'li',None),('<b>Deterrence</b>','li',None),('<b>Public protection</b>','li',None),('<b>Rehabilitation</b>','li',None),('A policy could','p',None)])
e.split(29,[(None,'p',None),('First, this did','li','The offence and territory'),('Second, Jenkins','li','Silverman and Jenkins')])
e.split(60,[(None,'p',None),('Abolition of the','li','Lasting limits on punishment'),('Suspended sentences','li','Alternatives to imprisonment'),('Meanwhile, demands','li','Tougher countercurrents')])
e.s.select_one('.fig .ctx')['style']='break-after:auto'
e.finish()

e=Edit('16 - Culture media and social change 1964-90.html')
e.bullets({5:'The youth market',6:'Youth culture and subcultures',7:'Technology and reach',12:'Youthful style and belonging',13:'British and American influences',14:'Film and broadcasting',15:'Fashion and the Swinging Sixties',18:'Radio responded to youth demand',22:'More television choice',23:'Social realism',25:'Familiar communities and continuity',26:'Commercial television and documentary',27:'Social drama in the 1980s',31:'The inherited satire boom',32:'Yes Minister',33:'Spitting Image',34:'Scrutiny and parliamentary coverage',39:'The Sex Pistols and visible defiance',40:'Music, participation and commerce',41:'Different explanations of punk',43:'Rock Against Racism',47:'Band Aid and Live Aid',48:'Acid house',49:'Conflicting messages about wealth',50:'My Beautiful Laundrette',55:'The Tube',57:'Cable and satellite',58:'The Broadcasting Act 1990',59:'Broadcasting restrictions in 1988',64:'The 1966 World Cup',65:'Viv Anderson’s breakthrough',66:'Torvill and Dean',67:'Broadcasting and commercial opportunities',68:'Hillsborough and safety',73:'Whitehouse’s organisation',74:'Publicity and pressure',75:'The Festival of Light',76:'The Gay News prosecution',77:'Theatre and film boundaries',79:'Video classification',81:'Public information about AIDS',82:'Section 28',86:'The conditions behind cultural change'})
e.split(46,[(None,'p',None),('Bands such as','li','Racial cooperation'),('Their <b>Ghost Town (1981)</b>','li','Music and economic frustration'),('Yet a mixed band','p',None)])
e.split(80,[(None,'p',None),('<b>HIV</b>','li','HIV and AIDS'),('The virus could','li','Transmission and fear')])
e.split(85,[(None,'p',None),('Young performers','li','Wider public visibility')])
next(x for x in e.s.find_all('li') if x.get_text().startswith('Clayton p. 168,'))['style']='break-inside:avoid'
e.finish()

for chapter in range(12,17):
    e=Edit(f'{chapter:02} - Recall and reasoning.html')
    # Each planned point keeps its causal explanation in the same developed
    # bullet. Full introduction, conclusion and paragraph judgements stay prose.
    for p in list(e.s.body.find_all('p')):
        b=p.find('b',recursive=False)
        if not b:continue
        title=b.get_text(' ',strip=True)
        if title=='Point.':
            nxt=p.find_next_sibling()
            assert nxt and nxt.name=='p' and nxt.find('b') and nxt.find('b').get_text(strip=True)=='Explanation.',(chapter,title)
            p.name='li';p['data-new-point']='true'
            p.append(NavigableString(' '))
            for c in list(nxt.contents):p.append(c.extract())
            nxt.decompose();e.changes.append({'plan_point_and_explanation':True})
        elif title in ('Counterargument.','Counterargument and weighing.','Evaluation.') or title.startswith(('Further evidence:','Alternative music evidence.','Further late-period evidence.')):
            p.name='li';p['data-new-point']='true';e.changes.append({'plan_bullet':title})
    # Clear existing recall points and correction examples become distinct
    # bullets, while introductory study instructions remain connected prose.
    if chapter==12:
        start=next(h for h in e.s.find_all('h2') if h.get_text()=='Check misunderstandings precisely')
        for p in list(start.find_next_siblings()):
            if p.name!='p':break
            p.name='li';p['data-new-point']='true';e.changes.append({'recall_correction':True})
    if chapter==13:
        for htitle in ('Useful checks after your attempt','Repair a connection, not just a missing date'):
            start=next(h for h in e.s.find_all('h2') if h.get_text()==htitle)
            for p in list(start.find_next_siblings()):
                if p.name!='p':break
                p.name='li';p['data-new-point']='true';e.changes.append({'recall_or_repair':True})
    # Split the compact repair menus into separate complete corrections.
    if chapter in (14,15,16):
        h=next(h for h in e.s.find_all(['h2','h3']) if h.get_text().startswith(('Repair the exact','Repair the connection','The misunderstandings')))
        p=h.find_next_sibling('p');i=e.els.index(p)
        if chapter==14:
            e.split(i,[(None,'li','Comprehensive reform'),('“Nineteen per cent','li','Higher-education participation')])
        elif chapter==15:
            e.split(i,[(None,'li','Forms of punishment'),('If you say, “Crime','li','Crime and causation')])
        else:
            e.split(i,[(None,'li','The Beatles and influence'),('“More channels','li','Choice and freedom'),('“Hillsborough','li','Hillsborough')])
    if chapter==14:
        e.s.select('section.part.essay')[1]['style']='break-before:page'
    e.finish()

(W/'britain_12_16_changes.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
for name,data in report.items():print(name,data['new_lists'],data['new_points'])


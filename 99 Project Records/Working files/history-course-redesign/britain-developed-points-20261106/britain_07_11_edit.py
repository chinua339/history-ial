from pathlib import Path
import sys, copy, json

work=Path(__file__).resolve().parent
root=work.parents[2]
sys.path.insert(0,str(work/'vendor'))
from bs4 import BeautifulSoup, NavigableString, Tag
original=root/'work/history-course-redesign/previous-releases/britain-before-developed-points-20261106/Britain/Rebuilt teaching course'

# Each entry is a complete original paragraph or a sequence of exact sentence
# starts. None keeps the span in connecting prose; labels identify developed
# points. All source text and inline reference markup are retained unchanged.
plans={
'07':{
4:'Settling the miners’ strike',
5:[('Labour campaigned','The campaign'),('Labour won','Votes and seats'),('There were also','Support from smaller parties')],
9:[('Callaghan went','The main appointments'),('Michael Foot','The link with the unions'),('Tony Benn','Benn and nationalisation')],
13:'Limits to the concessions',
14:[('Inflation had','Why inflation rose'),('The twelve-month','The scale of the crisis'),('When prices rise','Why inflation mattered')],
15:[('Instead, Jack','The £6 limit'),('Kenneth Morgan','Results and limits'),('Because a flat','The effect on pay differences')],
16:[('', 'Further restraint'),('The firefighters’','The firefighters’ dispute'),('But after','Growing pressure')],
18:[('In practice','Rescuing firms'),('Most of the Cabinet',None)],
21:[('Wilson adopted','Choosing a referendum'),('Callaghan, as','Renegotiation'),('A majority of the Cabinet','Labour’s divided response')],
22:[('Benn and Foot','Campaigning on different sides'),('On 5 June','The result')],
25:[('Labour MPs','Choosing the successor'),('Jenkins left','Jenkins’s departure')],
29:[('Income tax','Tax and unemployment'),('Inflation was','Inflation and borrowing costs'),('Despite a big','Pressure on sterling')],
31:[('The conditions centred','Borrowing targets'),('A cut to','What the spending reductions meant')],
32:[('He told delegates','Challenging demand stimulus'),('Healey and Callaghan then','The agreement'),('Only about two-thirds','Confidence and the amount drawn'),('Healey also sold','BP shares')],
35:[('It was not a coalition','The pact’s terms'),('On 25 May','The end of the pact'),('The Scottish and Welsh','Nationalist support')],
36:[('North Sea oil','Oil and the external accounts'),('The pound recovered','Economic recovery'),('It also showed',None)],
38:[('He decided against','Waiting for a better moment'),('With the Liberal pact','Weakening parliamentary support')],
39:[('Jack Jones retired','Pressure on union leaders'),('Callaghan wanted','The 5% ceiling')],
41:[('', 'Political damage'),('Returning from','Callaghan and the headline')],
42:[('Wales voted','The referendum results'),('The SNP, angry','The confidence vote'),('A government that','The election follows')],
43:[('', 'The Conservative campaign'),('Callaghan fought back','Labour’s response')],
44:'The result',48:'',49:'',
},
'08':{
4:[('', 'Communities and national identity'),('The two communities','Separation and distrust'),('It is important',None)],
8:[('In January 1967','The civil rights campaign'),('Its methods','Methods and aims')],
10:[('On 14 August','British troops arrive'),('Many Catholics','The initial welcome')],
11:[('The Hunt Report','Reforming policing'),('The B Specials','A new security force'),('The purpose','Purpose and reactions')],
14:[('Attacks on Catholic','Pressure for a split'),('The split at','Officials and Provisionals'),('This was a struggle',None)],
15:'The army’s changing relationship with Catholics',
17:[('342 people','The first raids'),('The textbook judges','Failure and resentment'),('Over the whole period','An unequal impact')],
18:[('The official Widgery','The inquiry and its reception'),('(Much later','The later finding')],
19:'Why Bloody Sunday mattered',
20:[('In March 1972','Direct rule introduced'),('Whitelaw held','Talks and renewed violence')],
22:[('A border poll','The border poll'),('A White Paper','The proposed settlement'),('Assembly elections','Initial electoral support')],
23:[('In November 1973','The power-sharing Executive'),('At Sunningdale','The Council of Ireland'),('Security and some','Powers and implementation')],
27:[('Under Labour','The change in prisoner status'),('New prisoners','Criminalisation and policing'),('Republican prisoners','Protest and the death toll')],
30:[('', 'Emergency legislation'),('Supporters saw','Security and civil liberties'),('The conflict also reached','Attacks on senior figures')],
32:[('Republican prisoners’','Hunger strikes, Brighton and the agreement'),('Chapter 11 returns',None)],
},
'09':{
3:[('Enoch Powell','The leadership field'),('Margaret Thatcher decided','Thatcher’s victory')],
4:'A different kind of leader',
9:[('High inflation','The experience of the 1970s'),('Thatcher offered','A clear remedy')],
10:[('', 'Favourable circumstances'),('Labour’s later',None)],
12:[('Yet her first Cabinet','Traditional Conservatives')],13:'The key economic posts',
16:'Interest rates and demand',17:'Borrowing and public debt',18:'Targets and changing methods',
20:'Income tax and incentives',21:'Shifting tax towards spending',22:'Removing direct controls',
23:'VAT and the initial rise in prices',24:'International pressures',25:'Why sterling strengthened',26:'Pressure on manufacturers',
27:[('In March 1980','Reductions against spending plans'),('However, £325','The net reduction')],
29:'Recession, borrowing and the decision to persist',
30:[('Howe called','Political resistance'),('In March 1981','The economists’ challenge')],
31:[('', 'The case for the Budget'),('Critics reply','The case against')],
36:'Regional and local effects',37:'Political geography',
38:[('British Steel','Steel'),('British Leyland','Leyland'),('The government also','Other rescues'),('The textbook concludes',None)],
40:'Policing, deprivation and trust',
41:[('', 'Competing explanations'),('Thatcher emphasised','The government’s response'),('Different disturbances',None)],
42:[('At a Cabinet meeting','Cabinet resistance'),('Thatcher then','Changing the Cabinet'),('The new Social Democratic','Opposition and the later recovery')],
44:[('Between 1984','Growth and lower inflation'),('These were substantial',None)],
45:[('', 'International recovery and oil'),('Within Britain','Consumption and tax cuts')],
46:'Credit and its risks',47:'Productivity and new industries',
48:[('Fixed commission','The market reforms'),('Electronic trading','New trading methods')],49:'Benefits and geographical limits',
50:'Those who gained',51:'Unemployment and uneven opportunities',
54:'The exchange-rate tension',55:'Raising interest rates',56:'Renewed instability',
59:'The programme expands',60:'Efficiency and less ministerial responsibility',61:'Money from sales',62:'Popular capitalism',
63:[('', 'Jaguar and British Telecom'),('Early trading','The price obtained for BT')],
64:[('', 'Further major sales'),('Electricity restructuring','Electricity and the date boundary')],
65:'Wider share ownership and its limits',67:'The need for regulators',
69:[('The right-to-buy','The right-to-buy rules')],70:'The attraction of ownership',71:'Uneven gains and fewer rented homes',
74:'',75:'',76:'',
},
'10':{
4:[('Can the employer','Production and alternatives'),('How long can workers','The ability to endure'),('A union’s size','Strategic importance')],
5:[('', 'Thatcher’s aims'),('Her opponents','The opposing view')],
8:[('Under Thatcher','A gradual approach'),('The 1980 Act','Cumulative legal change')],
10:[('A flying picket','Flying pickets'),('Secondary action','Secondary action')],
11:[('Its defenders','The case for a closed shop'),('Critics argued','The case against'),('Restricting the closed',None)],
12:'Legal risks for union funds',13:'Ballots and union democracy',
16:[('A departmental','The restriction and its justification'),('Unions challenged','The union challenge')],
20:'The case for closures',21:'The costs to communities',
24:[('It then prepared','Preparation for a long dispute'),('Energy Secretary','Key appointments')],
25:[('If a strike','Pressure on government'),('If stocks','How preparation changed endurance'),('It did not make',None)],
26:[('The NCB’s wider','The wider closure programme'),('Yorkshire action','The strike spreads')],
27:'The scale of threatened contraction',
29:[('Action developed','Area decisions'),('In April','The national-ballot decision')],
31:[('First, it','Working miners’ objection'),('Second, it','The government’s public argument')],
32:[('Continued production','Continuing coal supplies'),('Government preparation',None)],
33:'Picketing and policing',
36:[('The major confrontation','The June confrontation'),('To government supporters','Different reactions')],
37:'What the later prosecutions showed',38:'The battle over public opinion',
39:[('Support groups','Local support'),('Women Against','Women Against Pit Closures')],
41:[('Its members','Why NACODS mattered')],42:'Negotiation preserves production',
45:[('Stocks, alternative','Keeping supplies available'),('Meanwhile, households','Pressure on mining families and the union')],
46:'The return without an agreement',
47:[('But it worked','Preparation and continuing supply'),('The absence','The ballot and public support'),('Legal and police','Law and policing'),('These causes',None)],
51:[('Its failure','Government and managerial authority')],52:'The consequences for coal communities',
53:[('Computerised processes','Technology and new arrangements'),('About 5,500','Dismissals and the dispute')],
54:'Why production continued',
57:[('Legislation restricted','Legal restrictions'),('Unemployment and','Industrial contraction'),('New workplaces','New sectors and organisation'),('Employer decisions',None)],
},
'11':{
4:[('Argentina challenged','The Falklands'),('Britain and China','Hong Kong'),('Within Europe','European decisions'),('These issues',None)],
8:[('Robert Mugabe’s','The nationalist movements'),('A 1979 internal','The internal settlement'),('Giving the government',None)],
9:[('Sanctions, military','Pressure to negotiate'),('Commonwealth discussion','A route to talks')],
10:'Carrington and Lancaster House',
11:[('', 'Agreement and transition'),('Elections in February','Election and independence'),('Keep agreement',None)],
15:[('Recovering the islands','The junta’s motives'),('The junta judged','Calculating Britain’s response'),('That does not mean',None)],
16:[('The government now','The decision facing Britain'),('Foreign Secretary Carrington','The initial government failure')],
17:[('A task force','The military option')],18:'Military pressure and diplomacy',19:'The American response',
20:[('The main campaign','Keeping the force supplied'),('Sea power alone','The link between sea and land forces'),('The operation shows',None)],
21:'The contested sinking of the Belgrano',22:'The cost and outcome',
23:[('Victory supplied','Thatcher’s reputation'),('It also encouraged','Confidence after decline')],
24:'The electoral connection and its limits',
28:'Trust without equal power',29:'Grenada exposes the limits',30:'Libya and support for an ally',
32:'Trident',33:'Cruise missiles and dual-track policy',
34:[('She found him','A potential negotiating partner'),('Opposition to communism',None)],
35:'Reassuring Reagan',36:'Negotiation and disagreement',38:'German reunification',
41:[('Britain’s relatively','Why Britain objected'),('A net contribution','What the dispute concerned')],
42:'The Fontainebleau rebate',
43:[('A more complete','The single-market aim'),('Thatcher could','Why Thatcher supported it')],
44:'Common decisions and reduced veto power',
46:[('She linked this','The argument against centralisation'),('But the same speech','Membership continued')],47:'Divisions within the government',
49:[('Hong Kong Island','Different territorial arrangements'),('That lease','The 1997 deadline')],
50:'Why the legal distinction did not solve the problem',51:'Geography and relative power',52:'The Joint Declaration',
53:[('For residents and businesses','What the commitments meant'),('Assess Thatcher’s policy',None)],
57:[('The issue concerned','The prisoners’ demands'),('The government rejected','Rejection and the blanket protest'),('After the 1980','The 1981 hunger strike')],
58:[('', 'Different reactions'),('Sands’s electoral','The political consequences'),('A government could',None)],
60:'The Brighton bombing',61:'The Anglo-Irish Agreement',
62:[('', 'Cooperation and unionist opposition'),('It did not restore',None)],
63:[('The Falklands','Military action'),('The European rebate','European bargaining'),('Contacts with Reagan','Cold War diplomacy'),('Zimbabwe and Hong Kong','Negotiated transitions')],
64:[('Britain needed allies','Limits within the alliance'),('European cooperation','Shared authority'),('The Cold War’s ending','Change beyond British control'),('In Northern Ireland','Continuing conflict')],
}}

def fragment_range(node, start, end, soup):
    """Copy an exact visible-text range while preserving nested inline tags."""
    output=[];pos=0
    for child in node.contents:
        size=len(child.get_text() if isinstance(child,Tag) else str(child))
        lo=max(start-pos,0); hi=min(end-pos,size)
        if lo<hi:
            if isinstance(child,NavigableString): output.append(NavigableString(str(child)[lo:hi]))
            else:
                clone=soup.new_tag(child.name,attrs=copy.deepcopy(child.attrs))
                for inner in fragment_range(child,lo,hi,soup):clone.append(inner)
                output.append(clone)
        pos+=size
    return output

def replace_para(p, spec, soup):
    text=p.get_text()
    if isinstance(spec,str): spans=[(0,len(text),spec)]
    else:
        cuts=[]
        for anchor,label in spec:
            at=text.index(anchor) if anchor else 0
            cuts.append((at,label))
        assert cuts==sorted(cuts,key=lambda a:a[0]), (text,cuts)
        assert len({at for at,_ in cuts})==len(cuts)
        if cuts[0][0]:cuts.insert(0,(0,None))
        spans=[(at,cuts[i+1][0] if i+1<len(cuts) else len(text),label) for i,(at,label) in enumerate(cuts)]
    created=[]
    for start,end,label in spans:
        tag=soup.new_tag('p' if label is None else 'li')
        for child in fragment_range(p,start,end,soup):tag.append(child)
        if label:
            lead=soup.new_tag('b',attrs={'class':'point-lead','data-added-label':'true'})
            lead.string=label+': '
            tag.insert(0,lead)
        created.append(tag)
    for tag in created:p.insert_before(tag)
    p.decompose()

def wrap_loose_lis(soup):
    for li in list(soup.find_all('li')):
        if li.parent and li.parent.name not in ('ul','ol'):
            ul=soup.new_tag('ul',attrs={'class':'teaching-points'})
            li.insert_before(ul)
            node=li
            while node and (isinstance(node,NavigableString) and not node.strip() or isinstance(node,Tag) and node.name=='li'):
                nxt=node.next_sibling
                ul.append(node.extract())
                node=nxt

def companion(soup):
    changes=[]
    for p in list(soup.find_all('p')):
        # Models are intact prose; these are the explicitly labelled plan blocks.
        lead=p.find('b',recursive=False)
        if not lead:continue
        t=lead.get_text(' ',strip=True)
        if t.startswith(('Point.', 'Counterargument', 'Qualification', 'Evaluation.', 'Further evidence')):
            li=soup.new_tag('li')
            p.insert_before(li)
            li.append(p.extract())
            nxt=li.find_next_sibling()
            while nxt and nxt.name=='p':
                b=nxt.find('b',recursive=False)
                bt=b.get_text(' ',strip=True) if b else ''
                if bt.startswith(('Explanation.', 'Evidence.')):
                    follow=nxt.find_next_sibling();li.append(nxt.extract());nxt=follow
                else:break
            changes.append(t)
        elif t.startswith(('“','Law versus','Government preparation versus','Industrial defeat versus')):
            # Separate diagnostic explanations, not a model answer.
            p.name='li';changes.append(t)
    # Unlabelled developed evidence paragraphs attached to counterarguments.
    for p in list(soup.find_all('p')):
        if p.get_text().startswith(("The TUC's acceptance", "The Bank of England's 1988")):
            p.name='li'
            lead=soup.new_tag('b',attrs={'class':'point-lead','data-added-label':'true'});lead.string='Evidence and its meaning: '
            p.insert(0,lead);changes.append('Evidence and its meaning')
    wrap_loose_lis(soup)
    return changes

reports=[]
for number,plan in plans.items():
    for is_companion in (False,True):
        src=next(p for p in original.glob(number+' - *.html') if ('Recall' in p.name)==is_companion)
        soup=BeautifulSoup(src.read_text(encoding='utf-8-sig'),'html.parser')
        if is_companion:
            changes=companion(soup)
        else:
            paras=list(soup.find_all('p'));changes=[]
            for idx,spec in plan.items():
                p=paras[idx]
                assert not p.find_parent(class_='endnotes')
                changes.append({'paragraph':idx,'start':p.get_text()[:70]})
                replace_para(p,spec,soup)
            wrap_loose_lis(soup)
        dest=work/'candidate'/src.name
        dest.write_text(str(soup),encoding='utf-8')
        reports.append({'file':dest.name,'edits':changes,'new_developed_bullets':len(soup.select('ul.teaching-points > li'))})
(work/'britain_07_11_edits.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps([{k:v for k,v in x.items() if k!='edits'} for x in reports],ensure_ascii=False,indent=2))

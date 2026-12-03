from pathlib import Path
import sys, re, copy, json
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'vendor'))
from bs4 import BeautifulSoup, NavigableString, Tag
SOURCE=W.parent/'previous-releases'/'britain-before-developed-points-20261106'/'Britain'/'Rebuilt teaching course'
TARGET=W/'candidate'

# Each entry gives the original h2/h3/p index, then (start-of-chunk, added label).
# A None label retains prose. All original wording and inline references stay.
MAP={
'02': {
4:[('',None),('Two different things','A narrow margin.'),('Labour’s whips','Keeping MPs together.')],
5:[('','A shrinking majority.')],
6:[('','Limits on legislation.')],
7:[('','Choosing an election date.')],
11:[('',None)],
12:[('',None),('George Brown','Brown and the DEA.'),('James Callaghan','Callaghan and the Treasury.')],
13:[('',None),('But it also served','Managing rivals.'),('The textbook calls',None)],
15:[('',None),('This had advantages.','Keeping the party united.'),('But it could','Slower decisions.')],
16:[('',None),('Wilson relied','The kitchen cabinet.'),('He also created','Committees and reshuffles.')],
19:[('',None),('In 1965','Crosland and Jenkins.'),('Frank Cousins','Cousins and technology.'),('These appointments',None)],
22:[('',None),('Before the 1964 election','A modern public image.'),('When Marcia Williams','Making the contrast memorable.')],
23:[('','Journalists and public meetings.')],
24:[('','A more defensive relationship.'),('So Wilson’s media',None)],
28:[('',None),('Wilson, Brown and Callaghan','Defending the exchange rate.'),('To cut spending','Restricting imports and spending.')],
29:[('',None),('The attack was','Borrowing to defend sterling.'),('Dependence on American support','The foreign-policy cost.')],
31:[('',None),('In 1965 it set up','Prices and incomes.'),('In 1965 Brown published','The National Plan.'),('A Ministry of Technology','Modern industry.'),('Chapter 3 explains',None)],
33:[('',None),('Prescription charges','Welfare.'),('A Race Relations Act','Race relations and immigration.'),('Cigarette advertising','Other reforms.')],
35:[('',None),('Unemployment was','Living standards.'),('The underlying weaknesses','Continuing economic risks.'),('Labour could argue',None)],
36:[('','Rhodesia remained unresolved.')],
39:[('',None),('The way Douglas-Home','A new leadership election.')],
40:[('',None),('Like Wilson','A modern Conservative leader.'),('But the textbook','Difficulty competing with Wilson.'),('The Conservatives fought','A programme without enough appeal.')],
44:[('',None),('In January 1966','Signs that Labour could win.'),('The timing proved','A favourable moment.'),('That shows',None)],
46:[('',None),('He appeared','Confidence and authority.'),('Heath actually','The leadership comparison.'),('Callaghan, a rival',None)],
48:[('',None),('Compare this','Labour’s stronger support.'),('This kind of change','What the swing measures.'),('As in 1964',None)],
52:[('', '')],53:[('', '')],54:[('', '')],56:[('', '')]
},
'03':{
4:[('',None),('The basic objective','The economic aim.'),('Much of the thinking','Crosland’s ideas.')],
5:[('',None),('From growth','Paying for better welfare.'),('Labour argued','Moving beyond stop–go.'),('The textbook calls',None)],
9:[('',None),('So Wilson created','A department for growth.'),('Tension between them','Rival priorities.'),('The problem was not',None)],
11:[('',None),('It set out','Targets and investment.'),('The plan was','The limits of planning.'),('Alongside it','Technology, prices and incomes.')],
13:[('',None),('Faster growth','Growth and imports.'),('With the balance','Protecting the pound.'),('The government had','Alternative choices.'),('But as long',None)],
17:[('',None),('If many people','Defending the fixed rate.'),('A deficit on','External pressure.'),('Confidence was crucial.','A run on the pound.'),('If the reserves','When reserves ran low.')],
19:[('',None),('If British firms','Exports and imports.'),('Whether this improves','Why success was not automatic.'),('The government’s own',None)],
21:[('',None),('Wilson, Brown and Callaghan','Political risks.'),('Devaluation would also','Living standards.'),('Defending $2.80','Dependence on American support.'),('The cost of the choice',None)],
26:[('',None),('But it meant','The end of the growth target.'),('George Brown initially','The DEA loses influence.'),('As the textbook puts',None)],
31:[('',None),('The Treasury adviser','Accepting devaluation.'),('Bank Rate was raised','Supporting the new rate.'),('The same statement','Further restraint.')],
34:[('',None),('He wanted','Wilson’s intended message.'),('Anyone who listened','Why the message backfired.')],
36:[('',None),('For three years','A defeat for credibility.'),('The squeezes of','The cost of defending $2.80.'),('Callaghan resigned','Political consequences.')],
39:[('',None),('Roy Jenkins was','Restoring the external balance.'),('Prescription charges','Welfare and education costs.'),('Defence spending','Overseas commitments.')],
40:[('','Reducing spending and imports.'),('For a time','A delayed recovery.'),('Labour’s 1970 manifesto','The surplus in Labour’s campaign.'),('These are a party’s',None)],
45:[('',None),('The seamen’s strike','The cost of disruption.'),('The Conservatives added','Political pressure for reform.'),('Public opinion seemed',None)],
46:[('','The unions’ position.')],
49:[('',None),('No employer','Union membership.'),('Workers would gain','Unfair dismissal.'),('Where an independent','Recognition and arbitration.'),('Government money','Support for unions.')],
53:[('',None),('James Callaghan','Opposition inside the Cabinet.'),('As time went','The proposals collapse.')],
54:[('','A voluntary settlement.'),('Wilson later','Conflicting judgements.')],
59:[('', '')],60:[('', '')],61:[('', '')]
},
'04':{
6:[('',None),('Attitudes were hostile','Hostile attitudes.'),('Because their private lives','Blackmail.'),('A committee under','An earlier proposal for reform.')],
8:[('',None),('The law was not','Uncertain legal access.'),('Many women sought','Dangerous illegal abortions.')],
10:[('',None),('A marriage that','Marriage breakdown was not enough.'),('The press also','Social stigma.')],
12:[('',None),('Books were treated','Books and the law.'),('Penguin’s acquittal','The rules begin to weaken.')],
18:[('', '')],19:[('', '')],20:[('', '')],
23:[('',None),('In a book','Jenkins’s principle.'),('Promoted to Home Secretary',None)],
25:[('',None),('They were private','Individual sponsors.'),('The Cabinet was divided','A divided Cabinet.'),('MPs were given','A free vote.')],
26:[('',None),('This is where Jenkins','Government help.'),('In his memoirs','Jenkins’s own assessment.'),('That is his own',None)],
31:[('',None),('This applied','The scope of abolition.'),('Opinion polls','Public opposition.'),('Chapter 15',None)],
36:[('',None),('Abortions generally','Where abortions could take place.'),('The Act received','Dates and geographical limits.'),('It did not remove','Limits on the stage of pregnancy.')],
37:[('',None),('First, the inclusion','Doctors’ discretion.'),('Second, it allowed','NHS and private provision.'),('It was not','Medical authorisation remained.'),('The journalist Andrew',None)],
39:[('',None),('Before this','Earlier limits on access.'),('Critics said','Opposition.')],
41:[('',None),('Plays no longer','Ending approval before performance.'),('This was a change','What the Act did not change.')],
43:[('',None),('Adultery, behaviour','How breakdown could be proved.'),('The Act came','Dates and geographical scope.'),('A related Act','Property and women’s position.')],
44:[('','Debate and later divorce rates.'),('Chapter 13',None)],
49:[('',None),('There is evidence','Evidence of cultural change.'),('Many right-wing',None)],
55:[('',None),('Many people with','Religious opposition.'),('Some Labour ministers','Opposition inside Labour.')],
56:[('',None),('In 1964 she launched','Whitehouse’s campaign.'),('Many people mocked','Support for her message.'),('Chapter 16',None)],
57:[('',None),('Christie Davies argued','Criticism of long-term effects.'),('In 1988 Section 28','Section 28.'),('It showed how contested',None)],
60:[('', '')],61:[('', '')],62:[('', '')]
},
'05':{
4:[('',None),('It kept nuclear','Retained global influence.'),('Many of its overseas','Commitments east of Suez.')],
5:[('',None),('They protected','Trade, partners and prestige.'),('They also mattered','American pressure.'),('The problem was cost.',None)],
10:[('',None),('It was a major','Strategic importance.'),('In January 1963','The Federation of South Arabia.'),('The arrangement was','Local opposition.')],
11:[('',None),('In December 1963','The Emergency begins.'),('Two nationalist groups','Nationalist movements.'),('There was fighting','Armed conflict expands.')],
12:[('',None),('In 1964 Britain','Independence and the base.'),('That decision weakened','The Federation loses support.'),('With the Federation','Early withdrawal.')],
15:[('',None),('British policy required','Britain’s condition for independence.'),('On 11 November','Smith declares independence.')],
16:[('',None),('Wilson met Smith','Negotiations without a settlement.'),('A settlement leading','Majority rule came later.'),('Rhodesia showed',None)],
23:[('',None),('If welfare was','The pressure for deeper cuts.'),('On 16 January','The withdrawal announcement.'),('Defence spending was','Spending and regional reaction.'),('The plan concerned','Limits of the withdrawal.')],
30:[('',None),('But it was unequal','Financial dependence.'),('The biggest test','The Vietnam dilemma.'),('The textbook says','Avoiding a troop commitment.'),('When left-wing Labour MPs','The constraint on criticism.')],
35:[('',None),('The EEC was','A common market and customs union.'),('It also had','Shared policies and institutions.'),('Joining would therefore',None)],
36:[('',None),('In early 1967','Building support.'),('But that support','France’s power to block entry.'),('De Gaulle had','Reasons for French opposition.'),('The bid ended','The outcome.')],
41:[('',None),('Cuts, the return','Disappointment among Labour supporters.'),('George Brown resigned','A senior resignation.')],
43:[('',None),('The textbook describes','The parties’ shared approach.'),('Labour tightened','Restrictions and anti-discrimination measures.')],
44:[('',None),('Heath immediately','Heath’s response.'),('But many working-class','Popular support for Powell.'),('The speech brought','Political consequences.'),('It also showed',None)],
46:[('',None),('The statement issued','The Conservative message.'),('Wilson seized','Labour’s response.'),('The textbook explains',None)],
48:[('',None),('Wilson called','Calling the election.'),('It was the first','A younger electorate.')],
51:[('',None),('Wilson campaigned','A subdued campaign.'),('Opinion polls','Labour’s apparent lead.'),('Then bad news arrived.','Late trade figures.'),('England were also','The World Cup claim.'),('Heath won',None)],
52:[('',None),('That does not prove','Polling uncertainty.'),('The late trade figures','Why the economic news mattered.'),('Turnout fell',None)],
56:[('', '')],57:[('', '')],58:[('', '')]
},
'06':{
4:[('',None),('The textbook describes','Heath’s personal style.'),('There was no','Working through the formal machinery.'),('He was firmly','Control of the Cabinet.')],
5:[('',None),('Enoch Powell','Powell on the back benches.'),('Iain Macleod','The loss of Macleod.'),('Reginald Maudling','Maudling’s resignation.'),('Younger ministers',None)],
11:[('',None),('In Britain in this period','Collective bargaining.'),('If unions won','Pay, productivity and costs.'),('If prices rose','Pressure for further wage rises.'),('This possible mechanism',None)],
12:[('',None),('In 1970 he had','The promise to control prices.'),('But the BBC','Accelerating wage inflation.')],
13:[('',None),('It could restrain','The available approaches.'),('In practice governments',None),('Heath had promised','Heath’s difficult position.'),('That combination',None)],
17:[('',None),('The Conservatives had','A Conservative commitment to legislation.'),('The Employment Secretary','Passing the Act.')],
20:[('',None),('Registration in particular','Why unions resisted.'),('Howe himself','Complexity and opposition.')],
22:[('',None),('That did not put','The legal effect of non-registration.'),('But a mass boycott','Why the boycott mattered.'),('When it was used',None)],
23:[('',None),('The rail ballot','The assumption behind ballots.'),('The Act also','Damage to wider cooperation.')],
27:[('',None),('But in 1971','Rolls-Royce in crisis.'),('The government judged','Why the government intervened.')],
28:[('',None),('In June 1971','Support withdrawn.'),('The shop stewards','The work-in.'),('The campaign won','The government reverses course.'),('These rescues',None)],
30:[('',None),('Most of Britain’s electricity','Coal and electricity.'),('If miners stopped','The miners’ bargaining power.'),('That gave',None)],
31:[('',None),('Now they wanted','Pay demands.'),('More militant','Union militancy.'),('When the Coal Board','The strike begins.')],
33:[('',None),('The miners used','Flying pickets.'),('The focus became','Saltley closes.'),('The Home Secretary','The limits of force.')],
34:[('',None),('The miners won','The settlement.'),('Douglas Hurd','The political defeat.'),('It showed',None)],
38:[('',None),('Heath saw','The choice facing Heath.'),('Talks with the TUC','Voluntary agreement fails.'),('On 6 November','Stage I: the standstill.'),('Stage II','Stages II and III.'),('The policy actually',None)],
39:[('',None),('Later supporters','The Thatcherite criticism.'),('The textbook offers','A different reading.'),('It also points','Support at the time.'),('The historian John Campbell',None)],
42:[('',None),('Chapters 1 and 5','The opportunity reopens.'),('Heath played','Winning French support.')],
43:[('',None),('Enoch Powell','Opposition in Parliament.'),('On the key vote','Cross-party support for entry.'),('The detailed legislation','Legislation and entry.')],
44:[('',None),('Economically, Britain','Trade and agriculture.'),('Legally, the European','Community law and sovereignty.'),('It divided Labour','Party divisions.'),('And it did not','Continuing disagreement.'),('The textbook notes',None)],
46:[('',None),('Thatcher, as Education','Education policy.'),('Peter Walker’s','Local government.')],
50:[('',None),('Then, in October','The oil-price shock.'),('This hit Britain',None),('It pushed up','Inflation.'),('And it made','The miners’ stronger position.')],
52:[('',None),('The historian Peter Clarke',None),('Gormley suggested','The attempted compromise.'),('The Coal Board','The overtime ban.'),('Because Stage III','A test of government authority.')],
54:[('',None),('To save coal','Restricting electricity.'),('The textbook says','The effect on production.'),('Output did not fall','Why output fell by less.'),('In February 1974','The strike and election.')],
57:[('',None),('Neither main party','The appeal of the Liberals.'),('Enoch Powell','Powell’s intervention.'),('Powell returned',None)],
58:[('',None),('The Conservatives won','Votes and seats.'),('Under first past','How the electoral system worked.'),('Heath tried','The attempt to remain in office.'),('Wilson quickly','The miners’ settlement.')],
60:[('', '')],61:[('', '')],62:[('', '')],63:[('', '')]
},
}

def text_range(root, lo, hi):
    pos=0
    def visit(node):
        nonlocal pos
        if isinstance(node,NavigableString):
            s=str(node); a=pos; pos+=len(s)
            return NavigableString(s[max(0,lo-a):max(0,min(len(s),hi-a))]) if hi>a and lo<pos else None
        result=copy.copy(node); result.clear()
        for child in node.contents:
            new=visit(child)
            if new is not None: result.append(new)
        return result if result.contents else None
    result=[]
    for child in root.contents:
        new=visit(child)
        if new is not None: result.append(str(new))
    return ''.join(result)

def format_p(p, spec):
    txt=p.get_text()
    starts=[0]
    for marker,label in spec[1:]:
        start=txt.find(marker,starts[-1]+1)
        assert start>=0,(txt,marker)
        starts.append(start)
    starts.append(len(txt))
    out=[]; in_list=False
    for i,(_,label) in enumerate(spec):
        html=text_range(p,starts[i],starts[i+1])
        if label is None:
            if in_list: out.append('</ul>'); in_list=False
            attrs=''.join(f' {k}="{" ".join(v) if isinstance(v,list) else v}"' for k,v in p.attrs.items())
            out.append(f'<p{attrs}>{html}</p>')
        else:
            if not in_list: out.append('<ul class="teaching-points">'); in_list=True
            lead=f'<b class="point-lead" data-added-label="true">{label}</b> ' if label else ''
            out.append(f'<li>{lead}{html}</li>')
    if in_list: out.append('</ul>')
    return ''.join(out)

def edit_file(f):
    raw=f.read_text(encoding='utf-8')
    soup=BeautifulSoup(raw,'html.parser')
    indexed=soup.find_all(['h2','h3','p'])
    ps=soup.find_all('p')
    rawps=list(re.finditer(r'<p\b[^>]*>.*?</p>',raw,re.S))
    assert len(ps)==len(rawps),(f,len(ps),len(rawps))
    plans={}
    if 'Recall and reasoning' not in f.name:
        for index,spec in MAP[f.name[:2]].items():
            p=indexed[index]; assert p.name=='p',(f,index,p.name)
            plans[id(p)]=(format_p(p,spec),index)
    else:
        # Plan components become developed list entries; finished prose remains prose.
        for index,p in enumerate(indexed):
            if p.name!='p' or p.find_parent(class_='endnotes'): continue
            b=p.find('b',recursive=False)
            if b and b.get_text(strip=True) in {'Point.','Explanation.','Counterargument — point.','Evidence.','Evidence and link for this qualification.','Evidence and link for the qualification.','Qualification.'}:
                plans[id(p)]=(format_p(p,[('','')]),index)
        # Independent explanatory cases and the election sketch, not model prose.
        extras={'02':{5:'Cabinet management.',6:'Reading vote totals.'},'03':{5:'Why devaluation happened.',6:'How restraint supported exports.'},'04':{4:'Who passed the reforms.',5:'Explaining rising divorce.'},'05':{5:'Retreat and retained influence.',6:'The limits of election evidence.',20:'Evidence and link.',50:'Evidence and link.'},'06':{5:'Registration and the law.',6:'The timing of the oil shock.',7:'Votes and seats.'}}
        for index,label in extras[f.name[:2]].items():
            p=indexed[index]; plans[id(p)]=(format_p(p,[('',label)]),index)
    changes=[]
    for p,m in reversed(list(zip(ps,rawps))):
        if id(p) in plans:
            replacement,index=plans[id(p)]
            raw=raw[:m.start()]+replacement+raw[m.end():]
            changes.append(index)
    pattern=r'(<ul class="teaching-points">(?:(?!</ul>).)*?)</ul>\s*<ul class="teaching-points">'
    while re.search(pattern,raw,re.S):
        raw=re.sub(pattern,r'\1',raw,flags=re.S)
    if f.name=='04 - Recall and reasoning.html':
        # Keep each claim and its explanation together as one developed point.
        raw=re.sub(r'(<li><b>(?:Point\.|Counterargument — point\.)</b>(?:(?!</li>).)*?)</li><li><b>Explanation\.</b>',r'\1 <b>Explanation.</b>',raw,flags=re.S)
        # Permit natural three-line page continuations instead of sparse spill pages.
        raw=raw.replace('<li><b>Point.</b>','<li class="long-point"><b>Point.</b>').replace('<li><b>Counterargument — point.</b>','<li class="long-point"><b>Counterargument — point.</b>')
    if f.name=='06 - Recall and reasoning.html':
        # Keep this section kicker with its heading and explanation.
        raw=raw.replace('<section class="part"><div class="kicker">Changing the question','<section class="part pb"><div class="kicker">Changing the question')
    (TARGET/f.name).write_text(raw,encoding='utf-8')
    return sorted(changes)

if __name__=='__main__':
    log={}
    for f in sorted(SOURCE.glob('0[2-6] - *.html')):
        if f.name[:2] not in MAP: continue
        log[f.name]=edit_file(f)
    (W/'britain_02_06-edit-log.json').write_text(json.dumps(log,indent=2),encoding='utf-8')
    print(json.dumps(log,indent=2))

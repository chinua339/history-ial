from pathlib import Path
from html import escape
import json, re, shutil, hashlib

ROOT = Path.cwd()
WORK = Path(__file__).parent
BANK = ROOT/'01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank'
COURSE = ROOT/'01 Unit 1 - Britain 1964-90/99 Reading Views and Course Sources'
data = json.loads((BANK/'entries.json').read_text(encoding='utf-8'))
assert len(data['entries']) == 60, 'Inspect the bank before applying this one-time update.'
for f in [BANK/'entries.json', *BANK.glob('My Britain Revision Bank.*')]:
    dest=WORK/'before'/f.relative_to(ROOT)
    dest.parent.mkdir(parents=True,exist_ok=True)
    if not dest.exists(): shutil.copy2(f,dest)

# Selected evidence from already studied passages. Future Chapter 07 sections are not included.
groups = [
('reforms1960s','Private lives and social reform', '04 - Private lives and the permissive society.html',[
('1965–67','Jenkins and the opportunity for reform',
'Roy Jenkins became Home Secretary in December 1965. He supported private members’ bills and helped provide parliamentary opportunities for reform; MPs often had a free vote.',
'Explain how long-running campaigns became law when sympathetic ministers and MPs created political opportunities.',
'Jenkins did not personally introduce every reform. Individual sponsors and campaigners mattered, and the divorce legislation passed after he left the Home Office.'),
('1965; 1969','Hanging for murder: suspension then permanent abolition',
'Sydney Silverman’s private member’s bill suspended the death penalty for murder in Great Britain in 1965; abolition became permanent in 1969.',
'Show a major change in punishment and the willingness of Parliament to reform despite substantial public opposition.',
'This did not abolish every capital offence or cover the whole UK. The 1965 Act preceded Jenkins becoming Home Secretary.'),
('1967','Sexual Offences Act: limited decriminalisation',
'Leo Abse’s legislation partly decriminalised sexual acts between consenting men aged 21 or over in private in England and Wales.',
'Show that a significant legal protection could coexist with narrow conditions and continuing social hostility.',
'The armed forces and merchant navy were excluded. This was not equal treatment across ages, places or the whole UK.'),
('1967 Act; effective 1968','Abortion Act and medical authorisation',
'David Steel’s Act allowed abortion on specified grounds, generally requiring the good-faith agreement of two doctors and treatment in an NHS hospital or approved place.',
'Explain how reform expanded access to legal medical treatment and addressed harm from unsafe illegal abortions.',
'It was not abortion on demand or an unrestricted right at any stage of pregnancy; it did not extend to Northern Ireland.'),
('1967','Family Planning Act',
'Local health authorities gained wider powers to provide contraceptive services without the former restrictions of medical or marital status.',
'Connect legal reform to greater control over reproduction and opportunities for women.',
'Giving authorities powers did not guarantee uniform provision or an immediate change in public attitudes.'),
('1968','Theatres Act',
'The Act ended the Lord Chamberlain’s prior censorship of plays, so theatrical performances no longer required that office’s advance approval.',
'Use a specific example of reduced state control over cultural expression.',
'Other laws still applied. Film and broadcasting had separate systems of regulation.'),
('1969 Act; effective 1971','Divorce Reform Act',
'Irretrievable breakdown became the single ground for divorce in England and Wales. Separation could establish it after two years with consent or five years without consent.',
'Explain how the law made it easier to end marriages that had broken down even without proving a traditional matrimonial offence.',
'Divorce was already possible. The reform did not create immediate divorce on request or itself explain all later increases in divorce.'),
('1960s onwards','Legal change and changing attitudes',
'The reforms altered people’s legal options, while continuing opposition and Mary Whitehouse’s campaigns showed that public attitudes changed unevenly.',
'Weigh substantial legal change and benefits to affected groups against slower, uneven changes in behaviour and opinion.',
'Do not assume a law proves majority approval, or that continuing opposition made the legal reform insignificant.'),
]),
('world1970','Britain’s world role and the 1970 election','05 - Britain in the world and the 1970 defeat.html',[
('1966 decision; November 1967 withdrawal','Aden: resistance and retreat',
'Britain announced in 1966 that it would abandon its long-term military base on independence. Amid nationalist conflict and the collapse of its intended federation, British forces left in November 1967.',
'Connect local resistance with the cost of maintaining Britain’s overseas position.',
'Distinguish the decision from departure. Withdrawal reduced an unsustainable commitment as well as ending British control.'),
('1965; talks in 1966 and 1968','Rhodesia and the limits of sanctions',
'Ian Smith’s white-minority government issued UDI in November 1965. Wilson rejected it, ruled out military intervention and used sanctions; the Tiger and Fearless talks failed to secure a settlement.',
'Demonstrate limits on Britain’s ability and willingness to impose its preferred political outcome.',
'Sanctions and negotiations were actions, but they did not end minority rule during Wilson’s 1964–70 government.'),
('1964–70; January 1968','Healey and defence cuts',
'As Defence Secretary, Denis Healey reduced expensive commitments. The TSR-2 project was cancelled, and the January 1968 cuts included cancellation of the planned American F-111 purchase.',
'Link financial weakness and competing domestic priorities to reduced military ambitions.',
'Defence Secretary in 1964–70 is different from Healey’s later role as Chancellor. The disputed 6%-to-4% defence-spending figure is not used here.'),
('1964–70','Reduced global reach, continuing influence',
'Britain retained Polaris nuclear forces, NATO membership, its permanent UN Security Council seat and Hong Kong. Wilson also avoided sending combat troops to Vietnam despite US pressure.',
'Qualify an argument that retreat east of Suez meant the complete disappearance of British power or independent choice.',
'These assets did not restore the worldwide conventional military reach Britain was giving up; US financial support constrained freedom of action.'),
('1967','Wilson’s EEC application and the French veto',
'Labour sought entry to the EEC’s large market as an economic opportunity and a new focus for influence. De Gaulle blocked the bid in November 1967; admission required agreement from all existing members.',
'Explain both the turn towards Europe and the limits on Britain’s ability to secure its preferred international position.',
'The application failed, but Britain did not abandon the aim. Entry happened under Heath in 1973.'),
('20 April 1968','Powell’s speech and Heath’s response',
'Enoch Powell’s Birmingham speech attacked immigration policy. Heath dismissed him from the Shadow Cabinet, while public demonstrations and correspondence showed substantial support for Powell.',
'Show tensions within Conservatism and between party leadership and some voters.',
'Support for Powell does not establish how many votes his intervention changed in the 1970 election.'),
('January–June 1970','Selsdon, Labour’s record and campaign pressure',
'Selsdon Park helped present Heath as offering firmer government and a smaller state role. Labour’s earlier austerity, devaluation and union-policy retreat weakened its record; late adverse trade figures damaged its recovery message.',
'Explain how accumulated disappointment could combine with an opposition alternative and short-term campaign events.',
'Selsdon did not mean Heath rejected the welfare state. Claims that the World Cup result decided the election are speculative.'),
('18 June 1970','Heath wins a majority of 30',
'Conservatives won about 46.4% of the vote against Labour’s 43.1%, gaining a conventional Commons majority of 30. Labour had won about 48% and a majority of 96 in 1966.',
'Support a comparison of Labour’s strengthened position in 1966 with its defeat after a full governing record.',
'National vote changes cannot identify individual voter transfers or establish the main cause of defeat by themselves.'),
]),
('heath1974','Heath: intervention, unions and Europe','06 - Heath in power 1970-74.html',[
('1970','Heath’s programme',
'Heath promised less intervention and fewer industrial rescues, a legal framework for industrial relations, and entry to the EEC.',
'Set criteria for judging his government: compare later policy and outcomes with these initial aims.',
'The aims differed from the actual record. EEC entry succeeded while the domestic programme encountered major reversals.'),
('1971–72','Rolls-Royce and Upper Clyde',
'The government nationalised Rolls-Royce’s aero-engine business in 1971. After initially refusing support to Upper Clyde Shipbuilders, it reversed course by February 1972 following the work-in campaign.',
'Show intervention to protect strategic industry and jobs despite the promise not to rescue failing firms.',
'The reversal was a failure to maintain the original policy, not proof that rescuing an important business had no benefits.'),
('1971','Industrial Relations Act and the NIRC',
'The Act created the National Industrial Relations Court, a registration system linked to union legal protections, powers for ballots and cooling-off procedures in serious disputes, and individual employment rights.',
'Explain Heath’s attempt to bring industrial relations within an enforceable legal framework.',
'Unregistered unions were not outside the law. The Act combined restrictions with rights, including protection against unfair dismissal.'),
('1971–72','Resistance undermined the legal framework',
'The TUC encouraged unions not to register, and many employers avoided the court to preserve workplace relations. In the 1972 rail ballot, members voted about six to one to continue action.',
'Explain why legal powers failed to produce the cooperation or moderation the government expected.',
'The Act existed and had legal force; political ineffectiveness did not mean it could act only against registered unions.'),
('July 1972','The Pentonville Five',
'Five dock shop stewards were imprisoned for contempt of court. Their imprisonment escalated industrial resistance, and their release followed the Official Solicitor’s intervention through the courts.',
'Show how using the new legal machinery could intensify conflict and damage government authority.',
'Distinguish the legal process of release from the political pressure surrounding it.'),
('January–February 1972','The first miners’ strike and Saltley',
'Flying pickets and wider worker support helped close the Saltley coke depot near Birmingham in February. Falling fuel stocks and power cuts increased pressure, and miners secured a large pay settlement.',
'Explain why an organised union in a strategically important industry could force government concessions.',
'Saltley alone did not cause the whole defeat. Flying pickets are a tactic; a wildcat strike means action without official union authorisation.'),
('1971–72','The Barber boom',
'Tax cuts, higher allowances and easier credit encouraged demand. The March 1972 dash for growth sought to reduce unemployment, which had exceeded one million, but added pressure on prices and imports.',
'Explain how the government’s own expansionary policy contributed to the difficulties it later tried to control.',
'Inflation also reflected wage and international price pressures. The standard income-tax cut of 2.5 percentage points was separate from changes in Bank Rate.'),
('April 1971; June 1972','Bank Rate and a floating pound',
'Bank Rate fell from 7% to 6% on 1 April 1971. After disruption and a temporary realignment of international exchange rates, sterling was allowed to float on 23 June 1972.',
'Distinguish cheaper borrowing from exchange-rate policy, and explain how a falling pound could make imports dearer.',
'Do not confuse Bank Rate with income tax, or describe sterling as continuously pegged at $2.40 throughout the whole Heath government.'),
('November 1972 onwards','The statutory pay-and-price U-turn',
'After voluntary negotiations failed, Heath imposed a pay-and-price standstill in November 1972. Later stages used a Pay Board and Price Commission to limit increases.',
'Show the reversal of his original rejection of an incomes policy and the conflict between growth, unemployment and inflation.',
'A change of policy can be judged as adaptation to pressure as well as abandonment of an original promise.'),
('1971 approval; 1972 Act; 1973 entry','Britain joins the EEC',
'Heath won Pompidou’s support in 1971. Labour rebels led by Roy Jenkins helped the October 1971 vote of principle; the European Communities Act followed in 1972, and entry on 1 January 1973.',
'Use a clear lasting achievement alongside Heath’s domestic difficulties: closer European trade and participation in Community institutions.',
'Entry was not in 1971. A larger market offered opportunities but did not automatically eliminate Britain’s trade or economic problems.'),
('October 1973–February 1974','Oil, overtime ban, three-day week and strike',
'The oil shock began in October 1973; miners imposed an overtime ban in November. Electricity restrictions took effect in January 1974, before the full miners’ strike in February.',
'Explain how an external energy shock and a pay dispute combined to threaten production and government authority.',
'The full February strike did not cause the initial introduction of the three-day week. Coal conservation was already necessary during the overtime ban.'),
('February–March 1974','Who governs Britain? and a hung parliament',
'Heath sought electoral backing but won 297 seats to Labour’s 301, despite a slightly higher vote share: 37.9% against 37.2%. Talks with Liberal leader Jeremy Thorpe failed; Wilson formed a minority government in March.',
'Explain how the failure to secure a majority turned an industrial and economic crisis into a change of government.',
'Labour did not win a majority in February. Votes and seats measure different things under first past the post.'),
('1970–74','Continuity in education',
'Thatcher, as Education Secretary, approved most local comprehensive-school plans and supported the Open University inherited from Labour, although her government restored local discretion over reorganisation.',
'Qualify claims of complete policy difference between Labour and Heath: practical continuity could coexist with disagreement over principles.',
'Comprehensive expansion did not mean every school became non-selective. The Open University’s first teaching in 1971 followed its creation under Labour.'),
]),
('labour1974','Labour’s return and the Social Contract','07 - Wilson and Callaghan 1974-79.html',[
('March–October 1974','Settlement, second election and a majority of three',
'Wilson settled the miners’ dispute after returning in March. In October Labour won 319 seats and a majority of three; its vote share rose from 37.2% to 39.3%, while the Conservatives fell from 37.9% to 35.8%.',
'Explain why Wilson sought a second election and how his promise of cooperation secured only a narrow parliamentary advantage.',
'A majority of three was vulnerable to losses and rebellions. It did not represent overwhelming electoral enthusiasm.'),
('1974–76','Wilson’s team and a less interfering style',
'Wilson called himself a centre half, coordinating rather than constantly leading. Healey was Chancellor, Callaghan Foreign Secretary, Jenkins Home Secretary and Michael Foot Employment Secretary.',
'Connect policy to the people responsible: Healey at the Treasury and Foot as the link with the unions.',
'Less interference did not mean no authority. Wilson could still be effective in the Commons and limit ministers’ ambitions.'),
('February 1975; April 1976','Changes of party and government leadership',
'Thatcher replaced Heath as Conservative leader in February 1975. Callaghan succeeded Wilson as Prime Minister in April 1976.',
'Keep the leaders and dates straight when following the later stages of the Social Contract.',
'Thatcher becoming party leader did not make her Prime Minister in 1975. The later transfer of power in 1979 has not yet been studied in this session.'),
('1974 onwards','The Social Contract: the exchange',
'Labour offered union-friendly legislation, improved workers’ rights and social policies in exchange for voluntary restraint over wage demands. Foot helped negotiate cooperation with union leaders.',
'Explain why Labour hoped cooperation could restrain inflation while preserving its relationship with organised labour.',
'It was an informal political bargain, not a single Act or a guarantee that every union member would accept restraint.'),
('1974','Repeal and restored union protections',
'The Trade Union and Labour Relations Act repealed Heath’s Industrial Relations Act, abolished the NIRC and restored legal immunities for defined industrial action in trade disputes.',
'Provide a concrete concession offered to rebuild trust with the unions.',
'Immunities did not legalise every form of conduct. Defined civil protections were not blanket immunity from criminal law.'),
('1974–75','ACAS and employment protection',
'ACAS began operating in September 1974 to help employers and unions resolve disputes through independent advice and conciliation. The Employment Protection Act 1975 extended workers’ rights.',
'Explain Labour’s combination of stronger workplace rights with institutions encouraging negotiated settlement.',
'ACAS assisted both sides rather than acting as a union advocate. Its statutory status began in January 1976.'),
('1974–75','Cabinet limits on union and left-wing demands',
'Jenkins helped block proposals allowing pickets to stop vehicles and limited closed-shop concessions. Wilson rejected Benn’s proposal to nationalise the top 25 firms and moved him from Industry to Energy in 1975.',
'Qualify claims that Labour simply granted every union or left-wing demand.',
'Different proposals met different limits: do not replace these examples with the vague claim that closed shops were monitored.'),
('March 1974 Budget','Healey’s 83% top income-tax rate',
'Healey raised the top income-tax rate from 75% to 83% for 1974–75. This was a marginal rate applying to the highest slice of very high taxable incomes.',
'Distinguish Labour’s later tax increases from the earlier Barber cuts and explain the redistributive direction of policy.',
'It was not 83% of everyone’s total wages. The rate alone does not establish how much tax policy contributed to changes in inflation.'),
('1975–76','Jack Jones and the £6 limit',
'Jack Jones of the TGWU promoted a voluntary maximum rise of £6 in weekly pay, accepted by the TUC in 1975. The national policy covered public and private sectors; those earning £8,500 or more were to receive no rise.',
'Show that unions eventually delivered restraint, allowing Foot to resist the Treasury’s preference for statutory controls.',
'It was a maximum increase, not a guaranteed award or total weekly wage. Agreement was backed by union influence and government pressure.'),
('1975–76','Inflation fell, but remained high',
'The twelve-month inflation rate peaked at about 27% in 1975 and was about 15% by the end of 1976, above the roughly 10% the Treasury had hoped for.',
'Support a judgement of partial improvement rather than either complete failure or full economic recovery.',
'The 27% is a peak, not the 1975 annual average. Pay restraint contributed, but the whole fall cannot be attributed to the Social Contract alone.'),
('1977–78','The 10% guideline and the firefighters',
'The government’s 10% pay guideline applied to both public and private sectors. The national firefighters’ strike ran from November 1977 to January 1978: a 30% demand ended in a 10% settlement.',
'Use the dispute in both directions: conflict revealed dissatisfaction, while the settlement showed the government maintaining its guideline.',
'Government control was more direct over public pay, but the guideline was not exclusively public-sector policy. The pay guideline is distinct from the earlier 10% inflation objective.'),
('1974–78','Partial success, growing strains',
'Legal concessions came before effective wage restraint. Cooperation improved in 1975–77, but by 1978 several years of restraint increased pressure for larger rises and free collective bargaining.',
'Judge the Social Contract as useful for a time but dependent on union leaders persuading members to accept restraint.',
'Growing strain is not the same as saying there was no cooperation. The later Winter of Discontent and the 1979 defeat still require study.'),
]),
]

new=[]
for group,title,source,rows in groups:
    for date,name,evidence,use,limit in rows:
        new.append(dict(id=f'B{61+len(new):02}',session='2026-11-18',section=group,date=date,title=name,evidence=evidence,use=use,limit=limit,source=str((COURSE/source).relative_to(ROOT))))
data['entries'].extend(new)
data['updated']='2026-11-18'
data['coverage']='Chapters 01–06 and the studied Chapter 07 material on the 1974 return, leadership and Social Contract through 1978. The remainder of Chapter 07 is pending.'
data['update_note']='Consolidates previously studied Chapters 04–06 and the 18 November discussion; inclusion does not establish mastery or add study hours.'
old_limit=data['entries'][53]['limit']
data['entries'][53]['limit']='The January 1968 announcement preceded implementation, largely by the end of 1971. Hong Kong and other obligations remained; the decision did not remove every British commitment east of Suez.'
(BANK/'entries.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

html=(BANK/'My Britain Revision Bank.html').read_text(encoding='utf-8')
html=html.replace('Updated 8 November 2026','Updated 18 November 2026')
html=re.sub(r'<div class="summary">.*?</div>',f'<div class="summary"><p><b>{len(data["entries"])} cumulative entries.</b> Chapters 01–06 and the Chapter 07 material studied so far: Labour’s return, leadership and the Social Contract through 1978. Later Chapter 07 sections will be added after study.</p></div>',html,count=1,flags=re.S)
html=html.replace(escape(old_limit),escape(data['entries'][53]['limit']))
html=html.replace('These points were explained in discussion; the later topics have not yet been studied in full.','These are retained explanations from earlier sessions; later sections below extend the coverage.')
table_end=html.index('</tbody></table>')
extra_rows='<tr><td>1970</td><td>43.1%</td><td>46.4%</td><td>7.5%</td><td>Conservative 30</td></tr><tr><td>February 1974</td><td>37.2%</td><td>37.9%</td><td>19.3%</td><td>No overall majority</td></tr><tr><td>October 1974</td><td>39.3%</td><td>35.8%</td><td>18.3%</td><td>3</td></tr>'
html=html[:table_end]+extra_rows+html[table_end:]
html=html.replace('<th>Labour majority</th>','<th>Commons majority</th>',1)
addition=''
for group,title,source,rows in groups:
    addition+=f'<section class="topic" id="{group}"><div class="topic-opening"><h2>{escape(title)}</h2><p class="small">Added 18 November 2026 from material already studied. Evidence, use and limits.</p></div>'
    for entry in [x for x in new if x['section']==group]:
        addition+=f'<article class="bank-entry" id="{entry["id"]}"><div class="entry-date">{escape(entry["date"])}</div><h3>{entry["id"]} | {escape(entry["title"])}</h3><p><b>Evidence.</b> {escape(entry["evidence"])}</p><p><b>Use.</b> {escape(entry["use"])}</p><p><b>Limit.</b> {escape(entry["limit"])}</p></article>'
    addition+='</section>'
marker=html.rfind('<section')
html=html[:marker]+addition+html[marker:]
links=' · '.join(f'<a href="#{g}">{escape(t)}</a>' for g,t,_,_ in groups)
html=re.sub(r'(<p class="topic-list">.*?)(</p>)',lambda m:m[1]+' · '+links+m[2],html,count=1,flags=re.S)
source_add='<p>18 November additions use Chapters 04–07 and their underlying source notes. Later Chapter 07 sections are pending; this is a selective personal bank, not a new full historical audit.</p><ul>'
for _,title,source,_ in groups:
    source_add+=f'<li><a href="{(COURSE/source).as_uri()}">{escape(title)}</a></li>'
for title,url in [
('Bank Rate cut, April 1971','https://www.bankofengland.co.uk/-/media/boe/files/annual-report/1972/boe-1972.pdf'),
('Floating sterling, June 1972','https://api.parliament.uk/historic-hansard/commons/1972/jun/23/lb-sterling'),
('Healey’s March 1974 tax rates','https://api.parliament.uk/historic-hansard/commons/1974/mar/26/income-tax-rates'),
('1975 pay policy and the £8,500 cutoff','https://api.parliament.uk/historic-hansard/commons/1975/jul/24/remuneration-charges-and-grants-bill-2'),
('1977 pay policy: both sectors','https://hansard.parliament.uk/commons/1977-11-14/debates/a977bc47-4e0e-465f-871f-71305db75b90/WrittenAnswers')]:
    source_add+=f'<li><a href="{url}">{escape(title)}</a></li>'
source_add+='</ul>'
html=html.replace('<p>The existing Essential Evidence Bank remains',source_add+'<p>The existing Essential Evidence Bank remains')
(BANK/'My Britain Revision Bank.html').write_text(html,encoding='utf-8')
assert len(set(x['id'] for x in data['entries']))==len(data['entries'])
report=dict(entries_before=60,entries_added=len(new),entries_after=len(data['entries']),new_ids=[new[0]['id'],new[-1]['id']],original_entries_changed=['B54: removed superseded unstudied status, clarified retained commitments'],scope=data['coverage'])
(WORK/'update-manifest.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report))

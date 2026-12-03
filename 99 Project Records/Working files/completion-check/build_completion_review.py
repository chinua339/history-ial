from pathlib import Path
import json,re,html,hashlib,shutil
from urllib.parse import quote,unquote,urlparse

R=Path(__file__).resolve().parents[2]
W=Path(__file__).resolve().parent
OUT=Path(r'C:\Users\chinu\Documents\Codex\2026-11-01\edexcel-functional-skills-ial-whi041c-component-2\outputs')
OUT.mkdir(parents=True,exist_ok=True)
NAME='Britain and Russia - Independent completion review - 2026-11-02.html'
manifest=json.loads((W/'manifest.json').read_text())
old=json.loads((R/'work/russia-full-check/audit-findings.json').read_text(encoding='utf-8'))
S={
'comps':('Education Secretary, Hansard, 4 February 1976','https://hansard.parliament.uk/Commons/1976-02-04/debates/658f16e6-b719-4917-a812-836267da4ac1/EducationBill'),
'budget':('Bank of England, March 1981 economic commentary','https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1981/economic-commentary-qb-1981-q1.pdf'),
'rolls':('Rolls-Royce company history','https://www.rolls-royce.com/about/our-history'),
'sales':('Government privatisation dates, Hansard, 9 December 1993','https://api.parliament.uk/historic-hansard/written-answers/1993/dec/09/privatised-companies'),
'death':('Murder (Abolition of Death Penalty) Act 1965','https://www.legislation.gov.uk/ukpga/1965/71/pdfs/ukpga_19650071_en.pdf'),
'death2':('House of Lords Library, abolition of capital punishment','https://lordslibrary.parliament.uk/research-briefings/lif-2015-0044/'),
'he':('Commons Library RP04/08, p. 51, higher-education participation series','https://researchbriefings.files.parliament.uk/documents/RP04-08/RP04-08.pdf'),
'crime':('UK Parliament, Crimes of the century','https://www.parliament.uk/business/publications/research/olympic-britain/crime-and-defence/crimes-of-the-century/'),
'thatcher':('Parliament: Margaret Thatcher, government career','https://members.parliament.uk/member/953/career'),
'quote':('BBC interview, 17 December 1984, Thatcher Foundation transcript','https://www.margaretthatcher.org/document/105592'),
'leave':('USSR decree 677, 22 August 1989, amended 21 December 1989 (historical text mirror)','https://rubitnet.ru/USSR/Normative-legal-acts-of-the-USSR/usr_15845.php'),
'quota':('IPU report on the 1989 USSR Congress elections','https://data.ipu.org/election-summary/HTML/1263_89.htm'),
'cattle':('Molotov, September 1953 Central Committee speech, citing Khrushchev figures (translated primary text)','https://www.revolutionarydemocracy.org/rdv25n2/molotov.htm'),
'andropov':('CIA contemporary assessment, December 1983: USSR consumer policy','https://www.cia.gov/readingroom/docs/19831201.pdf'),
'education':('Archival research on Soviet education reform, Contemporary European History','https://www.cambridge.org/core/journals/contemporary-european-history/article/almighty-soros-education-reform-and-foreign-influence-in-postsoviet-russia/907C5D74DE22C8B0C556755C9C6DFF22'),
'alcohol':('Bhattacharya, Gathmann and Miller: campaign and mortality research','https://pmc.ncbi.nlm.nih.gov/articles/PMC3818525/'),
'women':('Molyneux, The Woman Question in the Age of Perestroika, 1990','https://newleftreview.org/issues/i183/articles/maxine-molyneux-the-woman-question-in-the-age-of-perestroika.pdf'),
'imf':('US State Department, contemporary memorandum, 30 September 1976','https://history.state.gov/historicaldocuments/frus1969-76ve15p2Ed2/d242'),
'union':('Department for Business and Trade, historical union-membership series','https://www.gov.uk/government/statistics/trade-union-statistics-2024/trade-union-membership-uk-1995-to-2024-statistical-bulletin'),
'falklands':('National Army Museum: British Army and the Falklands War','https://www.nam.ac.uk/explore/british-army-and-falklands-war'),
}
issues=[]
def add(i,p,k,where,change,evidence,links=(),items=()):
 issues.append(dict(id=i,priority=p,kind=k,where=where,correction=change,evidence=evidence,links=list(links),items=list(items)))

add('R01',1,'Incomplete correction — old F02','Russia 4.1 p. 3 body; Bank 4.1d p. 24',
'The body still describes 178m and 394m square metres as annual housing construction in 1951 and 1961. Use five-year totals for 1951–55 and 1961–65 throughout, as the corrected Must know box already does. Specify the official table’s non-collective-farm construction category. Change Bank 4.1d’s date heading so it covers the evidence through 1965.',
'USSR 1967 statistical handbook, printed p. 249 (PDF p. 241), already supplied in the first Russia review. The textbook printed p. 95 contains the original annual/period error.',items=['4.1d'])
add('R02',1,'Incomplete qualification — old F03','Russia 1.3 pp. 2, 8; 3.2 pp. 3, 6, 8; answer guide p. 3 (June 2025 Q3); Bank C6 p. 3',
'The disputed two-million political-prisoner release claim survives in memorisation boxes, a source-context list, recall answers, the guide and C6. Apply the safer distinction already in the revised bodies: the 1953 amnesty mainly concerned non-political prisoners; later releases and rehabilitation affected political prisoners. Do not retain an unexplained two-million total in shortened tables either.',
'First review F03: textbook printed p. 31 versus archival prisoner categories and amnesty records. This is a source/category problem, not a claim that the textbook never printed the figure.',items=['C6'])
add('R03',1,'Incomplete correction — old F05','Russia 1.2 p. 6 Must know',
'Replace Party-only candidates with one approved candidate per seat, Communist or approved non-Party. The body, recall answer and Bank 1.2e have already been corrected.',
'1937 election appeal and the constitutional-election evidence linked in first review F05.',items=['1.2e'])
add('R04',1,'Incomplete qualification — old U03','Russia 1.2 p. 1 timeline and p. 2 body',
'Do not label the whole 1923–25 recruitment drive the Lenin Enrolment. Distinguish the 1924 Lenin Enrolment (about 250,000 admissions by June) from the wider growth over 1923–25. The new Must know box and Bank C3 now make this distinction; apply it to the timeline and prose.',
'First review U03 and the now-corrected Bank C3; textbook printed pp. 21–22 supplies the wider-period figure.',items=['C3'])
add('R05',1,'Incomplete qualification — old U05','Russia 4.2 p. 2 Must know',
'The box still says that by 1926 50% of Moscow marriages ended in divorce. Replace it with the one-year ratio of divorces to marriages registered in Moscow in 1926, as in the corrected prose and Bank 4.2b. It is not a cohort divorce rate.',
'First review U05; the statistical denominator is the issue.',items=['4.2b'])
add('R06',2,'Incomplete explanation — old U02','Russia 4.3 p. 4 literacy paragraph',
'Remove the explanation that the textbook rounds rural literacy to 86%. The official 84.0% does not round to 86%. Say the textbook gives a different figure and identify the chosen official ages-9–49 series. The corrected percentage itself is sound.',
'USSR 1967 statistical handbook, printed p. 277 (PDF p. 267), first review U02.',items=['4.3e'])
add('R07',1,'New paragraph: date and entitlement qualification','Russia 4.2 p. 5, women and family 1985–91',
'Use “In 1989–90, partially paid childcare leave was extended to 18 months, with unpaid leave until the child’s third birthday.” The present wording assigns the change simply to 1990 and calls it paid leave. The 1989 decree and its amendment provide phased commencement; do not confuse this with maternity leave around childbirth.',
'Historical decree 677, clauses 1–2 and amendment notes: partial pay; December 1989/July 1990 phasing; unpaid leave to age three from December 1989.',links=['leave'])
add('R08',2,'New paragraph: electoral qualification','Russia 4.2 p. 5, representation under Gorbachev',
'Qualify the statement that women’s representation fell because the old quotas went. Competitive elections weakened earlier managed representation, but 75 seats in the 1989 USSR Congress were still allocated to the Soviet Women’s Committee. Do not imply that every quota/reserved-seat arrangement disappeared or conflate the USSR election with the 1990 Russian republic election.',
'IPU’s contemporary election summary identifies the 75 reserved seats.',links=['quota'])
add('R09',1,'Internal contradiction introduced by the addition','Russia 2.2 pp. 4 and 6',
'Page 4 says cattle recovered their pre-collectivisation numbers in 1953; the new paragraph on p. 6 says they were still below 1928. Keep the latter: “Cattle numbers remained below their 1928 level in 1953.” The contemporary comparison is approximately 66.8m (1928) and 56.6m (start of 1953); the student need not memorise another pair of figures.',
'Molotov’s September 1953 speech explicitly cites Khrushchev’s comparison of about 67m with about 57m. The new addition is the defensible statement.',links=['cattle'])
add('R10',2,'Later reform needs synchronising','Russia 2.3 p. 4; Bank 2.3d p. 16',
'Keep the useful 1973, 1979 and Andropov additions, but distinguish the 1983 authorisation of the five-ministry experiment from implementation in January 1984. Replace the bank’s “last serious reform before Gorbachev” for Kosygin with “a major attempt at reform before Gorbachev”; the existing absolute wording contradicts the new teaching.',
'Contemporary December 1983 assessment: experiment authorised the previous July and due to begin January 1984.',links=['andropov'],items=['2.3d'])
add('R11',2,'Unverified precise claim and inconsistent comparison','Russia 4.3 pp. 4–7',
'Supply a specific source for “compulsory Marxism-Leninism courses were cut back in 1990”, stating which institutions and jurisdiction, or use a securely sourced broader description of weakening ideological control. This review does not certify that exact date/scope. Describe the 1984 school reform as a programme implemented progressively. Revise “always under ideological control” and “continued throughout” to acknowledge late-1980s change already described in the new paragraph.',
'The 1988 cancellation of history examinations and creation of the State Committee are corroborated by research; these do not independently verify the separate 1990 curriculum claim.',links=['education'])

add('B01',1,'Incorrect statistic','Britain 4 p. 4 Must know; compare Bank B4d p. 10',
'Replace 80% in comprehensives by 1975. The Education Secretary reported 68% of secondary pupils in England and Wales in comprehensive schools in January 1975. The simplest repair is the bank’s existing “most secondary pupils by the mid-1970s”, avoiding a new compulsory statistic.',
'Hansard, 4 February 1976. Retain geography, pupil population and date if using 68%.',links=['comps'],items=['B4d'])
add('B02',1,'Wrong past-paper question numbers','Britain 3 pp. 6, 9 and Bank B3m p. 9; Britain 4 pp. 2, 9 and Bank B4c p. 10',
'January 2023: Thatcher’s domestic versus world achievements is Q3, not Q2. Women’s status/opportunities is Q4, not Q3. For Thatcher, the actual claim favours domestic achievements; January 2019’s claim favours world affairs. Preserve that polarity when paraphrasing.',
'03 Past Papers/Unit 1 Britain/January 2023/Question paper.pdf, PDF p. 2. Q2 concerns the Winter of Discontent and the 1979 Conservative victory.',items=['B3m','B4c'])
add('B03',1,'Misleading account of fiscal policy','Britain 3 pp. 1, 3–4; Bank B3d p. 7',
'Teach the 1981 Budget as fiscal tightening through substantial tax increases during recession, not simply a spending-cut budget. The freeze in personal tax allowances is a usable example. Distinguish the government’s wider spending-restraint policy from the mechanism of this budget.',
'Bank of England’s contemporary commentary explains the borrowing reduction mainly through taxation and forecasts slightly higher aggregate public spending than the earlier plan.',links=['budget'],items=['B3d'])
add('B04',1,'Wrong event year','Britain 2 p. 1 timeline; p. 2 U-turn grouping',
'Separate the Rolls-Royce rescue/nationalisation in 1971 from the Upper Clyde intervention in 1972. Do not put both under a 1972 timeline date. Bank B2a’s broad 1970–72 heading can stay, but distinguish the dates within the text.',
'Rolls-Royce’s corporate history dates state ownership to 1971; Stewart chapter 7 discusses the sequence.',links=['rolls'],items=['B2a'])
add('B05',1,'Privatisation outside item date range','Britain 3 p. 4; Bank B3g p. 8',
'Electricity does not belong in a list headed 1980–89 as an already completed sale. The 1989 Act enabled the process; regional electricity companies were sold in December 1990 and generating companies in March 1991. For decisive in-period recall use BT 1984, British Gas 1986, British Airways 1987 and British Steel 1988 (water 1989 optional). The booklet currently asks for four dated examples but teaches only two dates.',
'Government’s privatisation-date table. December 1990 is within the unit’s end year but after Thatcher left office; March 1991 is outside the unit.',links=['sales'],items=['B3g'])
add('B06',2,'Penal reform scope and attribution','Britain 1 pp. 6, 9; Britain 4 pp. 5–6; Bank B1g p. 3 and B4h p. 11',
'Specify suspension of the death penalty for murder in Great Britain in 1965, made permanent in 1969. It was not abolition for every offence throughout the UK. Avoid assigning the November 1965 Act to Jenkins as Home Secretary: he entered that office in December. The accurate Jenkins examples here are the 1967 Criminal Justice Act’s parole, suspended sentences and majority verdicts.',
'1965 Act and Lords Library account. Retain the distinction between legislation supported by Labour and changes made by a particular Home Secretary.',links=['death','death2'],items=['B1g','B4h'])
add('B07',2,'Statistics need defined periods','Britain 0 p. 3; Britain 4 pp. 5–6; Bank B4g p. 11',
'Remove the shifting “doubled every two decades/doubled again” summaries unless they use a consistent series, start/end dates and geography. Keep the secure point: recorded crime rose steeply in England and Wales through the 1960s–80s, reflecting opportunity and reporting/recording as well as offending. A 1992 total is outside the 1990 endpoint and should not anchor the examinable trend.',
'Parliament’s historical crime series distinguishes recorded crime from incidence and explains changes in classification. The broad rise is sound; the compressed ratios are not sufficiently specified.',links=['crime'],items=['B4g'])
add('B08',2,'Source navigation errors','Britain 1, 2 and 3 cover/coverage ranges',
'Correct Stewart chapter ranges: chapter 6 printed 96–121 (PDF 106–131); chapter 7 printed 122–147 (PDF 132–157); chapters 8–9 printed 148–182 (PDF 158–192). Current ranges 96–123, 122–151 and 152–182 misplace chapter boundaries. Clayton’s mapped units are printed 30–109 and 135–177 (PDF 40–119 and 145–187); filter material outside 1964–90.',
'Opened textbook contents and chapter title pages; both Britain PDFs have a ten-page PDF/printed offset.')
add('B09',2,'Timeline precision','Britain 0 p. 2; Britain 2 p. 2; Britain 3 pp. 2–3; Bank B3c p. 7',
'Split bundled dates. Britain 0’s June 1975 entry should give the June referendum separately from later-1975 legislation/inflation; alternatively label the row simply 1975. Britain 2 should distinguish the December 1973 announcement of the three-day week from its January 1974 start, already correctly stated on p. 4. For Thatcher, 22 November 1990 was the withdrawal/resignation announcement, while 28 November was the formal end of her premiership. Calling 22 November her fall is acceptable shorthand; do not say Major succeeded her that day.',
'The booklets’ own fuller chronology; Parliament’s government-career dates for Thatcher.',links=['thatcher'],items=['B3c'])
add('B10',2,'Quotation precision','Britain 3 p. 7 body and Must know',
'Use the verified “We can do business together” consistently, or paraphrase without quotation marks. The body’s shortened “we can do business with” is not the same quotation. This does not change the historical argument.',
'BBC interview transcript, 17 December 1984. Bank B3k already has the correct wording.',links=['quote'],items=['B3k'])
add('B11',2,'Higher-education evidence needs scope','Britain 4 pp. 4–5; Bank B4e p. 11',
'The broad expansion claim is sound, but identify what the “one in twenty to one in seven” measure covers and extend the bank date heading beyond 1963–71 if retaining 1980s evidence. A consistent alternative is the Commons Library’s young initial participation series: 8% in 1964 and 19% in 1990 in Great Britain. Do not mix this rate with total student numbers or label it all adults.',
'Commons Library RP04/08, p. 51: young home entrants to initial full-time/sandwich HE, measured against the relevant young population. The current late-1980s approximation is not treated as inherently false.',links=['he'],items=['B4e'])
add('B12',2,'Source labels and overclaiming completeness','Britain 1 p. 4 / Bank B1c p. 2; all theme coverage footers',
'The £800m inherited-deficit figure is present in Stewart (printed p. 111, Source S, Labour’s 1970 manifesto); it is not simply absent from the textbook as † suggests. Define it as the contemporary overall balance-of-payments estimate/claim rather than silently equating it with the narrower current-account measure. Education and crime also have relevant Stewart material, especially printed pp. 104–109. Replace “every point is taught” with a checked coverage statement after the gaps below are repaired, and attach real sources to supplementary facts.',
'Opened Stewart printed pp. 104–111; official June 2024 Q1 indicative content also illustrates why financial categories should not be merged.',items=['B1c'])

britain_coverage=[
('1.1','Wilson’s leadership, 1964–70','Represented','Election victories, cabinet/media and 1970 defeat are covered; keep causal judgement separate for 1964 and 1966.'),
('1.2','Economic policy, 1964–70','Represented; strengthen explanation','DEA/National Plan, sterling/devaluation, Castle and Jenkins present. Add a compact causal chain explaining the growth/sterling conflict and the effect of devaluation plus restraint; clarify the deficit category.'),
('1.3','Liberal reform, 1964–70','Represented; correction required','Named reforms and social pressure present. Correct murder-abolition scope/attribution. Keep restrictions and implementation dates visible.'),
('1.4','Britain’s world role','Represented','Empire/Commonwealth, east of Suez, defence, Vietnam and EEC covered. Use influence and military reach as criteria rather than a list of retreats.'),
('2.1','Political leadership, 1970–79','Represented; date repair','Heath, Wilson, Callaghan, both 1974 elections and the Lib–Lab Pact present. Correct Rolls-Royce date. Explain that the Pact sustained confidence in government.'),
('2.2','Industrial relations','Represented; small teaching gap','Laws, 1972 dispute, overtime ban, Social Contract and Winter present. Explicitly distinguish the 1974 miners’ strike from the preceding overtime ban; preserve the causal sequence into the election.'),
('2.3','Northern Ireland','Represented; thin on origins','Housing, jobs and voting are named, but a short explanation of Stormont/unionist dominance, discrimination and competing national allegiances would make the origins learnable. Direct rule, Sunningdale and mainland consequences are present.'),
('2.4','Europe and economic decline','Represented','Entry, referendum, IMF and decline debate present. Treat “end of Keynesianism” as an argued interpretation, not an uncontested single-date fact.'),
('3.1','Thatcher’s ideas and political career','Represented; strengthen 1987','Good 1983 evidence; 1987 needs one concrete opposition/policy example alongside the boom. Distinguish withdrawal announcement from formal resignation.'),
('3.2','Economic policy and society','Represented; repair and explain','Correct 1981 budget and electricity dates. Explain how interest rates/sterling affected manufacturing and why ownership policies created winners as well as losses; teach the dated examples demanded by recall.'),
('3.3','Industrial relations and trade unions','Represented; strengthen mechanisms','Acts and miners’ strike present. Explain one or two specific legal mechanisms (ballots, secondary action/immunities, closed shop) and how they changed union leverage, instead of adding more Act names.'),
('3.4','Britain’s world role under Thatcher','Represented','Falklands, US/Cold War, Europe, Zimbabwe and Hong Kong covered. Correct January 2023 Q3 reference and retain the actual claim’s direction.'),
('4.1','Women’s changing status and opportunities','Needs targeted depth','Laws, contraception and campaigning strong. The explicitly required education/employment opportunities in the 1970s–80s need two dated examples and a explained limitation. Do not let the early laws stand for the entire period.'),
('4.2','Education','Needs targeted depth','Comprehensives, HE, Ruskin, 1981 cuts and 1988 reform introduced. Correct the percentage, add a concrete 1970s/1980s school milestone (e.g. school-leaving age or GCSE) and a clearly defined end-period HE comparison; explain impact rather than append a list.'),
('4.3','Crime and punishment','Represented; qualifications required','Causes, liberal penal reform and law/order debate present. Repair scope/statistics. Explain both police powers and safeguards under PACE. If giving acquittal dates, Guildford Four is 1989; Birmingham Six is 1991, outside the unit.'),
('4.4','Culture and leisure','Represented; later satire gap','Music, TV, sport and backlash have useful examples. Satire is mainly evidenced by pre-1964 examples: add Spitting Image (1984), discussed in Clayton printed pp. 138–139. Keep Hillsborough as a disaster, not an example of hooliganism.'),
]
russia_coverage=[
('1.1','Establishing Communist control','Represented','Corrected bank references and source-method box retained. Earlier Kamenev/Zinoviev cities, Nicholas II, GPU/OGPU and Serge publication fixes retained.'),
('1.2','Stalin in power','Represented; incomplete corrections','R03 and R04 remain in high-priority learning text. The other checked corrections to trials, officer dismissals, leadership survival and congress chronology are retained.'),
('1.3','Reform and collapse, 1953–91','Represented; incomplete correction','New balanced account of early limits and Gorbachev’s presidential powers improves the argument. R02 remains in recall material; coup chronology now distinguishes detention from coup dates.'),
('2.1','Towards a command economy','Represented','No new follow-up correction identified; earlier famine/output qualifications retained.'),
('2.2','Stalin’s industry and agriculture','Improved; contradiction to fix','Fifth Plan now extends treatment through Stalin’s final years. Fix R09; reflect the Fifth Plan in the summary/recall rather than leaving the lesson’s endpoint at the Fourth Plan.'),
('2.3','Economic priorities, 1953–91','Improved; synchronise','Later Brezhnev/Andropov reform now represented and Gorbachev remains integrated. R10: bank absolute claim and experiment start date need alignment.'),
('3.1','Media, propaganda and religion','Represented','League foundation/renaming and surviving Patriarchate now distinguished. No additional follow-up factual correction identified.'),
('3.2','Police and opposition','Improved; incomplete correction','Late monitoring and the difference between Stalinist terror and later repression now clearer. R02 still appears in source context and recall.'),
('3.3','Cultural change and control','Represented','Late breakdown of controls present; retain contextual source evaluation rather than generic propaganda labels.'),
('4.1','Social security and welfare','Improved; synchronise','New anti-alcohol health benefit and cooperatives balance the collapse narrative. Correct R01 and extend Bank 4.1f beyond negative outcomes; one positive reform example is sufficient.'),
('4.2','Women and family','Improved but not finished','New 1985–91 paragraph fills a real gap; qualify R07–R08. Comparison table ends with Brezhnev and Bank 4.2f ends in 1979. Add a Gorbachev row, one recall prompt and an extension/replacement of an existing bank item. Avoid importing post-1991 female job losses without dated in-period evidence.'),
('4.3','Education and young people','Still needs late higher-education depth','School reform and glasnost added, but “Higher education to 1991” still relies chiefly on figures ending around 1980. Add a short sourced university/technical-education account for 1985–91 and its effects, not just more school facts. Align ideology comparison and recall with late change (R11).'),
]
areas=[('Government under Lenin and growing centralisation','1.1'),('Yeltsin’s June election and August 1991 coup','1.3'),('Collectivisation and destruction of the kulaks','2.2'),('Economy under Brezhnev','2.3'),('Gorbachev’s economic reform, 1985–91','2.3'),('Liberalisation under Khrushchev, 1953–64','3.2'),('Breakdown of traditional controls, 1985–91','3.3'),('Women under Lenin and Stalin','4.2'),('Education in the 1920s and 1930s','4.3')]
partial={'F02':'R01','F03':'R02','F05':'R03','U02':'R06','U03':'R04','U05':'R05'}
statuses=[{'id':x['id'],'status':'Partially applied — '+partial[x['id']] if x['id'] in partial else 'Specified correction applied','original':x['correction']} for x in old['issues']]
assert len(statuses)==29
banktext=(W/'text/Britain Evidence Bank.txt').read_text(encoding='utf-8')
bank=[]
for pg,content in re.findall(r'=== PDF PAGE (\d+) ===\n(.*?)(?==== PDF PAGE|\Z)',banktext,re.S):
 for m in re.finditer(r'(B[1-4][a-m])\s+☐☐☐\s*\n(.*?)(?=\n)',content):
  ident=m.group(1);bank.append({'id':ident,'page':int(pg),'heading':m.group(2).strip(),'findings':[x['id'] for x in issues if ident in x['items']]})
assert len(bank)==48,len(bank)
for x in manifest:
 assert hashlib.sha256((R/x['file']).read_bytes()).hexdigest()==x['sha256'], 'PDF changed while reviewing: '+x['file']
review=dict(status='Reviewed; corrections pending. Teaching PDFs not edited.',files=manifest,issues=issues,previous_russia_findings=statuses,britain_coverage=britain_coverage,russia_coverage=russia_coverage,source_areas=areas,britain_bank=bank,sources=S)
(W/'completion-findings.json').write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding='utf-8')

def e(s):return html.escape(str(s))
def link(p,label=None):return '<a href="'+p.as_uri()+'">'+e(label or p.name)+'</a>'
def cite(keys):return ' '.join('<a href="'+e(S[k][1])+'">'+e(S[k][0])+'</a>.' for k in keys)
def table(headers,rows):return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+e(x)+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(c)+'</td>' for c in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def card(x):return f'<article id="{x["id"]}"><div class="tag">{x["id"]} · Priority {x["priority"]} · {e(x["kind"])}</div><h3>{e(x["where"])}</h3><p>{e(x["correction"])}</p><p class="source">Evidence: {e(x["evidence"])} {cite(x["links"])}</p></article>'
css='''body{margin:0;background:#fff6e8;color:#171310;font:17px/1.6 "Segoe UI",sans-serif}main{max-width:1080px;margin:auto;padding:44px 28px}header{border-top:10px solid #d62828}h1,h2{font-family:Georgia,serif}h1{font-size:40px;line-height:1.15}h2{margin-top:38px}h3{font-size:19px;margin:8px 0}a{color:#a02020;text-underline-offset:3px}p{margin:12px 0}.intro{background:#f4d06f;padding:20px 25px}.stats{display:flex;gap:15px;flex-wrap:wrap;margin:22px 0}.stats div{background:#211b18;color:#fff6e8;padding:15px 22px;flex:1}.stats b{display:block;font:29px Georgia}.tag{color:#a02020;font-size:13px;font-weight:700}article{padding:18px 0;border-bottom:1px solid #bea88e}.source,.small{font-size:14px;color:#645044}table{border-collapse:collapse;width:100%;font-size:14px}td,th{padding:11px;border-bottom:1px solid #b8a28a;text-align:left;vertical-align:top}th{background:#211b18;color:#fff6e8}tbody tr:nth-child(even){background:#f1e4d1}.scroll{overflow-x:auto}details{margin:18px 0;padding:14px 18px;border:1px solid #baa283}summary{cursor:pointer;font-weight:bold}nav{display:flex;gap:20px;flex-wrap:wrap}li{margin:7px 0}code{overflow-wrap:anywhere;font-size:13px}@media(max-width:650px){main{padding:20px 12px}h1{font-size:30px}}@media print{details{display:block}summary{display:none}article{break-inside:avoid}}'''
parts=[f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Britain and Russia completion review</title><style>{css}</style></head><body><main>',
'<header><p class="tag">EDEXCEL IAL HISTORY · INDEPENDENT REVIEW · 2 NOVEMBER 2026</p><h1>Both sets are built.<br>Corrections remain before sign-off.</h1></header>',
'<div class="intro"><b>The format is worth keeping.</b><p>The booklets turn selected textbook content into manageable teaching, with chronology, explanation, evidence, judgement and recall. They are substantially usable foundations. Completion of production does not yet mean full accuracy or adequate depth in every late-period strand.</p><ol><li>Finish the Russia corrections everywhere, including Must know boxes, recall, comparisons and the bank.</li><li>Correct Britain’s comprehensive-school statistic, January 2023 references, budget account and chronology.</li><li>Repair the small number of late-period coverage gaps; keep the bank selective.</li></ol></div>',
'<div class="stats"><div><b>Russia: 15 PDFs</b>141 pages · 94 bank items</div><div><b>Britain: 7 PDFs</b>56 pages · 48 bank items</div><div><b>197 pages</b>Text reviewed and page layouts inspected</div></div>',
'<nav><a href="#russia">Russia corrections</a><a href="#britain">Britain corrections</a><a href="#coverage">Coverage</a><a href="#technique">Exam technique</a><a href="#records">Review records</a></nav>',
'<p class="small">Page references below mean PDF page numbers. Russia 1.3 means the current booklet beginning “Russia 1.3”; Bank means that country’s current Evidence Bank. Priority 1 should be fixed before memorising the affected claim. Priority 2 includes important qualifications and consistency repairs. An unresolved claim is identified as such, not declared false.</p>',
'<h2 id="russia">Russia: correction verification</h2><p>Of the 29 grouped findings in the earlier full review, <b>23 specified corrections have been applied; six are only partly applied</b> (F02, F03, F05, U02, U03, U05). This count concerns the original findings, not certification of every new sentence. The new late-period material introduces further qualifications below.</p>']
parts.extend(card(x) for x in issues if x['id'].startswith('R'))
parts+=['<details><summary>All 29 previous findings: verification status</summary>',table(['Original ID','Current status','Original required repair'],[[e(x['id']),e(x['status']),e(x['original'])] for x in statuses]),'</details>',
'<p>Retained correctly: Kamenev/Moscow and Zinoviev/Petrograd; Nicholas II; GPU 1922 and OGPU 1923; Zhenotdel’s establishment in 1919 with Inessa Armand first; Serge’s 1951 publication date; Katyn massacre/admission chronology; criminalisation of absenteeism in 1940; pre-1917 rural-schooling baseline. Textbook-derived estimates that were not independently certified in the first review remain estimates, not newly proven facts.</p>',
'<h2 id="britain">Britain: first full review</h2>']
parts.extend(card(x) for x in issues if x['id'].startswith('B'))
parts+=['<h2 id="coverage">Coverage: what remains to teach clearly</h2><p>All 16 Britain headline bullets and all 12 Russia headline bullets are represented. That is different from saying every sub-point is taught deeply enough. Make the following targeted additions within the existing booklets; do not restart the format or add a second large fact bank.</p>',
'<details open><summary>Britain: all 16 specification bullets</summary>',table(['Bullet','Scope','Assessment','Action / finding'],[[e(v) for v in row] for row in britain_coverage]),'</details>',
'<details open><summary>Russia: all 12 specification bullets</summary>',table(['Bullet','Scope','Assessment','Action / finding'],[[e(v) for v in row] for row in russia_coverage]),'</details>',
'<details><summary>Russia: all nine nominated Section A source areas remain present</summary>',table(['Source area','Booklet'],[[e(a),e(b)] for a,b in areas]),'<p>These are the bold-italic areas in Issue 6 printed pp. 28–29. Presence of a source box is not permission to skip the rest of the specification or predict the next source topic.</p></details>',
'<h2 id="technique">Exam technique and learning format</h2>',
'<p><b>Britain:</b> the guide correctly gives two essays from four, 25 marks each, AO1 10 + AO3 15, with Level 4 at 19–25. The question supplies a view to assess using knowledge; no primary-source analysis is required. The criteria-based judgement advice agrees with the official June 2025 report. The tutor’s frame is useful when adapted to the actual issue. For two-factor questions, compare those two factors directly rather than importing unrelated alternatives.</p>',
'<p><b>Russia:</b> Q1(a) is correctly value-only; Q1(b) evaluates weight. The revised omission rule allows information the author could reasonably have known, including relevant ignorance, and does not require deliberate concealment. The “all three components in every paragraph” rule has appropriately become an optional scaffold. Full date ranges and the exact enquiry remain essential.</p>',
'<p><b>Do not introduce a false correction to Britain June 2024 Q1.</b> A preliminary concern was whether the guide must compare liberal legislation only against other government changes. The June 2024 examiner report explicitly accepts both other drivers of permissiveness and other changes made by Labour. The present law-versus-attitudes route is therefore creditworthy; make the link to the precise view explicit rather than banning it.</p>',
'<p>Several practice frames still contain incomplete openings such as “One reason why Jenkins’s budgets…” (e.g. Britain 1 p. 5; similar frames in Britain 2 p. 5, Britain 3 p. 5, Britain 4 p. 3 and Russia 2.2 p. 5). Use “One reason the view is convincing is that…” or a complete causal statement. Remove the stray “provenance” wording from Britain 1’s Paper 1 model annotation (p. 9). These are editing repairs, not a new paragraph formula.</p>',
'<p>The twenty judgement sketches in each answer guide are appropriately labelled authored; they are not twenty full model essays. A useful next exercise is one fully worked plan from a real question, followed by Chinua’s independent attempt. Keep recall after the teaching; assess conceptual accuracy and then repair exact dates/numbers needed for the chosen evidence. Do not treat three ticks or a read-through as proof of exam readiness.</p>',
'<p><b>Bank discipline:</b> keep Britain’s 48 and Russia’s 94 items selective. Replace weak or duplicate facts and extend an existing late-period item before creating new items. Give one reliable fact and an explained use, not several unsupported statistics. Correct the claim that every Must know detail is already in the bank, or mark extra details as optional. The main format is a better learning arrangement than raw textbook pages, but incomplete explanations need repair rather than further compression.</p>',
'<h2>Past-paper references and source checks</h2>',
'<p>Britain: all 18 archived question papers (72 questions) were read against the references in the seven current PDFs, including the 20 answer-guide pairings and the bank. The two January 2023 number errors are B02. No other wrong series/question pairing was identified. Russia: the previous full audit covered 23 papers, 115 source parts/essays and 216 explicit citation occurrences; this pass checked the rebuilt material and changed references. The corrected 4.3c link to January 2017 Q4 is appropriate to 1918–41; the previous June 2017 question was about 1945–91.</p>',
'<p>Label June 2021 consistently as Pearson teacher-assessed-grade assessment material, not a normal exam sitting, in both countries. It remains useful practice. No restricted 2026 papers were used. January 2025 Britain’s examiner-report file is a notice, not substantive feedback.</p>',
'<p>Supplementary checks support the approximate $3.9bn IMF loan and 255 British service deaths in the Falklands; union membership’s approximately 13m peak is supported by the official historical series. Keep definitions and scope attached. '+cite(['imf','falklands','union'])+'</p>',
'<p>The new Russia anti-alcohol health-benefit balance is supported by research, and the “purely womanly mission” quotation is discussed in contemporary scholarship. The 1988 education changes have corroboration. These checks do not certify the separate exact 1990 curriculum claim, every unsourced late-period outcome, or the detailed interpretation of quota removal. '+cite(['alcohol','women','education'])+'</p>',
'<h2 id="records">Review scope, sources and handover</h2>',
'<p>Read the latest handover and shared instructions; extracted and reviewed current authored text; compared the rebuilt Russia material with the previously reviewed copies; consulted the relevant textbook passages, current specification, official question archive, matching mark schemes and selected examiner reports. The live tutor Google Doc was reopened. All 197 authored PDF pages were rendered and inspected for layout through page contact sheets. No clipping, missing page or overlapping text was identified at that inspection scale. This is not a claim to have read every page of both Britain textbooks cover to cover.</p>',
'<p>The PDFs and source books were not edited. Input SHA-256 hashes were rechecked before this report was built. The full earlier Russia findings remain in '+link(R/'07 Shared Handover/Russia - Full independent check - 2026-11-02.html','the previous Russia review')+'. Exact current input hashes and structured findings are retained under <code>work/completion-check</code>.</p>',
'<p>Scope authority: '+link(R/'01 Official Specification and Guides/Specification - Issue 6.pdf','Specification Issue 6')+', Britain printed pp. 21–22 / PDF 27–28; Russia printed pp. 28–29 / PDF 34–35. Official assessment evidence: '+link(R/'03 Past Papers/Unit 1 Britain/June 2025/Mark scheme.pdf','Britain June 2025 mark scheme')+', '+link(R/'03 Past Papers/Unit 1 Britain/June 2025/Examiner report.pdf','June 2025 examiner report')+', '+link(R/'03 Past Papers/Unit 1 Britain/June 2024/Examiner report.pdf','June 2024 examiner report')+', '+link(R/'03 Past Papers/Unit 1 Britain/January 2024/Examiner report.pdf','January 2024 examiner report')+'.</p>',
'<details><summary>All 48 Britain bank entries: locations and recorded findings</summary>',table(['ID','Page','Heading','Specific correction / qualification'],[[e(x['id']),e(x['page']),e(x['heading']),e(', '.join(x['findings']) or 'No separate factual correction identified; see theme coverage above.')] for x in bank]),'</details>',
'<details><summary>All 22 reviewed PDFs</summary>',table(['File','Pages','SHA-256'],[[link(R/x['file']),e(x['pages']),'<code>'+x['sha256']+'</code>'] for x in manifest]),'</details>',
'<p><b>Next handover:</b> Claude should correct the build text once, propagate it into every dependent box, summary, recall answer and bank item, then rebuild and record the changed pages. Verify those affected passages before changing the status to approved. Preserve the accepted design and earlier versions.</p>',
'</main></body></html>']
report=''.join(parts)
(R/'07 Shared Handover'/NAME).write_text(report,encoding='utf-8')
(OUT/NAME).write_text(report,encoding='utf-8')
print(json.dumps({'report':str(OUT/NAME),'issues':len(issues),'russia_previous_applied':23,'russia_previous_partial':6,'pdfs':len(manifest),'pages':sum(x['pages'] for x in manifest),'britain_bank_items':len(bank)},indent=2))

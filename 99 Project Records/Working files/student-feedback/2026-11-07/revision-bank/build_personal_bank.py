from pathlib import Path
from html import escape
import json
import shutil

ROOT = Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK = Path(__file__).parent
BANK = ROOT / '05 Recall and Workbooks/My Britain Revision Bank'
LOG = ROOT / '06 My Answers and Feedback/Study Session Log'
ASSETS = ROOT / '07 Shared Handover/skills/teach-history-from-first-principles/assets'
for folder in (BANK, LOG, WORK):
    folder.mkdir(parents=True, exist_ok=True)
    if folder != WORK:
        shutil.copytree(ASSETS, folder / 'assets', dirs_exist_ok=True)

# Entries are grouped by the material actually used or discussed on 7 November.
# Later additions should extend the saved entries and sessions, not infer mastery.
sections = [
('background', 'Britain before Wilson', 'Background to the examined period; used to explain the situation in 1964.', [
('1945-51; NHS 1948', 'Attlee and the post-war settlement',
 'Attlee’s Labour government expanded welfare provision and public ownership; the NHS began in 1948. Subsequent Conservative governments largely retained a mixed economy, welfare provision and the aim of high employment.',
 'Establish the common framework within which later governments operated.',
 'Welfare provision existed before Attlee, and consensus did not mean the parties agreed on every policy.'),
('1951-64; 1957', 'Affluence alongside relative decline',
 'Conservatives governed from 1951 to 1964. Rising real wages, household consumption and television ownership support Macmillan’s 1957 “never had it so good” message.',
 'Qualify an argument that economic failure alone caused the 1964 defeat: many voters were better off.',
 'Higher living standards could coexist with slower growth than Britain’s competitors.'),
('1953 to early 1964', 'Manufactured exports: 48% versus over 200% and 300%',
 'The textbook comparison shows the volume of manufactured exports rising about 48% in Britain, over 200% in West Germany and about 300% in Italy.',
 'Demonstrate relative decline: British exports grew, but rivals expanded much faster.',
 'These are increases in manufactured export volume over this period, not GDP growth, manufacturing output or annual rates.'),
('1950s-early 1960s', 'The stop-go mechanism',
 'A “go” used measures such as tax cuts to encourage spending and growth. Rising imports could worsen the external balance and put pressure on sterling. A “stop” used higher taxes, interest rates or spending restraint to reduce demand.',
 'Explain how repeated changes made business planning and investment harder, limiting sustained growth.',
 'Tax cuts belong to the “go”; tax rises belong to the “stop”. Stop-go was one explanation of relative decline, not its only cause.'),
('1963-64', 'Maudling’s expansion',
 'Chancellor Reginald Maudling’s 1963 tax-cutting Budget helped produce a boom before the election. Growth and rising living standards helped Conservative support recover, but imports also rose strongly.',
 'Develop both sides: short-term electoral benefits accompanied worsening external pressures.',
 'Do not describe the policy only as a failure: its immediate political and economic benefits explain why it was attractive.'),
]),
('conservatives', 'Conservative weaknesses in 1964', 'Evidence used in the first independent handwritten paragraph.', [
('July 1962', 'The Night of the Long Knives',
 'Macmillan dismissed seven Cabinet ministers in a major reshuffle.',
 'Support the argument that the government appeared panicky and divided rather than confidently in control.',
 'The significance lies in the impression and circumstances of the reshuffle; changing ministers is not itself proof of incompetence.'),
('1962', 'The Vassall scandal',
 'John Vassall, an Admiralty civil servant, was convicted of spying for the Soviet Union.',
 'Explain concerns about security and the government’s competence.',
 'Vassall was a civil servant, not the War Minister. Keep this separate from Profumo.'),
('March-June 1963', 'The Profumo scandal',
 'John Profumo, Secretary of State for War, lied to the Commons about his affair in March; he admitted the lie and resigned in June.',
 'Link scandal to ministerial honesty, parliamentary accountability and declining trust in the government.',
 'The political issue was the lie to Parliament, not simply the affair. The scandal does not by itself prove why each voter changed sides.'),
('1963-64', 'Douglas-Home and an old-fashioned image',
 'Douglas-Home succeeded Macmillan in 1963. His aristocratic background and Eton education allowed Wilson to contrast professional modernisation with an apparently outdated establishment.',
 'Explain why a change of Conservative leader did not automatically remove the impression of a tired government.',
 'This is an argument about public image, not proof that aristocratic politicians were necessarily incompetent.'),
('1964', 'The Resale Prices Act',
 'Heath’s reform largely ended manufacturers’ ability to enforce minimum retail prices, allowing shops greater freedom to discount. Some small shopkeepers feared being undercut by larger competitors.',
 'Explain how a reform intended to help consumers could alienate traditionally Conservative supporters.',
 'The date is 1964, not 1963. Distinguish this competition policy from Labour’s later prices and incomes policy.'),
]),
('labour', 'Labour’s recovery before 1964', 'Evidence used in the second independent handwritten paragraph.', [
('1959-60', 'Gaitskell and Clause IV',
 'After the 1959 defeat, Gaitskell tried to remove Labour’s constitutional commitment to common ownership. Opposition within the party forced him to retreat; Clause IV remained.',
 'Show both efforts to improve Labour’s electoral appeal and the limits imposed by party divisions.',
 'Do not say Gaitskell abolished Clause IV, or confuse this dispute with the successful reversal of unilateral disarmament.'),
('1960-63', 'Nuclear policy and Gaitskell’s recovery',
 'Labour’s 1960 conference backed unilateral nuclear disarmament. Gaitskell opposed it and secured reversal in 1961. Labour had recovered unity and was ahead in the polls by 1962; Gaitskell died in 1963.',
 'Explain why Labour’s recovery had begun before Wilson became leader.',
 'Wilson deserves credit for building on the recovery, not for creating it entirely from nothing.'),
('1963-64', 'Wilson and the “white heat” message',
 'Wilson became leader in 1963 and promoted scientific and technological modernisation. Government planning appealed to the left, while efficiency and growth could appeal across the party.',
 'Connect unity and a modern image to a credible answer to Britain’s relative economic decline.',
 'Clause IV remained. Shifting the emphasis reduced the visibility of old arguments; it did not remove every policy disagreement.'),
('1959-64', 'What the 1964 result shows',
 'Labour stayed around 44% of the vote, while Conservatives fell from about 49% to 43% and Liberals rose from about 6% to 11%. Labour won a majority of four.',
 'Support the case that lost Conservative support was central, while Labour’s recovery made it a credible alternative.',
 'National totals do not prove where individual Liberal voters came from or identify the main cause of Conservative losses.'),
]),
('governing', 'Governing with a majority of four', 'Connect parliamentary arithmetic to Wilson’s choices in 1964-66.', [
('1964-66', 'A narrow majority and the whips',
 'Labour’s four-seat Commons majority left little protection against absences or rebellions. Party whips organised attendance and tried to keep MPs voting together.',
 'Explain Wilson’s emphasis on unity, caution over divisive policies and desire for another election.',
 'Majority is a seat calculation; mandate is a political claim to authority to carry out a programme. A Commons majority is not a majority in the Lords.'),
('October 1964-January 1965', 'Patrick Gordon Walker and Leyton',
 'Gordon Walker lost Smethwick in 1964 but Wilson appointed him Foreign Secretary, expecting a return to Parliament. He lost the Leyton by-election in January 1965 and resigned. Labour’s loss of that seat reduced its majority from four to two.',
 'Illustrate the government’s vulnerability and the risk of assuming a supposedly safe seat would stay Labour.',
 'His ministerial difficulty came from remaining outside Parliament. The small majority explains why losing Leyton was especially damaging, not why he could not remain Foreign Secretary.'),
('1964-67', 'Delayed steel nationalisation',
 'Labour’s promise to renationalise steel was implemented in 1967, after the 1966 election gave it a much larger majority.',
 'Provide a concrete example of the connection between parliamentary strength and the ability to pass controversial legislation.',
 'The phrase Wilson’s “real Cabinet” means a stronger government he could shape more freely; his 1964 Cabinet was already legitimate.'),
]),
('cabinet', 'Wilson’s Cabinet management', 'Use methods, reasons and consequences together.', [
('1964-66', 'Brown, Callaghan and competing departments',
 'George Brown headed the Department of Economic Affairs (DEA), championing long-term growth. James Callaghan was Chancellor: the Treasury controlled taxes, spending and the defence of sterling. Their responsibilities pulled in different directions.',
 'Explain both the economic aim of giving growth a stronger voice and the political interpretation that Wilson kept potential rivals competing with each other.',
 'Both wanted economic success. Dividing responsibilities was not solely a personal plot, and departmental conflict could make policy less coherent.'),
('1964-66', 'Consultation and the kitchen cabinet',
 'Wilson allowed lengthy Cabinet discussion, helping colleagues feel heard, but also relied on an informal circle of advisers, especially Marcia Williams. He used committees and reshuffles to manage the government.',
 'Weigh inclusive party management against the concentration of influence among trusted advisers.',
 'Long meetings could delay decisions; frequent reshuffles could prevent ministers becoming established. Political survival was not identical to administrative efficiency.'),
('1964-68', 'Allies and new talent',
 'Barbara Castle was a left-wing ally: Overseas Development Minister from 1964, Transport Minister from 1965 and Employment and Productivity Secretary from 1968. Wilson promoted Anthony Crosland to Education in 1965.',
 'Show how trusted allies and capable ministers supported the image of an energetic, modernising government.',
 'Appointments support an argument about the government’s image and priorities; they do not prove every appointment was based solely on merit.'),
]),
('economy', 'Early economic choices and American support', 'The economic record considered by voters before the 1966 election.', [
('1964', 'The inherited deficit and the decision not to devalue',
 'Labour described the inherited balance-of-payments deficit as about £800 million. Wilson, Brown and Callaghan chose to defend the fixed rate of £1 = $2.80, fearing another Labour devaluation after 1949 would damage confidence in its competence.',
 'Explain why immediate financial problems restricted the modernisation programme.',
 '£800 million is the inherited 1964 figure, not an unchanged deficit throughout 1964-66. The quotation is dollars per pound.'),
('1964-66', 'Buying pounds versus restricting spending',
 'When holders sold sterling, the Bank of England could buy pounds using dollars and other reserves. This supported demand for sterling but depleted foreign-currency reserves. Higher taxes or interest rates separately restrained domestic spending and imports.',
 'Explain the two connected costs: pressure on reserves and borrowing, and weaker demand and investment at home.',
 'Do not say buying pounds and raising taxes are the same mechanism. Foreign-currency reserves are not ordinary domestic tax revenue.'),
('1964-67', 'US support and foreign-policy constraints',
 'Dollar credit helped Britain keep buying sterling; US authorities also purchased sterling directly under support agreements. Dependence on continued assistance encouraged Wilson to avoid a serious break with Washington, although he refused to send British troops to Vietnam.',
 'Link financial weakness to limits on diplomatic freedom, while recognising some British independence.',
 'Britain also obtained wider international support. American assistance bought time; it did not solve the underlying economic problems.'),
('1964-65', 'Import surcharge and higher income tax',
 'The government introduced a temporary 15% surcharge on many manufactured imports, excluding food and basic raw materials, and raised income tax. The surcharge fell to 10% in April 1965.',
 'Explain attempts to reduce imports and spending while defending sterling.',
 'The initial 15% was not a charge on every import, and restraint could slow the growth Labour had promised.'),
('1964-65', 'Modernisation institutions and the National Plan',
 'The Ministry of Technology was established in 1964. Brown’s National Plan, published in 1965, aimed at growth of around 4% a year.',
 'Give concrete examples of Labour acting on the “white heat” promise and offering hope of future improvement.',
 'Creating a ministry or publishing a plan is evidence of action and intention, not proof that the growth target was achieved.'),
('1965', 'National Board for Prices and Incomes',
 'The Board examined proposed wage and price increases as part of an initially voluntary policy seeking to keep incomes in line with output and restrain inflation.',
 'Explain the attempt to combine growth with more stable costs and prices.',
 'Remember both prices and incomes. This was coordinated restraint, whereas the 1964 Resale Prices Act encouraged competition between retailers.'),
]),
('social', 'Social measures before the 1966 election', 'Use a specific reform to support a claim about the early government’s record.', [
('February 1965', 'Prescription charges abolished',
 'Labour abolished NHS prescription charges, making prescribed medicines free at the point of dispensing.',
 'Show a tangible welfare measure and an early fulfilment of Labour’s social priorities.',
 'One popular reform does not establish that the economy’s structural problems were solved or that every voter supported Labour.'),
('1965', 'Race Relations Act and Board',
 'The Race Relations Act established the Race Relations Board to conciliate complaints of racial discrimination within the Act’s limited scope.',
 'Provide evidence of social reform and an institutional response to discrimination.',
 'The Board’s powers and the Act’s coverage were limited; its creation did not eliminate racial discrimination.'),
]),
('election1966', 'Wilson, Heath and the 1966 victory', 'Explain what changed after Labour became a governing party.', [
('1964-66', 'Television, journalists and a confident image',
 'Wilson appeared relaxed, sharp and competent on television and in Parliament, and handled hecklers with humour. He cultivated journalists; The Spectator later described the earlier press relationship as “cosy”.',
 'Explain how communication helped a vulnerable government project confidence and made Wilson an electoral asset.',
 'The Spectator comment looked back from 1967. A favourable image is not the same as successful policy, and not every journalist supported him.'),
('1965-66', 'Heath: a modern alternative with campaign difficulties',
 'Conservative MPs elected Heath leader in 1965. His grammar-school and Oxford background, professional image and support for the EEC offered a modern alternative. He nevertheless appeared stiff beside Wilson and had little time to establish himself. The manifesto was Action Not Words.',
 'Explain Conservative weakness in 1966 through leadership and persuasion rather than simply repeating the scandals of 1963.',
 'The Conservatives had a programme. The problem was making it persuasive enough, not having no policies.'),
('January-March 1966', 'Choosing the election moment',
 'Labour’s Hull by-election victory in January encouraged Wilson. He called the general election for 31 March, before the May seamen’s strike and July economic crisis. Callaghan later praised the timing and campaign as “faultless”.',
 'Connect political judgement and campaigning to the opportunity for a larger majority.',
 'Favourable timing does not prove Wilson foresaw those exact crises. Callaghan was a rival but also shared in the government’s victory.'),
('Early 1966', 'A favourable early record',
 'Unemployment remained low and earnings had risen faster than prices. Voters had seen social reforms and a government that could argue it needed more time and a larger majority to complete its work.',
 'Explain why Wilson’s campaign had credible achievements to build on, despite inherited difficulties.',
 'Conditions appeared more favourable; the pound and balance of payments remained vulnerable. Avoid claiming that long-term economic weakness had been solved.'),
('31 March 1966', 'A stronger majority and an actual rise in Labour support',
 'Labour’s vote share rose from about 44% to 48%, and its majority from four to 96. Conservatives fell from about 43% to 42%; Liberals from about 11% to around 8½%.',
 'Contrast a substantial increase in Labour’s own support in 1966 with its nearly unchanged share in 1964. A larger majority made legislation easier.',
 'There were about 18 months between the elections, not eight. The majority increased by 92; that is not the number of seats Labour gained. National totals do not identify individual voter transfers.'),
]),
('clarifications', 'Brief clarifications from today', 'These points were explained in discussion; the later topics have not yet been studied in full.', [
('1961 application; 1963 refusal', 'Heath and the EEC',
 'Macmillan’s government applied to join the European Economic Community in 1961. De Gaulle blocked entry in January 1963. Heath led the negotiations and strongly supported membership.',
 'Connect Heath’s European commitment to a modern outlook and hopes that a larger market would help address relative economic decline.',
 '1961 is the application date, not the refusal. Being pro-European did not automatically make a politician popular with every voter.'),
('1969', 'In Place of Strife',
 'Castle’s White Paper, backed by Wilson, combined workers’ rights with proposed legal powers over certain disputes, including a 28-day pause, ballots in exceptional cases and financial penalties. Union and Labour opposition, led in Cabinet by Callaghan, forced retreat over the compulsory powers in June.',
 'Show a limit to Wilson’s authority: a large Commons majority did not guarantee agreement within Labour and the unions.',
 'A White Paper is a statement of proposed policy, not itself an Act. The proposed powers were not automatic requirements before every strike.'),
('1946; 1964-66; 1997', 'Who controlled interest rates?',
 'The Bank of England was nationalised in 1946. During Wilson’s first government the Chancellor had the final say on interest rates, with the Bank advising and implementing policy. Operational independence arrived in 1997.',
 'Explain why Callaghan’s economic influence extended beyond taxation and spending.',
 '1997 is background clarification beyond this paper’s 1990 endpoint; the point needed here is that the Bank did not independently set rates in 1964-66.'),
]),
]

css = '''
.page{padding:0 22mm}.bank-entry{break-inside:avoid;border-top:1px solid var(--rule);padding:2.7mm 0 1.8mm;margin:0;font-size:12pt;line-height:1.42}.bank-entry h3{margin:0 0 1.2mm;font-size:12.2pt;line-height:1.25}.bank-entry p{margin:0 0 1.1mm}.entry-date{font-family:InterW,sans-serif;font-size:9.1pt;color:var(--red);font-weight:600}.topic{margin-top:7mm}.topic h2{margin-top:0}.topic-opening{break-inside:avoid;break-after:avoid}.intro{font-size:12pt;line-height:1.5}.summary{border-left:3px solid var(--red);padding-left:5mm}.intro table{font-size:10.4pt}.small{font-size:10pt;line-height:1.45}.session-detail{font-size:11.4pt;line-height:1.45}.session-detail li{margin-bottom:2.1mm}.stats{display:flex;gap:8mm;margin:6mm 0}.stat{flex:1;border-top:2px solid var(--red);padding-top:3mm;font-family:InterW,sans-serif}.stat strong{display:block;font-size:24pt;line-height:1.15}.stat span{font-size:9.5pt}.steps{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:4mm 0}.step{border-left:3px solid var(--red);padding:2mm 0 2mm 4mm;font-size:10.5pt;line-height:1.4}.step b{display:block;font-family:InterW,sans-serif}.chart{width:100%;height:auto;margin:3mm 0;display:block}.topic-list{font-size:11.5pt}.reference{font-size:9.5pt;line-height:1.5}.reference li{margin-bottom:2mm}h2{font-size:16pt}p,li{orphans:3;widows:3}
@media screen{.page{max-width:960px;padding:36px}.bank-entry{font-size:18px;padding:18px 0}.bank-entry h3{font-size:21px}.entry-date{font-size:14px}.intro,.session-detail{font-size:19px}.small,.reference{font-size:15px}.topic{margin-top:44px}.stat strong{font-size:34px}.stat span{font-size:15px}.step{font-size:16px}.topic-list{font-size:18px}.intro table{font-size:16px}}
@media screen and (max-width:650px){.page{padding:24px 18px}.steps{grid-template-columns:1fr}.stats{gap:14px}.stat strong{font-size:28px}.intro table{font-size:13px}}
'''

def document(title, body):
    return f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><link rel="stylesheet" href="assets/history.css"><style>{css}</style></head><body><main class="page">{body}</main></body></html>'

count = sum(len(entries) for _,_,_,entries in sections)
body = f'''<nav class="reading-nav"><a href="../../00%20Start%20Here/History%20IAL%20-%20Start%20here.html">Start Here</a><a href="../../06%20My%20Answers%20and%20Feedback/Study%20Session%20Log/History%20Study%20Session%20Log.html">Session log</a></nav>
<section class="opener intro"><div class="kicker">Britain 1964-90 | My revision | Updated 7 November 2026</div><h1>My Britain<br>Revision Bank</h1><p class="standfirst">Evidence and arguments used in my writing, recall and discussion.</p><div class="summary"><p><b>First session: {count} entries.</b> The core is Britain’s inherited problems, the 1964 election, Wilson’s leadership and the 1966 victory. Brief later clarifications are grouped separately.</p></div><p>Each entry gives <b>what happened, how to use it, and its limits</b>. These are the corrected versions from today’s work. Cover an entry and explain its significance before checking it. Add evidence from later sessions as the course develops.</p><h2>The election figures we used</h2><table><thead><tr><th>Election</th><th>Labour</th><th>Conservative</th><th>Liberal</th><th>Labour majority</th></tr></thead><tbody><tr><td>1959</td><td>About 44%</td><td>About 49%</td><td>About 6%</td><td>In opposition</td></tr><tr><td>1964</td><td>About 44%</td><td>About 43%</td><td>About 11%</td><td>4</td></tr><tr><td>1966</td><td>About 48%</td><td>About 42%</td><td>About 8½%</td><td>96</td></tr></tbody></table><p class="small">Rounded figures are enough for these arguments. From 1964 to 1966 Labour rose about 4 percentage points, Conservatives fell about 1½ and Liberals about 3. The figures show national changes, not the paths taken by individual voters.</p><h2>Find the evidence</h2><p class="topic-list">''' + ' · '.join(f'<a href="#{sid}">{escape(title)}</a>' for sid,title,_,_ in sections) + '</p></section>'
number = 0
saved_entries = []
for sid,title,context,entries in sections:
    body += f'<section class="topic" id="{sid}"><header class="topic-opening"><h2>{escape(title)}</h2><p class="ctx">{escape(context)}</p></header>'
    for date,label,fact,use,limit in entries:
        number += 1
        eid=f'B{number:02d}'
        body += f'<article class="bank-entry" id="{eid}"><div class="entry-date">{eid} | {escape(date)}</div><h3>{escape(label)}</h3><p>{escape(fact)} <b>Use:</b> {escape(use)} <b>Limit:</b> {escape(limit)}</p></article>'
        saved_entries.append(dict(id=eid,session='2026-11-07',section=sid,date=date,title=label,evidence=fact,use=use,limit=limit))
    body += '</section>'
body += '''<section class="topic intro"><h2>Terms and essay habits we clarified</h2><p><b>By-election:</b> an election for one vacant Commons seat between general elections. <b>Cabinet:</b> senior ministers chosen by the Prime Minister and formally appointed by the monarch; voters elect MPs, not Cabinet positions. Ministers normally sit in the Commons or Lords, though temporary exceptions are possible.</p><p><b>Majority:</b> the governing party’s seats minus the seats held by the other parties combined. <b>Mandate:</b> the claimed authority from an election to carry out a programme. A bigger majority makes passing Commons votes easier; vote share is also relevant when judging public support.</p><p><b>Names:</b> George Brown headed the DEA; James Callaghan was Chancellor in 1964-67 and later Prime Minister in 1976-79. Patrick Gordon Walker was the Foreign Secretary who lost at Leyton. Marcia Williams was Wilson’s close adviser.</p><p><b>Essay use:</b> choose evidence for the exact question. A paragraph on Conservative weaknesses can evaluate those weaknesses without becoming a Labour paragraph. Explain why evidence supports a claim and what it cannot establish. Named historians and exact quotations are optional in Paper 1; supported judgement matters.</p><p><b>Precision:</b> remember a useful year or sequence rather than attaching a date to every sentence. Keep the measure and period attached to a statistic. Party vote shares change by percentage points.</p></section>
<section class="topic reference"><h2>Reading and sources</h2><p>The entries draw on the current Britain teaching chapters and the corrections discussed on 7 November. The chapter endnotes retain the underlying textbook references.</p><ul><li><a href="../../04%20Revision%20Booklets/Britain/Rebuilt%20teaching%20course/01%20-%20The%20Britain%20Wilson%20inherited.html">Chapter 01: The Britain Wilson inherited</a> - background, Conservative weaknesses, Labour recovery and the 1964 result. The manufactured-export comparison comes from Samuel Brittan’s table quoted in Geoff Stewart, p.87.</li><li><a href="../../04%20Revision%20Booklets/Britain/Rebuilt%20teaching%20course/02%20-%20From%20survival%20to%20authority%201964-66.html">Chapter 02: From survival to authority, 1964-66</a> - leadership, Cabinet, early policies, Heath and the 1966 election.</li><li><a href="../../04%20Revision%20Booklets/Britain/Rebuilt%20teaching%20course/03%20-%20Modernisation%20and%20economic%20crisis%201964-70.html">Chapter 03: Modernisation and economic crisis</a> - currency mechanisms and In Place of Strife; selected clarifications only in this session.</li><li><a href="https://researchbriefings.files.parliament.uk/documents/RP04-61/RP04-61.pdf">House of Commons Library election statistics</a>; <a href="https://publications.parliament.uk/pa/cm200910/cmselect/cmpubadm/330/330.pdf">Parliament on ministers outside Parliament and Gordon Walker</a>.</li><li><a href="https://history.state.gov/historicaldocuments/frus1964-68v08/d147">US government record of sterling support</a>; <a href="https://www.bankofengland.co.uk/explainers/how-is-the-bank-of-england-independent-of-the-government">Bank of England on monetary-policy independence</a>.</li><li><a href="https://www.legislation.gov.uk/ukpga/1964/58/pdfs/ukpga_19640058_en.pdf">Resale Prices Act 1964</a>; <a href="https://hansard.parliament.uk/Lords/1966-08-03/debates/13181691-10fd-4d5a-8c9e-da4c8812573d/ThePricesAndIncomesPolicy">prices and incomes policy</a>; <a href="https://www.parliament.uk/about/living-heritage/transformingsociety/private-lives/relationships/collections1/race-relations-act-1965/first-report-of-the-race-relations-board-/">Race Relations Board</a>.</li><li><a href="https://ireland.representation.ec.europa.eu/european-union-enlargement_en">European Commission: 1961 application and 1963 veto</a>; <a href="https://api.parliament.uk/historic-hansard/lords/1969/mar/18/industrial-relations-in-place-of-strife-1">Parliamentary debate on In Place of Strife</a>.</li></ul><p>The existing Essential Evidence Bank remains the separate whole-course reference. This personal bank grows from actual study and practice.</p></section>'''
(BANK/'My Britain Revision Bank.html').write_text(document('My Britain Revision Bank',body),encoding='utf-8')
(BANK/'entries.json').write_text(json.dumps({'updated':'2026-11-07','entries':saved_entries},ensure_ascii=False,indent=2),encoding='utf-8')

session = {
    'id':'2026-11-07-01','date':'2026-11-07','subject':'Britain WHI01/1D',
    'mode':'Independent study','estimated_hours':4,'duration_basis':'User estimate: around 4 hours',
    'exact_start':None,'exact_finish':None,'breaks_minutes':None,
    'core_scope':['Chapter 01: inherited Britain and the 1964 election','Chapter 02: Wilson in power and the 1966 election'],
    'completed_work':['Extended oral recall and targeted repair','Independent Conservative-weakness paragraph','Independent Labour-strength paragraph','Comparison of the 1964 and 1966 elections'],
    'brief_extensions':['EEC application and veto','Central-bank independence','In Place of Strife','Callaghan’s later premiership'],
    'carry_forward':['Distinguish foreign-reserve spending from measures restricting domestic demand','Retain the 18-month chronology and rounded election figures','Distinguish the 1964 Resale Prices Act from the 1965 Prices and Incomes Board'],
    'next':'Brief delayed recall of corrections, then Chapter 03 from the beginning',
    'full_essay_completed':False,'exam_mark':None,
}
(LOG/'sessions.json').write_text(json.dumps({'sessions':[session]},ensure_ascii=False,indent=2),encoding='utf-8')

# A measured total only: no invented allocation of minutes between activities.
chart = '''<svg class="chart" viewBox="0 0 650 180" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by session</title><desc id="chart-desc">One session recorded: 7 November 2026, approximately four hours, estimated by the learner. The scale runs from zero to five hours.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111"><text x="0" y="30" font-size="18" font-weight="600">7 November 2026</text><text x="0" y="54" font-size="13">Britain | independent study</text><line x1="0" y1="129" x2="600" y2="129" stroke="#5f574b" stroke-width="1"/><g font-size="13"><text x="0" y="151">0</text><text x="116" y="151">1</text><text x="236" y="151">2</text><text x="356" y="151">3</text><text x="476" y="151">4</text><text x="580" y="151">5 hours</text></g><rect x="0" y="76" width="480" height="35" fill="#ef233c"/><text x="492" y="100" font-size="18" font-weight="700">~4 h</text><text x="0" y="176" font-size="12" fill="#5f574b">User-estimated duration; exact start, finish and breaks were not recorded.</text></g></svg>'''
log_body = f'''<nav class="reading-nav"><a href="../../00%20Start%20Here/History%20IAL%20-%20Start%20here.html">Start Here</a><a href="../../05%20Recall%20and%20Workbooks/My%20Britain%20Revision%20Bank/My%20Britain%20Revision%20Bank.html">My revision bank</a></nav><section class="opener intro"><div class="kicker">History IAL | Session record</div><h1>My Study<br>Session Log</h1><p class="standfirst">A record of time spent, material studied, work produced and the next step.</p><div class="stats"><div class="stat"><strong>~4 h</strong><span>Estimated time logged</span></div><div class="stat"><strong>1</strong><span>Session recorded</span></div><div class="stat"><strong>2</strong><span>Independent paragraphs</span></div></div><h2>Study time by session</h2>{chart}<h2>Session 01 | 7 November 2026</h2><p><b>Britain, WHI01/1D - independent study.</b> Approximately four hours, as estimated at the end of the session. The original plan was two hours. Exact start and finish times and breaks were not separately measured.</p><h3>The sequence of work</h3><div class="steps"><div class="step"><b>1. Build and recall the background</b>Post-war Britain, relative decline and why Labour won in 1964.</div><div class="step"><b>2. Write and repair</b>A Conservative-weakness paragraph, targeted recall, then a Labour-strength paragraph.</div><div class="step"><b>3. Study Wilson in power</b>The small majority, Cabinet, media, early government record and the 1966 victory.</div><div class="step"><b>4. Consolidate</b>Extended recall, corrections, a personal evidence bank and this session log.</div></div><p class="small">The boxes show the learning sequence, not a measured division of the four hours.</p></section>
<section class="session-detail pb"><h2>What was studied</h2><p><b>Chapter 01 - The Britain Wilson inherited.</b> Attlee and the post-war settlement; Conservative prosperity and relative decline; stop-go and Maudling; scandals and Douglas-Home; Gaitskell, party divisions and Wilson’s modernisation message; Liberal gains and the narrow 1964 result.</p><p><b>Chapter 02 - From survival to authority, 1964-66.</b> The majority of four, whips, Gordon Walker and by-elections; Brown and Callaghan; consultation and the kitchen cabinet; new talent; television and journalists; the early economic and social record; Heath; election timing and the 1966 result.</p><p><b>Brief extensions and definitions.</b> By-elections, Cabinet appointments, majority versus mandate, Bank of England independence, US currency support, the EEC application and veto, Castle and In Place of Strife. These were explanations alongside the core reading, not completion of the later chapters.</p><h2>Work produced</h2><ul><li><b>Two independent handwritten paragraphs:</b> Conservative weaknesses and Labour strengths in the 1964 election. Both were assessed as paragraph exercises, with corrections and relevant evaluation.</li><li><b>Recall and explanation:</b> opening recall, targeted correction recall, a Cabinet-management blurt and an extended explanation of the period to the 1966 election.</li><li><b>Saved answers:</b> both questions and all six submitted handwritten pages are recorded in the shared tutor document and local written-work record.</li><li><b>New revision resource:</b> this session’s evidence and corrected explanations added to My Britain Revision Bank.</li></ul><p><a href="../2026-11-07%20Britain%20-%201964%20election%20-%20Written%20work%20and%20feedback.pdf">Open the two questions, handwritten answers and feedback</a> · <a href="https://docs.google.com/document/d/1aHCMaYna10q6Vj4VS2s4FfdwMaDMp3-_WTolH05q5Yw/edit?tab=t.0">Shared tutor document</a></p><h2>What the attempts showed</h2><p>The recall connected events to consequences: Conservative loss of trust, Labour’s renewed credibility, Wilson’s management of rivals and the importance of election timing. The later explanation distinguished Labour’s nearly unchanged vote share in 1964 from its substantial increase in 1966. The two paragraphs practised evidence, explanation and limits. No complete 25-mark essay was written or marked.</p></section>
<section class="session-detail pb"><h2>Corrections to carry into the next session</h2><ul><li><b>Keep the economic mechanisms separate:</b> buying sterling spends foreign-currency reserves; higher taxes and interest rates restrict domestic demand. This distinction was explained again after the final long blurt, but a fresh explanation back was not yet recorded.</li><li><b>Keep the sequence accurate:</b> 1961 EEC application, 1963 first veto; 1964 Resale Prices Act; 1965 Prices and Incomes Board; about 18 months from the October 1964 election to March 1966; economic crisis in July 1966.</li><li><b>Use rounded election figures:</b> Labour 44 to 48, Conservatives 43 to 42 and Liberals 11 to around 8½ from 1964 to 1966. Majority: four to 96.</li><li><b>Retain the corrected identities and links:</b> Vassall was the convicted civil-servant spy; Profumo was the minister who lied to Parliament. The DEA was Economic Affairs. Gordon Walker’s failed return to Parliament and Labour’s loss of a seat were related but distinct problems.</li><li><b>Distinguish the price policies:</b> the Resale Prices Act encouraged retail competition; the Prices and Incomes Board examined wage and price increases as part of inflation policy.</li></ul><h2>Next session</h2><p>Begin with a short delayed recall of the currency distinction, the election comparison and the two price policies. Then start <a href="../../04%20Revision%20Booklets/Britain/START%20HERE%20-%20Britain%20in%20order/03a%20READ%20-%20Modernisation%20and%20economic%20crisis%201964-70.pdf">Chapter 03: Modernisation and economic crisis, 1964-70</a> from the beginning, using manageable reading sections followed by recall.</p><p>Chapter 02’s concluding comparison has been discussed through the election explanation; its closing synthesis can be skimmed before Chapter 03. No further full paragraph is needed before checking the remaining factual and causal gaps.</p><h2>Continue this log</h2><p>Add one dated entry after each session: subject and sections, actual or estimated duration, reading and recall completed, written outputs, corrections to revisit and next step. Extend the chart with the new session’s duration and label estimates. Coverage, practice and delayed retention are different things; the log records observed work rather than a mastery score.</p></section>'''
(LOG/'History Study Session Log.html').write_text(document('History Study Session Log',log_body),encoding='utf-8')
(WORK/'artifact-locations.json').write_text(json.dumps({'bank':str(BANK),'log':str(LOG),'entries':count,'session_hours':4,'duration_basis':'user estimate'},indent=2),encoding='utf-8')
print(f'Authored {count} evidence entries and one approximately four-hour session, with a study-time chart.')

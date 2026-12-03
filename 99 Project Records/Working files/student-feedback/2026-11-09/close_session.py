from pathlib import Path
from html import escape as e
import json, re, shutil, sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(__file__).resolve().parents[4]
WORK = Path(__file__).parent
RU = ROOT/'02 Unit 2 - Russia 1917-91'
BANK = RU/'02 Revision Banks/01 My Russia Revision Bank'
BRBANK = ROOT/'01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank'
LOG = ROOT/'05 Shared Guides and Study Log/03 Study Session Log'
REC = ROOT/'99 Project Records/Shared Handover'
assert ROOT.name == 'History IAL'
assert not (BANK/'entries.json').exists(), 'Inspect existing personal bank before updating.'
files = [LOG/'sessions.json', *LOG.glob('History Study Session Log.*'), ROOT/'00 START HERE.html',
         RU/'00 START HERE.html', RU/'99 Reading Views and Course Sources/Russia - Course home.html',
         ROOT/'01 Unit 1 - Britain 1964-90/00 START HERE.html', REC/'HANDOVER.md', REC/'CURRENT-STATUS.md']
for p in files:
    dest=WORK/'before'/p.relative_to(ROOT)
    if p.exists() and not dest.exists():
        dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(p,dest)
BANK.mkdir(parents=True,exist_ok=True)
shutil.copytree(BRBANK/'assets',BANK/'assets',dirs_exist_ok=True)

groups = [
('background','Russia and the pressures of war',[
('Early 1917','A large empire with different interests',
 'Russia was a predominantly rural, agrarian empire containing many nationalities. Peasants formed the majority; industrial workers were a smaller group concentrated in major cities and factories.',
 'Explain why no single revolutionary programme automatically satisfied the entire population. Concentrated workplaces gave strikes political and economic influence.',
 'Workers were influential because of their location and role, not simply because they were few. Ethnicity and social class are different categories.'),
('Before and during 1917','Peasants wanted land and greater control',
 'Landholding included landlords’ estates, state and Church land, communal allotments and private peasant holdings. Peasants commonly wanted redistribution of landlords’ land and less dependence on landlords.',
 'Explain the appeal of land reform and why postponing it weakened the Provisional Government.',
 'Family cultivation did not always mean private legal ownership. Wanting land did not make every peasant a Marxist or a supporter of compulsory collective farming.'),
('1914–March 1918','World war weakened the old order',
 'Russia fought alongside Britain and France against Germany and Austria-Hungary. Military losses and wartime disruption intensified shortages, exhaustion and discontent. Russia was still at war when the Bolsheviks took power.',
 'Connect soldiers’ demand for peace and civilian hardship to the weakening of both the monarchy and the Provisional Government.',
 'Russia left before Germany’s eventual defeat in November 1918. Do not describe October 1917 as the end of the war.'),
]),
('ideas','Ideas and competing socialist parties',[
('Before and during 1917','Marxism and Lenin’s vanguard party',
 'Marxism emphasised conflict between classes, including owners of productive capital and wage workers. Lenin wanted an organised vanguard party to lead the proletariat towards socialist transformation and ultimately communism.',
 'Explain why Bolshevik leaders claimed authority to act for workers, even when other groups disputed that claim.',
 'The proletariat means wage workers, not everyone who was poor. Dictatorship of the proletariat described class rule in theory; rule by one party was a distinct practical outcome.'),
('1917','Bolsheviks, Mensheviks and SRs',
 'Bolsheviks and Mensheviks emerged as rival wings of the same Marxist party. Mensheviks were more willing to work with non-socialist forces at this stage. The separate Socialist Revolutionary movement had strong support among peasants.',
 'Explain why socialist opponents could reject Bolshevik leadership without supporting the Tsar or capitalism.',
 'SR means Socialist Revolutionary, not Soviet Republican. Lenin’s particular vanguard strategy was not a programme shared identically by every socialist party.'),
]),
('revolutions','From February to October',[
('February 1917','The monarchy fell through spreading revolt',
 'Strikes and demonstrations in Petrograd, including women workers’ protests, combined with soldiers’ mutiny to undermine the monarchy. Nicholas II abdicated and a Provisional Government took office.',
 'Explain the importance of popular action and the loss of reliable military support in the collapse of tsarism.',
 'This was not an October-style Bolshevik seizure directed by Lenin. The February and October names use Russia’s old calendar.'),
('February–October 1917','The Provisional Government faced dual power',
 'The Provisional Government held formal governmental authority but had to coexist with soviets, especially the Petrograd Soviet, which had influence among workers and soldiers. Continuing the war and delaying land reform weakened the government.',
 'Explain why possessing ministerial offices did not guarantee obedience or the ability to carry out policy.',
 'Dual power was contested authority, not a neat division into two equal governments. Soviets were not automatically Bolshevik bodies.'),
('March 1917','Order No. 1 showed the challenge to military obedience',
 'The Petrograd Soviet’s Order No. 1 addressed the capital’s garrison, provided for elected soldiers’ committees, and made obedience to the Duma Military Commission conditional on its orders not contradicting the Soviet’s.',
 'Use as a concrete example of the Soviet’s influence over soldiers and the difficulty of restoring unquestioned command.',
 'Do not turn an order addressed to the Petrograd garrison into a claim that the Soviet formally commanded every Russian armed force.'),
('October 1917','Lenin pressed for the takeover; Trotsky helped organise it',
 'Bolshevik-led forces seized key positions in Petrograd and overthrew the Provisional Government. Trotsky, a Bolshevik and chairman of the Petrograd Soviet, helped organise the operation through its Military Revolutionary Committee.',
 'Connect political leadership with the practical organisation of Red Guards, sympathetic soldiers and sailors.',
 'February removed the Tsar; October removed the Provisional Government. Trotsky’s role was more than merely being sympathetic to workers and soldiers.'),
('October 1917','Limited resistance in the capital was not a national mandate',
 'The Provisional Government had little dependable armed support in Petrograd. Bolshevik-led forces benefited from organised supporters, sympathetic troops and the unwillingness of many others to defend the government.',
 'Explain how an organised minority could seize the main centre of government without a nationwide election victory.',
 'Relatively limited resistance during the Petrograd takeover does not mean universal support, no violence anywhere, or secure control of the whole former empire.'),
]),
('government','Party, councils and government',[
('October 1917 onwards','Sovnarkom was the executive government',
 'Sovnarkom means the Council of People’s Commissars. The Second Congress of Soviets established it after the October takeover, with Lenin as chairman. Commissars were government ministers with revolutionary titles.',
 'Identify who directed government and distinguish the executive from a political party or a representative assembly.',
 'Lenin chaired the government, rather than being just one ordinary minister. The founding decree described it as governing until the Constituent Assembly met.'),
('1917','The Congress of Soviets was a national representative gathering',
 'The All-Russian Congress of Soviets brought together delegates from soviets. In 1917 the relevant congress represented workers’ and soldiers’ councils; peasants also had their own soviet organisations. The Congress claimed authority to establish and supervise government.',
 'Explain the claimed source of Sovnarkom’s authority: a national gathering of soviet representatives rather than the Bolshevik membership alone.',
 'The Congress of Soviets was not the Bolshevik Party Congress. Nor did every member of every local soviet sit in the national Congress.'),
('Late 1917–early 1918','Bolshevik control and soviet authority were different claims',
 'The Bolshevik Party was a political organisation; soviets were representative councils; Sovnarkom was the executive. Bolshevik leaders controlled the government while claiming to exercise power through and on behalf of the soviets.',
 'Separate formal institutions and claims to legitimacy from the people who actually controlled decisions.',
 'Overlapping leaders did not make party and state identical. Bolshevik dominance developed unevenly; not every council or worker supported the party.'),
('October 1917','The Land Decree recognised peasants’ gains',
 'The Land Decree abolished landlords’ ownership and private property in land, recognising the drive to redistribute land. Peasant households could continue cultivating land even though private legal ownership had been abolished.',
 'Explain how accepting immediate peasant land demands helped the Bolsheviks gain support beyond their urban base.',
 'Household use of a plot and private legal ownership are different. This was not an immediate system of compulsory collective farms.'),
]),
('assembly','The challenge of the Constituent Assembly',[
('November 1917','The election exposed the limits of Bolshevik support',
 'The Bolsheviks inherited the commitment to elect a Constituent Assembly to decide Russia’s political system. The Socialist Revolutionaries emerged as the largest grouping; the Bolsheviks remained a minority.',
 'Show why strength in important urban centres did not establish a national parliamentary majority or an uncontested right to rule.',
 'The election was not a vote restricted to communists. Exact disputed seat totals are unnecessary for this argument.'),
('January 1918','The Assembly was dispersed after one sitting',
 'The Assembly would not accept Bolshevik authority on the required terms. Bolshevik power holders used armed force to prevent it continuing. Lenin justified soviet authority as superior and argued that the electoral lists did not properly reflect the SR split.',
 'Explain how the government removed an elected alternative that could have challenged or restrained it. This happened before the main phase of the Civil War.',
 'Lenin’s justification is evidence of his argument, not proof that all working people preferred Bolshevik rule. Losing an election did not automatically remove leaders who retained armed and governmental power.'),
('Late 1917–March 1918','The Left SR coalition shows that one-party rule developed in stages',
 'Left Socialist Revolutionaries joined Sovnarkom in a coalition with the Bolsheviks in late 1917. They left the government in March 1918 in opposition to the peace settlement with Germany.',
 'Qualify the claim that every rival socialist group was excluded from government immediately after October.',
 'They joined the government, not the Bolshevik Party. Their departure did not mean all opposition or popular discontent instantly disappeared.'),
]),
('peace','The position by March 1918',[
('December 1917; March 1918','Armistice first, then Brest-Litovsk',
 'An armistice in December 1917 suspended fighting with the Central Powers. The Treaty of Brest-Litovsk in March 1918 ended Russia’s participation in the First World War on extremely harsh terms.',
 'Keep the October takeover, the ceasefire and the final peace treaty in their correct sequence.',
 'An armistice is a suspension of fighting; it is not the same as the completed peace treaty. The wider First World War continued.'),
('March 1918','Lenin prioritised survival over avoiding a humiliating peace',
 'Russia could not successfully continue the war in its exhausted condition. Lenin accepted enormous territorial and economic losses to remove German military pressure and preserve the revolutionary government.',
 'Explain the trade-off: peace gave the regime breathing space but deepened hostility, including opposition from Left SRs and some Bolsheviks.',
 'The treaty did not create unity or make Bolshevik power secure. Avoid claiming that every soldier or worker approved the settlement.'),
('By March 1918','Power had been seized, but secure control had not been achieved',
 'The Bolsheviks held central government, had closed the Constituent Assembly and had taken Russia out of the world war. They still faced economic disruption, food shortages, political opponents and conflicting demands across the former empire.',
 'Frame the next question: how could a government in this position survive and extend its control?',
 'Important urban and military support coexisted with limited national backing. The main Civil War, terror and later centralisation remain the next study topics.'),
])]
entries=[]
for sid,title,rows in groups:
    for date,name,evidence,use,limit in rows:
        entries.append(dict(id=f'R{len(entries)+1:02d}',session='2026-11-09',section=sid,date=date,title=name,evidence=evidence,use=use,limit=limit))
(BANK/'entries.json').write_text(json.dumps({'updated':'2026-11-09','scope':'Opening Chapter 01 study through Brest-Litovsk; corrected discussion and recall, not a mastery score','entries':entries},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
template=(BRBANK/'My Britain Revision Bank.html').read_text(encoding='utf-8')
styles=re.search(r'<style>(.*?)</style>',template,re.S).group(1)
head=f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>My Russia Revision Bank</title><link rel="stylesheet" href="assets/history.css"><style>{styles}\n:root{{--page:#fbf3e4;--red:#d62828}} .timeline td:first-child{{width:30%}} .timeline{{font-size:10.8pt}} .reference{{overflow-wrap:anywhere}}</style></head><body><main class="page">'
nav=f'<nav class="reading-nav"><a href="{(ROOT/"00 START HERE.html").as_uri()}">Start Here</a><a href="{(RU/"00 START HERE.html").as_uri()}">Russia</a><a href="{(LOG/"History Study Session Log.html").as_uri()}">Session log</a></nav>'
intro='''<section class="opener intro"><div class="kicker">Russia 1917-91 | My revision | 9 November 2026</div><h1>My Russia<br>Revision Bank</h1><p class="standfirst">My personal evidence bank from reading, discussion and recall.</p><div class="summary"><p><b>20 entries from the opening study session.</b> Russia’s background, the two revolutions, competing claims to govern and the peace settlement of March 1918.</p></div><p>Each entry gives <b>evidence, its use and a limit</b>. These are the corrected versions of what we studied. Cover an entry and explain its significance before checking it. Inclusion records coverage, not secure retention.</p><h2>The sequence to keep clear</h2><table class="timeline"><thead><tr><th>Date</th><th>What changed?</th></tr></thead><tbody><tr><td>February 1917</td><td>The Tsar abdicated; the Provisional Government took office.</td></tr><tr><td>October 1917</td><td>Bolshevik-led forces overthrew the Provisional Government.</td></tr><tr><td>November 1917</td><td>The Constituent Assembly election produced an SR lead and a Bolshevik minority.</td></tr><tr><td>January 1918</td><td>The Assembly was dispersed after one sitting.</td></tr><tr><td>March 1918</td><td>Brest-Litovsk ended Russia’s participation in the world war.</td></tr></tbody></table><p class="small">February and October are the conventional revolution names from Russia’s old calendar. They fall in March and November in the Gregorian calendar.</p></section>'''
body=''
for sid,title,rows in groups:
    body+=f'<section class="topic" id="{sid}"><div class="topic-opening"><h2>{e(title)}</h2></div>'
    for x in [z for z in entries if z['section']==sid]:
        body+=f'<article class="bank-entry"><div class="entry-date">{e(x["date"])}</div><h3>{x["id"]} | {e(x["title"])}</h3><p><b>Evidence.</b> {e(x["evidence"])}</p><p><b>Use.</b> {e(x["use"])}</p><p><b>Limit.</b> {e(x["limit"])}</p></article>'
    body+='</section>'
source=f'''<section class="topic reference"><h2>Sources and next step</h2><p>The main basis is <a href="{(RU/'99 Reading Views and Course Sources/01 - From revolution to one-party rule 1917-24.html').as_uri()}">Chapter 01: From revolution to one-party rule</a>, sections 1–3 and the opening of section 4, with the clarifications discussed on 9 November. The course maps its core material to the supplied Pearson <i>Communist States in the 20th Century</i> (2015), printed pages 12–20 / PDF pages 14–22.</p><ul><li><a href="https://avalon.law.yale.edu/20th_century/soviet_001.asp">Petrograd Soviet Order No. 1</a>: its provisions and intended recipients.</li><li><a href="https://www.marxists.org/archive/lenin/works/1917/oct/25-26/26e.htm">Decree establishing the Council of People’s Commissars</a>: government, chairman and relationship to the coming Assembly.</li><li><a href="https://www.marxists.org/archive/lenin/works/1918/jan/06b.htm">Lenin on dissolving the Assembly</a>: his justification, not independent proof of popular consent.</li><li><a href="https://en.wikisource.org/wiki/The_Land_Revolution_in_Russia/Land_Decree_of_November_8%2C_1917">The Land Decree</a>: abolition of private landownership and land use.</li></ul><p><b>Next:</b> briefly retrieve the February–October distinction, party versus government, and the Left SR coalition; then resume Chapter 01, section 4, after Brest-Litovsk, with the Civil War. The rest of Chapter 01 is not recorded as completed.</p></section>'''
(BANK/'My Russia Revision Bank.html').write_text(head+nav+intro+body+source+'</main></body></html>',encoding='utf-8')

sessions=json.loads((LOG/'sessions.json').read_text(encoding='utf-8'))
assert not any(x['date']=='2026-11-09' for x in sessions['sessions'])
session=dict(id='2026-11-09-01',date='2026-11-09',subject='Britain WHI01/1D and Russia WHI02/1C',mode='Independent study and tutor lesson',estimated_hours=3,independent_hours=2,tutor_hours=1,duration_basis='User reported 2 hours individual study and 1 hour with tutor. No subject split or exact timing inferred from chat timestamps.',exact_start=None,exact_finish=None,breaks_minutes=None,
 core_scope=['Britain Chapter 04: private lives and the permissive society; six reforms, limits, Jenkins, private members’ bills, opposition, and censorship','Earlier Britain election recall and ministerial/union-reform clarifications','Russia Chapter 01 sections 1–3 and the opening of section 4 through Brest-Litovsk: background, ideology, land, war, February/October, dual power, Trotsky, institutions and the Constituent Assembly'],
 completed_work=['Britain oral recall with targeted corrections; official question examples discussed','Assistant supplied a model censorship paragraph; not an independent student paragraph','Russia extended oral recall and targeted feedback on chronology, party/coalition distinctions and limits of popular support','User reported giving the final Britain answers, but their transcription did not arrive; session closed at user request'],
 tutor_scope='User reported starting Russia with tutor today; one hour confirmed, precise lesson coverage not confirmed',
 carry_forward=['Russia: February ended monarchy; October brought Bolsheviks to power; November 1917 election; January 1918 Assembly dissolution; March 1918 Brest-Litovsk','Russia: SR means Socialist Revolutionary; Left SRs joined a government coalition, not the Bolshevik Party; government control differed from claimed soviet authority','Britain: precise Act names and limits, two/five-year divorce rules, legal versus social change; final check unavailable for assessment'],
 next='Russia: Chapter 01 section 4 after Brest-Litovsk, beginning the Civil War. Britain: brief delayed Chapter 04 recall/application; Chapters 01–03 and 05 have already been studied, so do not restart them.',
 full_essay_completed=False,exam_mark=None,independent_paragraphs=0,assessment='Recall and discussion only. No numerical mark or mastery claim. Final Britain transcription unavailable.',evidence_entries_added=[x['id'] for x in entries],personal_russia_bank=str((BANK/'My Russia Revision Bank.pdf').relative_to(ROOT)),personal_britain_bank='Unchanged at 60 entries; today’s Chapter 04 additions have not been appended to that bank.')
sessions['sessions'].append(session)
(LOG/'sessions.json').write_text(json.dumps(sessions,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
s=(LOG/'History Study Session Log.html').read_text(encoding='utf-8')
s=s.replace('<strong>~7.5 h</strong>','<strong>~10.5 h</strong>').replace('<strong>2</strong><span>Sessions recorded','<strong>3</strong><span>Dated sessions recorded')
chart='''<svg class="chart" viewBox="0 0 650 230" role="img" aria-labelledby="chart-title chart-desc" xmlns="http://www.w3.org/2000/svg"><title id="chart-title">Study time by date</title><desc id="chart-desc">7 November about 4 hours independent; 8 November 3.5 hours independent; 9 November 2 hours independent plus 1 hour tutor. Total about 10.5 hours.</desc><g font-family="InterW,Arial,sans-serif" fill="#111111"><text x="0" y="24" font-size="15">7 November</text><rect x="160" y="5" width="352" height="27" fill="#ef233c"/><text x="524" y="25" font-size="16">~4 h</text><text x="0" y="71" font-size="15">8 November</text><rect x="160" y="52" width="308" height="27" fill="#ef233c"/><text x="480" y="72" font-size="16">3.5 h</text><text x="0" y="118" font-size="15">9 November</text><rect x="160" y="99" width="176" height="27" fill="#ef233c"/><rect x="336" y="99" width="88" height="27" fill="#111111"/><text x="436" y="119" font-size="16">3 h</text><line x1="160" y1="145" x2="600" y2="145" stroke="#5f574b"/><g font-size="12"><text x="157" y="164">0</text><text x="245" y="164">1</text><text x="333" y="164">2</text><text x="421" y="164">3</text><text x="509" y="164">4</text><text x="584" y="164">5 h</text></g><rect x="0" y="186" width="14" height="14" fill="#ef233c"/><text x="22" y="198" font-size="13">Independent: ~9.5 h</text><rect x="252" y="186" width="14" height="14" fill="#111111"/><text x="274" y="198" font-size="13">Tutor: 1 h</text><text x="0" y="224" font-size="11">User-reported durations. No exact clock times or subject allocation inferred.</text></g></svg>'''
s=re.sub(r'<svg class="chart".*?</svg>',chart,s,count=1,flags=re.S)
newlog=f'''<section class="topic session-detail" id="session-2026-11-09"><div class="kicker">Session 03 | 9 November 2026</div><h1>Britain reforms<br>and Russia’s opening</h1><p class="standfirst">2 hours independent study + 1 hour with the tutor = 3 hours today.</p><p>Chinua supplied these durations. The two independent hours cover Britain and Russia together; no per-subject split is assumed. The tutor hour concerned starting Russia, but its precise coverage is not confirmed.</p><h2>Britain: what we covered</h2><p>Chapter 04: the inherited laws, pressures for reform, Roy Jenkins and government time for private members’ bills. The six reforms were the Murder (Abolition of Death Penalty) Act 1965, Sexual Offences Act 1967, Abortion Act 1967, Family Planning Act 1967, Theatres Act 1968 and Divorce Reform Act 1969.</p><p>Discussion connected legal change with slower and uneven changes in attitudes and practice. It included the reforms’ limits, Whitehouse and religious opposition, and censorship. The 1959 obscenity law and 1960 <i>Lady Chatterley</i> trial were earlier context, not achievements of Wilson’s government. Earlier recall covered the 1964, 1966 and 1970 elections; clarifications revisited Jenkins, Callaghan, Castle and <i>In Place of Strife</i>.</p><h2>Russia: what we covered</h2><p>Chapter 01, sections 1–3 and the opening of section 4 through Brest-Litovsk: the empire and its social groups; land demands; Marxism and Lenin’s vanguard; Bolsheviks, Mensheviks and SRs; the world war; February and October; dual power; Trotsky and the takeover; Sovnarkom, soviets and their Congress; the Constituent Assembly; the Left SR coalition; and peace in March 1918.</p><h2>Recall, writing and limits</h2><p>Britain oral recall showed a connected explanation of reform and its limits, with corrections to names, dates, divorce rules and the distinction between law and social attitudes. A censorship model paragraph was supplied by the assistant. <b>No new independent paragraph or full essay was completed.</b></p><p>Russia’s final blurt explained wartime pressures, the Assembly conflict and the costs of peace. It repeatedly substituted February for the October takeover and confused Left SR membership of government with membership of the Bolshevik Party. Feedback corrected these and the overstatement that the Bolsheviks had no popular support.</p><p><b>Final Britain check:</b> Chinua said he gave the answers, but the transcription did not load. Those answers cannot be assessed; no extra attempt was requested. The session ended at his request.</p><h2>Keep these three points clear</h2><ol><li><b>Russia chronology:</b> February 1917 removed the Tsar; October removed the Provisional Government; the Assembly election was in November, its dissolution in January 1918, and Brest-Litovsk in March 1918.</li><li><b>Institutions:</b> SR means Socialist Revolutionary. Left SRs joined a government coalition, not the Bolshevik Party. Bolshevik control of government differed from its claim to rule on behalf of the soviets.</li><li><b>Britain:</b> retain the precise Act names and limits, two years’ separation with consent versus five without, and de jure legal change versus de facto practice and attitudes.</li></ol><h2>Saved evidence and next study</h2><p><a href="{(BANK/'My Russia Revision Bank.html').as_uri()}">My Russia Revision Bank</a> now contains 20 corrected entries through March 1918, with evidence, uses and limits. The separate Britain personal bank remains at 60 entries; Chapter 04 has not yet been appended there.</p><p><b>Russia:</b> resume section 4 after Brest-Litovsk, beginning the Civil War. The main Civil War, terror and later centralisation have not been completed. <b>Britain:</b> a short delayed Chapter 04 recall or independent application can precede new material; Chapters 01–03 and 05 have already been studied.</p><p>Total recorded across three dates: <b>approximately 10.5 hours</b> (9.5 independent + 1 tutor), with <b>three independent paragraphs</b> from the earlier sessions. Coverage and immediate recall do not establish secure retention.</p></section>'''
s=s.replace('</main>',newlog+'</main>',1)
(LOG/'History Study Session Log.html').write_text(s,encoding='utf-8')

banklink=f'<a href="{(BANK/"My Russia Revision Bank.pdf").as_uri()}">My Russia Revision Bank</a>'
bankhtml=f'<a href="{(BANK/"My Russia Revision Bank.html").as_uri()}">Read online</a>'
latest='9 November 2026 · Britain Chapter 04 and Russia Chapter 01 through Brest-Litovsk. 2 hours independent study + 1 hour tutor. Total logged: approximately 10.5 hours.'
p=ROOT/'00 START HERE.html'; s=p.read_text(encoding='utf-8')
s=re.sub(r'(<h3>Your latest study</h3><p>).*?(</p>)',lambda m:m[1]+latest+m[2],s,count=1,flags=re.S)
s=s.replace('<a href="'+(LOG/'History Study Session Log.pdf').as_uri()+'">Graphical session log</a>',banklink+'<a href="'+(LOG/'History Study Session Log.pdf').as_uri()+'">Graphical session log</a>',1)
p.write_text(s,encoding='utf-8')
p=RU/'00 START HERE.html';s=p.read_text(encoding='utf-8')
insert=f'<section id="my-russia-revision-bank" class="focus"><h2>My Russia Revision Bank</h2><p>20 corrected entries from your 9 November study, from Russia’s background to Brest-Litovsk in March 1918. Evidence, uses and limits.</p><div class="links">{banklink}{bankhtml}</div><p class="muted">Next lesson: Chapter 01, section 4 after Brest-Litovsk, beginning the Civil War.</p></section>'
s=s.replace('<h2>Revision and written work</h2>',insert+'<h2>Other revision and written work</h2>',1)
p.write_text(s,encoding='utf-8')
p=RU/'99 Reading Views and Course Sources/Russia - Course home.html';s=p.read_text(encoding='utf-8')
s=s.replace('</header>',f'</header><section class="start"><h2>My Russia Revision Bank</h2><p>{banklink} · {bankhtml}</p><p>20 entries from 9 November, through Brest-Litovsk. Resume Chapter 01 section 4 with the Civil War after a brief recall of the chronology.</p></section>',1)
p.write_text(s,encoding='utf-8')
p=ROOT/'01 Unit 1 - Britain 1964-90/00 START HERE.html';s=p.read_text(encoding='utf-8')
# Preserve all lesson links; update only the dated learner checkpoint if present.
s=re.sub(r'(<h3>Your latest study</h3><p>).*?(</p>)',lambda m:m[1]+'9 November 2026 · Chapter 04 reforms, Jenkins, censorship and legal versus social change studied through discussion and oral recall. Next: brief delayed recall or independent application, then new material. Today’s 2 independent hours were shared with Russia.'+m[2],s,count=1,flags=re.S)
p.write_text(s,encoding='utf-8')

record='''On **9 November 2026**, Chinua reported **2 hours of individual study plus 1 hour with his tutor: 3 hours today**. No division of the two independent hours between Britain and Russia, exact clock times or break duration is inferred. The tutor hour involved starting Russia, but exact tutor coverage is unconfirmed. Across the three dated entries the log totals **approximately 10.5 hours: 9.5 independent and 1 tutor**, with **three independent paragraphs**, all from earlier sessions.

**Britain:** Chapter 04’s main content was studied through explanation and oral recall: inherited laws, reform pressures, Jenkins, private members’ bills and parliamentary time, all six reforms and their limits, legal versus social change, opposition and censorship. Earlier election recall and ministerial/union-reform clarifications were also covered. Official question examples were discussed and an assistant-authored censorship paragraph supplied; this was not new independent writing. The user said he supplied the final Britain recall answers, but their transcription did not arrive. Do not assess unseen answers or require a repeat after his request to stop.

**Russia:** Chapter 01 sections 1–3 and the opening of section 4 through the March 1918 Treaty of Brest-Litovsk. Coverage included background and land; ideology and parties; the world war; February/October; dual power; Trotsky; Sovnarkom, soviets and their Congress; the Constituent Assembly and Left SR coalition. The final oral blurt explained pressures and competing authority but repeatedly substituted February for the October takeover, confused SR terminology and government coalition with party membership, and overstated the absence of popular support. Feedback repaired these. Later questions clarified Bolshevik governmental control versus claimed soviet authority. No mastery or numerical mark is inferred.

**Next Russia:** briefly retrieve February versus October, the institutions and the Left SR coalition; resume section 4 after Brest-Litovsk with the Civil War. The main Civil War, terror and later centralisation are not recorded as completed. **Next Britain:** delayed Chapter 04 recall or independent application before new material. Do not restart Chapters 01–03 or 05; Chapter 04 is no longer unstudied.

- Personal Russia bank: `02 Unit 2 - Russia 1917-91/02 Revision Banks/01 My Russia Revision Bank/`, with 20 corrected entries in JSON, HTML and PDF. Added to root and Russia START HERE and the Russia course home. The earlier whole-course reference remains separate.
- Personal Britain bank remains at 60 entries. Today’s Chapter 04 material has not been appended to that bank.
- Session log JSON, HTML and PDF record both subjects, the 2 + 1 hours, corrections and stopping points. The live tutor documents were not edited in this close-out.
- The earlier Chapter 05 defence-spending percentage remains unverified. Do not reuse it as a share of the government budget or treat this session as resolving it.

The session is ended at the user’s request. No background study or monitoring is implied.
'''
p=REC/'HANDOVER.md';s=p.read_text(encoding='utf-8');s=s.replace('updated 8 November 2026.','updated 9 November 2026.',1)
pos=s.find('\n\n');s=s[:pos+2]+'## Britain and Russia study close — 9 November 2026\n\n'+record+'\n'+s[pos+2:];p.write_text(s,encoding='utf-8')
p=REC/'CURRENT-STATUS.md';s=p.read_text(encoding='utf-8');s=s.replace('# Current project status — 8 November 2026','# Current project status — 9 November 2026',1)
a=s.index('## Latest study record');b=s.index('## Reviews and continuing production',a)
s=s[:a]+'## Latest study record\n\n'+record+'\n'+s[b:];p.write_text(s,encoding='utf-8')
(WORK/'session-update.json').write_text(json.dumps({'date':'2026-11-09','russia_entries':len(entries),'hours_today':3,'hours_independent_today':2,'hours_tutor_today':1,'hours_total':10.5,'final_britain_recall':'User reported supplied; transcription unavailable; not assessed','pdfs_pending_render':[str(BANK/'My Russia Revision Bank.pdf'),str(LOG/'History Study Session Log.pdf')]},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'russia_entries':len(entries),'bank':str(BANK),'session_hours':3,'total_hours':10.5,'next':'Render and inspect both PDFs'},ensure_ascii=False))

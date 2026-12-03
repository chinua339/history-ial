from pathlib import Path
import json, re, html, hashlib, shutil

ROOT=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
W=ROOT/'work/russia-full-check'
OUT=Path(r'C:\Users\chinu\Documents\Codex\2026-11-01\edexcel-functional-skills-ial-whi041c-component-2\outputs')
OUT.mkdir(parents=True,exist_ok=True)
TB=ROOT/'02 Textbooks and Reading/Unit 2 Russia/Communist States in the 20th Century - Pearson 2015.pdf'
SPEC=ROOT/'01 Official Specification and Guides/Specification - Issue 6.pdf'
inputs=json.loads((W/'reviewed-inputs.json').read_text(encoding='utf-8'))
bank=json.loads((W/'bank-items.json').read_text(encoding='utf-8'))
refs=json.loads((W/'reference-occurrences.json').read_text(encoding='utf-8'))
official=json.loads((W/'official-question-pages.json').read_text(encoding='utf-8'))

S={
 'stats':('USSR official statistical handbook, Fifty Years (1967), printed pp. 249 and 277; PDF pp. 241 and 267','https://www.marxists.org/history/ussr/overview/sovietunion50years.pdf'),
 'family':('UN Commission on the Status of Women, 1969, E/CN.6/SR.538, p. 67: Soviet representative explains the 1968 reform','https://digitallibrary.un.org/record/4080678/files/E_CN.6_SR.534-545-EN.pdf'),
 'katyn':('Institute of National Remembrance: Katyn chronology, 13 April 1990','https://eng.ipn.gov.pl/en/news/8009,The-Katyn-Massacre-timeline.html'),
 'constitution':('CPSU official history (1939), ch. 12, reproducing the December 1937 election appeal to support Communist and non-Party candidates','https://www.marxists.org/reference/archive/stalin/works/1939/x01/ch12.htm'),
 'trial':('US diplomatic account of the January 1937 trial and its sentences','https://history.state.gov/historicaldocuments/frus1933-39/d338'),
 'congress':('Proceedings of the Fifteenth Party Congress, December 1927; notes identify the Fourteenth Congress in December 1925','https://www.marxists.org/reference/archive/stalin/works/1927/12/02.htm'),
 'coup':('Gorbachev Foundation: August 1991 chronology, including detention on 18 August','https://www.gorby.ru/en/gorbi_fund/meropriyatiya/event_2273'),
 'agriculture':('US Joint Economic Committee, Soviet Economic Growth: comparison with the USA, printed p. 105; low fractions concern labour productivity','https://www.jec.senate.gov/reports/85th%20Congress/Soviet%20Economic%20Growth%20-%20A%20Comparison%20with%20the%20United%20States%20%28100%29.pdf'),
 'gulag':('Warwick CAGE working paper 218 (2015), archival prisoner statistics, Table A1','https://warwick.ac.uk/fac/soc/economics/research/centres/cage/manage/publications/218-2015_miller.pdf'),
 'amnesty':('George Mason University / National Park Service Gulag exhibition: March 1953 amnesty mainly non-political','https://gulaghistory.org/nps/onlineexhibit/dissidents/death.php.html'),
 'army':('Peter Whitewood, archival research on the Red Army purge, University of Leeds thesis; discharged and reinstated officers distinguished','https://etheses.whiterose.ac.uk/id/eprint/4447/1/The_Red_Army_and_the_Terror.pdf'),
 'school':('Canadian Institute of Ukrainian Studies, Education: eight-year compulsory education retained after the reversal of other reforms','https://www.encyclopediaofukraine.com/display.asp?linkpath=pages%5CE%5CD%5CEducation.htm'),
 'league':('Encyclopedia of Russian History: League founded in 1925; Militant added in 1929','https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/league-militant-godless'),
 'lenin':('Stalin report, June 1924: approximately 250,000 in the Lenin enrolment by that point','https://www.marxists.org/reference/archive/stalin/works/1924/06/17.htm'),
 'alcohol':('Reagan Presidential Library contemporary briefing: anti-alcohol campaign intensified in May 1985','https://www.reaganlibrary.gov/public/digitallibrary/smof/cos/regan/box-005/40-468-7257737-005-017-2017.pdf'),
 'miners':('Contemporary Associated Press report, 2 November 1989, reproduced in Notre Dame Observer, 3 November, p. 9','https://archives.nd.edu/observer/1989-11-03_v23_044.pdf'),
 'nobel':('Nobel Foundation: Pasternak, 1958 award and enforced refusal','https://www.nobelprize.org/prizes/literature/1958/summary/'),
 'yeltsin':('US Congressional Record, 13 June 1991, contemporary report of Yeltsin winning over 57%','https://www.govinfo.gov/content/pkg/GPO-CRECB-1991-pt10/pdf/GPO-CRECB-1991-pt10-7-2.pdf'),
}
issues=[]
def issue(id,priority,where,correction,evidence,items=(),kind='Correction'):
 issues.append(dict(id=id,priority=priority,where=where,correction=correction,evidence=evidence,items=list(items),kind=kind))

issue('F01','1','4.2 pp. 2, 5, 7; Bank 4.2f p. 27',
 'Replace the claim that the 1968 Family Code made divorce harder again. The 1965–66 and 1968 reforms simplified divorce, while policy continued to value stable families. Distinguish the Union-wide 1968 Fundamentals from the RSFSR code of 1969. Rebuild the Khrushchev–Brezhnev comparison; a straightforward relaxed/tightened contrast is misleading.',
 'Textbook printed pp. 97, 102–103 supplies the misleading framing; family.',('4.2f',))
issue('F02','1','4.1 pp. 3, 5; Bank 4.1d p. 24',
 '178m square metres in 1951 and 394m in 1961 are not annual housing output. The matching official figures are 178.1m for 1951–55 and 394.4m for 1961–65, in the table’s non-collective-farm construction category. Prefer a simple, accurately labelled five-year comparison or remove these figures from compulsory recall.',
 'Textbook printed p. 95 repeats the annual error; stats, printed p. 249.',('4.1d',))
issue('F03','1','1.3 pp. 2–3, 8; 3.2 pp. 3–4, 6, 8; Bank C6 p. 3; answer guide p. 3',
 'Do not memorise “two million political prisoners released, 1953–60” as a securely established count. It conflates categories unless a definition and source are supplied. Separate the 1953 amnesty of mainly non-political prisoners from later political releases and rehabilitation. Retain the major reduction in repression; use a defensible, explicitly defined count only after checking it.',
 'Textbook printed p. 31 does say two million political prisoners; archival camp statistics and amnesty sources raise a substantial category problem: gulag; amnesty.',('C6',),'Source conflict / qualification required')
issue('F04','1','2.3 pp. 3–4; Bank 2.3f p. 17',
 'Remove the claim that Soviet agriculture produced only one-sixth of total US agricultural output. Very low US-relative fractions refer to productivity measures, not aggregate output. Do not silently relabel the fraction as productivity without a year and definition. Keep the supported point: large labour/investment inputs and weak productivity.',
 'Textbook printed p. 58 contains the aggregate-output claim; agriculture distinguishes output per worker from total output.',('2.3f',))
issue('F05','1','1.2 pp. 6, 9; Bank 1.2e p. 10',
 'Replace “only Communist/Party candidates could stand” with Party-controlled selection of Communist and approved non-Party candidates. The absence of genuine opposition is the relevant limitation of the 1936 Constitution.',
 'constitution: the contemporary official appeal explicitly asks electors to support non-Party candidates.',('1.2e',))
issue('F06','1','Bank C13 p. 5',
 'Separate increased criticism by 1989 from the Soviet admission of responsibility for Katyn on 13 April 1990. Booklets 3.2 and 3.3 already give 1990 correctly.',
 'katyn.',('C13',))
issue('F07','1','Answer guide p. 1; 1.1 p. 12; 1.3 p. 8',
 'Replace the rule that omissions can be criticised only if the author knew about them. Pearson permits relevant omissions through ignorance as well as deliberate omission; it rejects criticising a source for failing to describe events that had not yet happened. Always relate an omission to the enquiry and justified limits of the author’s knowledge.',
 'June 2025 Russia examiner report PDF pp. 3, 7; June 2024 report PDF p. 3. Local archive.')
issue('F08','1','Answer guide p. 2, January 2025 Q3; 1.3 p. 3 judgement box',
 'Do not present the ending of mass terror as an alternative to de-Stalinisation. It is one of its central dimensions. Assess de-Stalinisation’s impact against administrative and Party reforms, with clearly defined criteria.',
 'January 2025 Q3 mark scheme explicitly includes the terror legacy and legal reform under de-Stalinisation.')
issue('F09','1','1.1 pp. 6–7, 9, 13; 4.3 p. 2',
 'Repair stale Evidence Bank IDs. 1.1 p.6: Kronstadt/Tambov 1.1c → 1.1d; Party growth 1.1b → 1.1e. p.7: Politburo 1.1d → 1.1c. p.9: Constitution 1.1e → 1.1g; Lenin’s illness 1.1g → 1.1h. Repeat those fixes in the p.13 table; its limits row should point to 1.1h. In 4.3 p.2, enrolment 14m→20m is in 4.3c, not 4.3d (which covers the Great Retreat).',
 'Current bank IDs, checked in rendered PDF and bank/data2.py.',('1.1c','1.1d','1.1e','1.1g','1.1h','4.3c','4.3d'))
issue('F10','1','4.3 p. 7; Bank 4.3c p. 28',
 'Remove June 2017 Q4 as a direct practice link for the 1929 quota/1929–31 enrolment figures. That essay covers higher education in 1945–91. Use the early evidence for a 1920s–30s question, and use 4.3h plus repaired later coverage for June 2017 Q4. The series and question number exist; the evidence falls outside its required dates.',
 'June 2017 question paper Q4; current bank 4.3c.',('4.3c',))
issue('F11','2','1.2 p. 4',
 'Qualify the assertion that the show-trial defendants were all shot: in the 1937 trial, Radek and Sokolnikov received ten-year prison sentences. Many others were executed. Do not collapse different sentences into one outcome.',
 'trial. Booklet p.4 names Radek immediately before the blanket assertion.')
issue('F12','2','1.2 p. 4; Bank C5 p. 3 is already more careful',
 'Use “about 35,000 officers purged/dismissed” with an estimate label, not “35,000 shot or imprisoned”. Dismissal, arrest, execution and later reinstatement are different categories.',
 'army; the research distinguishes over 34,000 discharged from smaller arrest totals and later reinstatements.',('C5',))
issue('F13','2','1.2 p. 6 and model p. 9',
 '“Stalin was the only survivor of the 1924 Politburo by the end of the 1930s” is too early if survivor means alive: Trotsky lived until 1940. Say Stalin was the only one still in the Soviet leadership, or date the literal survival claim after Trotsky’s death.',
 'The same booklet p.5 correctly dates Trotsky’s murder to 1940; textbook printed pp. 26–27.')
issue('F14','2','1.3 pp. 7–8, 10; Bank C17 p. 6',
 'Make the coup’s duration consistent. The public coup ran 19–21 August 1991 (three calendar days); the four-day sequence includes Gorbachev’s detention on 18 August. Either give dates only or explain the distinction.',
 'Textbook printed pp. 134–135 uses four days; coup.',('C17',))
issue('F15','2','1.1 p. 7',
 'Change “Congress still met every year until 1926” to annual congresses through 1925; the next was in December 1927. Do not confuse the 1926 Party Conference with a Party Congress.',
 'Textbook printed p.17 contains the error; congress.')
issue('F16','2','1.1 p. 9; Bank 1.1h p. 8',
 'Remove quotation marks around “pulled from below” when attributing it to Robert Service (1997), unless the original wording and page are found. It is a useful paraphrase of the textbook’s interpretation, not a quotation established by the cited textbook passage.',
 'Textbook printed p.18 describes local members welcoming direction; that phrase is absent. 1.1 p.10 correctly presents the explanation as a paraphrase.',('1.1h',))
issue('F17','2','4.3 pp. 1–2, 4–5, 7–8; Bank 4.3f p. 29',
 'Specify which parts of Khrushchev’s 1958 education reform were reversed in 1964–66. Eight-year compulsory schooling survived; “the reform was dropped in 1964” is too sweeping. Retain the distinction between general schooling and compulsory production/work-training requirements.',
 'Textbook printed pp.110–113 is compressed; school.',('4.3f',))
issue('F18','2','3.1 pp. 1, 4, 7; Bank 3.1b p. 18',
 'Distinguish the League of the Godless founded in 1925 from its renaming as the League of the Militant Godless in 1929. Retain 1929 as the intensified anti-religious drive, not the beginning of the organisation.',
 'league; textbook printed pp.68–69.',('3.1b',))
issue('F19','2','3.1 p. 4 Must know; Bank 3.1d p. 18',
 'Replace “wartime concessions withdrawn” with renewed pressure after the war. The restored patriarchate survived; not every element of the wartime accommodation was reversed. The booklet’s later wording “controls tightened again” is better.',
 'Textbook printed p.69 and the continued Orthodox patriarchate; distinguish the institution from the fluctuating level of repression.',('3.1d',))
issue('F20','2','4.1 pp. 4–5',
 'Qualify “no mass unrest” in 1953–82: Novocherkassk in 1962 is a counterexample already taught in 3.2. For the 1989 miners’ strikes, teach conditions, shortages and pay grievances; the specific claim that these miners were unpaid needs evidence and risks importing the much later wage-arrears story.',
 '3.2 p.4; miners. Preserve the overall argument for relative stability, with limits.')
issue('F21','2','Timeline 0 pp. 2–3; Bank 1.3a p. 11 and 4.1a p. 24',
 'Split March 1985 appointment from the May 1985 anti-alcohol drive. The Great Retreat in schooling began before the 1936 family decree; label it the 1930s. Expand Bank 1.3a’s Mar–Jun 1953 heading to include September appointment/December execution; expand 4.1a’s 1926–39 heading to include its 1940 absenteeism fact.',
 'alcohol; the bank text itself gives September and 1940; textbook printed pp.105–107.',('1.3a','4.1a'))
issue('F22','2','2.3 pp. 2–3; Bank 2.3c p. 16; answer guide p. 2, June 2023 Q3',
 'Label 7.1% as the textbook’s average growth of the Soviet economy in the 1950s. It is not a measured industrial-growth rate for Khrushchev’s full tenure or the 1959–65 Seven-Year Plan. Use relevant industrial output evidence from the textbook’s plan table for that claim.',
 'Textbook printed p.54 explicitly says economy and 1950s.',('2.3c',))
issue('F23','2','2.2 p. 2; Bank 2.2e p. 14',
 'Standardise Stakhanov’s record as about 15 times the norm (102 tonnes against a norm of about seven). The booklet currently says fourteen, the bank about fifteen. Explain the organised assistance rather than treating the record as ordinary solo productivity.',
 'Textbook printed pp.44–45; constitution source also recounts the 1935 record.',('2.2e',))
issue('F24','2','Answer guide p. 3, June 2025 Q4; 1.3 pp. 6, 10; Bank C12 and 1.3f',
 'Keep the argued judgement but remove the blanket “firm until 1987 / accurate only 1988–91” division and “Party powerless by end 1990”. Assess early resistance to Andropov/Chernenko and Gorbachev’s later presidential powers alongside decline. End of the legal monopoly did not immediately remove the Party/KGB’s practical power.',
 'June 2025 Q4 mark scheme and report identify both early weakness and powers gained by the 1990 presidency.',('C12','1.3f'))

issue('U01','2','4.3 pp. 3, 7; Bank 4.3a p. 28',
 'Do not make “14m of 17m illiterate people in 1917 were women” a compulsory fact until its population and source are established. It is inconsistent as a whole-country total alongside a roughly 65% illiterate population. Keep the supported gender/rural disparity; remove the unsupported precise denominator.',
 'Textbook printed p.108 contains the same statement; no adequate denominator is supplied.',('4.3a',),'Unresolved precision')
issue('U02','2','4.3 pp. 3–4, 7–8; Bank 4.3e p. 29; answer guide p. 4',
 'Add the age band and geography to census literacy percentages. The official USSR series for ages 9–49 gives 1939 urban 93.8%, rural 84.0%; 1959 98.7% and 98.2%. The textbook’s 1939 rural 86% differs. Use one clearly identified series rather than unexplained rounded figures or a claim about every age.',
 'Textbook printed pp.108–109; stats printed p.277, visually checked.',('4.3e',),'Source conflict / definition required')
issue('U03','2','Bank C3 p. 2; 1.2 pp. 1–2; 1.1 p. 13',
 'Separate the named Lenin enrolment after Lenin’s death in 1924 from wider recruitment over 1923–25. The textbook’s 500,000 is a broad total; a contemporary June 1924 account refers to about 250,000. Do not simply replace the larger figure with the smaller one: they refer to different intervals. Prefer a dated, defined statement about recruitment and patronage.',
 'Textbook printed p.21; lenin.',('C3',),'Chronology / definition to qualify')
issue('U04','2','Bank C7 p. 3; 2.2 p. 2',
 'The very precise Magnitogorsk population jump of 25 in 1929 to 250,000 in 1932 is reproduced from the textbook but remains insufficiently secure. Estimates vary by date, temporary population and settlement boundary. Remove the exact comparison from must-learn recall pending a traceable demographic source; retain rapid construction and population growth.',
 'Textbook printed pp.44, 91. No verified like-for-like independent population series established in this review.',('C7',),'Unresolved precision')
issue('U05','2','Bank 4.2b p. 26; 4.2 p. 2',
 'Qualify the Moscow divorce statistic: a ratio of divorces to new marriages in a particular year does not establish that half of all marriages eventually ended in divorce. Preserve the scale of marital instability without making an unsupported lifetime/cohort claim.',
 'Textbook printed pp.98–99 supplies the statistic; the denominator and measurement period require clarification.',('4.2b',),'Statistical wording to qualify')

coverage=[
 ('1.1','12–20','One-party state; 1921 congress; Lenin government; centralisation are taught.','Correct the IDs, Congress date and Service attribution. The 1924–29 succession bridge is useful, but distinguish it from this bullet’s 1917–24 scope.'),
 ('1.2','20–31','Opponents in Party/government; 1930s purges; power over Party/state all present.','Fix candidates/sentences/army categories. Strengthen direct examples of wartime and postwar constraints, rather than treating personal rule as absolute throughout.'),
 ('1.3','31–35 + 114–138','Khrushchev; Brezhnev/stagnation; Gorbachev; Yeltsin and coup all present.','Expand the legal and institutional significance of the 1990 presidency. Show limits to each leader’s control, and distinguish de-Stalinisation from the Secret Speech alone. Correct coup/count claims.'),
 ('2.1','36–43','Nationalisation; War Communism; NEP; state control of both sectors covered.','Explain that war damage, disruption and drought also contributed to the 1921–22 famine. Avoid treating all collapse as the effect of one policy.'),
 ('2.2','43–52','Plans, industrial change, war preparation, collectivisation/kulaks and recovery present.','Add a short Fifth Plan 1951–53 bridge: armaments/Cold War priorities and continued agricultural weakness. Fourth Plan alone leaves the end of Stalin’s rule thin. Textbook p.52 supplies it.'),
 ('2.3','52–61 + 117–120','Light industry/chemicals/consumer goods; agriculture/Virgin Lands; Kosygin; Brezhnev economy; Gorbachev all present.','Repair attempts at reform 1964–91: add the later Brezhnev initiatives (e.g. 1973 associations) and Andropov’s 1982–84 measures from textbook p.56. Do not teach 1965 as the last serious attempt before Gorbachev. Explain agricultural incentives under late reform as well as enterprise laws.'),
 ('3.1','62–69; later controls in 122–125','Media, Stalin cult, religion under the named leaders and Brezhnev controls are present.','Give one concrete example of Brezhnev’s censorship/religious restriction to support the general explanation. Link to 3.3 for glasnost; do not duplicate a new religion chapter to 1991, which the bullet does not explicitly demand.'),
 ('3.2','70–79; later controls in 122–125, 134–138','Police heads; attacks; Khrushchev liberalisation; dissidents/Andropov; monitoring to 1991 all mentioned.','Monitoring 1982–91 is too compressed. Teach continuity of surveillance/repressive capacity alongside release of dissidents, with one verified late example. Keep the 1965–67 start of the dissident period distinct from Andropov’s KGB tenure from 1967.'),
 ('3.3','80–89 + 122–125','Proletkult, avant-garde, Socialist Realism; nonconformity; clashes to 1985; breakdown 1985–91 covered.','Strong overall thematic redistribution. Explicitly distinguish permitted criticism from abolition of controls; add one dated legal turning point if needed rather than another long narrative.'),
 ('4.1','88–96 + 117–121','Employment, housing, benefits; stability 1953–85; 1985–91 effects all covered at headline level.','1985–91 mostly repeats economic crisis. Add one distinct social-policy change and balance initial anti-alcohol health gains against revenue loss, shortages and social damage. Correct housing and strike claims.'),
 ('4.2','97–103; supplementary late-period evidence needed','Lenin/Stalin status; urban/rural differences; WWII; post-1953 family policy covered to Brezhnev.','Substantial gap: attitudes and family policy in 1985–91. Add a compact, sourced late-period section on women’s work/domestic roles, childcare/leave and policy outcomes. Repair 1968 before using the Khrushchev/Brezhnev comparison.'),
 ('4.3','105–113; supplementary late-period evidence needed','1920s/30s methods; literacy; postwar ideology; higher-education growth included.','Substantial gap: real chronological coverage to 1991, including later school/higher-education reform and changing ideological control under glasnost. “Always ideological” and a 1980 enrolment figure do not cover 1985–91. Explain uneven access/quality and achievements with correctly dated evidence.'),
]
areas=[
 ('Lenin: nature of government and centralisation','1.1','Institutional diagram, chronology and contextual links are useful; repair IDs/quote.','June 2016; June 2017; October 2018; October 2019; June 2021; June 2022; January 2024; June 2025'),
 ('Yeltsin election / August coup','1.3','Clearly flagged; retain the warning against importing August events into a June-source judgement.','June 2016; October 2017; June 2019; January 2021; January 2024; June 2024'),
 ('Collectivisation and destruction of kulaks','2.2','Well developed; keep effects, methods and reasons distinct.','January 2017; January 2018; January 2019; June 2021; January 2022; June 2023'),
 ('Brezhnev economy','2.3','Present; repair aggregate-output claim and add later reform attempts.','January 2017; October 2018; January 2021; June 2025'),
 ('Gorbachev economic reform 1985–91','2.3','Measures and consequences present; separate aim/reason/outcome questions.','October 2016; October 2019; January 2023'),
 ('Liberalisation under Khrushchev 1953–64','3.2','Present; correct the prisoner category and retain clear limits.','June 2018; January 2019; October 2020; June 2023'),
 ('Breakdown of traditional controls 1985–91','3.3','Present; chronology is mostly good, with Bank C13 requiring the 1990 Katyn fix.','June 2017; June 2019; June 2022; January 2025'),
 ('Status of women under Lenin and Stalin','4.2','Present; distinguish formal rights, work, family experience and political power.','October 2016; October 2017; June 2018; January 2020; October 2020; January 2022; January 2025'),
 ('Education in the 1920s and 1930s','4.3','Present; question-date focus is clear, but statistical claims need repair.','January 2018; January 2020; January 2023; June 2024'),
]

technique=[
 'Q1(a) value only, Q1(b) weighed evaluation, and the 10/15/25 marks are correct. Content, inference, provenance and contextual knowledge are taught. Source areas are correctly nominated. Do not convert them into predictions.',
 'Answer guide p.1: “top answers do all three in every paragraph” is a useful optional scaffold, not an official rule. Pearson assesses the answer as a whole; avoid repetitive provenance sentences added just to satisfy a template.',
 'Repair the omission rule (F07). In Q1(b), evaluation of weight must be tied to the specified enquiry, not merely a list of generic advantages and disadvantages.',
 'The live tutor document was refreshed. Its developed argument/evidence/explanation/counterargument/judgement method fits. Adapt sentence openings to the question: “a major change/difference/consequence was…” is often clearer than forcing “one reason why” and “its importance was limited” into every essay.',
 'Full-date-range instructions are generally good. Repair the late coverage and out-of-period 4.3c link. For June 2025 Q4 use institutional control, not simply economic failure or the collapse narrative; see F24.',
 'The twenty answer-guide entries are brief judgement sketches, not complete model essay plans. That is acceptable if labelled clearly. A sketch on 1982–91 should at least signpost Andropov/Chernenko as well as Gorbachev, and provide evidence for both sides.',
 'Authored practice is labelled separately from real questions. June 2021 questions are official Pearson assessment material for teacher-assessed grades, not a normal exam sitting; apply that label consistently outside booklet 1.1 too.',
 'The June 2025 Serge model correctly uses “published in 1951”. Keep publication distinct from composition (Serge died in 1947). Provenance evaluation should connect his experience/stance and the actual extract to weight, rather than treating hindsight as automatically unreliable.'
]
suggestions=[
 'Keep the continuous-reading design, chronology, causal explanation, contrasting arguments and short recall sections. This is the intended textbook-to-teaching transformation; factual repair does not require a redesign.',
 'Treat the bank as 94 multi-part items, not 94 single facts and not a complete course. C7, C8, C10 and 2.3f are overloaded. Choose one main statistic per argument and keep others as optional precision; do not expand the bank automatically to absorb every booklet fact.',
 'Repair the promise that every Must know box matches the bank. Some boxes contain extras, e.g. 2.2 p.6’s tank/aircraft production and 1.2 p.4’s 22% chistka figure. Either add a small “booklet-only evidence” label or swap out weaker bank material. Do not mislabel 1.2b (Ryutin) as containing the chistka figure.',
 'Daily 15–20-minute recall should rotate current and older items. Test explanation and an unprompted date as well as recognising an event from a displayed date. Accept accurate meaning and appropriately rounded estimates; use mistakes to select the next teaching repair.',
 'All 137 pages were rendered and visually inspected in contact sheets. No obvious clipped body text or overlapping content found. 2.2 p.9 contains only the end of its coverage note: bring it back onto p.8 if possible. The small coverage notes and 1.1 timeline deserve readable full-size treatment; preserve the user’s chosen cream/black/red design.',
 'Do not add a compulsory progress tracker or claim exam readiness from the existence of these files. Use recall and independent answers after the corrections.'
]

def esc(x):return html.escape(str(x))
def link(path,label): return f'<a href="{Path(path).as_uri()}">{esc(label)}</a>'
def evidence(s):
 text=esc(s)
 for key,(name,url) in S.items():
  text=re.sub(r'\b'+re.escape(key)+r'\b',f'<a href="{esc(url)}">{esc(name)}</a>',text)
 return text
def table(head,rows):return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+esc(h)+'</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+c+'</td>' for c in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def ul(items):return '<ul>'+''.join('<li>'+esc(x)+'</li>' for x in items)+'</ul>'
css='''body{background:#fbf3e4;color:#111111;margin:0;font:17px/1.55 system-ui,Segoe UI,sans-serif}main{max-width:1180px;margin:auto;padding:36px 26px}h1{font-size:38px;line-height:1.14}h2{border-top:3px solid #d62828;padding-top:22px;margin-top:36px}h3,a{color:#a51d1d}a{text-underline-offset:3px}header{border-top:12px solid #d62828}.banner{border-left:6px solid #d62828;background:#f1dfc6;padding:18px 24px}.small{font-size:14px}table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-bottom:1px solid #bca888;padding:10px;text-align:left;vertical-align:top}th{background:#111111;color:#fbf3e4}tr:nth-child(even){background:#f5e8d3}.scroll{overflow-x:auto}details{margin:18px 0}summary{font-weight:700;cursor:pointer}li{margin:10px 0}.priority{color:#a51d1d;font-weight:700}nav a{margin-right:15px}code{overflow-wrap:anywhere}section.issue{padding:10px 0;border-bottom:1px solid #d7bfa0}@media print{body{font-size:10pt}main{padding:0}details{display:block}section.issue{break-inside:avoid}}'''
parts=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Russia full independent check — 2 November 2026</title><style>'+css+'</style><main>',
 '<header><p>WHI02/1C · INDEPENDENT REVIEW · 2 NOVEMBER 2026</p><h1>Russia: keep the teaching format; correct the content before final sign-off.</h1></header>',
 '<div class="banner"><b>Review complete; corrections pending.</b> The current set is a useful teaching resource, but it is not cleared for uncorrected memorisation. Claude should fix the identified claims and gaps, rebuild, then return the changed pages for verification. No reviewed PDF was edited.</div>',
 '<p>Scope: all <b>15 current PDFs / 137 pages</b>: timeline, twelve section booklets, answer guide and <b>94-item Evidence Bank</b>. Checked against the supplied textbook, Issue 6 specification (printed pp.28–29), archived papers/mark schemes/reports, and the live tutor document. Additional historical sources resolve or flag suspect textbook claims.</p>',
 '<p class="small">“Checked” means the current text, cross-references and scope were reviewed; it does not certify every inherited statistic as independently established. Unresolved claims are identified below. Textbook pages here are printed pages; add two for PDF pages. Booklet and bank pages are PDF pages. No new teaching booklet or model answer was commissioned in this review.</p>',
 '<nav><a href="#errors">Corrections</a><a href="#coverage">Specification</a><a href="#sources">Source areas</a><a href="#exam">Exam method</a><a href="#bank">94-item check</a><a href="#archive">Question references</a><a href="#files">Files</a></nav>',
 '<h2 id="errors">Corrections, in priority order</h2><p>Priority 1: repair before daily recall or model-answer use. Priority 2: correct or qualify in the same rebuild. An unresolved source conflict is not a claim that the opposite number has been proved.</p>']
for x in issues:
 parts.append(f'<section class="issue"><h3>{esc(x["id"])} · Priority {esc(x["priority"])} · {esc(x["kind"])}</h3><p><b>{esc(x["where"])}</b></p><p>{esc(x["correction"])}</p><p class="small"><b>Evidence:</b> {evidence(x["evidence"])}</p></section>')
parts+=['<h2 id="coverage">Coverage against every specification bullet</h2><p>All twelve bullets are represented. That is not yet full teaching coverage: family policy and education to 1991 are the clearest remaining gaps. 1985–91 has generally been redistributed into the right themes; it should not become a detached UK-style interpretations chapter.</p>',
 table(['Bullet','Textbook printed pages','Present','Repair or remaining gap'],[[esc(a),esc(b),esc(c),esc(d)] for a,b,c,d in coverage]),
 '<h2 id="sources">All nine nominated source areas</h2><p>All nine are flagged in the teaching set. Their contextual and provenance prompts generally fit the IAL tasks. The lists below reconcile all 46 source parts in the 23-paper local archive; June 2021 is assessment material, not a normal sitting.</p>',
 table(['Nominated area','Booklet','Assessment','Archived series'],[[esc(a),esc(b),esc(c),esc(d)] for a,b,c,d in areas]),
 '<h2 id="exam">Exam technique and tutor scaffold</h2>',ul(technique),
 '<h2>Earlier corrections: current status</h2><p>The four requested textbook corrections are now present: Kamenev in Moscow / Zinoviev in Petrograd; Nicholas II; GPU in 1922 then OGPU in 1923; Zhenotdel founded in 1919, initially led by Inessa Armand, followed by Kollontai. Serge’s publication date, absenteeism criminalisation in 1940, the pre-1917 placement of the rural schooling baseline, and the Katyn massacre in 1940 rather than its 1943 discovery have also been repaired. Rokossovsky is used instead of the false claim that Zhukov was a camp prisoner. Keep those corrections.</p>',
 '<p>Use a scope note where figures differ by definition. Approximate famine estimates and official production totals should remain labelled as estimates/official figures. The bank’s remaining weak statistics should be removed or qualified rather than given stronger-looking precision.</p>',
 '<h2>Keep the resource decisive</h2>',ul(suggestions),
 '<h2 id="bank">Evidence Bank: every item reviewed</h2><p>Every current item is listed below. “No additional discrepancy identified” means comparison with its mapped textbook section and exam use did not disclose a further error; it is not an independent guarantee of every figure. Listed issues apply to the booklet repetitions as well as the bank. All items also remain subject to the coverage and technique findings above.</p>']
bankrows=[]
for k,row in bank.items():
 matches=[x['id'] for x in issues if k in x['items']]
 sec=k[:3] if not k.startswith('C') else None
 pp=next((v[1] for v in coverage if v[0]==sec),'Cross-theme: see linked sections')
 heading=re.search(r'<b>(.*?)</b>',row[2]);heading=heading.group(1) if heading else re.sub('<[^>]+>','',row[2])[:65]
 note=('See '+', '.join(matches)) if matches else 'No additional discrepancy identified against mapped source; retain estimates/qualifiers.'
 if k in ['4.1f','4.2f','4.3h','3.2f','2.3d']:note+=' Coverage repair required in this section.'
 bankrows.append([esc(k),esc(heading),esc(pp),esc(note)])
parts.append('<details><summary>Open the 94-item audit register</summary>'+table(['ID','Heading','Textbook printed pages','Finding'],bankrows)+'</details>')
parts+=['<h2 id="archive">Past-paper reference audit</h2><p>The local corpus contains 23 question papers, with 46 source parts and 69 essays. All named question references and grouped series lists in the reviewed PDFs were compared with these papers. The extraction records 216 explicit reference occurrences (94 distinct series/question labels), with grouped references checked separately. The twenty answer-guide series/question pairings match the archive.</p>',
 '<p><b>No remaining wrong series/question number was found.</b> The material does contain the out-of-period teaching link at 4.3c (F10) and broad topic labelling that should be tightened: 1.3 p.9’s January 2019 Q3 is stable <em>society</em>, whereas October 2017 Q4 is political stability. Use the former with 4.1 as well. The June 2021 status needs consistent labelling. A preliminary suspected error in Bank 4.2c was rechecked and rejected: October 2016 Q1(b) is already correct.</p>',
 '<p>Question-frequency claims describe this public archive only. They do not include restricted 2026 material and are not predictions. The June 2025 Q1(a) generic grid is missing from that scheme; January 2025 supplies the correct Level 3 / 7–10 grid.</p>']
qrows=[]
for s,v in sorted(official.items(),key=lambda a:(a[0][-4:],{'January':1,'June':2,'October':3}[a[0].split()[0]])):
 p=ROOT/'03 Past Papers/Unit 2 Russia'/s/'Question paper.pdf'
 for q,r in v['questions'].items():qrows.append([link(p,s),esc('Q'+q),esc(r['text'])])
parts.append('<details><summary>Open the question register used for checking (115 questions/parts)</summary>'+table(['Series','Question','Official question'],qrows)+'</details>')
parts+=['<h2 id="files">Reviewed files and preservation</h2>']
file_rows=[]
for f in inputs:
 path=ROOT/f['file']; current=hashlib.sha256(path.read_bytes()).hexdigest()
 if current!=f['sha256']:raise RuntimeError('Reviewed PDF changed: '+str(path))
 file_rows.append([link(path,path.name),esc(f['pages']),'<code>'+f['sha256']+'</code>'])
parts.append(table(['Current PDF','Pages','SHA-256 (unchanged)'],file_rows))
parts+=['<h2>Working sources</h2><p>'+link(SPEC,'Issue 6 specification, Russia printed pp.28–29')+' · '+link(TB,'Supplied Pearson textbook')+' · '+link(ROOT/'03 Past Papers/Archive index.html','Local official exam archive')+'</p>',
 '<p><a href="https://docs.google.com/document/d/1aHCMaYna10q6Vj4VS2s4FfdwMaDMp3-_WTolH05q5Yw/edit?tab=t.0">Live tutor document</a> was opened for this review; the current developed essay plan supports a flexible argument scaffold. It is not the official assessment authority.</p>',
 '<p>External references are linked next to the relevant findings. The official housing/literacy tables and UN family-law statement were opened and visually checked. Where external corroboration remained insufficient, the finding is explicitly unresolved. Sources with propaganda or institutional purposes are used for the particular event, rule or recorded table, not as neutral accounts of every outcome.</p>',
 '<h2>Next action for Claude</h2><p>Correct the flagged facts/IDs and the exam-method wording first; fill the limited late-period gaps; rebuild the affected PDFs while preserving the current accepted teaching style and earlier versions. Return the changed pages and a short correction log for verification. This review does not mark the current PDFs as corrected.</p>',
 '</main></html>']
report=''.join(parts)
shared=ROOT/'07 Shared Handover/Russia - Full independent check - 2026-11-02.html'
shared.write_text(report,encoding='utf-8')
public=OUT/shared.name;public.write_text(report,encoding='utf-8')
(W/'audit-findings.json').write_text(json.dumps({'issues':issues,'coverage':coverage,'source_areas':areas,'sources':S,'inputs':inputs,'bank_items':len(bank),'explicit_references':len(refs),'pages':sum(x['pages'] for x in inputs)},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'report':str(public),'shared':str(shared),'issues':len(issues),'items':len(bank),'pages':sum(x['pages'] for x in inputs),'all_pdfs_unchanged':True},indent=2))

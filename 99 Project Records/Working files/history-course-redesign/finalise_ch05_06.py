from pathlib import Path
import json

root=Path(__file__).resolve().parent
out=root/'codex-reviewed-sources'
out.mkdir(exist_ok=True)
repairs={
'ch05-world-role-and-1970.html':[
('In January 1963 Britain persuaded the rulers of the surrounding sheikhdoms to join with Aden in a <b>Federation of South Arabia</b>, hoping that a friendly federation would allow Britain to keep its base after independence.', 'In January 1963 Aden joined the <b>Federation of South Arabia</b>, linking the colony to neighbouring territories ruled by local sheikhs. Britain hoped that a friendly federation would allow it to keep its base after independence. The arrangement was contested: Adeni opponents feared domination by the traditional rulers as well as continuing British influence.'),
('The textbook simply records that Aden “was abandoned”, but the story is of a settlement Britain tried to build and could not sustain at a price it was willing to pay.', 'Britain tried to build a friendly successor state around its base, but local resistance and the cost of the commitment undermined that strategy. Withdrawal was therefore both a loss of imperial control and a decision to reduce an unsustainable commitment.'),
('relied instead on <b>sanctions</b>.', 'relied instead on <b>sanctions</b>: restrictions on trade and economic dealings intended to put pressure on Smith’s government.'),
('Devaluation in November 1967 forced much deeper cuts.', 'After devaluation in November 1967 ministers chose much deeper cuts as part of their effort to restore financial confidence.'),
('The textbook says all British troops were to leave by 1971; more precisely, the 1968 plan was to withdraw the main garrisons and bases, while dependencies such as Hong Kong remained and Britain still had obligations in the region.', 'The plan concerned the main garrisons and bases. Hong Kong remained a British dependency, and Britain retained other obligations in the region.'),
('The biggest test was <b>Vietnam</b>.', 'The biggest test was Vietnam, where the United States was fighting to prevent a communist victory over South Vietnam. American leaders wanted allied support; Wilson had to balance that pressure against British resources and opposition to the war inside Labour.'),
('National Army Museum, “Aden Emergency 1963–67” (Aden’s importance; Federation of South Arabia, January 1963; grenade attack, 10 December 1963; NLF and FLOSY; Radfan; NLF urban campaign from November 1964).', '<a href="https://www.nam.ac.uk/explore/aden-emergency">National Army Museum, “Aden Emergency”</a> (the base, armed resistance and withdrawal). For Aden joining an existing federation and the disputed political settlement, see <a href="https://api.parliament.uk/historic-hansard/commons/1962/nov/13/aden">HC Deb 13 November 1962, “Aden”</a>, and <a href="https://documents.un.org/api/symbol/access?l=en&amp;s=A%2F5446%2FRev.1&amp;t=pdf">UN General Assembly, A/5446/Rev.1</a>, account of the January 1963 accession. These distinguish accession from the earlier formation of the federation.'),
('HC Deb 8 November 1967, “Aden (Withdrawal of British Forces)” (Hansard)', '<a href="https://api.parliament.uk/historic-hansard/commons/1967/nov/08/aden-withdrawal-of-british-forces">HC Deb 8 November 1967, “Aden (Withdrawal of British Forces)”</a>'),
('RAF Museum, “History of aviation timeline: 1967”', '<a href="https://www.rafmuseum.org.uk/research/research-enquiries/history-of-aviation-timeline/british-military-aviation/1967-2/">RAF Museum, “History of aviation timeline: 1967”</a>'),
('House of Commons Library, <i>UK Election Statistics 1918–2023</i> (CBP-7529)', '<a href="https://researchbriefings.files.parliament.uk/documents/CBP-7529/CBP-7529.pdf">House of Commons Library, <i>UK Election Statistics 1918–2023</i> (CBP-7529)</a>'),
],
'ch06-heath.html':[
('April: Barber’s tax-cutting Budget.', 'March: Barber’s tax-cutting Budget.'),
('<b>Timeline.</b> The Heath government. Dates from the textbook’s timeline.', '<b>Timeline.</b> The Heath government. The Budget was delivered on 30 March 1971; April in the textbook is incorrect.'),
('Protection from being sued for damages caused by a strike. Since 1906 unions had enjoyed it (Chapter 3).', 'Protection from specified civil claims arising from industrial action. It was not blanket permission for every act during a strike; violence remained unlawful.'),
('restrictions on the <b>closed shop</b>,', 'restrictions on the <b>closed shop</b>—an arrangement requiring workers to belong to a union as a condition of employment—'),
('The textbook presents this as the government finding a way out; either way, the episode made the law look unenforceable.', 'Their imprisonment had escalated the dispute rather than securing cooperation. The episode damaged confidence in the government’s legal approach; it did not mean that the Act had no legal force.'),
('the Act was clearly a failure and brought the government into contempt, because it could not enforce its own law.', 'the Act was a political failure: legal powers existed, but using them did not produce the orderly, cooperative bargaining the government wanted.'),
(' (the textbook gives 11 February)', ''),
('Barber’s April 1971 Budget cut the standard rate of income tax by 2.5 percentage points.', 'Barber had announced a 2.5-percentage-point cut in the standard income-tax rate in October 1970, taking effect in 1971–72. His Budget of 30 March 1971 added measures including higher child tax allowances. Tax reductions left households and firms with more money to spend; easier credit also encouraged borrowing.'),
('; the textbook summarises it as a six-month freeze', ''),
('the textbook takes the figure as raising questions about normal productivity.', 'these exceptional adjustments mean the estimate cannot by itself establish that workers normally produced too little.'),
('(Powell returned to Parliament in October 1974 as an Ulster Unionist MP for South Down; the textbook wrongly places this in February.)', 'Powell returned to Parliament in October 1974 as an Ulster Unionist MP for South Down.'),
('The Liberal vote rose sharply, showing disillusion with both main parties,', 'The Liberal vote rose sharply, consistent with disillusion with both main parties,'),
('with a lasting achievement in Europe and an honest attempt to modernise industrial relations,', 'with a lasting achievement in Europe and an attempt to modernise industrial relations,'),
('Stewart, p. 123 (timeline).', 'Stewart, p. 123 (timeline), corrected against <a href="https://api.parliament.uk/historic-hansard/commons/1971/mar/30/index.html">Hansard, 30 March 1971</a>, for Budget day.'),
('Industrial Relations Act 1971, as enacted (legislation.gov.uk)', '<a href="https://www.legislation.gov.uk/ukpga/1971/72/pdfs/ukpga_19710072_en.pdf">Industrial Relations Act 1971, as enacted</a>'),
('Economic History Society, “Legacies and lessons from the Upper Clyde Shipbuilders work-in of 1971/72”', '<a href="https://ehs.org.uk/legacies-and-lessons-from-the-upper-clyde-shipbuilders-work-in-of-1971-72/">Mike Power, Economic History Society, “Legacies and lessons from the Upper Clyde Shipbuilders work-in of 1971/72”</a>'),
('Barber’s 1971 Budget; 9% prices and 14% earnings, 1971–73);', 'Barber’s policy; 9% prices and 14% earnings, 1971–73). Budget chronology and the earlier announcement of the rate cut: <a href="https://api.parliament.uk/historic-hansard/commons/1971/mar/30/personal-direct-taxation">Barber’s statement, HC Deb 30 March 1971, “Personal direct taxation”</a>;'),
('House of Commons Library, CBP-7529, p. 16 (shares)', '<a href="https://researchbriefings.files.parliament.uk/documents/CBP-7529/CBP-7529.pdf">House of Commons Library, CBP-7529</a>, p. 16 (shares)'),
]}
for name,changes in repairs.items():
 s=(root/'claude/britain'/name).read_text(encoding='utf-8-sig')
 for old,new in changes:
  assert old in s,(name,old)
  s=s.replace(old,new)
 (out/name).write_text(s,encoding='utf8')
 (out/(name.replace('.html','-final-repairs.json'))).write_text(json.dumps(changes,indent=2,ensure_ascii=False),encoding='utf8')
 print(name,len(changes),'review edits')

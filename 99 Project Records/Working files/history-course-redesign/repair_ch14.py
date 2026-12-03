from pathlib import Path
import re
w=Path(__file__).parent
changes={
'codex-drafts/ch14-education.html':{
"One consistent official series for <b>England's maintained secondary pupils</b>":"Maintained schools are schools supported through the public system; this series excludes fee-paying independent schools. One consistent official series for <b>England's maintained secondary pupils</b>",
'It supported assessment of needs and provision through statements, with education in ordinary schools subject to conditions.':'It supported assessment of needs and provision through statements, with education in ordinary schools subject to conditions. A <b>statement of special educational needs</b> was a formal record of the child’s assessed needs and the provision required to meet them.',
'GCSE courses began in 1986, with first examinations in 1988, replacing the separate O-level and CSE systems in England, Wales and Northern Ireland.':'Before the GCSE, the General Certificate of Education Ordinary level (O-level) was aimed mainly at more academically advanced pupils, while the Certificate of Secondary Education (CSE) provided a qualification for a broader attainment range. These were not rigid labels for the pupils of one school type alone. GCSE courses began in 1986, with first examinations in 1988, replacing the separate systems in England, Wales and Northern Ireland.',
'The intended mechanism was that greater responsibility and parental choice would make schools more responsive and encourage improvement.':'The intended mechanism was that greater responsibility and parental choice would make schools more responsive and encourage improvement. Admissions were to open towards schools’ available capacity, while funding formulae took pupil numbers and ages into account. Attracting and retaining pupils could therefore affect resources as well as reputation, giving schools an incentive to respond to families. This did not mean all funding depended only on headcount or that parents could demand a place in an already full school.',
'Restraint did not mean that advanced education ceased to expand in every form.':'A concrete turning point came in July1981, when the University Grants Committee—the body distributing government university funding—sent institutions allocations and planning guidance based on reduced resources. Universities were asked to adjust provision and student numbers, with different treatment of subjects and institutions. The episode shows how financial decisions could shape courses and access; a single forecast percentage should not be treated as the actual cut in every university.<sup>16</sup></p>\n<p>Restraint did not mean that advanced education ceased to expand in every form.',
'home-domiciled entrants aged under21':'home-domiciled initial entrants aged under21',
'</ol></section><section class="part pb">':'<li><a href="https://hansard.parliament.uk/Commons/1981-07-02/debates/44582ac8-8c48-4ab7-b6a9-2686a303eea8/UniversityGrants">University grants, Commons2July1981</a>, UGC letter of1July, opening and paragraphs1–7. The teaching uses the dated allocations/planning episode, not a blanket cut percentage or a forecast treated as a final outcome.</li></ol></section><section class="part pb">'
},
'codex-companions/ch14-body.html':{
'distinguishes greater access from equal outcomes.':'distinguishes formal access from the practical ability to use it.',
'when opportunity means equally good results for all.':'when opportunity means equally usable access across different social circumstances.',
'<b>The new universities inherited from the early1960s and the later-1960s polytechnic programme.</b>':'<b>Inherited expansion at universities such as Sussex and York, and the later-1960s polytechnic programme.</b>',
'<b>Mandatory student awards from1962; full tuition-fee grants for eligible students from1977 regardless of parental income.</b> These reduced financial barriers, while maintenance remained means-tested.':'<b>Mandatory student awards from1962 were an inherited support; full tuition-fee grants for eligible students from1977 were a within-period change.</b> The earlier system helped make subsequent expansion usable. The1977change removed parental-income means-testing of the fee element, while maintenance remained means-tested.',
'This provides a consistent comparison of young entry to full-time or sandwich undergraduate higher education.':'This compares initial home-domiciled entrants under21 to full-time or sandwich undergraduate higher education with the average18–19-year-old population of Great Britain.',
'University funding restraint and the long period of relatively flat young-entry participation qualify an account of constant expansion.':'The UGC’s1981allocations and instructions to plan for reduced resources provide a concrete example of restraint. Alongside the long period of relatively flat young-entry participation, they qualify an account of constant expansion.',
'New rules did not remove every barrier':'The newest reforms had uncertain effects by1990',
'The claim needs qualification because educational opportunities remained unequal and some major reforms were too recent to judge fully by1990.':'The late reforms changed qualifications and institutional control, but their effect on usable educational opportunity was still uncertain by1990.',
'Changing admissions, qualifications or management could improve access without equalising the resources pupils brought into education. In addition, a law\'s intention must be separated from its implementation and results.':'A common qualification could broaden routes, while different management arrangements might improve a school’s responsiveness. Neither development alone proves better practical access for every pupil. A law’s intention must be separated from its implementation and results.',
'By1990 the structure was substantially different, but neither equal outcomes nor the success of every late reform had been established.':'By1990 the structure was substantially different, but the practical effects of the newest reforms had not yet been fully established.',
'You must confront the large comprehensive and higher-entry changes rather than dismiss them without explanation.':'You must confront the large comprehensive and higher-entry changes rather than dismiss them without explanation. A strong claim about unequal access between social groups also needs direct evidence of that distribution; the aggregate participation index cannot supply it.'
}}
for rel,replacements in changes.items():
    p=w/rel;s=p.read_text(encoding='utf-8')
    for old,new in replacements.items():
        assert old in s,(rel,old)
        s=s.replace(old,new,1)
    # Editorial spacing in text nodes only. Preserve identifiers such as RP04/08.
    parts=re.split(r'(<[^>]*>)',s)
    for i in range(0,len(parts),2):
        parts[i]=re.sub(r'(?<=[a-z])(?=\d)',' ',parts[i])
        parts[i]=re.sub(r'(?<=\d)(?=[a-zA-Z])',' ',parts[i])
    p.write_text(''.join(parts),encoding='utf-8')
print('Applied chapter14 content and clarity review repairs')

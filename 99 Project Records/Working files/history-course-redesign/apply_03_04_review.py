from pathlib import Path
import re
b=Path(__file__).resolve().parent
p=b/'codex-companions/ch03-body.html'
s=p.read_text(encoding='utf-8')
s=s.replace('Use three developed paragraphs:', 'This route uses three developed paragraphs:')
s=s.replace('Restricting demand and wages weakened the conditions needed for the growth programme.', 'Spending cuts and statutory pay restraint restricted demand; the 4% growth target was abandoned.')
s=s.replace("Labour inherited a large external deficit; the 1966 seamen's strike disrupted trade, while the Suez Canal closure and dock strikes added pressure in 1967.", "Labour inherited a large external deficit; the 1966 seamen's strike disrupted trade and increased the pressure before the July measures.")
s=s.replace('Recovery depended on wider conditions as well as government action, but the policy combination addressed the external imbalance more effectively than defending the old rate indefinitely.', 'The earlier defence of $2.80 had brought only temporary relief. After further pressure from the Suez Canal closure and dock strikes in 1967, the government changed course. Devaluation and restraint were followed by external recovery by 1969–70; expanding world trade also contributed.')
p.write_text(s,encoding='utf-8')
p=b/'codex-companions/ch04-body.html';s=p.read_text(encoding='utf-8')
s=s.replace('These examples directly limit a claim that his Home Office role was the dominant cause of the entire 1965–69 programme.', 'These dates limit claims about his direct Home Office management. They do not show that his influence ended: divorce reform remained a favoured project which he supported after moving to the Treasury. The stronger qualification is that sponsors and campaigns supplied proposals and legislative work across the whole period.')
s=s.replace('<b>Campaigns against unsafe illegal abortion.</b> Reformers argued from preventable injury and death, making the effects of the existing law a public concern.', '<b>David Steel’s abortion bill, 1967.</b> Steel argued from preventable injury and death caused by unsafe abortion. Campaigning supplied both a public case and a parliamentary sponsor, rather than leaving Jenkins to devise the reform.')
s=s.replace('<li><b>The Divorce Reform Act 1969.</b>', '<li><b>Sydney Silverman’s 1965 bill.</b> His long campaign against hanging supplied the initiative that produced the murder death-penalty Act before Jenkins became Home Secretary. This is direct evidence of a reformer whose legislative contribution cannot be reduced to Jenkins’s ministerial assistance.</li><li><b>The Divorce Reform Act 1969.</b>')
s=s.replace('The wider setting was necessary to make a programme of reform credible and achievable.', 'The wider setting helped make a programme of reform credible and achievable.')
s=s.replace('important measures passed before or after his Home Secretaryship.', 'important measures passed before or after his Home Secretaryship, although he continued to support reform after leaving the Home Office.')
p.write_text(s,encoding='utf-8')
for name in ['ch03-body.html','ch04-body.html']:
 p=b/'codex-companions'/name;s=p.read_text(encoding='utf-8')
 s=re.sub(r',(?=[A-Za-z0-9])',', ',s)
 p.write_text(s,encoding='utf-8')
for d,n in [('codex-drafts','ch14-education.html'),('codex-companions','ch14-body.html')]:
 p=b/d/n;s=p.read_text(encoding='utf-8').replace('117–119,185–186','117–119, 185–186').replace('107–109,175–176','107–109, 175–176');p.write_text(s,encoding='utf-8')

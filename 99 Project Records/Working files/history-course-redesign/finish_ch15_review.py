from pathlib import Path
import re
w=Path(__file__).resolve().parent
p=w/'codex-drafts/ch15-crime.html';s=p.read_text(encoding='utf-8')
s=s.replace('More reporting made crime more visible in the official series, even where it did not represent an entirely new incident.', 'Offences that previously went unreported could now enter police records. Recorded crime could therefore rise without an equivalent rise in offences actually committed.')
a=s.index('<p>Parole policy also moved');b=s.index('</p>',a)+4
s=s[:a]+'''<p>Parole policy moved in more than one direction. Under restrictions announced in 1983, prisoners serving more than five years for violent offences or drug trafficking were normally to receive parole only near the end of their sentences, where a short supervised period was likely to reduce longer-term danger. This gave continued custody and public protection greater weight. Yet in June 1984 the minimum qualifying period was reduced from twelve to six months, widening earlier consideration for other prisoners. Eligibility did not guarantee release. The 1988 Carlisle review criticised the restrictive policy and argued for different release arrangements. Protection and rehabilitation remained competing considerations; later implementation belongs beyond 1990.<sup>9</sup></p>'''+s[b:]
s=s.replace('He did not adopt the later Macpherson report\'s conclusion of institutional racism.', 'He did not adopt the later Macpherson report’s conclusion of institutional racism: discriminatory patterns embedded in an organisation’s practices, rather than only prejudice by individual members.')
s=s.replace('Its old suspected-person and reputed-thief provisions concerned suspected intent to commit an offence; it was not simply a rule against possessing stolen goods.', 'Its old provisions could criminalise a suspected person or reputed thief found in a public place with intent to commit the relevant offence. This was not simply a rule against possessing stolen goods or a general power to search anybody.')
anchor='<h2><span class="no">8</span>What changed most by 1990?</h2>'
addition='''<p>The <b>Guildford Four</b> case showed why reliable evidence mattered as much as the power to convict. On 19 October 1989 the Court of Appeal quashed the convictions of four people convicted over the 1974 pub bombings. Newly discovered material undermined the confession evidence, with serious problems in interview and detention records. A grave investigation had produced wrongful convictions. Safeguards were therefore part of effective justice, not simply obstacles to it. The case also exposed the limits of assuming that new procedures immediately repaired earlier convictions. The 1989 decision did not cause PACE, which had already been passed in 1984.<sup>19</sup></p>\n'''
s=s.replace(anchor,addition+anchor)
s=s.replace('</ol><p>This is original teaching','<li>Hurd, <a href="https://api.parliament.uk/historic-hansard/commons/1989/oct/19/public-house-bombings-guildford-and">Guildford and Woolwich statement, 19 October 1989</a>, newly discovered evidence and quashed convictions.</li></ol><p>This is original teaching')
s=re.sub(r'\b(pp?\.|ss?\.)(?=\d)',r'\1 ',s)
p.write_text(s,encoding='utf-8')
p=w/'codex-companions/ch15-body.html';s=p.read_text(encoding='utf-8')
s=s.replace('Powers and safeguards', 'Powers and safeguards')
s=s.replace('and distinguish 1984 passage from later implementation.</li>', 'and distinguish 1984 passage from later implementation. Why does the 1989 Guildford Four decision illustrate the need for reliable evidence without being the cause of PACE?</li>')
s=s.replace('Liberal changes coexisted with continuing efforts to strengthen conviction, discipline and protection.', 'Punishment did not become uniformly more liberal: the 1980s included deliberately stricter custodial regimes and narrower early-release opportunities for selected prisoners.')
s=re.sub(r'<li><b>Majority verdicts in the 1967 Act, normally ten of twelve jurors\.</b>.*?</li>','',s,flags=re.S)
a=s.index('<li><b>Parole changes in 1983 and 1984.');b=s.index('</li>',a)+5
s=s[:a]+'''<li><b>Restricted parole in 1983.</b> Specified longer-sentence violent/drug offenders were normally to remain in custody until near the end of their sentences. This directly narrowed early-release opportunities, making it stronger evidence about punishment than a rule about jury verdicts.</li><li><b>The 1984 qualifying-period reduction to six months.</b> Other prisoners could be considered earlier, though release was not automatic. The contrast shows selective policy rather than a uniform reversal of liberal approaches.</li>'''+s[b:]
anchor='<p><b>Evaluation.</b> These measures concern the process leading to conviction'
addition='<p><b>Further evidence: Guildford Four, October 1989.</b> The quashed convictions show the stakes of reliable confession evidence. They do not establish that every investigation was corrupt or that PACE had no effect. The later decision must not be used as a cause of the 1984 Act.</p>'
s=s.replace(anchor,addition+anchor)
s=s.replace('<h2>One independent reasoning task</h2>','<section style="break-inside:avoid"><h2>One independent reasoning task</h2>')
s=s.replace('</div></section>','</div></section></section>')
s=re.sub(r'\b(pp?\.|ss?\.)(?=\d)',r'\1 ',s)
p.write_text(s,encoding='utf-8')
print('Applied chapter15 content and layout repairs')

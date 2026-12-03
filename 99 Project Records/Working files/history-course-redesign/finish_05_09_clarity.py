from pathlib import Path
import re
w=Path(__file__).resolve().parent
def item(title,text):return '<li><b>'+title+'</b> '+text+'</li>'
def replace_item(s,start,items):
 a=s.index('<li>'+start);b=s.index('</li>',a)+5
 return s[:a]+''.join(item(*x) for x in items)+s[b:]
def load(n):p=w/f'codex-companions/ch{n:02}-body.html';return p,p.read_text(encoding='utf-8')
p,s=load(5)
s=replace_item(s,'Selsdon Park in January 1970',[
 ('Selsdon Park, January 1970.','The meeting helped present Heath as offering firmer government and a smaller state role. It supplied a recognisable alternative, although it should not be read as proof of a completely consistent free-market philosophy.'),
 ('Vote shares, 1966–70.','The Conservative share rose from 41.9% to 46.4%, while Labour’s fell from 48.0% to 43.1%. These totals establish the net result. They do not demonstrate that Selsdon caused it or identify individual voter transfers.')])
s=replace_item(s,'Jenkins recalled that disappointing May export figures',[
 ('Trade news three days before polling.','Disappointing May export figures and the cost of two imported jumbo jets challenged Labour’s claim of restored economic competence. The timing gave Heath a way to connect the latest news with earlier doubts.'),
 ('Jenkins’s and Healey’s retrospective accounts.','Jenkins recalled the release, and Healey judged that it helped Heath. Their testimony supports the plausible campaign mechanism. Neither the accounts nor mistaken polls measure how many people changed their votes because of it.')])
s=s.replace('<p><b>Qualification.</b> These aggregate figures establish net electoral change, not the individual motives of voters. They cannot prove that Selsdon, Powell or any single policy caused the increase.</p>','<p><b>Qualification.</b> A recognisable alternative need not be an entirely coherent new ideology. Heath’s wider commitment to modernisation and willingness to intervene qualify a simple free-market reading of Selsdon.</p>')
p.write_text(s,encoding='utf-8')
p,s=load(6)
s=replace_item(s,"Barber&#x27;s March 1972 Budget",[
 ('Barber’s March 1972 Budget.','The roughly 5% growth ambition was a target, not an achieved result. Expanding demand faster than productive capacity could respond helps explain inflation independently of union resistance.'),
 ('The November 1972 standstill.','Statutory controls on pay and prices reversed the earlier rejection of an incomes policy. This demonstrates a failure of the original method before the oil shock occurred.'),
 ('The October 1973 oil shock.','Higher energy costs intensified existing difficulties. Its late timing prevents it explaining the earlier U-turn, but it helps explain the severity of the final crisis.')])
# The same stage-III/oil evidence is already explained in the revised list.
s=re.sub(r'<p><b>Evidence\.</b> Stage III had legal backing;.*?</p>','',s,flags=re.S)
p.write_text(s,encoding='utf-8')
p,s=load(7)
s=replace_item(s,'The 26.9% twelve-month inflation peak',[
 ('August 1975: 26.9% twelve-month inflation.','This establishes the scale of earlier pressure on purchasing power, not the rate at the 1979 election. It helps explain why wage restraint accumulated political costs.'),
 ('The 1976 IMF facility, about $3.9 billion.','Reductions against earlier spending plans and external conditions gave opponents grounds to question Labour’s economic competence. This was a political vulnerability, although subsequent recovery means the episode did not make defeat inevitable.'),
 ('Unemployment around 1.3 million by the election.','A continuing employment grievance limited claims that recovery had resolved Labour’s difficulties. The winter then made an already vulnerable record more damaging.')])
s=replace_item(s,"Labour&#x27;s majority of three",[
 ('October 1974: a majority of three.','The small margin was vulnerable to by-election losses, so outside support became important to survival.'),
 ('The Lib–Lab Pact, 1977–78.','The agreement from March 1977 provided support without a coalition. In May 1978 Steel announced that it would end at the close of the parliamentary session; Labour subsequently lost this formal arrangement.'),
 ('The motion of no confidence, 28 March 1979.','After the devolution votes the SNP supported the motion, while Plaid Cymru supported Labour. Defeat by 311–310 explains the route to a May election. It does not establish why individual voters then chose the Conservatives.')])
s=replace_item(s,'“Labour isn&#x27;t working”',[
 ('“Labour isn’t working”.','The campaign made unemployment a memorable challenge to the government’s competence. Its prominence is not a measurement of its separate effect on votes.'),
 ('The Conservative alternative.','Stable money, order and changed relations with unions offered answers to several grievances. This helps explain where dissatisfaction could find political expression.'),
 ('The 1979 result.','Conservatives won 43.9% against Labour’s 36.9%, with a conventional majority of 43. The figures confirm victory, not endorsement of every policy subsequently introduced under Thatcher.')])
p.write_text(s,encoding='utf-8')
p,s=load(8)
s=s.replace('while the Council provided an Irish dimension.', 'while the proposed Council of Ireland was intended to provide an Irish dimension through cooperation with the Republic.')
s=replace_item(s,'The UWC strike in May 1974',[
 ('UWC strike and Executive collapse, May 1974.','Key workplace control and intimidation disrupted power and essential services. Opposition could therefore defeat an institution outside parliamentary debate. The Executive’s collapse on 28 May demonstrates the immediate political outcome.'),
 ('Dublin and Monaghan bombings.','Loyalist bombs killed 33 civilians during the strike. They illustrate surrounding violence and insecurity, not a separately proved direct cause of the Executive’s collapse.')])
s=s.replace('<b>Recorded deaths: 297 in 1976, 82 in 1978.</b>','<b>Troubles-related deaths recorded in the Sutton Index: 297 in 1976, 82 in 1978.</b>')
p.write_text(s,encoding='utf-8')
p,s=load(9)
s=replace_item(s,'Annual unemployment increased',[
 ('The unemployment trajectory.','Annual UK unemployment rose from about 1.4 million in 1979 to above three million in 1983 and stayed above that level through 1986. It was still around 2.1 million in 1990. Persistence during recovery makes this more than a brief cost before growth resumed.'),
 ('Regional and skills mismatch.','Losses concentrated in older industrial areas, while new service jobs could be elsewhere and require different skills. People could not instantly retrain or move their homes. This explains why aggregate growth was an incomplete remedy without claiming every closure was caused solely by policy.')])
s=re.sub(r'<p><b>Evidence\.</b> The government moved away from reliance on sterling M3,.*?</p>','',s,flags=re.S)
s=re.sub(r'<p><b>Evidence\.</b> New regulators included Oftel, Ofgas and Ofwat\..*?</p>','<p><b>Further evidence and limit.</b> BT’s early trading premium raised a distinct question about the value obtained for taxpayers. The shares were partly paid, so a simple claim that the price doubled would misdescribe the transaction.</p>',s,flags=re.S)
s=s.replace('<span class="lead-label">How to use this in an essay</span>','<span class="lead-label">Returning to the overall economic-management question</span>')
p.write_text(s,encoding='utf-8')
print('Split evidence and resolved integration findings for05–09')

from pathlib import Path
root=Path(__file__).resolve().parent
def edit(rel,changes):
 p=root/rel;s=p.read_text(encoding='utf-8-sig')
 for old,new in changes:
  assert old in s,(rel,old[:80]);s=s.replace(old,new,1)
 p.write_text(s,encoding='utf-8')
edit('codex-companions/ch10-body.html',[
 ('They show a legal cause independent of its final outcome.</li>', 'They show a legal cause independent of its final outcome.</li><li><b>Further legislation in 1988 and 1990.</b> The 1988 Act protected members against unjustifiable union discipline and further restricted the closed shop; the 1990 Act removed remaining secondary-action immunity and the pre-entry closed shop. Government therefore continued to alter the balance after the strike, through legal mechanisms in a programme begun before 1985.</li>'),
 ('A dramatic defeat could accelerate change and alter expectations more sharply than a gradual membership trend.', 'A dramatic defeat could accelerate change and alter expectations more sharply than a gradual membership trend. This does not establish that the defeat alone caused the later Acts.')])
edit('codex-companions/ch11-body.html',[
 ('Zimbabwean elections and independence on 18 April 1980.', 'Elections in February 1980; independence on 18 April 1980.'),
 ('<p><b>Point.</b> The war’s broadest short-term effect', '<p style="break-inside:avoid"><b>Point.</b> The war’s broadest short-term effect'),
 ('Campbell stresses enlarged authority and more centralised decision-making.', 'Campbell interprets victory as the start of a longer increase in authority and centralised decision-making, not a process already completed by June 1983.'),
 ('<li><b>The contrast with wider diplomatic constraints.</b> The later need to negotiate over Hong Kong illustrates the continuing limits taught in this chapter. It is contextual comparison, not an outcome already completed in 1982–83 or caused by the war.</li>', '<li><b>Grenada, October 1983.</b> The United States intervened despite Thatcher’s objections. This in-period comparison tests the claim that Falklands victory gave Britain control over its ally; it is not presented as an effect caused by the Falklands war.</li>')])
edit('codex-drafts/ch12-victory-and-fall.html',[
 ('<p class="ctx"><b>Keep the mechanism clear:', '<p class="ctx" style="break-inside:avoid"><b>Keep the mechanism clear:')])
edit('codex-companions/ch12-body.html',[
 ('<section class="part pb"><div class="kicker">A different causal problem', '<section class="part"><div class="kicker">A different causal problem')])
edit('codex-companions/ch13-body.html',[
 ('The rate fell to 54.2% in 1983.', 'The female employment rate fell from 56.7% in 1980 to 54.2% in 1983.'),
 ('No women-only participation percentage is assumed; the significance lies in additional possible routes, alongside conventional education.', 'The comparison covers higher education generally; it does not isolate the Open University’s effect. Adult study supplied an additional possible route alongside conventional education.')])
p=root/'codex-companions/ch13-body.html';s=p.read_text(encoding='utf-8');old='<li><b>Women in higher education, 1979–80 to 1988–89.</b> Their share of home full-time and part-time students in Great Britain rose from 37% to 44%. This supports wider educational participation, not proof that one Act or university caused it.</li>';assert s.count(old)==2
pos=s.rfind(old);s=s[:pos]+s[pos:].replace(old,'<li><b>Women’s share of higher-education students: 37% in 1979–80, 44% in 1988–89.</b> This measures home full-time and part-time students in Great Britain. The movement towards a more equal student balance supports substantial change in educational opportunity, while the remaining gap qualifies complete equality. It is not the percentage of all women entering higher education.</li>',1);p.write_text(s,encoding='utf-8')
edit('codex-companions/ch16-body.html',[("Channel 4's remit", "Channel&nbsp;4's remit")])
edit('codex-drafts/ch16-culture.html',[("An earlier example illustrates a problem that continued: the textbook’s discussion of Alf Garnett in <i>Till Death Do Us Part</i> illustrates that problem:", "The textbook’s discussion of Alf Garnett in <i>Till Death Do Us Part</i> illustrates a problem that continued:")])
print('Focused content and page-flow repairs integrated.')

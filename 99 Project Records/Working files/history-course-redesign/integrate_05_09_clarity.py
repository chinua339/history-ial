from pathlib import Path
import re,html
w=Path(__file__).resolve().parent
review=(w/'CH05-09-COMPANION-CLARITY-REVIEW.md').read_text(encoding='utf-8')
def section(n):return review.split(f'## Chapter {n:02}:',1)[1].split('\n## Chapter ',1)[0]
def inline(t):
 t=html.escape(t);t=re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',t);return re.sub(r'\*([^*]+)\*',r'<i>\1</i>',t)
def quoted(r,label):
 rest=r.split(label,1)[1];lines=rest.splitlines();out=[];started=False
 for line in lines:
  if line.startswith('>'):out.append(line[1:].lstrip());started=True
  elif started and line.strip():break
  elif started:out.append('')
 return [x.strip() for x in '\n'.join(out).strip().split('\n\n') if x.strip()]
def qhtml(r,label,aslist=False):
 blocks=quoted(r,label)
 assert blocks,label
 if aslist:return '<h3>Evidence and its link</h3><ul class="evidence-chain">'+''.join('<li>'+inline(x)+'</li>' for x in blocks)+'</ul>'
 return ''.join('<p>'+inline(x)+'</p>' for x in blocks)
def evidence(s,num,new,occurrence=0,secondessay=False):
 starts=[m.start() for m in re.finditer(fr'<h3>Argument {num}:',s)]
 a=starts[1 if secondessay else 0];end=s.find('<h3>Argument ',a+5)
 if end<0:end=s.find('<h3>Weighed conclusion',a)
 chunk=s[a:end];hits=list(re.finditer(r'<p><b>Evidence\.</b>.*?</p>',chunk,re.S));assert len(hits)>occurrence,(num,len(hits))
 hit=hits[occurrence];chunk=chunk[:hit.start()]+new+chunk[hit.end():];return s[:a]+chunk+s[end:]
def model(s,new,second=False):
 hits=list(re.finditer(r'<h3>(?:Introduction|A possible introduction)</h3><p>.*?</p>',s,re.S));m=hits[1 if second else 0]
 return s[:m.start()]+'<h3>Model introduction</h3>'+new+s[m.end():]
def conclude(s,new,second=False):
 hits=list(re.finditer(r'<h3>Weighed conclusion</h3><p>.*?</p>',s,re.S));m=hits[1 if second else 0]
 return s[:m.start()]+'<h3>Weighed conclusion</h3>'+new+s[m.end():]
def after_conclusion(s,alt,second=False):
 hits=list(re.finditer(r'<h3>Weighed conclusion</h3><p>.*?</p>',s,re.S));m=hits[1 if second else 0]
 return s[:m.end()]+'<h3>Other defensible routes and their limits</h3>'+alt+s[m.end():]
def recall(r,n):
 part=r.split(f'**Precise optional recall prompts for {n:02}:**',1)[1]
 items=re.findall(r'^\d+\. (.+)$',part,re.M)
 return '<p>After your free blurt, use these optional checks to locate gaps:</p><ol class="check">'+''.join('<li>'+inline(t)+'</li>' for t in items)+'</ol>'
def route(s,t):
 m=re.search(r'<h3>Model introduction</h3><p>.*?</p>',s,re.S)
 return s[:m.end()]+'<h3>Recommended route</h3><p>'+t+'</p>'+s[m.end():]
for n in range(5,10):
 p=w/f'codex-companions/ch{n:02}-body.html';s=p.read_text(encoding='utf-8');r=section(n)
 if n==5:
  a=s.index('<p>For the world-role section');b=s.index('<h3>What accurate feedback',a);s=s[:a]+recall(r,n)+s[b:]
  for i in range(1,4):s=evidence(s,i,qhtml(r,f"**Replace argument {i}'s evidence block:**",True))
  s=evidence(s,1,qhtml(r,'**Explain the counter-evidence separately:**'),0)
  s=conclude(s,qhtml(r,'**Replacement weighted conclusion:**'))
  s=after_conclusion(s,qhtml(r,'**Alternative route to add:**'))
  s=s.replace('<h3>Introduction: establish the relationship</h3>','<h3>Model introduction</h3>')
  s=route(s,'Begin with economic pressure across several areas, then test local resistance and the independent decisions of other states. Weigh retained influence within those arguments: its survival qualifies the extent of decline but does not alone explain its causes.')
  # The second introduction is the remaining plain Introduction heading.
  m=re.search(r'<h3>Introduction</h3><p>.*?</p>',s,re.S)
  s=s[:m.start()]+'<h3>Model introduction</h3>'+qhtml(r,'**Replace the model introduction.**')+s[m.end():]
  s=evidence(s,1,qhtml(r,"**Replace argument 1's evidence block:**".replace('block','block'),True),secondessay=True) if False else s
  r2=r.split('### The 1970 defeat plan',1)[1]
  s=evidence(s,1,qhtml(r2,"**Replace argument 1's evidence block:**",True),secondessay=True)
  s=evidence(s,1,qhtml(r2,'**Explain the recovery evidence rather than merely listing it:**'),secondessay=True)
  s=evidence(s,2,qhtml(r2,'**Argument 2 evidence/link replacement:**',True),secondessay=True)
  s=evidence(s,3,qhtml(r2,'**Argument 3 evidence/link replacement:**',True),secondessay=True)
  s=after_conclusion(s,qhtml(r2,'**Existing conclusion:**'),second=True)
 elif n==6:
  s=re.sub(r'<p>Check the relationship.*?</p>',recall(r,n),s,count=1,flags=re.S)
  s=model(s,qhtml(r,'**Replacement introduction for that route:**'))
  s=route(s,'Test the legal framework and cooperation, then miners and energy, then economic management. Finish by qualifying the extent of failure with EEC entry. That last paragraph is an achievement against which to weigh the record, not another cause of failure.')
  for i in range(1,4):s=evidence(s,i,qhtml(r,f"**Replace argument {i}'s evidence:**",True))
  s=evidence(s,4,'<h3>Evidence and its link</h3><ul class="evidence-chain"><li><b>Pompidou’s agreement, 1971.</b> Agreement with the French president removed the diplomatic obstacle that had blocked earlier applications.</li><li><b>69 Labour MPs backed the October 1971 vote.</b> Support across party lines helped demonstrate the breadth of parliamentary backing. The number alone does not establish that those precise votes were indispensable.</li><li><b>The 1972 Act and entry on 1 January 1973.</b> Legislation supplied the legal framework; entry realised the objective. The durable achievement limits a blanket failure verdict but did not remove the immediate domestic crisis.</li></ul>')
  s=conclude(s,qhtml(r,'**Replacement conclusion matching the proposed introduction:**'))
  s=after_conclusion(s,qhtml(r,'**Alternative route:**'))
  s=s.replace('<h3>Worked reasoning: was the U-turn fundamental?</h3>','<h3>Single-paragraph application: the extent of the U-turn</h3>')
  s=s.replace('<h3>Building the February 1974 explanation</h3>','<h3>A route sketch for February 1974</h3><p>This sketch identifies the separate questions a full plan would develop; it is not a completed answer.</p>')
 elif n==7:
  s=re.sub(r'<p>For the Social Contract.*?</p>',recall(r,n),s,count=1,flags=re.S)
  s=s.replace('<h3>A possible introduction</h3>','<h3>Model introduction</h3>')
  s=route(s,'Explain the breach of Labour’s distinctive promise; compare it with the economic record and recovery; treat parliamentary arithmetic as timing; then assess the Conservative alternative. Rank these causes in the conclusion rather than treating their existence as equal importance.')
  for i in range(1,5):s=evidence(s,i,qhtml(r,f"**Replace argument {i}'s evidence block:**",True))
  s=evidence(s,1,qhtml(r,'**Qualification evidence:**'))
  s=conclude(s,qhtml(r,'**Replacement conclusion:**'))
  s=after_conclusion(s,qhtml(r,'**Alternative route:**'))
  s=s.replace('<h2>Was 1976 a turning point?</h2>','<h2>Single-paragraph application: 1976 as a turning point</h2>')
  s=s.replace('the Social Contract continued and the Lib-Lab Pact sustained the existing government through recovery.','negotiated wage restraint continued through the Social Contract, showing continuity in the methods of economic management. The later Lib-Lab Pact explains parliamentary survival, not economic continuity by itself.')
 elif n==8:
  s=re.sub(r'<p>For 1967–69,.*?</p>',recall(r,n),s,count=1,flags=re.S)
  s=model(s,qhtml(r,'**Improved introduction:**'))
  s=route(s,'Assess the consent needed for institutions, the practical ability of opponents to disrupt them, the contribution of state policy to distrust, and the unresolved political problem after 1975. The first two arguments can be combined if both political rejection and the means of disruption are fully explained.')
  for i in range(1,4):s=evidence(s,i,qhtml(r,f"**Replace argument {i}'s evidence:**",True))
  s=s.replace('Later reductions in violence show that government was not wholly powerless, but they did not establish a lasting political solution by 1979.','A reduction in violence by the late 1970s was not equivalent to an agreed political settlement.')
  s=evidence(s,4,'<h3>Evidence and its link</h3><ul class="evidence-chain"><li><b>Constitutional Convention, 1975–76.</b> Its failure left the central problem of an acceptable governing arrangement unresolved after Sunningdale.</li><li><b>Labour’s changed prison regime in 1976 and the blanket protest.</b> Removing special category status for prisoners covered by the new rules sustained conflict over whether their offences were political. Security policy could itself create a continuing focus for confrontation.</li><li><b>Recorded deaths: 297 in 1976, 82 in 1978.</b> The figures establish a lower death toll. They do not identify its cause or demonstrate reconciliation between parties and communities.</li></ul>')
  s=s.replace('This distinguishes limited security improvement from success against the question\'s criterion of a durable political agreement.','Government could pursue containment without obtaining the durable agreement required by the question. Reduced violence qualifies the intensity of the crisis but does not demonstrate a political solution by 1979.')
  s=after_conclusion(s,qhtml(r,'**Existing conclusion:**'))
  s=s.replace('<h3>Worked mainland-impact argument</h3>','<h3>Single-paragraph application: mainland impact</h3>')
  s=s.replace("Airey Neave's assassination at Westminster in March 1979 brought", "The INLA's assassination of Airey Neave at Westminster in March 1979 brought")
 elif n==9:
  a=s.index('<h3>Repair the connection');s=s[:a]+recall(r,n)+s[a:]
  s=s.replace('<h3>Introduction</h3>','<h3>Model introduction</h3>')
  s=route(s,'Compare inflation across the whole period, then growth and overheating, employment and distribution, and ownership. Each paragraph needs a result and a limit. Institutional transformation is evidence of change; its benefits must be assessed separately.')
  for i in range(1,4):s=evidence(s,i,qhtml(r,f"**Replace argument {i}'s evidence block:**",True))
  s=evidence(s,2,qhtml(r,'**Strengthen the counter-evidence:**'))
  s=evidence(s,4,qhtml(r,'**Replace its evidence block:**',True))
  s=s.replace('ownership changed more clearly than universal welfare improved','ownership changed, but its benefits need separate assessment')
  s=s.replace('A transfer of ownership does not demonstrate that every consumer, taxpayer or household benefited.','A large transfer of ownership does not by itself establish improved efficiency, good value for taxpayers or sufficiently broad consumer benefits.')
  s=s.replace('The wider claim of universal economic success','The wider claim of successful economic management')
  s=conclude(s,qhtml(r,'**Replacement weighted conclusion:**'))
  s=after_conclusion(s,qhtml(r,'**Alternative routes:**'))
  s=s.replace('<h2>If the question is about privatisation</h2>','<h2>Two paragraph applications: privatisation</h2><p>The following arguments illustrate transfer to a different question. They are two possible paragraphs, not a complete essay plan.</p>')
 s=re.sub(r'<h3>Argument (\d): (.*?)</h3>',lambda m:'<h2>Possible paragraph '+m[1]+'<br>'+m[2][0].upper()+m[2][1:]+'</h2>',s)
 s=s.replace('<h3>Weighed conclusion</h3>','<h2>Weighted conclusion</h2>')
 s=s.replace('<section class="part pb">','<section class="part essay">',1)
 s=s.replace('pp.104','pp. 104').replace('pp.48','pp. 48')
 p.write_text(s,encoding='utf-8')
 print('Integrated',n)

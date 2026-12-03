import re
def items(rows):return '<h3>Evidence and its link</h3><ul class="evidence-chain">'+''.join('<li><b>'+a+'</b> '+b+'</li>' for a,b in rows)+'</ul>'
def evidence(s,num,new,occurrence=0,essay=0):
 starts=[m.start() for m in re.finditer(fr'<h3>Argument {num}:',s)];a=starts[essay]
 end=s.find('<h3>Argument ',a+5)
 if end<0:end=s.find('<h3>Weighed conclusion',a)
 chunk=s[a:end];hits=list(re.finditer(r'<p><b>Evidence\.</b>.*?</p>',chunk,re.S));m=hits[occurrence]
 return s[:a]+chunk[:m.start()]+new+chunk[m.end():]+s[end:]
def after_conclusion(s,text,essay=0):
 matches=list(re.finditer(r'<h3>Weighed conclusion</h3><p>.*?</p>',s,re.S));m=matches[essay]
 return s[:m.end()]+text+s[m.end():]
def replace_model(s,text,essay=0):
 matches=list(re.finditer(r'<h3>(?:Introduction|A possible introduction)</h3><p>.*?</p>',s,re.S));m=matches[essay]
 return s[:m.start()]+'<h3>Model introduction</h3><p>'+text+'</p>'+s[m.end():]
def finish(s):
 s=re.sub(r'<h3>Argument (\d): (.*?)</h3>',lambda m:'<h2>Possible paragraph '+m[1]+'<br>'+m[2][0].upper()+m[2][1:]+'</h2>',s)
 s=s.replace('<h3>Weighed conclusion</h3>','<h2>Weighted conclusion</h2>').replace('<h3>Introduction</h3>','<h3>Model introduction</h3>')
 return s.replace('<section class="part pb">','<section class="part essay">',1)

from pathlib import Path
w=Path(__file__).parent
p=w/'codex-drafts/ch11-world.html';s=p.read_text(encoding='utf-8-sig')
old='The prison dispute followed the ending of special-category status for newly qualifying prisoners in 1976, under Labour. Republican prisoners resisted treatment as ordinary criminals.'
new='The prison dispute grew from Labour’s1976decision to end special-category status for prisoners sentenced under a new regime. The issue concerned everyday treatment as well as a political claim: republican prisoners wanted to wear their own clothes, avoid ordinary prison work and associate with fellow prisoners. They argued that their offences arose from a political conflict and resisted being treated as ordinary criminals. The government rejected that distinction. Refusing prison uniform began the blanket protest, named for prisoners covering themselves in blankets instead.'
assert old in s;s=s.replace(old,new.replace('Labour’s1976decision','Labour’s 1976 decision'));p.write_text(s,encoding='utf-8')
p=w/'codex-drafts/ch12-victory-and-fall.html';s=p.read_text(encoding='utf-8-sig');assert '<section class="endnotes pb">' in s;s=s.replace('<section class="endnotes pb">','<section class="endnotes">');p.write_text(s,encoding='utf-8')
p=w/'codex-drafts/ch13-women.html';s=p.read_text(encoding='utf-8-sig')
old='The development of free NHS family-planning provision in 1974 reduced another barrier.'
new='In England and Wales, free NHS family-planning clinics began in April1974, followed by free provision through family doctors in July1975. Removing charges reduced another barrier.'
assert old in s;s=s.replace(old,new.replace('April1974','April 1974').replace('July1975','July 1975'))
s=s.replace('later universal maternity entitlements','later, broader maternity protections')
s=s.replace('<table><caption>Employment expanded','<div class="fig"><table><caption>Employment expanded')
s=s.replace('employment.<sup>13</sup></p>','employment.<sup>13</sup></p></div>',1)
s=s.replace('widening access and free provision by 1974.','widening access. Free-service dates are specified by <a href="https://hansard.parliament.uk/Commons/1976-11-16/debates/b462c815-87cd-46b3-a021-720e17591ad4/FamilyPlanningServices">Commons16November1976</a>: England-and-Wales clinics April1974, family doctors July1975.')
p.write_text(s,encoding='utf-8')
print('Applied reading reviews11–13; staged PDFs require regeneration')

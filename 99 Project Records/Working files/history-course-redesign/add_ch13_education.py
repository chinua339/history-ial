from pathlib import Path
import re
w=Path(__file__).resolve().parent
p=w/'codex-drafts/ch13-women.html';s=p.read_text(encoding='utf-8')
anchor='<p>The Sex Discrimination Act strengthened the principle that educational opportunity'
new='<p>Women’s share of home full-time and part-time higher-education students in Great Britain rose from 37% in 1979–80 to 44% in 1988–89. These percentages describe the student population, not the proportion of all women entering higher education. The comparison shows wider representation and potential access to qualifications, without proving equal subject choices, completion or later career opportunities.<sup>18</sup></p>'
assert anchor in s;s=s.replace(anchor,new+anchor)
s=s.replace('</ol></section><section class="part pb">','<li>Department of Education and Science, <a href="https://api.parliament.uk/historic-hansard/written-answers/1990/jul/10/women-higher-education">Women (Higher Education), 10 July 1990</a>: home full-time and part-time students, Great Britain, 1979–80 and 1988–89. This is a share of students, not a population participation rate.</li></ol></section><section class="part pb">')
s=s.replace('Commons16November1976','Commons, 16 November 1976').replace('April1974','April 1974').replace('July1975','July 1975')
p.write_text(s,encoding='utf-8')
p=w/'codex-companions/ch13-body.html';s=p.read_text(encoding='utf-8')
needle='<li><b>Service-sector opportunities.</b>'
evidence='<li><b>Women in higher education, 1979–80 to 1988–89.</b> Their share of home full-time and part-time students in Great Britain rose from 37% to 44%. This supports wider educational participation, not proof that one Act or university caused it.</li>'
s=s.replace(needle,evidence+needle)
needle='<li><b>Services and the Open University, teaching from 1971.</b>'
s=s.replace(needle,evidence+needle)
s=s.replace('Use Thatcher and the number of women MPs', 'Use the 37% to 44% higher-education comparison with its correct student denominator. Use Thatcher and the number of women MPs')
p.write_text(s,encoding='utf-8')
for name in ['ch10-unions.html','ch11-world.html','ch12-victory-and-fall.html','ch13-women.html']:
 p=w/'codex-drafts'/name;s=p.read_text(encoding='utf-8');s=re.sub(r'\b(pp?\.|ss?\.)(?=\d)',r'\1 ',s);p.write_text(s,encoding='utf-8')
for n in range(10,14):
 p=w/f'codex-companions/ch{n}-body.html';s=p.read_text(encoding='utf-8');s=re.sub(r'\b(pp?\.|ss?\.)(?=\d)',r'\1 ',s);p.write_text(s,encoding='utf-8')
print('Added checked female higher-education comparison and spaced source references')

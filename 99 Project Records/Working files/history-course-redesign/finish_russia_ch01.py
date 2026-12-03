from pathlib import Path
w=Path(__file__).resolve().parent;p=w/'codex-russia/ch01-reading.html';s=p.read_text(encoding='utf-8')
changes=[
 ('These calendar names can be confusing, so keep the events separate:', 'These calendar names can be confusing, so keep the events separate:'),
 ('Exclusive party rule nevertheless developed through stages.', 'The Bolsheviks renamed their organisation the Russian Communist Party (Bolshevik) in March 1918. These are successive names for the same ruling party. Exclusive party rule nevertheless developed through stages.'),
 ('Civil war developed between the Bolshevik', 'The main civil-war fighting in 1918–20/21 developed between the Bolshevik'),
 ('Its task was to combat counter-revolution and sabotage.', 'Its task was to combat counter-revolution—action seen as reversing or destroying the revolution—and sabotage.'),
 ('giving him an important position within party organisation.', 'giving him an important position within party organisation. The office administered organisational work and staffing, connecting him to the appointment mechanisms explained earlier; it did not immediately make every appointment his unrestricted personal choice.'),
 ('</ol></section>', '<li>Background checks: <a href="https://cdn.nationalarchives.gov.uk/documents/education/spotlight-on-the-russian-revolution.pdf">National Archives, Russian Revolution teaching resource</a>, introductory chronology/calendar; <a href="https://exhibits.library.utoronto.ca/exhibits/show/the-russian-revolution-in-cont/historical-context-of-the-russ">University of Toronto exhibition</a>, 1905 and the limited Duma; Lenin, <a href="https://www.marxists.org/archive/lenin/works/1917/staterev/ch05.htm">State and Revolution, chapter 5</a>, socialist transition and the communist ideal; <a href="https://www.loc.gov/exhibits/archives/sovi.html">Library of Congress historical introduction</a>, the March 1918 party name change. These sources support the specified prerequisites, not every interpretation on their pages.</li></ol></section>')]
for old,new in changes:
 assert old in s,old;s=s.replace(old,new,1)
p.write_text(s,encoding='utf-8')
p=w/'codex-russia/ch01-companion.html';s=p.read_text(encoding='utf-8').replace('the actual 1921 unity resolution','the published 1921 unity-resolution material identified in the reading').replace('<section class="part pb">','<section class="part">',1);p.write_text(s,encoding='utf-8')
print('Russia01 review repairs integrated')

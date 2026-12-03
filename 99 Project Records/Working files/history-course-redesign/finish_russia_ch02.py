from pathlib import Path

w = Path(__file__).resolve().parent
reading = w / 'codex-russia/ch02-reading.html'
companion = w / 'codex-russia/ch02-companion.html'
r = reading.read_text(encoding='utf-8-sig')
c = companion.read_text(encoding='utf-8-sig')

def replace_once(text, old, new):
    assert text.count(old) == 1, old[:120]
    return text.replace(old, new, 1)

r = replace_once(r, 'their appearance in court is not reliable proof that the alleged plots existed.</p>', 'their appearance in court is not reliable proof that the alleged plots existed.</p><p>Zinoviev and Kamenev were convicted and executed in August 1936. Their deaths removed former leaders with authority of their own within Bolshevik history. Earlier service to the party offered no protection.</p>')
r = replace_once(r, 'Tomsky had already died by suicide in 1936. The sequence destroyed', 'Bukharin and Rykov were executed after the March 1938 trial: former allies on the Right could be physically eliminated as well as earlier opponents. Tomsky had already died by suicide in 1936. The sequence destroyed')
r = replace_once(r, 'Infrequent congresses and the intimidation of colleagues weakened collective deliberation.', 'The Eighteenth Party Congress met in 1939; the Nineteenth did not meet until 1952. This thirteen-year gap reduced opportunities for a large formal gathering to review the leadership\'s work. Administration continued through smaller bodies and selected officials. Infrequent congresses and the intimidation of colleagues weakened collective deliberation.')
r = replace_once(r, '<li>Official Issue 6 specification,', '<li>Supplementary checks: the <a href="https://www.loc.gov/exhibits/archives/trans-a2rykov.html">13 March 1938 clemency appeal by Rykov</a> documents his death sentence, not the truth of coerced accusations; the archive-based Sakharov Centre records for <a href="https://www.sakharov-center.ru/asfcd/martirolog/?id=3698&amp;t=page">Bukharin</a> and <a href="https://www.sakharov-center.ru/asfcd/martirolog/?id=12891&amp;t=page">Rykov</a> record their executions. The <a href="https://www.marxists.org/history/ussr/government/party-congress/index.htm">congress document index</a> and <a href="https://www.marxists.org/reference/archive/stalin/works/1952/08/20.htm">August 1952 announcement</a> establish the congress gap. Contemporary documents also show the <a href="https://history.state.gov/historicaldocuments/frus1943v03/d709">1943 Orthodox organisational revival</a> and <a href="https://www.loc.gov/exhibits/archives/trans-l2tartar.html">1944 Crimean Tatar deportation order</a>. The latter is evidence of state policy, not proof of collective guilt. Further institutional checks on the precise dates are preserved in the project\'s independent chapter review.</li><li>Official Issue 6 specification,')
c = replace_once(c, 'This gives three distinct comparisons without requiring a separate paragraph for every police chief or purge.</p>', 'This gives three distinct comparisons without requiring a separate paragraph for every police chief or purge.</p><p><b>Using the evidence menus.</b> These are choices, not a requirement to copy every bullet. Select distinct examples across the question\'s period and explain their connection to your argument. A few developed examples are more useful than an unexplained list.</p>')
c = replace_once(c, '<li><b>The enlarged Presidium in 1952.</b>', '<li><b>The thirteen-year gap between the 1939 and 1952 Party Congresses.</b> Fewer large formal gatherings reduced opportunities for collective scrutiny. Administration continued through smaller bodies and chosen officials; the gap does not mean that government stopped.</li><li><b>The enlarged Presidium in 1952.</b>')
c = replace_once(c, 'Prestige, opportunity and wartime cooperation broadened control', 'Prestige and wartime cooperation broadened control')
c = replace_once(c, 'People might support a system because they believed in its aims, gained education or promotion, or associated its leader with security and success.', 'People might support a system because they believed in its aims or associated its leader with security and success.')
c = replace_once(c, '<li><b>Promotion and opportunity within the expanding party-state.</b> New officials could gain status as older figures were displaced. Their interest in the system\'s survival supplied a basis for cooperation alongside fear.</li>', '')
reading.write_text(r, encoding='utf-8')
companion.write_text(c, encoding='utf-8')
print('Applied the three independent review repairs to Russia 02.')

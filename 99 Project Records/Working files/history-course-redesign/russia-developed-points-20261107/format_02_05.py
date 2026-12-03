"""Explicit editorial maps for Russia 02–05; source paragraphs read in full.

Maps refer to the preserved pre-format copies, never to the active course.
No sentences, quotations, figures, glosses or references are rewritten.
Setting, chronological narration, synthesis and full model prose stay prose.
"""
import json
from format_helpers import WORK, format_file

def group(*items):
    return {'items':[{'p':indices,'lead':lead} for indices,lead in items]}

MAPS = {
 '02 - How Stalin built personal rule 1928-53.html': {
  'groups':[
   group(([12,13],'Economic failure and sabotage'),([14],'Party membership purges')),
   group(([18,19],'The first Moscow show trial'),([20],'The later Moscow trials')),
   group(([24],'The army purge'),([25,26],'Mass operations and their machinery'),([27],'Forced-labour camps')),
   group(([31],'Party institutions'),([32],'The cult of personality')),
   group(([38],'Specialist expertise'),([39],'Patriotic and religious appeals'),([40],'Wartime repression')),
   group(([43],'The Leningrad Affair'),([44],'The ageing leader and his circle'),([45],'The enlarged Presidium')),
  ],
  'notes': 'The succession bridge is a connected sequence of alliances, expulsions and policy changes, so remains prose. Economic blame and membership purges, the trial sequences, wider forms of terror, institutional and public-image mechanisms, wartime methods and three postwar mechanisms become developed points. The first show trial remains with its immediate outcome; mass-operation categories remain with troikas and denunciation. Kirov uncertainty, police-chief sequence, central/local responsibility, constitutional qualifications, the Doctors\' Plot endpoint and final comparative judgement remain prose. Glosses and sources stay in place.'
 },
 '02 - Recall and reasoning.html': {
  'groups':[group(([5],''),([6],''))],
  'existing_lists':['ul.evidence-chain'],
  'notes': 'Separate the question decision and criterion as two planning steps using their existing lead terms. The useful evidence menus and alternative routes receive developed-point spacing; their original bullets remain. Point/explanation connections, evaluation and mini-judgements remain prose around those menus. Full introduction and weighted conclusion remain prose. Optional recall questions remain separate and unchanged.'
 },
 '03 - Reform, stability and stagnation 1953-85.html': {
  'groups':[
   group(([20],'Prisoner review and rehabilitation'),([21],'Criminal-law reform'),([22],'Regular party government')),
   group(([46],'Security and collective leadership'),([47],'The 1977 Constitution')),
  ],
  'existing_lists':['section > ul:not([class])'],
  'notes': 'Preserve the 1953–57 succession and conflict, the Secret Speech and its bounds, the wider thaw, the 1964 removal and the 1982–85 bridge as connected prose. Three practical forms of de-Stalinisation become points; the thaw\'s back-and-forth remains a prose contrast. Existing descriptive subheadings already separate the three Khrushchev reorganisations and the three mechanisms of stagnation, so these are not mechanically converted. The existing four-cause list for Khrushchev\'s removal gets developed spacing. Under stability of cadres, the definition remains prose before two points on elite security and constitutional control. The party/state distinction, office comparison table, two Presidiums gloss and final synthesis stay intact.'
 },
 '03 - Recall and reasoning.html': {
  'groups':[group(([5],''),([6],''),([7],'')),group(([25],''),([26],''))],
  'existing_lists':['ul.evidence-chain'],
  'notes': 'Expose the first question\'s decision, criterion and definitional choice as distinct planning steps, and the second question\'s decision and criterion likewise. Existing evidence/alternative-route lists receive developed spacing. Full model introductions and conclusions, argued Point/Explanation passages, evaluation, mini-judgements and the independent comparison stay in prose. No official question or historical wording changes.'
 },
 '04 - Reform and the end of the USSR 1985-91.html': {
  'groups':[
   group(([16],'The March 1989 elections'),([17],'Televised parliamentary debate')),
   group(([42],'A direct popular mandate'),([43],'An executive office for Russia')),
   group(([47],'Yeltsin and organised resistance'),([48],'The plotters and the security forces')),
  ],
  'existing_lists':['section > ul:not([class])'],
  'notes': 'The chapter depends heavily on an unfolding sequence and on the difference between party, Union-state and Russian-republic authority. Preserve that sequence: inheritance, acceleration/perestroika, glasnost, Article 6, Yeltsin\'s earlier offices, republics, treaty and the August–December dissolution remain prose. The Congress\'s design and electoral limits stay as prose/gloss before points on elections and public debate. Separate two effects of the June presidency, then two reasons for coup failure; preserve the election\'s limits and coup aftermath in prose. The existing dated list of Gorbachev\'s offices gets developed spacing. The final structure/choice discussion remains prose.'
 },
 '04 - Recall and reasoning.html': {
  'groups':[group(([5],''),([6],'')),group(([28],''),([29],''))],
  'existing_lists':['ul.evidence-chain'],
  'notes': 'Use short existing-label planning steps for each question\'s decision and criterion. Preserve the different organisation of significance and change/continuity essays. Existing evidence and alternative-route lists receive developed spacing, while full introductions, complete conclusions, Point/Explanation connections and evaluation remain prose. Keep the 1982 starting point and question wording unchanged.'
 },
 '05 - War Communism and the NEP 1917-28.html': {
  'groups':[
   group(([11],'Nationalisation and management'),([12],'Labour and discipline')),
   group(([15],'Trade and rationing'),([16],'Money and barter')),
   group(([30],'The Left'),([31],'The Right')),
  ],
  'existing_lists':['section > ul:not([class])'],
  'notes': 'Keep the return to 1917, inherited economy, Bolshevik aims, first decrees, emergency/ideology explanation, requisitioning and peasant response, revolt/famine and the move to the NEP as prose. Developed points separate industry from labour control, trade/rationing from money/barter, and the Left from the Right in the industrialisation debate. The existing NEP-policy and unresolved-problem lists receive developed spacing. The scissors crisis and 1927–29 sequence need connected causation and remain prose, as does the final criteria-based judgement. Preserve the Chapter 01/02 backward links and Chapter 06 forward link.'
 },
 '05 - Recall and reasoning.html': {
  'groups':[group(([5],''),([6],'')),group(([28],''),([29],''))],
  'existing_lists':['ul.evidence-chain'],
  'notes': 'Separate each question\'s decision and criterion into existing-label planning steps. Retain the first question\'s three tests of success and the second\'s aims/methods distinction in full. Existing evidence and alternative-route lists get developed spacing, without replacing or abbreviating their explanations. Preserve all full model introductions and conclusions, evaluation and mini-judgements as prose; recall stays separate.'
 },
}

if __name__ == '__main__':
    reports=[format_file(name,**settings) for name,settings in MAPS.items()]
    (WORK/'02-05-format-decisions.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps([{k:r[k] for k in ('file','new_bullets','converted_paragraphs','all_original_text_retained')} for r in reports],ensure_ascii=False,indent=2))

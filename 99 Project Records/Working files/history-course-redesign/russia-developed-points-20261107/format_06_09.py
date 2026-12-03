"""Selective Russia 06–09 presentation revision, 7 November 2026.

Every original paragraph, list item, glossary and endnote was read before choosing
these maps. The maps deliberately vary by the chapter's subject structure.
All indices refer to the untouched release backup, not the current staged soup.
No historical wording, qualifications or original ordering is changed.
"""
from format_helpers import *

def group(*items):
    return {'items':[{'p':[i] if isinstance(i,int) else i,'lead':lead} for i,lead in items]}

READING = {
    "06 - Stalin's economic transformation 1928-53.html": {
        'groups':[
            group((7,'New industrial centres'),(8,'Training the workforce')),
            group((9,'Mobilising workers'),(10,'The camp economy')),
            group((15,'Industrial gains'),(16,'Costs and imbalances')),
            group((33,'Wartime mobilisation'),(34,'Human and material losses')),
            group((36,'Living standards'),(37,'Agricultural recovery')),
        ],
        'notes': 'Keep the opening reasons, Gosplan explanation, plan sequence, coercion/resistance/retreat sequence, famine narrative and interpretation, rural institutions and final judgement in connected prose. Select separate industrial projects/workforce, labour methods, outcomes by 1941, wartime achievement/cost and uneven post-war recovery. Retain and restyle the existing four developed reasons for collectivisation. The chronological return to 1928 agriculture remains explicitly dated in the original text. Stalinist party direction, ministries and Gosplan remain distinct.',
    },
    '07 - Economic reform and its limits 1953-91.html': {
        'groups':[
            group((6,'Industry and energy'),(7,'Housing and work'),(8,'Scientific achievements')),
            group((19,'Improvements in daily life'),(20,'Slowing growth and shortages')),
            group((29,'Military conversion'),(30,'Cooperatives and supplies')),
        ],
        'notes': 'Retain the 1953 inheritance, Khrushchev and Virgin Lands chronology, Kosygin reform and dilution, Brezhnev initiatives, Andropov transition, 1985–86 policies, 1990–91 crisis and overall judgement in prose. Select distinct Khrushchev achievements, the contrast between Brezhnev living standards and underlying weakness, and two mechanisms limiting perestroika. The framing explanation of the half-reformed system and the accumulating crisis stay prose. Keep and restyle the original slowdown causes and perestroika law lists; do not turn the leader sequence into an election-style framework.',
    },
    '08 - Media, propaganda and religion 1917-91.html': {
        'groups':[
            group((5,'The newspaper network'),(6,'Selecting the news')),
            group((9,'Radio'),(10,'Cinema'),(11,'Television and entertainment')),
            group((18,'Khrushchev'),(19,'Brezhnev')),
            group((33,'Media freedom'),(34,'Religious freedom')),
        ],
        'notes': 'Select distinct media channels and print mechanisms, the two later cults and the two areas of freedom under Gorbachev. Preserve the ideological setting, Lenin-to-Stalin succession, purposes and limits of the cult, the dated religious-policy narrative including the thematic return to Lenin, Islam comparison, and final synthesis in prose. Retain the four original methods of building Stalin’s cult as developed points. The distinction between party Pravda and state Izvestiya stays intact.',
    },
    '09 - Police, terror and dissent 1917-91.html': {
        'groups':[
            group((7,'The party and state elite'),(8,'Mass operations')),
            group((23,'Release and legal change'),(24,'Continuing surveillance')),
        ],
        'notes': 'This chapter already has well-developed lists for Khrushchev’s changes and limits, dissident groups and Andropov’s methods. Restyle those rather than duplicating them. Add only two comparative groups: elite/mass targets under Yezhov and relaxation/continued monitoring under Gorbachev. Keep the Cheka-to-Beria institutional and chronological narrative, Stalin/Politburo responsibility, dissidents’ development, Andropov’s significance, 1991 collapse and final change/continuity argument in prose.',
    },
}

COMPANIONS = {
    '06 - Recall and reasoning.html': [(5,6),(24,25)],
    '07 - Recall and reasoning.html': [(5,6),(25,26)],
    '08 - Recall and reasoning.html': [(5,6),(23,24)],
    '09 - Recall and reasoning.html': [(5,6),(21,22)],
}

reports=[]
for name, settings in READING.items():
    reports.append(format_file(name,settings['groups'],settings['notes'],existing_lists=('section > ul:not(.russia-points)',)))
for name, pairs in COMPANIONS.items():
    reports.append(format_file(name,[group((a,''),(b,'')) for a,b in pairs],
        notes='Keep recall as an ordered, separate task. The existing evidence-and-link lists already contain explained examples; restyle them, including the existing alternative routes. Present only each question’s decision and criterion as two analytical steps, preserving their original bold labels. Keep all model introductions, the Point → Explanation prose, evaluation, mini-judgements, recommended arrangement and complete conclusions unchanged as prose. Source-link boxes retain the Q1(a) value/Q1(b) weight distinction.',
        existing_lists=('ul.evidence-chain',)))

# Independent structural checks supplement the helper's exact complete-text test.
for report in reports:
    before=load(report['file'])
    after=BeautifulSoup((STAGED/report['file']).read_text(encoding='utf-8'),'html.parser')
    assert len(before.find_all('p'))==len(after.find_all('p'))
    assert [x.get_text(' ',strip=True) for x in before.select('h1,h2,h3')]==[x.get_text(' ',strip=True) for x in after.select('h1,h2,h3')]
    assert [(a.get('href'),a.get_text(' ',strip=True)) for a in before.select('a')]==[(a.get('href'),a.get_text(' ',strip=True)) for a in after.select('a')]
    if 'Recall' in report['file']:
        for heading in after.find_all(['h2','h3']):
            if heading.get_text(' ',strip=True) in ('Model introduction','Weighted conclusion'):
                assert heading.find_next_sibling().name=='p'
        assert len(before.select('ol.check > li'))==len(after.select('ol.check > li'))
    report['paragraph_heading_link_and_model_prose_checks']=True
    print(f"{report['file']}: {report['new_bullet_groups']} selected groups, {report['new_bullets']} new bullets; original text retained")

(WORK/'06-09-structural-checks.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2),encoding='utf-8')

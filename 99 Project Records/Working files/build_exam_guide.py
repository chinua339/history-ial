from pathlib import Path
import json, re, hashlib, shutil, html, os
from collections import Counter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, Frame
from pypdf import PdfReader, PdfWriter

ROOT=Path(__file__).resolve().parent.parent
OUT=Path(r'C:\Users\chinu\Documents\Codex\2026-11-01\edexcel-functional-skills-ial-whi041c-component-2\outputs')
OUT.mkdir(exist_ok=True,parents=True)
W=ROOT/'work/archive-audit'
CREAM='#F1E3C7'; INK='#29271F'; RUST='#99492F'; MOSS='#555B3D'; TAN='#E4D1AA'; MUTED='#625747'
for name,fn in [('Body','calibri.ttf'),('BodyB','calibrib.ttf'),('BodyI','calibrii.ttf'),('Display','georgia.ttf'),('DisplayB','georgiab.ttf')]:
    pdfmetrics.registerFont(TTFont(name,Path('C:/Windows/Fonts')/fn))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='BodyB',italic='BodyI',boldItalic='BodyB')
styles={
 'p':ParagraphStyle('p',fontName='Body',fontSize=11.4,leading=15.3,textColor=HexColor(INK),spaceAfter=9),
 'small':ParagraphStyle('small',fontName='Body',fontSize=9.6,leading=12.5,textColor=HexColor(MUTED),spaceAfter=7),
 'h':ParagraphStyle('h',fontName='BodyB',fontSize=12.5,leading=16,textColor=HexColor(RUST),spaceBefore=7,spaceAfter=6),
 'table':ParagraphStyle('table',fontName='Body',fontSize=10.4,leading=13.5,textColor=HexColor(INK)),
 'th':ParagraphStyle('th',fontName='BodyB',fontSize=10.4,leading=13.5,textColor=HexColor(CREAM)),
 'quote':ParagraphStyle('quote',fontName='Body',fontSize=11.5,leading=16,textColor=HexColor(INK)),
}
PW,PH=A4;CW=PW-84
archive=json.loads((ROOT/'03 Past Papers/Archive manifest.json').read_text(encoding='utf8'))
base=json.loads((ROOT/'00 Start Here/source-manifest.json').read_text(encoding='utf8'))
sources={x['file']:x['url'] for x in base+archive if x.get('file')}
def p(t,style='p'):return Paragraph(t,styles[style])
def h(t):return p(t,'h')
def bullets(*items):return [p('<font color="'+RUST+'">•</font> '+x) for x in items]
def box(label,text):
    t=Table([[p(label,'h')],[p(text,'quote')]],colWidths=[CW-22])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),HexColor(TAN)),('LEFTPADDING',(0,0),(-1,-1),11),('RIGHTPADDING',(0,0),(-1,-1),11),('TOPPADDING',(0,0),(-1,0),3),('BOTTOMPADDING',(0,-1),(-1,-1),12)]))
    return [t,Spacer(1,10)]
def table(rows,widths):
    data=[[p(str(x),'th' if i==0 else 'table') for x in row] for i,row in enumerate(rows)]
    t=Table(data,colWidths=[CW*x for x in widths],hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),HexColor(MOSS)),('ROWBACKGROUNDS',(0,1),(-1,-1),[HexColor(TAN),HexColor(CREAM)]),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    return [t,Spacer(1,11)]
def ref(file,label):
    return f'<a href="{html.escape(sources[file],quote=True)}" color="{RUST}">{label}</a>'
def ms(unit,kind='Mark scheme',session='January 2025'):
    folders={'1D':'Unit 1 Britain','2C':'Unit 2 Russia','3D':'Unit 3 USA','4C':'Unit 4 Superpowers'}
    return f'03 Past Papers/{folders[unit]}/{session}/{kind}.pdf'
def ex(fragment):return next(x for x in sources if '/Exemplars/' in x and fragment in x)
pages=[]
def page(kicker,title,deck,body,source):pages.append((kicker,title,deck,body,source))

page('THE EXAM MAP','Four papers. Eight tasks.',
     'Pearson Edexcel International A Level History · YHI01 · January 2027',[
 p('Each paper lasts <b>2 hours</b>, carries <b>50 raw marks</b> and contributes <b>25% of the full IAL</b>. There is no coursework. The table shows what you must actually answer.'),
 *table([['Paper / option','Your answer choices','What is assessed'],
 ['1 · Britain<br/>WHI01/1D','Two of four essays.<br/>25 + 25 marks.','Each essay: AO1 10 + AO3 15. Evaluate the stated interpretation using knowledge.'],
 ['2 · Russia<br/>WHI02/1C','Compulsory Q1(a) 10 and Q1(b) 15; one of three 25-mark essays.','Q1(a)/(b): AO2 source evaluation.<br/>Essay: AO1 25.'],
 ['3 · USA<br/>WHI03/1D','Compulsory Q1 25; one of two 25-mark essays.','Q1: AO2, two contemporary sources together.<br/>Essay: AO1 25.'],
 ['4 · Superpowers<br/>WHI04/1C','Compulsory Q1 25; one of two 25-mark essays.','Q1: AO3 20 + AO1 5, two historians’ extracts.<br/>Essay: AO1 25.']],[.21,.35,.44]),
 h('Translate the assessment objectives'),
 p('<b>AO1:</b> select accurate knowledge to analyse the question and reach a supported judgement. <b>AO2:</b> evaluate contemporary evidence in context. <b>AO3:</b> evaluate interpretations of the past. A source’s usefulness and a historian’s convincingness require different arguments.'),
 *box('No compulsory paragraph formula','The structures in this guide are authored scaffolds. Pearson does not prescribe PEEL, a fixed paragraph count, an exact word count or a quotation quota. Choose the organisation that answers the particular question.'),
 ],'Authority: '+ref('01 Official Specification and Guides/Specification - Issue 6.pdf','Specification, printed pp. 6–10 and 56–57')+'. Level grids: the matching January 2025 mark schemes.')

page('YOUR SPECIFICATION','What the course covers',
     'Use the companion extract for every specification bullet, including Russia’s bold-italic source areas.',[
 *table([['Option','Content to learn','Original specification pages'],
 ['Britain 1964–90','Wilson 1964–70; the 1970s; Thatcher 1979–90; changing society 1964–90.','Printed 21–22<br/>PDF 27–28'],
 ['Russia 1917–91','Government; the economy; control of the people; social developments. Learn changes across leaders and periods.','Printed 28–29<br/>PDF 34–35'],
 ['USA 1865–2009','Five key periods: 1865–77; 1883–c1900; 1933–45; 1954–68; c2000–09. Link themes across them.','Printed 42–44<br/>PDF 48–50'],
 ['Superpowers 1943–90','Origins 1943–53; conciliation and confrontation 1953–64; stalemate and détente 1964–79; renewed confrontation and resolution 1979–90.','Printed 51–52<br/>PDF 57–58']],[.25,.53,.22]),
 h('Three scope rules that matter'),
 *bullets('<b>Russia:</b> source questions draw on the nominated bold-italic areas; essays can address the full option. See page 7 for a working source-area map.',
 '<b>USA:</b> this is the history of black–white race relations. The five periods are linked through government, campaigners, resistance, economic/educational opportunity and settlement/housing. Your old OCR book does not define this syllabus.',
 '<b>Superpowers:</b> interpretations focus on 1943–53. Section B concerns the later specified material. China matters where the question includes it; “superpower relations” is not automatically just USA–USSR.'),
 *box('Question dates control the answer','A question can cross topic boundaries. For example, Superpowers June 2017 Q2 covers 1962–79. Follow its dates and focus; do not force it into one textbook chapter or leave out the part you know less well.'),
 ],'Authority: '+ref('01 Official Specification and Guides/Specification - Issue 6.pdf','Specification, unit introductions and option content')+'. The separate extract preserves the original wording and emphasis.')

page('BEFORE YOU WRITE','Turn the question into a test',
     'Keep the introduction short; spend your effort on evidence and the reasoning that makes it matter.',[
 p('Identify the <b>claim</b>, <b>dates</b>, <b>people/place</b> and <b>concept</b>. Then decide what would make the claim convincing. These are your criteria: practical standards you apply throughout, rather than a decorative sentence in the introduction.'),
 *table([['Question focus','A useful way to judge it'],
 ['Cause / “mainly” / responsibility','Compare explanatory power: mechanism, timing, reach, and whether another factor enabled the stated cause.'],
 ['Consequence / impact','Trace a result back to the development; judge scale, duration and who or what was affected.'],
 ['Change / continuity / turning point','Compare before and after; separate a legal or diplomatic change from its practical effects and durability.'],
 ['Similarity / difference','Use shared criteria for both cases or periods; compare directly instead of writing two unrelated accounts.'],
 ['Success / significance','Measure against objectives and outcomes, the breadth of impact, and short- versus longer-term effects.']],[.32,.68]),
 h('Build a paragraph around a judgement'),
 p('<b>Answer the issue → select precise evidence → explain how it proves the point → test it against a counterargument or qualification → state what that means for the question.</b> Source and interpretation answers must also do the specific work explained on their own pages.'),
 *box('Authored comparison example','“A reform may be significant because it changed legal entitlement, yet its immediate effect could remain limited where enforcement was weak. I would judge its importance by both the right created and the extent to which that right became usable.” This supplies criteria; the actual essay must establish each claim with specific evidence.'),
 p('If the question explicitly compares two factors, compare those factors. Do not automatically add a third simply because a memorised structure says to. A conclusion should explain <b>why one consideration outweighs another</b>, with any necessary limits.'),
 ],'Evidence: '+ref(ms('1D','Examiner report','June 2025'),'Britain June 2025 report')+'; '+ref(ms('4C','Examiner report','June 2025'),'Superpowers June 2025 report')+'. Scaffolds and illustrative wording are authored, not official model answers.')

page('BRITAIN · TWO × 25 MARKS','Evaluate the stated view',
     'WHI01/1D · AO1 10 + AO3 15 per essay · highest band: Level 4, 19–25',[
 p('Choose two questions you can answer across their full focus and dates. The interpretation is the claim written in the question. There are <b>no supplied extracts</b>; you do not have to invent historians’ opinions or memorise named quotations.'),
 h('A workable structure'),
 *bullets('<b>Opening:</b> give a provisional answer to the stated view and identify the main reason for that answer. Clarify a genuinely important term, such as “fundamental” or “successful”, if necessary.',
 '<b>Argument:</b> examine the stated view seriously. Explain the evidence that supports it and the limits of that evidence. Compare alternative explanations or dimensions that the question permits.',
 '<b>Judgement:</b> decide the extent to which the view survives your comparison. Reconnect each main paragraph to the view, not only the final paragraph.'),
 *box('Authored mini-example: evaluate, then qualify','In an essay about permissive legislation, the Sexual Offences Act 1967 can support the argument that the legal limits on private behaviour changed. However, its restricted decriminalisation in England and Wales did not establish general equality. This makes it stronger evidence of a significant legal shift than of complete social acceptance. The essay would need further evidence about attitudes and experience before making that broader judgement.'),
 h('What separates a strong answer from a narrative'),
 p('A sequence of events explains what happened. A strong answer uses selected events to decide whether the <b>particular interpretation</b> is convincing. Evidence does not speak for itself: explain the link between the fact, your criterion and the judgement.'),
 p('<b>Avoid:</b> introducing the view and then ignoring it; listing policy successes without deciding how much they mattered; calling an event “important” without a comparison; adding an irrelevant third factor to a two-factor question.'),
 p('<b>Read next:</b> Britain June 2018 examiner report, PDF pp. 4–7: an option-specific answer awarded high Level 4. Read the assessment commentary on p. 4, then identify the evidence and criteria in the script.'),
 ],'Sources: '+ref(ms('1D'),'January 2025 mark scheme, generic grid')+'; '+ref(ms('1D','Examiner report','June 2018'),'June 2018 report, PDF pp. 3–7')+'; '+ref(ms('1D','Examiner report','June 2025'),'June 2025 report')+'. Mini-example authored; historical scope is also in the specification.')

page('RUSSIA · Q1(a) · 10 MARKS','Explain the value',
     'Source 1 only · AO2 10 · highest band: Level 3, 7–10',[
 p('Answer why the source is valuable for the <b>specified enquiry</b>. Value is not a summary of everything it says. Explain what a historian can learn, including supported inferences, and why the evidence is useful in its historical setting.'),
 h('Integrate three things in your explanation'),
 *bullets('<b>Content and inference:</b> select a detail, explain what it implies, and connect that inference to the enquiry.',
 '<b>Context:</b> use precise knowledge to explain or support the inference. Avoid a separate paragraph of general background.',
 '<b>Provenance:</b> explain how the author’s position, purpose, audience or circumstances make this evidence valuable for this enquiry. “He was there” alone does not explain what he could know.'),
 *box('Authored illustration: June 2017 Source 1','Lenin’s draft decree justifying the dissolution of the Constituent Assembly is valuable for investigating his attitude to parliamentary democracy. His preference for Soviet authority over a rival elected assembly reveals how he justified concentrating power. The Bolsheviks’ failure to secure a majority in the Assembly helps explain the political stakes. As a justification by the leader responsible, the decree provides direct evidence of the reasoning Lenin wanted to advance.'),
 p('This example uses a source detail, an inference, context and the author’s role together. It does not claim that everything Lenin asserted was objectively true. His argument is itself useful historical evidence.'),
 h('Keep the 10-mark task focused'),
 p('A few developed points can work better than many thin claims. A brief closing sentence may pull the value together; a long introduction is unnecessary. <b>Do not spend Q1(a) discussing the source’s limitations: that is not rewarded by this question.</b> Save weighed strengths and limitations for Q1(b).'),
 p('<b>Read next:</b> Unit 2 Section A exemplar pack, PDF pp. 8–11. The Russia Q1(a) answer receives 10/10; the examiner’s explanation is on p. 11.'),
 ],'Sources: '+ref(ms('2C'),'January 2025 mark scheme, PDF p. 5')+'; '+ref(ms('2C','Question paper','June 2017'),'June 2017 question paper, Source 1')+'; '+ref(ex('Unit 2 - Breadth Study with Source Evaluation Section A'),'Unit 2 Section A exemplars')+'. Illustration is authored, not a marked Pearson answer.')

page('RUSSIA · Q1(b) · 15 MARKS','Decide the weight',
     'Source 2 only · AO2 15 · highest band: Level 4, 12–15',[
 p('Weight concerns how far you can rely on the source as evidence for the enquiry. Distinguish between what it <b>reports</b>, what its author <b>claims</b>, and what it reveals about attitudes or purposes. Different parts may bear different weight.'),
 h('A workable structure'),
 *bullets('<b>Start with a relevant inference.</b> Explain how the source supports it. Test the evidence against precise contextual knowledge.',
 '<b>Weigh strengths and limits.</b> Link provenance to a particular claim: opportunity to know, purpose, audience, timing, representativeness or deliberate selection. Explain the consequence for using the evidence.',
 '<b>Reach a differentiated judgement.</b> Say what the source can establish with greater confidence, what remains less secure, and why. Do not just label it “quite reliable”.'),
 *box('Authored illustration: June 2017 Source 2','The newspaper article reports both the popularity of an outspoken Soviet newspaper and pressure on its editor. This supports an inference that glasnost widened public discussion while political limits persisted. As a contemporary report it is evidence of a specific controversy. However, the editor’s account of his own newspaper’s factual purity is a self-description, not independent proof that all its reporting was accurate. Its weight is stronger for investigating this tension than for establishing complete freedom across the Soviet press.'),
 p('In a full answer, add precise contextual evidence about glasnost and surviving party control to test these claims. Do not assume an American newspaper is automatically truthful or hostile; demonstrate any effect of its position from the material and context.'),
 h('Frequent errors to avoid'),
 p('Do not award or subtract imaginary “weight points”. Bias does not make a source useless. Silence about an event that happened <b>after</b> the source was produced is not a valid criticism. An omission matters only when you can explain why it should have been included for the claim being made.'),
 p('<b>Read next:</b> Unit 2 Section A exemplars, pp. 12–14: Russia Q1(b), Level 2. Compare with the Level 4 China answer and commentary on pp. 18–22 for the transferable evaluation skill.'),
 ],'Sources: '+ref(ms('2C'),'January 2025 mark scheme, PDF p. 6')+'; '+ref(ms('2C','Question paper','June 2017'),'June 2017 Source 2')+'; '+ref(ms('2C','Examiner report','June 2025'),'June 2025 report')+'. Illustration authored; other-option examples demonstrate technique only.')

page('RUSSIA · SECTION B · 25 MARKS','Explain change across Russia',
     'Choose one of three essays · AO1 25 · highest band: Level 4, 19–25',[
 p('Identify the question’s concept: cause, consequence, change/continuity, similarity/difference or significance. Build an argument across its required years. A comparison needs shared criteria; a causation answer needs reasons and their relative importance.'),
 p('<b>Structure:</b> short judgement → analytical paragraphs organised by the issues in the question → conclusion weighing those issues. For a question comparing leaders, compare them within each relevant theme rather than leaving all comparison until the end.'),
 *box('Authored planning example','For a comparison of political control, useful criteria might be the institutions used, the targets of repression and the intensity of coercion. Select evidence from both periods under each criterion, then decide whether the underlying method changed more than its scale. This is a planning illustration, not a prediction of a future question.'),
 h('Where Section A sources can come from'),
 p('The specification marks the following areas in bold italics. This is a navigational paraphrase; use the exact wording on original PDF pp. 34–35.'),
 *table([['Theme','Nominated source areas'],
 ['Government','Lenin’s government and growing centralisation; Yeltsin’s June 1991 election and the failed August coup.'],
 ['Economy','Collectivisation, including destruction of the kulaks; the economy under Brezhnev and Gorbachev’s economic reforms, 1985–91.'],
 ['Control','Liberalisation under Khrushchev, 1953–64; breakdown of traditional controls, 1985–91.'],
 ['Social developments','Women under Lenin and Stalin; changing approaches to education in the 1920s and 1930s.']],[.23,.77]),
 p('<b>The distinction:</b> these areas focus source preparation; they do not narrow Section B revision. Learn all specified government, economic, control and social material, including the connections across leaders. Do not substitute a well-rehearsed Stalin answer for a question on a different period.'),
 ],'Sources: '+ref('01 Official Specification and Guides/Specification - Issue 6.pdf','Specification, printed pp. 23 and 28–29')+'; '+ref(ms('2C'),'January 2025 mark scheme, PDF p. 7')+'. Structure and planning example are authored.')

page('USA · SECTION A · 25 MARKS','Use the sources together',
     'Compulsory Q1 · AO2 25 · highest band: Level 5, 21–25',[
 p('Decide how far the <b>pair of contemporary sources</b> can help a historian investigate the stated enquiry. Both need substantial analysis. Their agreement, differences and complementary perspectives should shape the answer, not appear as an afterthought.'),
 h('Organise the response around the enquiry'),
 *bullets('<b>Identify two or three useful issues.</b> For each, make inferences from the sources and explain how they relate. Agreement is not proof by itself; two writers can share a perspective or limitation.',
 '<b>Test the evidence.</b> Integrate contextual knowledge and evaluate the particular claim in light of author, purpose, audience and timing. Separate the value for studying attitudes from proof of objective conditions.',
 '<b>Judge their combined use.</b> Explain what the pair reveals that either source alone would not, and what remains uncertain. Return to the precise enquiry rather than choosing a “better” source in the abstract.'),
 *box('Authored illustration: January 2019 sources','Turner’s attack on discrimination and Washington’s emphasis on industrial education reveal different responses to black Americans’ position. Together they support an enquiry into the range of attitudes: one stresses denial of rights, the other self-help and progress. Yet two public interventions by prominent figures cannot establish the distribution of attitudes among all black Americans. Their different audiences and purposes help explain the contrast; the disagreement is itself useful evidence, not a reason to discard one.'),
 p('A full answer would tie this comparison to specific details in both sources and to context such as the 1883 civil rights rulings and Washington’s educational programme. Source 1’s anger may be valuable evidence for attitudes even where its sweeping claims need qualification.'),
 h('Avoid the common ceiling'),
 p('Writing a complete Source 1 essay followed by a complete Source 2 essay makes sustained joint use harder. You may discuss one source closely where appropriate, but keep returning to what the sources establish <b>together</b>. Generic claims about “bias” do not replace evaluation.'),
 ],'Sources: '+ref(ms('3D'),'January 2025 mark scheme, PDF pp. 5–6')+'; '+ref(ms('3D','Question paper','January 2019'),'January 2019 paper, sources PDF pp. 2–3')+'; '+ref(ms('3D','Examiner report','June 2025'),'June 2025 report')+'. Illustration authored.')

page('USA · SECTION B · 25 MARKS','Make the breadth visible',
     'Choose one of two essays · AO1 25 · highest band: Level 5, 21–25',[
 p('This is a thematic study. Essays require you to connect and compare the relevant material across the question’s periods. They may compare two specified periods or trace a theme over a longer span. Follow the exact dates and claim.'),
 h('A workable structure'),
 *bullets('<b>Opening:</b> establish the answer and criteria, such as legal rights, enforcement and lived economic opportunity.',
 '<b>Body:</b> organise paragraphs around those issues. Bring relevant evidence from the required periods into direct comparison. Explain both continuity and difference where the question requires them.',
 '<b>Conclusion:</b> judge the stated claim across the whole scope. Explain why a legal advance, a change in enforcement or a shift in daily experience carries the most weight for this question.'),
 *box('Authored illustration: comparing advances','Reconstruction created major constitutional guarantees through the Fourteenth and Fifteenth Amendments. By contrast, Roosevelt’s presidency offered new federal economic intervention without an equivalent constitutional transformation of black civil rights. That makes Reconstruction more transformative by the criterion of formal legal entitlement. A full comparison must then test enforcement and practical economic outcomes before claiming that it improved lives more overall.'),
 h('Adapt your existing OCR knowledge'),
 p('Use relevant historical knowledge, but rebuild it around this IAL option’s five key periods and cross-cutting themes. Include the c2000–09 material. Do not import essays on women, workers or Native Americans from the wider OCR course.'),
 p('<b>Watch absolute language:</b> “only”, “always”, “most significant” and “changed little” create a demanding test. A valid exception can qualify an absolute claim, but the overall judgement still needs to weigh the extent and importance of that exception.'),
 p('<b>Read next:</b> Unit 3 Section B exemplar pack: the Southern Democrats question has a Level 2 response on pp. 2–7 and a mid-Level 5 response on pp. 19–24. Compare how each connects 1865–77 with 1933–45.'),
 ],'Sources: '+ref(ms('3D'),'January 2025 mark scheme, PDF pp. 7–8')+'; '+ref(ex('Unit 3 - Thematic Study with Source Evaluation Section B'),'Unit 3 Section B exemplars')+'; '+ref(ms('3D','Examiner report','June 2025'),'June 2025 report')+'. Mini-example authored, not a complete essay.')

page('SUPERPOWERS · SECTION A · 25 MARKS','Evaluate the historians’ arguments',
     'Compulsory Q1 · AO3 20 + AO1 5 · highest band: Level 5, 21–25',[
 p('Identify the view in the question and each historian’s main argument, supporting evidence and assumptions. Use your knowledge to test those arguments. This is a debate about an interpretation, not a primary-source reliability exercise.'),
 h('A workable structure'),
 *bullets('<b>Opening:</b> locate the disagreement and give a provisional judgement on the question’s view.',
 '<b>Body:</b> organise around major issues in the debate. Explain what each extract argues, compare where useful, and use precise contextual evidence to validate, challenge or qualify the reasoning.',
 '<b>Conclusion:</b> decide how far the stated view is convincing, accounting for both extracts. Explain which argument has greater explanatory reach, or why a qualified synthesis explains the evidence best.'),
 *box('Authored illustration: January 2019 extracts','Walker emphasises the escalation of 1947–48; Dobbs locates the foundations in the breakdown of wartime cooperation in 1945. Evidence about Marshall Aid, the Czechoslovak coup and Berlin can test whether 1947–48 created a new conflict or made earlier divisions harder to reverse. The judgement depends partly on what marks the Cold War’s beginning: the emergence of incompatible aims or their consolidation into rival blocs. Each criterion must be tested against the evidence, not merely announced.'),
 h('Keep the extracts doing real work'),
 p('Use short references or quotations to identify an argument, then evaluate it. Do not write an ordinary knowledge essay with occasional quotations attached. Evaluate the author’s explanation of events; do not assume nationality, publication date or being a secondary source makes the argument strong or weak.'),
 p('Labels such as “orthodox” or “revisionist” are optional and cannot replace analysis. You are not required to invent historians’ views or name a school of interpretation. Relevant knowledge earns its place by testing the debate.'),
 p('<b>Read next:</b> Unit 4 Section A exemplars, pp. 28–36: compare the mid-Level 2 response with the high-Level 5 response to the same Superpowers question.'),
 ],'Sources: '+ref(ms('4C'),'January 2025 mark scheme, PDF pp. 5–6')+'; '+ref(ms('4C','Question paper','January 2019'),'January 2019 paper, extracts PDF p. 2')+'; '+ref(ms('4C','Examiner report','June 2025'),'June 2025 report')+'. Illustration authored.')

page('SUPERPOWERS · SECTION B · 25 MARKS','Judge relations over time',
     'Choose one of two essays · AO1 25 · highest band: Level 5, 21–25',[
 p('Use precise knowledge to answer the question’s concept and date range. A chronological account of successive leaders is rarely enough: show how their actions bear on responsibility, change, continuity, significance or success.'),
 h('Choose criteria suited to the question'),
 p('For improvement in relations, possible criteria include direct diplomatic cooperation, limits on nuclear rivalry, conflict by proxy and the durability of agreements. For responsibility, explain how a factor changed behaviour and compare its importance with alternatives. Use China where the scope requires it.'),
 *box('Authored illustration: improvement during détente','The SALT I agreements in 1972 support an argument that the USA and USSR accepted negotiated limits on parts of their strategic rivalry. They are weaker evidence that competition ended: limits coexisted with continuing armament and conflict elsewhere. By the criterion of managing direct confrontation, relations improved; by the criterion of ending rivalry, the claim needs substantial qualification.'),
 p('A full essay would establish the actual terms and limits of agreements and compare them with relevant counter-evidence across the question’s dates. It would not use one treaty to stand for the entire period.'),
 h('What recent examiners repeatedly flag'),
 *bullets('<b>Chronology matters:</b> put the right leader, policy and event in the right period. Earlier background should not displace analysis of the years asked.',
 '<b>Selection matters:</b> writing everything you know can blur the argument and create contradictions. Explain fewer well-chosen examples properly.',
 '<b>The stated factor matters:</b> test it seriously before comparing alternatives. Do not dismiss it in the opening and then answer a different question.'),
 p('<b>Read next:</b> Unit 4 Section B exemplars, PDF pp. 3–6: a Level 5 answer on whether relations improved greatly in 1962–79. The commentary stresses the relationship between rapprochement, détente and confrontation, rather than a year-by-year account.'),
 ],'Sources: '+ref(ms('4C'),'January 2025 mark scheme, PDF pp. 7–8')+'; '+ref(ex('Unit 4 International Study with Historical Interpretations Section B'),'Unit 4 Section B exemplars, PDF p. 6')+'; '+ref(ms('4C','Examiner report','June 2025'),'June 2025 report')+'. Mini-example authored.')

page('EXEMPLARS · READING ROUTE','See what earns the marks',
     'These are official candidate responses with examiner commentary, not generated model essays.',[
 p('All seven standalone packs are in <b>01 Official Specification and Guides / Exemplars</b>. Page numbers below are PDF page numbers. Some packs use other options: their technique transfers, their content does not define your syllabus.'),
 *table([['Task','Official reading and what to look for'],
 ['Britain 25','June 2018 Britain examiner report, pp. 4–7: high Level 4. Look for evaluation of the given view, selected knowledge and criteria. The standalone Unit 1 pack also provides comparisons using other options.'],
 ['Russia 10','Unit 2 Section A, pp. 8–11: Russia Q1(a), 10/10. Identify developed inferences and the explained value of Lenin’s position and purpose.'],
 ['Russia 15','Same pack, pp. 12–14: Russia Q1(b), Level 2. Then pp. 18–22: China Q1(b), Level 4. Compare description with weighed evaluation; transfer the skill only.'],
 ['Russia 25','Unit 2 Section B, pp. 2–5: Russia terror essay, Level 2. Compare with the Level 4 China answer on pp. 12–18 for argument and judgement.'],
 ['USA sources','Unit 3 Section A: Obama election question, Level 3 on pp. 6–12 and Level 4 on pp. 13–18. The Level 5 example on pp. 19–24 is a different option (Churchill).'],
 ['USA breadth','Unit 3 Section B: Southern Democrats, Level 2 on pp. 2–7; mid-Level 5 on pp. 19–24. Compare how the two periods are connected.']],[.24,.76]),
 p('<b>How to use an exemplar:</b> first make your own brief plan. Then read the response and mark where it makes an inference, deploys evidence, evaluates or compares. Finally read the commentary and repair one feature in your own plan. If using the question as a test, keep the exemplar hidden until after your attempt.'),
 ],'Sources: the linked official '+ref(ex('Unit 1 - Depth Study'),'Unit 1')+', '+ref(ex('Unit 2 - Breadth Study with Source Evaluation Section A'),'Unit 2 A')+', '+ref(ex('Unit 2 - Breadth Study with Source Evaluation Section B'),'Unit 2 B')+', '+ref(ex('Unit 3 - Thematic Study with Source Evaluation Section A'),'Unit 3 A')+' and '+ref(ex('Unit 3 - Thematic Study with Source Evaluation Section B'),'Unit 3 B')+' packs. See the archive index for direct local links.')

page('EXEMPLARS · APPLY THE CRITERIA','From a sound answer to a strong one',
     'A high-level exemplar is an illustration of quality, not a script to reproduce.',[
 *table([['Superpowers task','Official reading'],
 ['Interpretations','Unit 4 Section A: same 1C question about US motives, mid-Level 4 on pp. 12–16; mid-Level 2 on pp. 28–32; high-Level 5 on pp. 33–36. Commentary follows each response.'],
 ['Essay','Unit 4 Section B: relations in 1962–79, Level 5 on pp. 3–6. Historiographical knowledge appears in the answer, but the commentary says it is not required for Level 5.']],[.25,.75]),
 h('Check the thinking, not the word count'),
 *bullets('<b>Focus:</b> does each main point answer the exact question, including its dates and qualifying language?',
 '<b>Evidence:</b> is knowledge accurate and precise, and does the answer explain what that evidence proves?',
 '<b>Evaluation:</b> are conclusions supported by criteria? In source work, are claims tested in context? In interpretations work, are both authors’ arguments evaluated?',
 '<b>Coverage:</b> are all required periods, factors or sources addressed substantially, with the relationships between them explained?'),
 h('How we will mark your practice'),
 p('Use the exact question, matching official mark scheme and complete answer; consult the report where one exists. Identify the best-fit level, then the mark within it. Mark estimates are not an official result. Indicative content illustrates valid material; it is not an exhaustive checklist or a model essay structure.'),
 p('Credit rough but conceptually sound points. Separate errors and important omissions from optional precision and material not yet taught. Give at most three priorities for repair, while still identifying significant coverage gaps. Reading an exemplar or owning a booklet is not evidence of independent mastery.'),
 *box('A useful final check','“Have I actually proved my judgement, or have I simply repeated it?” If the answer depends on “more important”, “more useful” or “more convincing”, make the comparison and the reason explicit.'),
 ],'Sources: '+ref(ex('Unit 4 International Study with Historical Interpretations Section A'),'Unit 4 Section A exemplars')+'; '+ref(ex('Unit 4 International Study with Historical Interpretations Section B'),'Unit 4 Section B exemplars')+'; '+ref(ms('2C'),'January 2025 general marking guidance')+'. Feedback routine adapted to your established study preferences.')

page('THE NEXT MATERIALS','What the textbooks will enable',
     'Exam technique can begin now. Full teaching pamphlets need mapped, accessible source material.',[
 p('The textbooks are identified, but current full copies have not been acquired. A product listing, preview or contents page is not the book. The older OCR civil-rights textbook is available as supporting content; it does not cover the whole IAL requirement or its assessment.'),
 h('Build one small pilot before the whole course'),
 *bullets('<b>Map:</b> link each current specification bullet to book chapters and exact pages. Record uncovered content, especially the USSR to 1991, USA to 2009 and Cold War origins from 1943.',
 '<b>Teach:</b> write continuous explanations with a clear chronology, precise evidence, causal links, change/continuity and competing explanations. Give source references and distinguish evidence from interpretation.',
 '<b>Practise separately:</b> create closed-book recall prompts, source or interpretation exercises and essay plans, with a separate answer guide. Label authored questions and models clearly.',
 '<b>Audit:</b> check full specification coverage and historical accuracy, then render and inspect every finished page. Past-paper recurrence helps choose practice; it does not justify dropping syllabus content.'),
 h('A provisional sequence to January'),
 *table([['By when','Priority'],
 ['First study week','Russia foundations and Cold War origins; sample Britain/USA recall. Start short independent writing and agree the pilot format.'],
 ['By 13 December','Aim to complete first-pass teaching of all four options, while revisiting earlier material. Adjust this target to demonstrated learning pace.'],
 ['14 December–11 January','Delayed recall, timed sections and full-paper practice, followed by precise repair. Keep all four units active.'],
 ['12–25 January','Shift the balance after each exam toward the remaining papers: Britain 12th, Russia 15th, USA 20th, Superpowers 25th.']],[.28,.72]),
 p('<b>Starting proposal:</b> 24 focused hours/week including tutoring: Russia 8, Superpowers 7, Britain 5, USA 4. Review after one week; protect sleep and gym. This is a planning assumption, not a grade guarantee or a compulsory tracker.'),
 ],'Scope authority: current specification and topic guides. Textbook identification and access limits remain in the Research and setup PDF and shared handover. Centre clock-time administration is deferred at your request.')

page('SOURCE AUDIT · 1 NOVEMBER 2026','What is in the archive',
     'Public availability has been checked. Missing or restricted files are recorded explicitly.',[
 *table([['Option','Question papers','Final mark schemes','Report files¹'],
 ['Britain','18','18','16'],['Russia','23','23','22'],['USA','17','17','16'],['Superpowers','20','19','18'],['Total','78','77','72']],[.34,.21,.24,.21]),
 p('The exam archive contains <b>231 public PDFs</b>: the items above plus four provisional June 2021 mark schemes. Of the 78 question papers, four are June 2021 unseen assessment materials, not an ordinary examination series; 74 are normal-series paper files. October 2020 papers may retain cancelled summer dates on their covers.'),
 p('¹ <b>15 report files are notices that no report was produced</b> because entries were insufficient; 57 contain substantive feedback. The index distinguishes them. June 2021 has no examiner report expected in this archive because it was an assessment-materials arrangement.'),
 h('Limits that remain'),
 *bullets('<b>2026:</b> 24 January/June files are listed by Pearson as restricted—paper, mark scheme and report for each of your four options in each series. They are indexed, not downloaded. Centre-authorised access is needed.',
 '<b>Three older public gaps:</b> Britain January 2019 report; Superpowers January 2019 report; Superpowers October 2019 mark scheme. Searches did not locate these files; that does not prove they were never published.',
 '<b>Russia June 2025:</b> the downloaded mark scheme omits the generic Q1(a) level grid. Use the January 2025 grid or sample assessments alongside its question-specific guidance. Original files are preserved.'),
 p('Also saved: the full specification, sample assessments, four topic guides, Getting Started guide, seven standalone exemplar packs, textbook mapping and Pearson’s delivery/assessment training ZIP with its presentation and delegate booklet extracted. The ZIP contains older documents and other options; the current specification remains authoritative.'),
 p('<b>Navigate:</b> open <b>03 Past Papers / Archive index.html</b>. It links every downloaded item, flags notices and gaps, lists restricted entries, and gives direct local routes to the exemplars. Exact URLs, page counts and hashes are recorded in the manifests.'),
 ],'Audit basis: '+ref('01 Official Specification and Guides/Specification - Issue 6.pdf','Pearson qualification sources')+' and the public course-materials index, checked 1 November 2026. See Archive index.html for the full source inventory and special-series notes.')

def draw_page(c,num,kicker,title,deck,body,source):
    c.setFillColor(HexColor(CREAM));c.rect(0,0,PW,PH,fill=1,stroke=0)
    c.setFillColor(HexColor(RUST));c.rect(0,PH-10,PW,10,fill=1,stroke=0)
    c.setFont('BodyB',9.5);c.drawString(42,PH-38,kicker)
    c.setFont('DisplayB',24);c.setFillColor(HexColor(INK));c.drawString(42,PH-73,title)
    d=p(deck,'small');_,dh=d.wrap(CW,100);d.drawOn(c,42,PH-88-dh)
    top=PH-103-dh
    story=list(body)
    f=Frame(42,84,CW,top-84,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,showBoundary=0)
    f.addFromList(story,c)
    if story:raise RuntimeError(f'Page {num} overflow: {title}; remaining {len(story)}')
    c.setStrokeColor(HexColor(RUST));c.setLineWidth(.6);c.line(42,73,PW-42,73)
    s=p(source,'small');_,sh=s.wrap(CW-27,60)
    if sh>49:raise RuntimeError(f'Footer overflow {num}: {sh}')
    s.drawOn(c,42,67-sh)
    c.setFont('BodyB',10);c.setFillColor(HexColor(RUST));c.drawRightString(PW-42,33,f'{num:02}')
    c.bookmarkPage(f'p{num}');c.addOutlineEntry(title,f'p{num}',0,False);c.showPage()

guide=OUT/'History IAL - How to answer every question.pdf'
c=canvas.Canvas(str(guide),pagesize=A4)
c.setTitle('History IAL | How to answer every question');c.setAuthor('Chinua study workspace · authored exam guide')
for i,pg in enumerate(pages,1):draw_page(c,i,*pg)
c.save()
dest=ROOT/'04 Revision Booklets';dest.mkdir(exist_ok=True)
shutil.copy2(guide,dest/guide.name)

# Preserve official source pages without altering their original layout or emphasis.
cover=W/'specification-cover.pdf';c=canvas.Canvas(str(cover),pagesize=A4)
c.setFillColor(HexColor(INK));c.rect(0,0,PW,PH,fill=1,stroke=0)
c.setFillColor(HexColor(RUST));c.rect(42,PH-103,75,9,fill=1,stroke=0)
c.setFillColor(HexColor(CREAM));c.setFont('BodyB',12);c.drawString(42,PH-76,'PEARSON EDEXCEL · INTERNATIONAL A LEVEL HISTORY')
c.setFont('DisplayB',32);c.drawString(42,PH-161,'Your specification');c.setFont('Display',20);c.drawString(42,PH-196,'Four selected options · Issue 6')
coverstyles=ParagraphStyle('cover',parent=styles['p'],textColor=HexColor(CREAM),fontSize=12,leading=17)
texts=[
('What follows','20 unchanged pages from the official specification, with navigation bookmarks. Original printed page numbers remain visible. This extract is a convenience copy; the full 80-page source is retained.'),
('Britain · WHI01/1D','1964–90 · original printed pp. 21–22'),('Russia · WHI02/1C','1917–91, From Lenin to Yeltsin · original printed pp. 28–29'),('USA · WHI03/1D','Civil Rights and Race Relations, 1865–2009 · original printed pp. 42–44'),('Superpowers · WHI04/1C','The World Divided, 1943–90 · original printed pp. 51–52'),
('Assessment included','Qualification overview, the four unit introductions and assessment information. Russia’s nominated source areas remain in bold italics. Official pages retain Pearson’s original colours and layout.')]
y=PH-239
for title,body in texts:
    a=Paragraph('<b>'+title+'</b><br/>'+body,coverstyles);_,hh=a.wrap(CW,500);a.drawOn(c,42,y-hh);y-=hh+18
c.setFont('Body',9);c.drawString(42,36,'Selected 1 November 2026 · Pearson Issue 6, July 2021 · not the UK 9HI0 specification')
c.save()
selected=[12,13,14,15,16,18,27,28,29,34,35,39,48,49,50,51,57,58,62,63]
r=PdfReader(ROOT/'01 Official Specification and Guides/Specification - Issue 6.pdf');writer=PdfWriter();writer.append(str(cover))
for n in selected:writer.add_page(r.pages[n-1])
for label,start in [('Qualification and assessment overview',12),('Paper 1 · Britain',18),('Paper 2 · Russia',29),('Paper 3 · USA',39),('Paper 4 · Superpowers',51),('Assessment information',62)]:writer.add_outline_item(label,1+selected.index(start))
writer.add_metadata({'/Title':'History IAL - Your official specification extracts','/Author':'Pearson Edexcel; selected pages assembled for Chinua'})
specout=OUT/'History IAL - Your official specification extracts.pdf'
with specout.open('wb') as f:writer.write(f)
shutil.copy2(specout,ROOT/'01 Official Specification and Guides'/specout.name)
(W/'authored-guide-content.json').write_text(json.dumps([{'page':i,'title':x[1],'source_note':x[-1]} for i,x in enumerate(pages,1)],indent=2),encoding='utf8')
print(json.dumps({'guide':str(guide),'pages':len(pages),'specification':str(specout),'spec_pages':21},indent=2))

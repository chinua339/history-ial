from pathlib import Path
import re,html
w=Path(__file__).resolve().parent;r=(w/'CH16-INDEPENDENT-REVIEW.md').read_text(encoding='utf-8')
def inline(t):
 t=html.escape(t);t=re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',t);return re.sub(r'\*([^*]+)\*',r'<i>\1</i>',t)
def quote_after(label):
 lines=r.split(label,1)[1].splitlines();out=[];started=False
 for l in lines:
  if l.startswith('>'):out.append(l[1:].lstrip());started=True
  elif started and l.strip():break
  elif started:out.append('')
 return [x.strip() for x in '\n'.join(out).strip().split('\n\n') if x.strip()]
def paras(label,cite):return ''.join('<p>'+inline(t)+(f'<sup>{cite}</sup>' if i==len(quote_after(label))-1 else '')+'</p>' for i,t in enumerate(quote_after(label)))
def replace_p(s,prefix,new):
 a=s.index('<p>'+prefix);b=s.index('</p>',a)+4;return s[:a]+new+s[b:]
p=w/'codex-drafts/ch16-culture.html';s=p.read_text(encoding='utf-8')
s=s.replace('<p>It is tempting to treat the Beatles',paras('Suggested addition:','3')+'<p>It is tempting to treat the Beatles')
s=replace_p(s,'It would be a mistake to end the music story',paras('**2 Tone — suggested replacement:**','20'))
s=replace_p(s,'Band Aid in 1984',paras('**Band Aid/Live Aid — suggested replacement:**','4,21'))
s=replace_p(s,'Late in the decade, acid house',paras('**Acid house — suggested replacement:**','9'))
s=s.replace('At its launch it was an IBA subsidiary','At its launch it was a subsidiary of the Independent Broadcasting Authority (IBA), the public regulator of commercial broadcasting,')
s=s.replace('supported through advertising arrangements with ITV.', 'supported through advertising arrangements with ITV.')
# Repair punctuation around the expanded apposition.
s=s.replace('broadcasting, supported', 'broadcasting, and was supported')
s=s.replace('<p>This structure brought commercial', '<p><i>The Tube</i>, a live pop programme running from 1982 to 1987, gives the model a concrete example: performers and a less conventional presentation could find a place on a new channel serving audiences differently from established schedules.<sup>12</sup></p><p>This structure brought commercial')
s=replace_p(s,'The Broadcasting Act 1990 changed',paras('Suggested replacement for that paragraph:','11'))
s=s.replace('for public-service broadcasters to obtain at least a quarter of their non-news programmes from independent producers.', 'for substantial independent production, normally a quarter of qualifying programme time. The quota concerned defined qualifying programmes, not literally every minute of broadcasting.')
s=replace_p(s,'The Festival of Light in 1971',paras('Replace it with two or three short paragraphs along these lines:','3,18,22–23'))
s=s.replace('The textbook\'s discussion of Alf Garnett', 'An earlier example illustrates a problem that continued: the textbook’s discussion of Alf Garnett')
s=s.replace('without requiring an invented audience total.', 'through its combination of sporting and artistic appeal.')
new='''<p>The AIDS crisis made the limits of acceptance visible in the 1980s. <b>HIV</b>, the human immunodeficiency virus, damages the immune system, which defends the body against illness. <b>AIDS</b> describes serious illnesses associated with advanced damage from HIV; having HIV did not mean someone already had AIDS. The virus could pass through sexual contact or infected blood, including shared injecting equipment. It was not spread by ordinary contact such as shaking hands or sharing crockery. Fear could nevertheless become hostility towards people believed to be infected. Some coverage blamed gay men, turning a health issue into moral condemnation.<sup>24–25</sup></p>
<p>The government's <b>1986–87 public-information campaign</b> used advertising and a national household leaflet. In early 1987 the television advertisement <i>Monolith</i> showed a headstone with AIDS carved into it and warned, “Don't Die of Ignorance”. It aimed to make people take the danger seriously and seek information about prevention. The state was using television's reach to encourage behaviour change, while severe imagery connected information with fear. The campaign's existence does not prove that prejudice disappeared.<sup>26</sup></p>
<p>At the same time, <b>Section 28 of the Local Government Act 1988</b> restricted councils in England, Wales and Scotland. It prohibited their intentional promotion of homosexuality, including publications for that purpose, and their promotion of teaching its acceptability as what the Act called a “pretended family relationship” in maintained schools. This restricted council activity; it was not a new criminal ban on being gay or a blanket prohibition on every classroom discussion. The Act explicitly protected work to treat or prevent disease, so its scope did not simply outlaw AIDS education.<sup>27</sup></p>
<p>Supporters defended the measure as preventing councils from promoting homosexuality. Opponents argued in 1988 that uncertainty would encourage avoidance of legitimate information, arts and support, and make discrimination more acceptable. Government guidance said objective classroom discussion and counselling were not prohibited. Legal wording, people's understanding of it and its wider social message were therefore different. By 1990 greater visibility coexisted with public-health education, stigma and new restrictions; change had not moved steadily towards acceptance.<sup>25</sup></p>'''
s=replace_p(s,'The late-1980s controversies over sexuality',new)
notes='''<li>Herbert Art Gallery and Museum, <a href="https://culturespacecoventry.com/two-tone">2 Tone digital exhibition</a>, 1979 label, ska/punk, mixed bands and <i>Ghost Town</i> in 1981.</li>
<li>Concern, <a href="https://www.concern.net/news/ethiopia-timeline-history">Ethiopia response chronology</a>, Band Aid record, alongside BBC chronology in note 4.</li>
<li>Commons Library, <a href="https://researchbriefings.files.parliament.uk/documents/SN04597/SN04597.pdf">SN04597</a>, pp. 18–19, <i>Gay News</i> prosecution and conviction.</li>
<li>BBFC, <a href="https://www.bbfc.co.uk/release/monty-pythons-life-of-brian-q29sbgvjdglvbjpwwc0yotc5odc">Life of Brian record</a>; BFI <a href="https://bfidatadigipres.github.io/big%20screen%20classics/2024/12/11/life-of-brian/">programme notes</a>, controversy and local exhibition decisions. No ambiguous local-authority count is used.</li>
<li><a href="https://www.nhs.uk/conditions/hiv-and-aids/">NHS HIV/AIDS explanation</a>, basic terminology and transmission only; Science Museum <a href="https://collection.sciencemuseumgroup.org.uk/objects/co148292/government-aids-awareness-leaflet-leaflets">historical government leaflet</a>. Modern treatment is not imported into the 1980s account.</li>
<li>Clayton p. 168, retrospective account of hostile coverage; Commons Library <a href="https://researchbriefings.files.parliament.uk/documents/RP00-47/RP00-47.pdf">RP00/47</a>, pp. 10–13, reproducing 1988 debate and government guidance. Opponents' anticipated effects are identified as their arguments.</li>
<li>IPA, <a href="https://ipa.co.uk/knowledge/case-studies/dhsscoi-aids-public-education-1986-88">public campaign synopsis</a>; Science Museum leaflet record; BFI <a href="https://player.bfi.org.uk/free/film/watch-aids-monolith-1987-online">Monolith archive record</a>, 1987. Records were read; no full film playback or paid case-study access is claimed.</li>
<li><a href="https://www.legislation.gov.uk/ukpga/1988/9/pdfs/ukpga_19880009_en.pdf">Local Government Act 1988, original text</a>, s. 28 (printed p. 27/PDF p. 33) and territorial scope. This is historical scope, not current legal advice.</li>'''
s=s.replace('</ol><p>This is original teaching',notes+'</ol><p>This is original teaching')
p.write_text(s,encoding='utf-8')
p=w/'codex-companions/ch16-body.html';s=p.read_text(encoding='utf-8')
s=s.replace('What changed internationally in 1964?','What changed internationally in 1964? What did the Swinging Sixties image mean, and how did fashion display a chosen identity?')
s=s.replace('Contrast that with anti-racist campaigning, Live Aid and the late-1980s acid-house scene.', 'Explain 2 Tone and the Specials’ <i>Ghost Town</i> (1981). Distinguish Band Aid’s 1984 record from the 1985 Live Aid concerts. Contrast these with anti-racist campaigning and acid house.')
s=s.replace('What belongs to the 1990 Act and what happened later?', 'What did the 1990 Act propose for ITV licensing and independent production, and what happened in 1991 and 1993?')
s=s.replace('What did Whitehouse want, and how did she campaign?', 'What did Whitehouse want, and how did she campaign? Explain the aim, method and result of one campaign, including why the <i>Gay News</i> conviction was more than an expression of disagreement.')
s=s.replace('</ol><h2>The misunderstandings', '<li><b>Late-1980s tensions.</b> Distinguish HIV from AIDS and explain the public-information campaign. Whose activity did Section 28 restrict, and why did its disease-prevention exception matter?</li></ol><h2>The misunderstandings',1)
old='<li><b><i>Up the Junction</i>, 1965, and <i>Cathy Come Home</i>, 1966.</b> Social drama made abortion, poverty and homelessness public concerns through particular people\'s stories. The mechanism was visibility and empathy, not proof that all viewers adopted the same policy view.</li>'
new='<li><b><i>Up the Junction</i>, 1965.</b> Its portrayal of working-class women’s lives and abortion brought a sensitive experience into domestic viewing. It supports influence through visibility, not proof that every viewer backed legal reform.</li><li><b><i>Cathy Come Home</i>, 1966.</b> Homelessness became vivid through a family’s experience. The programme widened recognition of a social problem, without being the sole cause of later campaigning or policy.</li>'
assert old in s;s=s.replace(old,new)
old='<li><b><i>Yes Minister</i>, 1980, and <i>Spitting Image</i>, 1984.</b> Bureaucratic satire and personal caricature made authority a subject of ordinary entertainment. They show scope for questioning and ridicule, though they do not measure the size of any change in trust.</li>'
new='<li><b><i>Yes Minister</i>, 1980.</b> Humour about ministers and civil servants exposed the gap between formal authority and practical control, encouraging scrutiny of how government worked.</li><li><b><i>Spitting Image</i>, 1984.</b> Personal caricature made public figures less distant and dignified. This establishes space for ridicule, not the size of a measured change in public trust.</li>'
assert old in s;s=s.replace(old,new)
anchor='<p><b>Evaluation.</b> Broadcasters selected'
addition='''<h3>Selectable evidence for the middle and later period</h3><p>Choose examples that cover the question's range; do not cram this whole menu into one paragraph.</p><ul class="evidence-chain"><li><b><i>The World at War</i>, 1973–74.</b> ITV brought substantial documentary history into domestic viewing. Commercial television widened access to the past as well as supplying light entertainment; viewers did not necessarily draw one identical lesson.</li><li><b>Live Aid, 1985.</b> Television carried concerts far beyond their venues and helped turn entertainment into shared fundraising. Musicians, organisers and donors supplied initiative and resources, making this evidence of both television's reach and interacting causes.</li></ul>'''
s=s.replace(anchor,addition+anchor)
s=s.replace('The dated archive evidence demonstrates a subculture\'s activity; it does not establish that the whole youth population participated.', 'Dancing and shared venues helped create a participatory identity, while flyers and promoters connected audiences. This developed through routes beyond television; it was not the taste of the entire generation.')
s=s.replace('<p><b>Evaluation.</b> These examples qualify television', '<p><b>Alternative music evidence.</b> The 2 Tone label from 1979 and the Specials’ <i>Ghost Town</i> (1981) connect musical mixture, racial cooperation and frustrated economic prospects. They can replace another music example if they better serve the argument; a mixed band did not automatically create a tolerant audience.</p><p><b>Evaluation.</b> These examples qualify television')
s=s.replace('<p><b>Evaluation.</b> These measures often reacted', '<p><b>Further late-period evidence.</b> Section 28 in 1988 restricted specified council activity while preserving disease-prevention work. Public-health education and a restrictive social policy could coexist, qualifying any account in which television alone determined cultural freedom.</p><p><b>Evaluation.</b> These measures often reacted')
p.write_text(s,encoding='utf-8')
print('Integrated chapter16 teaching and companion repairs')

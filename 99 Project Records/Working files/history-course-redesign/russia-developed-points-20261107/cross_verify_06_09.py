"""Independent bounded retention review; does not execute authoring maps or edit HTML."""
from pathlib import Path
from bs4 import BeautifulSoup
import json,re
from format_helpers import WORK, STAGED, load, plain

def normal(text):
    return re.sub(r'\s+',' ',text).strip()

reports=[]
names=sorted(p.name for p in STAGED.glob('*.html') if p.name[:2] in ('06','07','08','09'))
assert len(names)==8
for name in names:
    original=load(name)
    staged=BeautifulSoup((STAGED/name).read_text(encoding='utf-8'),'html.parser')
    clean=BeautifulSoup(str(staged),'html.parser')
    for lead in clean.select('[data-format-lead]'): lead.decompose()
    before_p=[normal(p.get_text(' ',strip=True)) for p in original.find_all('p')]
    after_p=[normal(p.get_text(' ',strip=True)) for p in clean.find_all('p')]
    assert before_p==after_p,(name,'paragraph text/order')
    assert plain(original)==plain(clean),(name,'all text')
    assert [a.get('href') for a in original.find_all('a')]==[a.get('href') for a in staged.find_all('a')],(name,'links')
    for tag in ['aside','table','sup']:
        assert [normal(x.get_text(' ',strip=True)) for x in original.find_all(tag)]==[normal(x.get_text(' ',strip=True)) for x in staged.find_all(tag)],(name,tag)
    assert [(h.name,normal(h.get_text(' ',strip=True))) for h in original.find_all(['h1','h2','h3','h4'])]==[(h.name,normal(h.get_text(' ',strip=True))) for h in staged.find_all(['h1','h2','h3','h4'])],(name,'headings')
    models=[]
    for heading in staged.find_all(['h2','h3']):
        if heading.get_text(' ',strip=True) in ['Model introduction','Weighted conclusion']:
            model=heading.find_next_sibling()
            assert model and model.name=='p' and not model.find_parent('li'),(name,'model prose')
            models.append(heading.get_text(' ',strip=True))
    reports.append({'file':name,'paragraphs_retained_in_order':len(before_p),'all_text_retained':True,'all_links_retained':True,'headings_retained':True,'glosses_tables_and_footnote_markers_retained':True,'complete_models_kept_as_prose':models,'new_bullet_groups':len(staged.select('ul.russia-points')),'all_developed_lists':len(staged.select('.teaching-points'))})
(WORK/'06-09-independent-retention-verification.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(reports,ensure_ascii=False,indent=2))

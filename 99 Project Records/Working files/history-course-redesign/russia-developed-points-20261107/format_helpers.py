from pathlib import Path
from bs4 import BeautifulSoup,Tag,NavigableString
import re,json
ROOT=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK=ROOT/'99 Project Records/Working files/history-course-redesign/russia-developed-points-20261107'
BEFORE=ROOT/'99 Project Records/Working files/history-course-redesign/previous-releases/russia-before-developed-points-20261107/course'
STAGED=WORK/'staged'

def load(name):return BeautifulSoup((BEFORE/name).read_text(encoding='utf-8'),'html.parser')
def plain(soup,remove_leads=False):
    soup=BeautifulSoup(str(soup),'html.parser')
    for x in soup.select('style,script'):x.decompose()
    if remove_leads:
        for x in soup.select('[data-format-lead]'):x.decompose()
    return re.sub(r'\s+',' ',soup.get_text(' ',strip=True)).strip()
def dump(name,path=None):
    soup=load(name);lines=[]
    for i,p in enumerate(soup.find_all('p')):
        heading=p.find_previous(['h1','h2','h3'])
        lines.append(f'P{i:03d} [{heading.get_text(" ",strip=True) if heading else ""}]\n{p.get_text(" ",strip=True)}')
    result='\n\n'.join(lines)
    if path:Path(path).write_text(result,encoding='utf-8')
    return result

def format_file(name,groups=(),notes='',existing_lists=()):
    """groups: [{'items': [{'p':[indices], 'lead':'short label'}, ...]}].
    Each group must be consecutive sibling paragraphs; preserve their order.
    Paragraph indices refer to the original soup.find_all('p').
    Existing lists can be selected by CSS for clearer developed-point spacing.
    """
    soup=load(name);before=plain(soup);paragraphs=soup.find_all('p');used=set()
    for group in groups:
        selected=[paragraphs[i] for item in group['items'] for i in item['p']]
        ids=[i for item in group['items'] for i in item['p']]
        assert len(ids)==len(set(ids)) and not used.intersection(ids),(name,ids)
        used.update(ids)
        assert ids==sorted(ids),(name,ids)
        parent=selected[0].parent
        assert all(p.parent is parent for p in selected),(name,ids,'different parents')
        siblings=[n for n in selected[0].next_siblings if isinstance(n,Tag)]
        assert siblings[:len(selected)-1]==selected[1:],(name,ids,'not contiguous')
        ul=soup.new_tag('ul',attrs={'class':'teaching-points russia-points'})
        selected[0].insert_before(ul)
        for item in group['items']:
            li=soup.new_tag('li')
            texts=[paragraphs[i] for i in item['p']]
            if sum(len(p.get_text().split()) for p in texts)>145:li['class']='long-point'
            if item.get('lead'):
                label=soup.new_tag('strong',attrs={'class':'point-lead','data-format-lead':'true'})
                label.string=item['lead'].rstrip('. ')+'. '
                texts[0].insert(0,label)
            for p in texts:li.append(p.extract())
            ul.append(li)
    for selector in existing_lists:
        for ul in soup.select(selector):
            classes=ul.get('class',[])
            if 'teaching-points' not in classes:ul['class']=classes+['teaching-points']
            for li in ul.find_all('li',recursive=False):
                if len(li.get_text().split())>145:li['class']=list(set(li.get('class',[])+['long-point']))
    for sheet in soup.select('link[rel="stylesheet"]'):sheet['href']='assets/history.css'
    assert plain(soup,True)==before, f'Text retention failed: {name}'
    (STAGED/name).write_text(str(soup),encoding='utf-8')
    report={'file':name,'converted_paragraphs':sorted(used),'new_bullet_groups':len(groups),'new_bullets':sum(len(g['items']) for g in groups),'existing_list_selectors':list(existing_lists),'all_original_text_retained':True,'editorial_reason':notes}
    (WORK/'decisions').mkdir(exist_ok=True)
    (WORK/'decisions'/name.replace('.html','.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    return report

if __name__=='__main__':
    import sys
    print(dump(sys.argv[1]))

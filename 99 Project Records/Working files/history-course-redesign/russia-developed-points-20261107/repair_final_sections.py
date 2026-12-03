from pathlib import Path
from bs4 import BeautifulSoup
from format_helpers import STAGED,WORK,plain,load
import json
repairs=json.loads((WORK/'layout-repairs.json').read_text(encoding='utf-8'))
def apply(name,fn,reason):
    p=STAGED/name;s=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser');before=plain(s)
    fn(s)
    assert plain(s)==before and plain(s,True)==plain(load(name)),name
    p.write_text(str(s),encoding='utf-8');repairs.append({'file':name,'repair':reason})
def final_task(s):
    sec=s.select('section.part')[-1]
    sec['class']=list(dict.fromkeys(sec.get('class',[])+['wide','final-practice']))
    sec['style']='break-inside:avoid;padding-top:2mm'
    sec.find('h2')['style']='margin-top:3mm'
apply('07 - Recall and reasoning.html',final_task,'Keep the short final independent comparison together in the standard wide layout, reducing only excessive heading gaps.')
def eighth(s):
    final_task(s)
    p=next(p for p in s.find_all('p') if p.get_text().endswith('supervision rather than campaigns.'))
    p['style']='break-inside:avoid'
apply('08 - Recall and reasoning.html',eighth,'Fit the final task with unchanged body type and keep the short Brezhnev explanation together.')
def fourth(s):
    p=next(p for p in s.find_all('p') if 'A secure answer keeps three things apart' in p.get_text())
    p['style']='break-after:avoid'
apply('04 - Recall and reasoning.html',fourth,'Keep the closing synthesis with its source-method box instead of isolating the box.')
def fifth(s):
    s.select_one('.endnotes')['style']='break-inside:avoid'
apply('05 - War Communism and the NEP 1917-28.html',fifth,'Keep the complete short sources section and heading together instead of starting the last page mid-note.')
(WORK/'layout-repairs.json').write_text(json.dumps(repairs,indent=2),encoding='utf-8')

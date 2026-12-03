from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor,as_completed
from pypdf import PdfReader
import json,re,hashlib,collections,time

ROOT=Path(__file__).resolve().parent.parent
WORK=ROOT/'work/archive-audit'
WORK.mkdir(parents=True,exist_ok=True)
UNITS={'1D':'Unit 1 Britain','2C':'Unit 2 Russia','3D':'Unit 3 USA','4C':'Unit 4 Superpowers'}
def get(url):
    return urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()
page=get('https://qualifications.pearson.com/en/qualifications/edexcel-international-advanced-levels/history-2015.coursematerials.html').decode()
def config(name):
    tag=re.search(r'<input[^>]+class="'+name+r'"[^>]*>',page).group()
    return re.search(r'value="([^"]+)"',tag).group(1)
appid,key,index=[config(x) for x in ['algoliaAppId','algoliaAPIKey','algoliaIndexName']]
body=json.dumps({'query':'history','filters':'type:"dam:Asset" AND category:"Pearson-UK:Qualification-Family/International-Advanced-Level"','hitsPerPage':1000,'attributesToRetrieve':['title','url','category','secure','modifiedUrl']}).encode()
req=Request(f'https://{appid}-dsn.algolia.net/1/indexes/{index}/query',data=body,headers={'Content-Type':'application/json','X-Algolia-Application-Id':appid,'X-Algolia-API-Key':key})
data=json.loads(urlopen(req,timeout=60).read())
assert data['nbPages']==1,'Pagination needed'
(WORK/'pearson-public-index.json').write_text(json.dumps(data,indent=2),encoding='utf8')
selected=[]
for hit in data['hits']:
    url=hit['url'];title=hit['title'].strip();cats=hit.get('category',[])
    code=next((u for u in UNITS if any(c.lower().endswith('/unit-'+u.lower()) for c in cats)),None)
    if not code:
        normal=url.lower().replace('_','-')
        code=next((u for u in UNITS if f'whi0{u[0]}-1{u[1].lower()}' in normal),None)
    if not code:continue
    session=re.search(r'(January|June|October)\s+(20\d\d)',title,re.I)
    if not session:continue
    session=session.group().title()
    kind=('Provisional mark scheme' if 'provisional' in title.lower() else 'Mark scheme' if 'mark scheme' in title.lower() else 'Examiner report' if 'examiner report' in title.lower() else 'Source booklet' if 'source' in title.lower() else 'Question paper' if 'question' in title.lower() else None)
    if not kind:continue
    full='https://qualifications.pearson.com'+quote(url,safe='/%:')
    selected.append({'unit':code,'session':session,'kind':kind,'title':title,'url':full,'file':f'03 Past Papers/{UNITS[code]}/{session}/{kind}.pdf','status':'restricted' if '/secure/' in url.lower() else 'pending'})
print('INDEX',data['nbHits'],'SELECTED',len(selected),'COUNTS',dict(collections.Counter(x['status'] for x in selected)),flush=True)
for unit in UNITS:
    ss=collections.defaultdict(list)
    for x in selected:
        if x['unit']==unit:ss[x['session']].append(x['kind'])
    print(unit,dict(ss),flush=True)
(WORK/'archive-selection.json').write_text(json.dumps(selected,indent=2),encoding='utf8')

def download(item):
    if item['status']=='restricted':return item
    path=ROOT/item['file'];path.parent.mkdir(parents=True,exist_ok=True)
    try:
        if path.exists():raw=path.read_bytes()
        else:
            raw=get(item['url'])
            if not raw.startswith(b'%PDF'):raise ValueError('Response is not a PDF')
            path.write_bytes(raw)
        pdf=PdfReader(path)
        texts=[p.extract_text() or '' for p in pdf.pages]
        item.update(status='downloaded',pages=len(pdf.pages),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),accessed='2026-11-01')
        if len(pdf.pages)<=2 and any(s in '\n'.join(texts).lower() for s in ['insufficient','not enough','not published','no report']):item['report_note']='Unavailability notice; not substantive feedback'
        textpath=WORK/'text'/item['unit']/item['session']/(item['kind']+'.txt');textpath.parent.mkdir(parents=True,exist_ok=True)
        textpath.write_text('\n'.join(f'\n--- PDF PAGE {n+1} ---\n'+t for n,t in enumerate(texts)),encoding='utf8')
    except Exception as e:item.update(status='failed',error=type(e).__name__+': '+str(e))
    return item

results=[]
with ThreadPoolExecutor(max_workers=6) as pool:
    for n,f in enumerate(as_completed([pool.submit(download,x) for x in selected]),1):
        item=f.result();results.append(item)
        if item['status']=='failed' or n%25==0:print('PROGRESS',n,len(selected),item['status'],item['unit'],item['session'],item['kind'],flush=True)
results.sort(key=lambda x:(x['unit'],int(x['session'].split()[1]),{'January':1,'June':6,'October':10}[x['session'].split()[0]],x['kind']))
(ROOT/'03 Past Papers/Archive manifest.json').write_text(json.dumps(results,indent=2),encoding='utf8')
print('FINAL',dict(collections.Counter(x['status'] for x in results)),flush=True)

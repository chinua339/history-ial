from pathlib import Path
import hashlib, json, re
from urllib.parse import urlsplit, unquote
from html.parser import HTMLParser
class Node:
 def __init__(self,tag,attrs):self.name=tag;self.attrs=dict(attrs);self.text=''
 def has_attr(self,a):return a in self.attrs
 def __getitem__(self,a):return self.attrs[a]
 def get_text(self):return self.text
class BeautifulSoup(HTMLParser):
 def __init__(self,text,parser):
  super().__init__(convert_charrefs=True);self.nodes=[];self.stack=[];self.feed(text)
 def handle_starttag(self,tag,attrs):
  n=Node(tag,attrs);self.nodes.append(n)
  if tag not in ('meta','link','img','br','input','hr','source'):self.stack.append(n)
 def handle_endtag(self,tag):
  for i in range(len(self.stack)-1,-1,-1):
   if self.stack[i].name==tag:self.stack=self.stack[:i];break
 def handle_data(self,data):
  for n in self.stack:n.text+=data
 def find_all(self,x):return self.nodes
 def find(self,tag=None,attrs=None,**kw):
  criteria={**(attrs or {}),**kw}
  return next((n for n in self.nodes if (tag is None or n.name==tag) and all(n.attrs.get(k)==v for k,v in criteria.items())),None)
from pypdf import PdfReader
root=Path.cwd()
work=root/'work/history-course-redesign'
pub=root/'04 Revision Booklets/Britain/Rebuilt teaching course'
manifest=json.loads((work/'course_manifest.json').read_text(encoding='utf-8-sig'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
issues=[]; links=[]; externals=[]; checks=[]; css=set()
htmls=[pub/'Britain - Course home.html']+[pub/c[k] for c in manifest['chapters'] for k in ('html','companion')]
for f in htmls:
 s=BeautifulSoup(f.read_text(encoding='utf-8-sig'),'html.parser')
 for tag in s.find_all(True):
  for a in ('href','src'):
   if not tag.has_attr(a):continue
   u=tag[a]; split=urlsplit(u)
   if split.scheme or split.netloc:
    externals.append((f.name,u));continue
   p=(f.parent/unquote(split.path)).resolve() if split.path else f
   ok=p.exists()
   if ok and split.fragment and p.suffix.lower() in ('.html','.htm'):
    target=BeautifulSoup(p.read_text(encoding='utf-8-sig'),'html.parser')
    ok=bool(target.find(id=unquote(split.fragment)) or target.find(attrs={'name':unquote(split.fragment)}))
   links.append((f.name,u,ok))
   if not ok:issues.append(f'Unresolved local reference: {f.name} -> {u}')
   if p.suffix=='.css':css.add(p)
for f in css:
 for u in re.findall(r'url\([\s\"\']*([^\)\"\']+)',f.read_text(encoding='utf-8-sig')):
  if urlsplit(u).scheme:continue
  p=(f.parent/unquote(u)).resolve();ok=p.exists();links.append((str(f.relative_to(pub)),u,ok))
  if not ok:issues.append(f'Unresolved CSS asset {f.name} -> {u}')
counts={'reading':0,'companion':0}
for c in manifest['chapters']:
 if c['status']!='reviewed':issues.append(f"Chapter {c['number']}: status not reviewed")
 if c['companion_method']!='Complete essay-plan walkthrough v1.2.0':issues.append(f"Chapter {c['number']}: old companion method")
 for kind,key,countkey in [('reading','html','pages'),('companion','companion','companion_pages')]:
  h=pub/c[key];pdf=h.with_suffix('.pdf');build=h.with_suffix('.build.json')
  data=json.loads(build.read_text(encoding='utf-8-sig'))
  pages=len(PdfReader(str(pdf)).pages);counts[kind]+=pages
  if pages!=c[countkey] or pages!=data['pages']:issues.append(f'{pdf.name}: page-count metadata mismatch')
  digest=sha(pdf)
  if digest!=data['output_sha256'].lower():issues.append(f'{pdf.name}: build PDF hash mismatch')
  source=Path(data['source'])
  if not source.exists() or sha(source)!=data['source_sha256'].lower():issues.append(f'{pdf.name}: build-source hash mismatch')
  n=f"{c['number']:02d}"
  staged=work/('companion-revisions' if kind=='companion' and c['number']<=9 else 'release-candidates')/n/pdf.name
  if staged.exists():
   match=sha(staged)==digest
   if not match:issues.append(f'{pdf.name}: staged PDF differs')
   candidate=str(staged.relative_to(root))
  elif c['number']==1 and kind=='reading':
   candidate='Built in published location; verified against recorded build SHA-256';match=True
  else:candidate='MISSING staged copy';match=False;issues.append(f'{pdf.name}: missing staged copy')
  # Publication can add navigation; build HTML and publication body should still be traceable.
  checks.append({'chapter':n,'kind':kind,'file':pdf.name,'pages':pages,'sha256':digest,'build_hash_match':digest==data['output_sha256'].lower(),'staged_match':match,'candidate':candidate,'source_html':str(source),'published_html_matches_build_source':sha(h)==data['source_sha256'].lower()})
home=BeautifulSoup(htmls[0].read_text(encoding='utf-8-sig'),'html.parser')
for c in manifest['chapters']:
 a=home.find('a',href=c['pdf'])
 if a is None or not re.search(rf"\b{c['pages']} pages\b",a.get_text()):issues.append(f"Home page count/link mismatch chapter {c['number']}")
result={'html_files':len(htmls),'local_references':len(links),'external_references':len(externals),'counts':counts,'issues':issues,'pdf_checks':checks,'local_checks':links,'external_links':externals}
(work/'BRITAIN-FINAL-NAVIGATION-VERSION-CHECK.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'html_files':len(htmls),'local_references':len(links),'external_references':len(externals),'counts':counts,'issues':issues,'pdf_count':len(checks),'published_html_differences':[x['file'] for x in checks if not x['published_html_matches_build_source']]},indent=2))

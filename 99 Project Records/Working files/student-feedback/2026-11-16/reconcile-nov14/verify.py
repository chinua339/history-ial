from PIL import Image,ImageDraw
from pathlib import Path
from pypdf import PdfReader
w=Path(__file__).parent;r=w.parents[4]; fs=sorted(w.glob('page-*.jpg'));out=Image.new('RGB',(1250,1900),'#ddd');draw=ImageDraw.Draw(out)
for i,f in enumerate(fs):
 im=Image.open(f);out.paste(im,((i%5)*250,(i//5)*380));draw.text(((i%5)*250,(i//5)*380+355),str(i+1),fill='black')
out.save(w/'all-pages.jpg')
d=PdfReader(r/'05 Shared Guides and Study Log/03 Study Session Log/History Study Session Log.pdf')
for i,p in enumerate(d.pages):
 if 'Retrospectively reported' in p.extract_text(): print('New entry page',i+1)
assert '20 minutes independent study' in ''.join(p.extract_text() for p in d.pages)
print('Verified PDF contains new duration; pages',len(fs))

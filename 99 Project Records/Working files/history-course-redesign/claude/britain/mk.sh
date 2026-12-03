# usage: ./mk.sh NN slug "Short title"   (canonical renderer v1.1)
set -e
python3 render_history.py ch$1-$2.html ch$1.pdf --left "Britain 1964–90 · A teaching course" --right "Chapter $((10#$1)) · $3" --title "Britain 1964–90: Chapter $((10#$1)) $3" | tail -2
rm -rf p$1 && mkdir p$1 && pdftoppm -r 40 -png ch$1.pdf p$1/p
python3 -c "
from PIL import Image; import glob
fs=sorted(glob.glob('p$1/*.png')); ims=[Image.open(f) for f in fs]; w,h=ims[0].size
cols=6; rows=(len(ims)+cols-1)//cols
M=Image.new('RGB',(w*cols,h*rows),'white')
for i,im in enumerate(ims): M.paste(im,((i%cols)*w,(i//cols)*h))
M.save('p$1/m.png'); print(len(ims),'pages')"

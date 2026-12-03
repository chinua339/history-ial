cd $1 && rm -rf png m*.png && mkdir png && pdftoppm -r 45 -png $1.pdf png/p && python3 -c "
from PIL import Image; import glob
fs=sorted(glob.glob('png/*.png'))
for k in range(0,len(fs),8):
    ims=[Image.open(f) for f in fs[k:k+8]]
    w,h=ims[0].size; M=Image.new('RGB',(w*4,h*2),'white')
    for i,im in enumerate(ims): M.paste(im,((i%4)*w,(i//4)*h))
    M.save(f'm{k//8}.png')
" && rm -rf png && ls m*.png

import sys
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
def cut(src,dst,seeds):
    im=Image.open(src).convert('RGB');k=im.width/921;y0=round(541*k)+2;y1=round(1459*k)-3
    im=im.crop((0,y0,im.width,y1));W,H=im.size;a=np.asarray(im).astype(float);mn=a.min(2)
    m=Image.fromarray(np.where(mn>232,255,0).astype('uint8')).copy()
    for x,y in seeds(W,H):
        if m.getpixel((x,y))==255:ImageDraw.floodfill(m,(x,y),128)
    bg=np.asarray(m)==128
    near=np.asarray(Image.fromarray((bg*255).astype('uint8')).filter(ImageFilter.MaxFilter(7)))>0
    al=np.where(near,np.clip((246-mn)/150,0,1),1.0)
    c=np.where(al[...,None]>.02,(a-255*(1-al[...,None]))/np.maximum(al[...,None],.02),0).clip(0,255)
    Image.fromarray(np.dstack([c,al*255]).astype('uint8'),'RGBA').save(dst);print(dst,W,H,round(float(al.mean()),2))
f=lambda W,H:[(3,3),(W-4,3),(3,H-4),(W-4,H-4),(int(W*.29),H-8),(int(W*.71),H-8)]
g=lambda W,H:[(3,3),(W-4,3),(W//2,3)]
cut(sys.argv[1],'ph/blau.png',f);cut(sys.argv[2],'ph/schwarz.png',f);cut(sys.argv[3],'ph/nah.png',g)
b=Image.new('RGB',(3960,1320),(230,60,40))
for i,n in enumerate(['blau','schwarz','nah']):
    p=Image.open(f'ph/{n}.png');b.paste(p,(i*1320,0),p)
b.resize((1500,500)).save('cut.jpg')

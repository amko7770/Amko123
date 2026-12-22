from PIL import Image,ImageDraw
import numpy as np
im=Image.open(__import__('sys').argv[1]).convert('RGB')
k=1320/921;y0=int(387*k)+3;y1=int(1612*k)-3
im=im.crop((0,y0,1320,y1));W,H=im.size
a=np.asarray(im).astype(float);mn=a.min(2)
m=Image.fromarray(np.where(mn>225,255,0).astype('uint8')).copy()
for p in [(2,2),(W//2,2),(W-3,2),(2,H-3),(W-3,H-3)]:
    if m.getpixel(p)==255:ImageDraw.floodfill(m,p,128)
bg=(np.asarray(m)==128)
from PIL import ImageFilter
near=np.asarray(Image.fromarray((bg*255).astype('uint8')).filter(ImageFilter.MaxFilter(7)))>0
al=np.where(bg,np.clip((246-mn)/170,0,1),1.0);al=np.where(near&~bg,np.clip((246-mn)/170,0.0,1),al);al[mn>246]=np.where(near[mn>246],0,al[mn>246])
c=np.where(al[...,None]>.02,(a-255*(1-al[...,None]))/np.maximum(al[...,None],.02),0).clip(0,255)
o=Image.fromarray(np.dstack([c,al*255]).astype('uint8'),'RGBA')
L=[(448,380),(430,700),(410,1000),(410,1100),(465,1118),(476,1140),(488,1165),(486,1185),(472,1213),(468,1260),(466,1300),(466,1330),(480,1400),(480,1620)]
P=[(x*k,y*k-y0) for x,y in L]
ml=Image.new('L',(W,H),0);ImageDraw.Draw(ml).polygon([(0,-20)]+P+[(0,H+20)],fill=255)
A=np.asarray(o)
for n,mk in (('l',np.asarray(ml)>0),('r',np.asarray(ml)==0)):
    b=A.copy();b[...,3]=np.where(mk,b[...,3],0);Image.fromarray(b,'RGBA').save(n+'.png')
t=Image.new('RGBA',(W*2,H),(40,90,200,255));l=Image.open('l.png');r=Image.open('r.png');t.alpha_composite(l,(0,0));t.alpha_composite(r,(W,0));t.convert('RGB').resize((W,H//2)).save('cut.jpg');print(W,H)

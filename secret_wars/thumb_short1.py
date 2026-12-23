"""Vertical thumbnail for Short 1: cracked Doom mask. Needs out/doom_face.png (source frame at 10.5 s)."""
import random,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
F=lambda s:ImageFont.truetype('fonts/anton.ttf',s)
W,H=1080,1920;GR=(58,255,125)
src=Image.open('out/doom_face.png').convert('RGB')
im=Image.new('RGB',(W,H),(2,8,5));src=src.resize((1300,1582),Image.LANCZOS);im.paste(src,(-20,0))
# green grade everywhere except the mask itself
L=np.asarray(im.convert('L')).astype(float)/255
g=np.stack([L**1.4*90,L**.8*290,L**1.2*150],-1)
m=Image.new('L',(W,H));ImageDraw.Draw(m).ellipse((180,330,690,1235),fill=255);m=np.asarray(m.filter(ImageFilter.GaussianBlur(45)))[...,None]/255
base=np.asarray(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.95)).enhance(1.18)).astype(float)
a=g*(1-m)+base*m
# fades: top edge, bottom for text
y=np.arange(H);f=np.clip(1-(y-1130)/330,0,1);a=a*f[:,None,None]+np.array([1,7,4])*(1-f)[:,None,None]
im=Image.fromarray(a.clip(0,255).astype(np.uint8))
# glowing crack through the mask
random.seed(4);cr=Image.new('L',(W,H));d=ImageDraw.Draw(cr)
def crack(p,q,w,depth=0):
    n=9 if depth==0 else 5;pts=[p]
    for i in range(1,n):
        t=i/n;j=26 if depth==0 else 13;pts.append((p[0]+(q[0]-p[0])*t+random.uniform(-j,j),p[1]+(q[1]-p[1])*t+random.uniform(-j/2,j/2)))
    pts.append(q)
    for i,(s,e) in enumerate(zip(pts,pts[1:])): d.line((s,e),fill=255,width=max(2,int(w*(1-.6*i/n))))
    if depth==0:
        for i in (2,3,5,6,7): x,yy=pts[i];k=1 if i%2 else -1;crack((x,yy),(x+k*random.uniform(60,115),yy+random.uniform(20,90)),6,1)
crack((535,400),(465,1150),18)
def add(im,l,c,k): return ImageChops.add(im,Image.merge('RGB',[l.point(lambda v,q=q:int(min(255,v*k)*q/255)) for q in c]))
for r,k in ((60,2.2),(22,1.6),(7,1.1)): im=add(im,cr.filter(ImageFilter.GaussianBlur(r)),(30,255,110),k)
im=add(im,cr.filter(ImageFilter.GaussianBlur(1)),(215,255,225),1)
def text(im,xy,s,size,col):
    sh=Image.new('L',im.size);ImageDraw.Draw(sh).text(xy,s,font=F(size),fill=255,anchor='mm',stroke_width=22)
    im.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).text(xy,s,font=F(size),fill=col,anchor='mm',stroke_width=9,stroke_fill=(0,0,0))
text(im,(540,1330),'DOOM BHI',225,(255,255,255));text(im,(540,1580),'HAAREGA?',250,GR)
im.save('thumbs/short1_thumb_new.jpg',quality=93)
o=Image.open('thumbs/short1_cover.jpg');s=Image.new('RGB',(1500,960),(20,20,20));s.paste(im.resize((540,960)),(0,0));s.paste(o.resize((540,960)),(560,0));s.paste(im.resize((180,320)),(1210,60));s.paste(o.resize((180,320)),(1210,420));s.save('out/s1cmp.jpg')

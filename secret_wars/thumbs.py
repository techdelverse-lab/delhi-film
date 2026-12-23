from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageOps
F=lambda s:ImageFont.truetype('fonts/anton.ttf',s)
GR=(58,255,125);YE=(255,222,40);WH=(255,255,255);RD=(235,30,40)
def shade(im,side,s=.85):
    w,h=im.size;g=Image.linear_gradient('L').rotate(-90).resize((w,h))
    if side=='b': g=Image.linear_gradient('L').resize((w,h))
    g=g.point(lambda v:int(max(0,(v-70)/185)*255*s));return Image.composite(Image.new('RGB',(w,h)),im,g)
def text(im,xy,s,size,col,anchor='la',ow=9,rot=0):
    l=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(l);f=F(size)
    b=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(b).text(xy,s,font=f,fill=(0,0,0,255),anchor=anchor,stroke_width=ow+12)
    im.paste(Image.new('RGB',im.size),(0,0),b.filter(ImageFilter.GaussianBlur(14)).getchannel('A'))
    d.text(xy,s,font=f,fill=col+(255,),anchor=anchor,stroke_width=ow,stroke_fill=(0,0,0,255));im.paste(l,(0,0),l);return im
def tag(im,x,y,s,size,bg,fg=(0,0,0)):
    d=ImageDraw.Draw(im);f=F(size);b=d.textbbox((0,0),s,font=f);d.rectangle((x,y,x+b[2]+44,y+b[3]+26),fill=bg);d.text((x+22,y+8),s,font=f,fill=fg)
def fit(p,box,cx=.5,cy=.5): return ImageOps.fit(Image.open(p).convert('RGB'),box,Image.LANCZOS,centering=(cx,cy))
def pop(im): return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.25)).enhance(1.12)
W,H=1280,720
a=ImageEnhance.Brightness(pop(fit('out/th_5.9.png',(W,H),.02,.5))).enhance(1.25);a=shade(a,'l',.8)
text(a,(48,70),'DOOM KI',150,WH);text(a,(48,245),'SABSE BADI',150,WH);text(a,(48,420),'GALTI?',210,GR);a.save('thumbs/thumb_a.jpg',quality=93)
b=pop(fit('assets/ai/planet.jpg',(W,H)));b=shade(b,'b',.95)
text(b,(640,560),'DOOM HAAREGA?',190,GR,'mm');tag(b,40,36,'SECRET WARS',62,WH);tag(b,1000,36,'7 CLUES',62,RD,WH);b.save('thumbs/thumb_b.jpg',quality=93)
c=pop(fit('assets/ai/runeking.jpg',(W,H),.6,.4));c=shade(c,'l',.8)
text(c,(44,300),'RUNE KING',150,WH);text(c,(44,470),'THOR?',200,YE);tag(c,48,40,'SECRET WARS THEORY',56,GR);c.save('thumbs/thumb_c.jpg',quality=93)
d=pop(fit('assets/ai/tyrant.jpg',(1080,1920),.58,.5));d=shade(d,'b',.95)
text(d,(540,1130),'DOOM KI SABSE',150,WH,'mm');text(d,(540,1330),'BADI KAMZORI',180,GR,'mm');d.save('thumbs/short1_cover.jpg',quality=92)
e=pop(fit('assets/ai/runeking.jpg',(1080,1920),.52,.5));e=shade(e,'b',.95)
text(e,(540,1130),'RUNE KING',210,WH,'mm');text(e,(540,1370),'THOR?',260,YE,'mm');e.save('thumbs/short2_cover.jpg',quality=92)
s=Image.new('RGB',(1920,900))
for i,q in enumerate((a,b,c)): s.paste(q.resize((640,360)),(i*640,0))
s.paste(d.resize((300,533)),(100,365));s.paste(e.resize((300,533)),(500,365));s.save('out/thsheet.jpg')

import json
from PIL import ImageFont
from plan import *
G='&H7DFF3A&';W='&HFFFFFF&'          # ASS colours are BGR: doom green, white
def tc(t): t=max(0,t);cs=round(t*100);return f'{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}'
def head(w,h): return f"""[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
ScaledBorderAndShadow: yes
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Montserrat Thin ExtraBold,56,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,4,2,5,0,0,0,1
Style: T,Anton,150,&H00FFFFFF,&H00FFFFFF,&H00000000,&HA0000000,0,0,0,0,100,100,1,0,1,3,5,4,0,0,0,1
Style: Box,Anton,54,&H00101010,&H00101010,&H007DFF3A,&H00000000,0,0,0,0,100,100,2,0,3,14,0,4,0,0,0,1
Style: Lab,Montserrat Thin ExtraBold,24,&H30FFFFFF,&H00FFFFFF,&H60000000,&H00000000,0,0,0,0,100,100,1,0,1,2,0,9,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def D(a,b,st,tx,l=5): return f'Dialogue: {l},{tc(a)},{tc(b)},{st},,0,0,0,,{tx}\n'
_f=ImageFont.truetype('fonts/montserrat.ttf',100)
def width(s,fs): return _f.getlength(s)*fs/100*.82   # libass sizes by ascent+descent, not em
PAUSE=json.load(open('pauses.json'))
def words(caps):
    """word timings: length-weighted inside each caption, re-anchored on real pauses in the voice"""
    o=[]
    for a,b,t in caps:
        ws=t.split();wt=[len(w)+1.6 for w in ws]
        for p0,p1 in PAUSE:                       # speech really starts/ends here
            if p0<=a<p1<b-.2: a=p1
            if a+.2<p0<b<=p1+.05: b=p0
        anch=[(0,a,a)]                            # (word index, previous end, start)
        est=[a+(b-a)*sum(wt[:i])/sum(wt) for i in range(len(ws))]
        for i in range(1,len(ws)):
            if ws[i-1][-1] in '.,?!':
                c=[p for p in PAUSE if p[1]-p[0]>=.14 and a<p[0]<b and abs((p[0]+p[1])/2-est[i])<.75 and p[0]>anch[-1][2]+.1]
                if c: p=min(c,key=lambda p:abs((p[0]+p[1])/2-est[i])-.8*(p[1]-p[0]));anch.append((i,p[0],p[1]))
        anch.append((len(ws),b,b))
        for (i,_,s),(j,e,_) in zip(anch,anch[1:]):
            tot=sum(wt[i:j]);x=s
            for k in range(i,j): o.append([x,x+(e-s)*wt[k]/tot,ws[k]]);x+=(e-s)*wt[k]/tot
    return o
def flash(t,al='30'): return D(t,t+.22,'T',r'{\an7\pos(0,0)\1c&HFFFFFF&\bord0\shad0\1a&H'+al+r'&\t(0,220,\1a&HFF&)\p1}m 0 0 l 1920 0 1920 1920 0 1920{\p0}',9)
def long_ass():
    e=head(1920,1080);caps=json.load(open('captions.json'))
    for a,b,t in caps:
        ws=words([[a,b,t]]);fs=min(74,int(74*1720/max(1,width(t,74))))
        for i,(x,y,_) in enumerate(ws):
            tx=' '.join((r'{\1c%s}%s{\1c%s}'%(G,w[2],W) if i==j else w[2]) for j,w in enumerate(ws))
            e+=D(a if i==0 else x,ws[i+1][0] if i<len(ws)-1 else b,'Cap',r'{\pos(960,985)\fs%d}%s'%(fs,tx))
    def title(a,tag,ti,sub,d=2.8):
        o=D(a,a+d,'T',r'{\an7\pos(0,0)\1c&H000000&\1a&H38&\bord0\shad0\blur60\fad(120,250)\p1}m -200 470 l 1500 470 1250 900 -200 900{\p0}',3)
        o+=D(a+.05,a+d,'Box',r'{\move(-600,545,110,545,0,220)\fad(0,200)}'+tag)
        o+=D(a+.12,a+d,'T',r'{\move(-1100,675,96,675,0,260)\fad(0,200)\fs170}'+ti)
        o+=D(a+.35,a+d,'Cap',r'{\an4\pos(100,810)\fs44\1c%s\fad(200,200)}'%G+sub)
        return o+flash(a)
    # hook + title card
    e+=D(.15,2.42,'T',r'{\an5\pos(960,170)\fs150\fscx160\fscy160\t(0,160,\fscx100\fscy100)\fad(0,150)}DOOM {\1c%s}JEET GAYA?'%G)
    e+=D(5.2,8.0,'T',r'{\an5\pos(960,570)\fs230\fscx130\fscy130\t(0,200,\fscx100\fscy100)\t(200,2800,\fscx106\fscy106)\fad(0,150)}SECRET WARS')
    e+=D(5.45,8.0,'Box',r'{\an5\pos(960,765)\fs64\fad(150,150)}7 CLUES JO DOOM KO HARA SAKTE HAIN')+flash(5.17)
    e+=D(22.05,24.05,'T',r'{\an5\pos(960,760)\fs190\fscx150\fscy150\t(0,160,\fscx100\fscy100)\fad(0,150)}BATTLEWORLD')+flash(22.0)
    for k,(a,tag,ti,sub,keep) in enumerate(CH):
        e+=title(a,tag,ti,sub)
        if keep:
            end=CH[k+1][0] if k+1<len(CH) else 383
            e+=D(a+3,end-.05,'Lab',r'{\an7\pos(48,40)\fs30\fad(300,150)}{\1c%s}'%G+tag+r'{\1c%s}  '%W+ti)
    e+=D(226.1,234.0,'Box',r'{\an5\pos(1500,110)\fs56\1c&HFFFFFF&\3c&H2020D0&\fad(150,150)}FAN THEORY  ·  CONFIRMED NAHI HAI')
    # vote
    e+=D(383.0,385.45,'T',r'{\an5\pos(960,170)\fs140\fad(100,100)}AB TUMHAARI {\1c%s}BAARI'%G)
    e+=D(387.0,392.2,'T',r'{\an5\pos(960,130)\fs120\fad(100,100)}TUM KISE {\1c%s}CHUNOGE?'%G)
    vt=[w for w in words([c for c in caps if 389<c[0]<394])]
    for i,(n,key) in enumerate([('THOR','Thor,'),('STEVE','Steve,'),('TONY','Tony'),('REED','Reed')]):
        t=[w[0] for w in vt if w[2]==key][0]
        e+=D(t,392.2,'Box',r'{\an5\pos(%d,770)\fs84\fscx140\fscy140\t(0,140,\fscx100\fscy100)}%d  %s'%(330+i*420,i+1,n))
    e+=D(392.75,396.4,'T',r'{\an5\pos(960,120)\fs110\fad(100,0)}COMMENT + {\1c%s}SUBSCRIBE'%G)
    for a,b,n,*_ in INS:
        e+=D(a,b,'Lab',r'{\pos(1880,40)}'+(STK.get(n) or 'AI IMAGE'))
    open('out/long.ass','w').write(e)
if __name__=='__main__': long_ass()

"""Two vertical shorts. python3 shorts.py 1|2"""
import sys,json,os,subprocess as sp,numpy as np
from plan import *
from ass import head,D,words,G,W,width
import render_long as R, audio as AU
# horizontal focus (0..1 of 1920) per source shot start
FOC={0.0:.72,1.58:.52,3.0:.42,3.29:.62,4.33:.6,8.0:.5,8.38:.55,9.54:.78,9.88:.78,11.17:.64,11.46:.64,13.08:.8,18.33:.5,24.08:.42,25.96:.55,28.04:.35,30.75:.45,32.75:.5,35.29:.5,38.17:.6,38.46:.62,39.29:.5,40.17:.78,42.08:.65,42.46:.5,44.79:.52,46.33:.5,49.83:.8,52.12:.5,54.46:.5,
173.25:.42,173.58:.52,174.33:.45,177.5:.5,181.38:.5,183.92:.42,185.0:.68,188.04:.62,188.96:.62,191.71:.25,192.0:.45,195.21:.4,195.58:.52,207.58:.55,208.79:.48,214.38:.5,217.12:.6,226.04:.45,228.96:.68,230.96:.48}
AIS={1:{5.17:'tyrant',15.12:'collide',22.0:'planet'},2:{175.25:'runeking',177.5:'ragnarok',180.62:'vesuvius',193.54:'runeking2',210.38:'tree'}}
VZ={'tyrant':((1.0,.56,.5),(1.15,.56,.45)),'collide':((1.0,.42,.5),(1.15,.55,.45)),'planet':((1.25,.35,.5),(1.0,.5,.5)),'runeking':((1.0,.5,.5),(1.18,.51,.4)),
'ragnarok':((1.15,.38,.4),(1.0,.45,.5)),'vesuvius':((1.05,.27,.5),(1.1,.27,.5)),'odin':((1.35,.55,.33),(1.5,.55,.33)),'runeking2':((1.6,.5,.3),(1.4,.5,.35)),'tree':((1.3,.5,.42),(1.0,.5,.5))}
CFG={1:dict(seg=[(0,1338)],name='short1_doom_kamzori',title=('DOOM KI SABSE','BADI KAMZORI')),
     2:dict(seg=[(4160,4733),(4983,5225),(5425,5621)],name='short2_rune_king_thor',title=('RUNE KING THOR','LAUTEGA?'))}
H0,PH=430,998    # picture band (source 790x730 -> 1080x998)
def main(k):
    c=CFG[k];seg=c['seg'];nm=c['name'];off=[];n=0
    for a,b in seg: off.append(n);n+=b-a
    m=lambda f:next((o+f-a for (a,b),o in zip(seg,off) if a<=f<b),None)
    cuts=sorted(set([fr(x) for x in list(FOC)+list(AIS[k])]+[a for a,_ in seg]))
    ends=json.load(open('shots.json'));parts=[]
    allc=sorted(set(cuts)|set(b for _,b in seg))
    for a,b in seg:
        cs=[a]+[x for x in allc if a<x<b]+[b]
        for x,y in zip(cs,cs[1:]): parts.append((x,y))
    fi=[];lst=[];lab=[];jobs=[]
    os.makedirs('out/s%d'%k,exist_ok=True)
    for i,(x,y) in enumerate(parts):
        fn=f'out/s{k}/p{i:02d}.mp4';lst.append(fn)
        ai=next((v for t,v in AIS[k].items() if fr(t)<=x and x-fr(t)<2),None)
        if ai:
            im=ai.replace('2','');R.insert(0,1080,1920,fn,(x/24,y/24,im)+VZ[ai]);lab.append((m(x),m(x)+y-x,R.STK.get(im) or 'AI IMAGE'))
        else:
            key=max([t for t in FOC if fr(t)<=x],default=min(FOC));cx=int(min(max(FOC[key]*1920-395,0),1130))//2*2
            g=(f"[0:v]split[a][b];[a]crop=410:730:{min(max(cx+190,0),1510)}:0,scale=270:480,gblur=sigma=16,scale=1080:1920,eq=brightness=-0.16:saturation=1.1[bg];"
               f"[b]crop=790:730:{cx}:0,scale=1080:{PH}:flags=lanczos,eq=contrast=1.05:saturation=1.08[f];[bg][f]overlay=0:{H0},format=yuv420p,setsar=1[v]")
            jobs.append(['ffmpeg','-v','error','-y','-threads','1','-ss',f'{max(0,x-.5)/24:.5f}','-i',R.SRC,'-filter_complex',g,'-map','[v]','-frames:v',str(y-x),'-r','24','-c:v','libx264','-preset','veryfast','-crf','14',fn])
    from concurrent.futures import ThreadPoolExecutor as T
    with T(3) as t: list(t.map(lambda j:sp.run(j,check=True),jobs))
    # ---------- text
    TT=n/24;e=head(1080,1920);t1,t2=c['title']
    fx=r'\fscx125\fscy125\t(0,180,\fscx100\fscy100)'
    e+=D(0,TT,'T',r'{\an5\pos(540,170)\fs132%s\4a&H60&}%s'%(fx,t1),6)
    e+=D(0,TT,'T',r'{\an5\pos(540,330)\fs178%s\1c%s\4a&H60&}%s'%(fx,G,t2),6)
    if k==2: e+=D((off[2])/24,TT,'Box',r'{\an5\pos(540,1350)\fs50\1c&HFFFFFF&\3c&H2020D0&\fad(150,0)}FAN THEORY · CONFIRMED NAHI')
    caps=json.load(open('captions.json'));ws=[]
    for a,b,w in words(caps):
        f=m(int(a*24+.5))
        if f is not None: ws.append([f/24,min(TT,f/24+b-a),w])
    gr=[];cur=[]
    for w in ws:
        if cur and (len(cur)>=3 or sum(len(q[2]) for q in cur)+len(w[2])>17 or cur[-1][2][-1] in '.?!,' or w[0]-cur[-1][1]>.3): gr.append(cur);cur=[]
        cur.append(w)
    gr.append(cur)
    for gi,q in enumerate(gr):
        txt=' '.join(w[2] for w in q);fs=min(104,int(104*980/max(1,width(txt.upper(),104))))
        for i,w in enumerate(q):
            en=q[i+1][0] if i+1<len(q) else min(w[1]+.12,gr[gi+1][0][0] if gi+1<len(gr) else TT)
            s=' '.join((r'{\1c%s}%s{\1c%s}'%(G,z[2].upper(),W) if j==i else z[2].upper()) for j,z in enumerate(q))
            e+=D(w[0],en,'Cap',r'{\pos(540,1505)\fs%d\bord7\shad3%s}%s'%(fs,r'\fscx90\fscy90\t(0,90,\fscx100\fscy100)' if i==0 else '',s))
    for a,b,l in lab: e+=D(a/24,b/24,'Lab',r'{\an5\pos(540,1425)\fs24}'+l)
    if k==2: e+=D(max(0,TT-2.6),TT,'Cap',r'{\pos(540,1610)\fs46\bord5\fad(150,0)\1c%s}FULL THEORY CHANNEL PAR'%G)
    else: e+=D(TT-1.4,TT,'Cap',r'{\pos(540,1610)\fs46\bord5\fad(150,0)\1c%s}COMMENT MEIN BATAO'%G)
    open(f'out/{nm}.ass','w').write(e)
    # ---------- audio: narration pieces with 15 ms edges, fresh score
    v=AU.voice();vv=[]
    for a,b in seg:
        q=v[a*2000:b*2000].copy();r=np.linspace(0,1,720);q[:720]*=r;q[-720:]*=r[::-1];vv.append(q)
    v=np.concatenate(vv);en=(lambda t:min(1,.6+.4*t/TT)) if k==1 else (lambda t:.95 if t<off[2]/24 else .5)
    ai0=[a/24 for a,_,_ in lab]
    AU.mix(v,AU.score(TT,en),AU.sfx(TT,[.05,ai0[0]]+[o/24 for o in off[1:]],ai0[1:]),f'out/{nm}.wav')
    open(f'out/s{k}/l.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in lst))
    sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'out/s{k}/l.txt','-i',f'out/{nm}.wav','-vf',f'setpts=N/24/TB,ass=out/{nm}.ass:fontsdir=fonts,format=yuv420p','-r','24','-c:v','libx264','-preset','medium','-crf','18','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',f'out/{nm}.mp4'],check=True)
main(int(sys.argv[1]))

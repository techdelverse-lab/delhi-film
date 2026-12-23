"""python3 render_long.py inserts | chunk K | join"""
import sys,subprocess as sp,os,glob
import numpy as np
from PIL import Image,ImageOps,ImageDraw
from plan import *
SRC=glob.glob(os.environ.get('SRC','/mnt/user-data/uploads/*/XSIFAR_Secret_Wars_Hinglish_Full.mp4'))[0]
def load(n):
    p=(A if os.path.exists(A+n+'.jpg') else S)+n+'.jpg';im=Image.open(p).convert('RGB')
    if n=='horsemen': im=ImageOps.colorize(ImageOps.invert(im.convert('L')),(2,10,6),(150,255,190),mid=(20,90,50))
    if n=='odin': im=ImageOps.colorize(ImageOps.autocontrast(im.convert('L'),2),(4,8,26),(205,225,255),mid=(60,90,150))
    if n=='colosseum': im=Image.fromarray((np.asarray(im)*np.array([.95,.75,.5])).astype(np.uint8))
    return im
def insert(k,W=1920,H=1080,out=None,spec=None):
    a,b,n,p,q=spec or INS[k]
    if n.startswith('nasa/'):
        sp.run(['ffmpeg','-v','error','-y','-i',f'assets/{n}.mp4','-frames:v',str(fr(b)-fr(a)),'-c:v','libx264','-preset','veryfast','-crf','13',out or f'out/ins{k:02d}.mp4'],check=True);return
    im=load(n);w,h=im.size;L=fr(b)-fr(a)
    base=min(w/W,h/H)
    f=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',out or f'out/ins{k:02d}.mp4'],stdin=sp.PIPE)
    for i in range(L):
        t=i/max(1,L-1);t=t*t*(3-2*t)*.5+t*.5
        z,cx,cy=[u+(v-u)*t for u,v in zip(p,q)]
        s=base/z;x=min(max(cx*w-W*s/2,0),w-W*s);y=min(max(cy*h-H*s/2,0),h-H*s)
        f.stdin.write(im.transform((W,H),Image.AFFINE,(s,0,x,0,s,y),Image.BICUBIC).tobytes())
    f.stdin.close();assert f.wait()==0
def grad():
    y=np.clip((np.arange(1080)-760)/150,0,1)**1.2*.86;y[898:]=np.linspace(y[897],.95,182)
    a=np.zeros((1080,1920,4),np.uint8);a[...,3]=(y*255).astype(np.uint8)[:,None];Image.fromarray(a).save('out/grad.png')
CUT=[0,1235,2405,3600,4900,5810,7100,8280,N]
def chunk(k,preset='medium',crf='18'):
    F0,F1=CUT[k],CUT[k+1]
    assert not any(fr(i[0])<F<fr(i[1]) for i in INS for F in(F0,F1))
    use=[(j,i) for j,i in enumerate(INS) if F0<=fr(i[0])<F1]
    c=['ffmpeg','-v','error','-y','-threads','2','-ss',f'{max(0,F0-.5)/24:.5f}','-i',SRC,'-i','out/grad.png']
    for j,_ in use:c+=['-i',f'out/ins{j:02d}.mp4']
    g="[0:v]setpts=N/24/TB,crop=1560:730:180:0,scale=1920:898:flags=lanczos,eq=contrast=1.05:saturation=1.08,pad=1920:1080:0:0,setsar=1[b0]"
    for m,(j,i) in enumerate(use):
        o=fr(i[0])-F0;e=fr(i[1])-F0
        g+=f";[{m+2}:v]setpts=PTS-STARTPTS+{o}/24/TB,setsar=1[i{m}];[b{m}][i{m}]overlay=eof_action=pass[b{m+1}]"
    g+=f";[b{len(use)}][1:v]overlay,setpts=PTS+{F0}/24/TB,ass=out/long.ass:fontsdir=fonts,setpts=PTS-{F0}/24/TB,format=yuv420p[v]"
    c+=['-filter_complex',g,'-map','[v]','-frames:v',str(F1-F0),'-r','24','-c:v','libx264','-preset',preset,'-crf',crf,'-profile:v','high','-bf','2','-g','48',f'out/ch{k}.mp4']
    sp.run(c,check=True)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='inserts':
        grad();k0=int(sys.argv[2])
        for k in range(k0,len(INS),4):insert(k)
    if m=='chunk':
        for k in map(int,sys.argv[2:]):chunk(k)
    if m=='join':
        open('out/l.txt','w').write(''.join(f"file 'ch{k}.mp4'\n" for k in range(len(CUT)-1)))
        sp.run(['ffmpeg','-v','error','-y','-f','concat','-i','out/l.txt','-i','out/mix_long.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','out/secret_wars_full_1080p.mp4'],check=True)

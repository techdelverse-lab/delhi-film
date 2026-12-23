"""Original score + sound design in numpy, ducked under the narration. python3 audio.py -> out/mix_long.wav (+ stems kept in memory for shorts)"""
import numpy as np,wave,subprocess as sp,glob,os,sys
from plan import *
SR=48000;rng=np.random.default_rng(7)
def lp(x,fc):  # fft lowpass, gentle
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(f/fc)**4),len(x))
def bp(x,a,b):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(f/b)**4)*(f/a)**4/(1+(f/a)**4),len(x))
def add(m,x,t,g=1.,pan=0.):
    i=int(t*SR);
    if i<0:x=x[-i:];i=0
    n=min(len(x),m.shape[1]-i)
    if n>0:m[0,i:i+n]+=x[:n]*g*(1-max(0,pan));m[1,i:i+n]+=x[:n]*g*(1+min(0,pan))
def taiko(f=58,d=1.1):
    t=np.arange(int(d*SR))/SR;ph=2*np.pi*np.cumsum(f*(1+1.6*np.exp(-t*28)))/SR
    return np.sin(ph)*np.exp(-t*4.5)+.35*lp(rng.standard_normal(len(t)),900)*np.exp(-t*30)*4
def boom():
    t=np.arange(int(2.6*SR))/SR;ph=2*np.pi*np.cumsum(34+60*np.exp(-t*9))/SR
    return np.tanh(1.6*np.sin(ph))*np.exp(-t*1.9)+.5*lp(rng.standard_normal(len(t)),500)*np.exp(-t*6)*5
def whoosh(d=.7):
    n=int(d*SR);t=np.linspace(0,1,n);x=rng.standard_normal(n);lo=bp(x,200,900);hi=bp(x,900,5000)
    return (lo*(1-t)+hi*t)*np.sin(np.pi*t**1.8)**2*1.6
def riser(d=2.):
    n=int(d*SR);t=np.linspace(0,1,n);return (bp(rng.standard_normal(n),700,6000)*t**3*.8+np.sin(2*np.pi*np.cumsum(110*2**(t*1.5))/SR)*t**3*.25)
def saw(f,n,cut):
    t=np.arange(n)/SR;y=np.zeros(n)
    for h in range(1,int(min(24,cut*2.2/f))+1): y+=np.sin(2*np.pi*f*h*t)/h/(1+(h*f/cut)**2)
    return y
BAR=2.4;BEAT=.6           # 100 BPM
CHORD=[(38,'m'),(38,'m'),(34,'M'),(36,'M'),(38,'m'),(41,'M'),(34,'M'),(33,'M')]  # Dm Dm Bb C Dm F Bb A
mf=lambda m:440*2**((m-69)/12)
def score(T,energy):
    """energy(t) 0..1 drives layers"""
    m=np.zeros((2,int(T*SR)+SR*3));tk=taiko();tk2=taiko(82,.7);cache={}
    for b in range(int(T/BAR)+1):
        t0=b*BAR;r,q=CHORD[(b//1)%8];E=energy(t0+.1);n=int((BAR+.5)*SR)
        key=(r,)
        if key not in cache:
            env=np.minimum(1,np.minimum(np.arange(n)/(.35*SR),(n-np.arange(n))/(.5*SR)))
            th=3 if q=='m' else 4
            pad=lambda dt:sum(saw(mf(r+o)*(1+dt),n,650) for o in(12,12+th,19))*env
            t=np.arange(n)/SR
            low=(saw(mf(r),n,220)+.8*np.sin(2*np.pi*mf(r-0)*t))*env
            ost=[]
            for o in(24,31,24+th,31):
                k=int(.28*SR);s=saw(mf(r+o),k,1700)*np.exp(-np.arange(k)/SR*11)*np.minimum(1,np.arange(k)/120);ost.append(s)
            cache[key]=(pad(.0022),pad(-.0022),low,ost)
        pl,pr,low,ost=cache[key];i=int(t0*SR);j=min(m.shape[1],i+n)
        m[0,i:j]+=pl[:j-i]*(.05+.05*E);m[1,i:j]+=pr[:j-i]*(.05+.05*E)
        m[:,i:j]+=low[:j-i]*(.10+.07*E)
        if E>.25:
            for s in range(16): add(m,ost[[0,1,2,1,0,1,3,1][s%8]],t0+s*BAR/16,(.10 if s%4==0 else .06)*E*1.5,(-.35 if s%2 else .35))
        if E>.4:
            for bt,g in((0,1),(1.5,.55),(2.5,.7)): add(m,tk,t0+bt*BEAT,.42*E*g)
        if E>.75:
            for bt in(.75,1,2,3,3.25,3.5,3.75): add(m,tk2,t0+bt*BEAT,.22*E,(-.3 if bt%1 else .3))
    # small room
    w=m.copy()
    for d,g in((.031,.22),(.047,.18),(.083,.14),(.127,.1),(.21,.07)):
        k=int(d*SR);w[0,k:]+=m[1,:-k]*g;w[1,k:]+=m[0,:-k]*g
    return w[:,:int(T*SR)]
def sfx(T,booms,whs,rises=()):
    m=np.zeros((2,int(T*SR)));B=boom()
    for t in booms: add(m,B,t,.5);add(m,whoosh(.8),t-.62,.32)
    for k,t in enumerate(whs): add(m,whoosh(.5),t-.3,.16,(-.4 if k%2 else .4))
    for t in rises: add(m,riser(),t-2,.2)
    return m
def voice(): 
    src=glob.glob(os.environ.get('SRC','/mnt/user-data/uploads/*/XSIFAR_Secret_Wars_Hinglish_Full.mp4'))[0]
    return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',src,'-vn','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def mix(v,mu,fx,out,music_db=-15.,duck_db=-5.5):
    n=min(len(v),mu.shape[1],fx.shape[1]);v,mu,fx=v[:n],mu[:,:n],fx[:,:n]
    rms=lambda x:np.sqrt(np.mean(x[np.abs(x)>1e-4]**2))
    mu=mu*(rms(v)*10**(music_db/20)/rms(mu))
    h=SR//100;e=np.sqrt((v[:n//h*h].reshape(-1,h)**2).mean(1));act=(e>.02).astype(float)
    k=np.ones(18)/18;act=np.convolve(act,np.ones(25),'same')>0;act=np.convolve(act.astype(float),k,'same')
    g=np.interp(np.arange(n),np.arange(len(act))*h,10**(duck_db*act/20));mu=mu*g*10**(5.5/20)
    x=mu+fx*.5*(.55+.45*g)+v
    x[:,-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))
    raw=(x.T.astype(np.float32)).tobytes()
    sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-af','volume=-2.4dB,alimiter=limit=0.80:level=false:attack=3:release=80','-c:a','pcm_s16le',out],input=raw,check=True)
    d=lambda q:20*np.log10(rms(q)+1e-9);print(out,round(n/SR,2),'s voice/music/sfx dB',round(d(v),1),round(d(mu),1),round(d(fx*.5),1))
def en_long(t):
    P=[(0,.8),(8,.8),(9,.45),(50,.6),(56,.5),(93,.55),(94,.7),(136,.6),(170,.5),(171,.95),(208,.8),(226,.3),(234,.55),(274,.45),(305,.45),(326,.65),(339,.6),(351,.7),(352,1),(372,.85),(383,.6),(396,.9)]
    return float(np.interp(t,*zip(*P)))
if __name__=='__main__':
    v=voice();T=len(v)/SR
    mu=score(T,en_long);fx=sfx(T,[.15,5.17,22.0]+[c[0] for c in CH],[i[0] for i in INS if i[0] not in(5.17,22.0)]+[387.0,392.75],[93.71,170.25,351.5])
    mix(v,mu,fx,'out/mix_long.wav')

# Second batch of sounds: container scrape, Bolt laser, part chime, part fusing, earthquake and the music theme.
from sfx import *
def scrape():
    # heavy steel container dragged over sand and gravel, ~3.4 s, with strain pulses
    d=3.4;x=t(d)
    push=.55+.45*np.abs(np.sin(2*np.pi*x*1.1))
    grit=lpv(hp(noise(d),300),900+900*push)*push
    groan=np.sin(2*np.pi*np.cumsum(70+25*np.sin(2*np.pi*x*.7)+8*rng.standard_normal(len(x)).cumsum()/SR*0)/SR)
    metal=ring([212,331,517,780],d,1.2,[.25,.18,.12,.08])*push
    thud=np.zeros_like(x);i=int((d-.35)*SR);th=np.sin(2*np.pi*55*t(.35))*np.exp(-t(.35)*9);thud[i:i+len(th)]=th[:len(x)-i]
    e=np.minimum(1,x/.25)
    save('Scrape',(grit*.9+groan*.35+metal*.5)*e+thud*1.3)
def laser():
    # charge whine then a crackling energy beam, 1.3 s
    d=1.3;x=t(d)
    whine=sweep(300,2400,d*.55,1.8);whine=np.concatenate([whine,np.zeros(len(x)-len(whine))])*np.minimum(1,x/.05)
    beam=(np.sin(2*np.pi*180*x)+.6*np.sin(2*np.pi*362*x)+.35*np.sign(np.sin(2*np.pi*90*x)))*(x>d*.5)
    crack=hp(noise(d),2500)*(x>d*.5)*(.5+.5*np.sin(2*np.pi*31*x))
    e=np.where(x<d*.5,1,np.exp(-(x-d*.5)*2.2))
    save('Laser',(whine*.35+beam*.35+crack*.25)*e)
def chime():
    d=1.4;x=t(d)
    y=ring([880,1318.5],d,.5,[.5,.3])+np.concatenate([np.zeros(int(.09*SR)),ring([1174.7,1760],d-.09,.45,[.45,.25])])
    save('Chime',y+hp(noise(d),5000)*np.exp(-x*30)*.2)
def fuse():
    d=1.6;x=t(d)
    zap=sweep(900,140,d*.6,.5);zap=np.concatenate([zap,np.zeros(len(x)-len(zap))])*np.exp(-x*2.5)
    hum=np.sin(2*np.pi*110*x)*np.minimum(1,x/.3)*np.exp(-np.maximum(0,x-.8)*3)*.5
    sp=hp(noise(d),3500)*(rng.random(len(x))>.985)*np.exp(-x*2)
    save('Fuse',zap*.6+hum+sp*.8+ring([523.3,784],d,.5,[.2,.12]))
def quake():
    d=4.;x=t(d)
    low=lp(brown(d),60)*1.4+np.sin(2*np.pi*38*x+3*np.sin(2*np.pi*2.3*x))*.4
    crack=lp(noise(d),900)*(.5+.5*np.sin(2*np.pi*x*3.1))**4
    e=np.minimum(1,x/.4)*np.minimum(1,(d-x)/1.2)
    save('Quake',(low+crack*.5)*e)
def theme():
    # calm adventure loop, D dorian, 84 BPM, 16 bars: plucked arpeggios, warm pad, soft bass, hand drum
    bpm=84.;beat=60/bpm;bars=16;d=bars*4*beat;n=int(SR*d)
    L=np.zeros(n);R=np.zeros(n)
    def put(sig,at,pan=0.,g=1.):
        i=int(at*SR);j=min(n,i+len(sig))
        if i>=n:return
        L[i:j]+=sig[:j-i]*g*(1-max(0,pan));R[i:j]+=sig[:j-i]*g*(1+min(0,pan))
    def pluck(f,dur=1.6):
        N=max(2,int(SR/f));buf=rng.uniform(-1,1,N);out=np.empty(int(SR*dur))
        for k in range(len(out)):
            out[k]=buf[k%N];buf[k%N]=.996*.5*(buf[k%N]+buf[(k+1)%N])
        return lp(out,3200)*np.minimum(1,np.arange(len(out))/80)
    D=146.83
    def hz(semi):return D*2**(semi/12)
    chords=[[0,3,7,10],[-2,2,5,9],[-4,0,3,7],[-2,2,5,9]]  # Dm7, C(add9), Bb, C
    pat=[0,2,1,3,2,1,3,2]
    cache={}
    for bar in range(bars):
        ch=chords[(bar//2)%4];t0=bar*4*beat
        for s in range(8):
            semi=ch[pat[s]]+12*(1 if s in (3,6) else 0)
            if semi not in cache:cache[semi]=pluck(hz(semi))
            put(cache[semi],t0+s*beat/2,pan=-.35 if s%2 else .35,g=.55 if s%4 else .75)
        if bar%2==0:
            x=t(8*beat);pad=np.zeros_like(x)
            for k,sm in enumerate(ch):pad+=np.sin(2*np.pi*hz(sm-12)*x+k)*(.5 if k==0 else .3)
            pad=lp(pad,900)*np.minimum(1,x/1.)*np.minimum(1,(8*beat-x)/1.2)
            put(pad,t0,g=.35)
            bass=np.sin(2*np.pi*hz(ch[0]-24)*t(2*beat))*np.exp(-t(2*beat)*1.2)
            for q in (0,3,4):put(bass,t0+q*beat,g=.6)
        if bar>=4:
            for s in range(4):
                hit=np.sin(2*np.pi*(95*np.exp(-t(.3)*12)+70)*t(.3))*np.exp(-t(.3)*14)
                put(hit,t0+s*beat,g=.5 if s%2==0 else .3)
                sh=hp(noise(.06),6000)*np.exp(-t(.06)*60)
                put(sh,t0+s*beat+beat/2,pan=.3,g=.12)
    for k in (0,8):
        mel=[(0,7),(1,10),(2,12),(3.5,10),(4,7),(6,5),(7,3),(8,5),(10,7),(12,2),(14,0)]
        for b,sm in mel:put(pluck(hz(sm+12),2.4)*.9,(k*4+b)*beat+4*4*beat,g=.45)
    f=int(SR*.5);w=np.linspace(0,1,f)
    for a in (L,R):a[:f]*=w
    save('Theme',L,R,peak=.6)
for fn in (scrape,laser,chime,fuse,quake,theme):fn()

# Synthesises every sound of the game (system Python + numpy): lever, crane, pickup, power-up, charge,
# blast, stone rumble, titan awakening, stomp, desert wind loop and a slow ambient pad loop.
import numpy as np,wave,os
SR=44100
OUT=os.path.join(os.path.dirname(__file__),'audio');os.makedirs(OUT,exist_ok=True)
rng=np.random.default_rng(7)
def t(d):return np.arange(int(SR*d))/SR
def env(n,a,d,curve=3.):
    x=np.arange(n)/SR;e=np.minimum(1,x/max(a,1e-4))*np.exp(-np.maximum(0,x-a)/max(d,1e-4)*curve/3)
    return e
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR);y=np.empty_like(x);s=0.
    for i,v in enumerate(x):s=(1-a)*v+a*s;y[i]=s
    return y
def lpv(x,fc):
    # time varying one-pole low-pass, fc array
    a=np.exp(-2*np.pi*np.asarray(fc)/SR);y=np.empty_like(x);s=0.
    for i,v in enumerate(x):s=(1-a[i])*v+a[i]*s;y[i]=s
    return y
def hp(x,fc):return x-lp(x,fc)
def noise(d):return rng.standard_normal(int(SR*d))
def brown(d):
    w=np.cumsum(noise(d));w-=lp(w,8.);return w/np.max(np.abs(w)+1e-9)
def sweep(f0,f1,d,shape=1.):
    x=t(d)/d;f=f0+(f1-f0)*x**shape;return np.sin(2*np.pi*np.cumsum(f)/SR)
def save(name,x,stereo=None,peak=.89):
    x=np.asarray(x,float)
    if stereo is None:st=np.stack([x,x],1)
    else:st=np.stack([x,stereo],1)
    st=st/max(1e-9,np.max(np.abs(st)))*peak
    fade=min(len(st),int(.01*SR));st[-fade:]*=np.linspace(1,0,fade)[:,None]
    with wave.open(os.path.join(OUT,name+'.wav'),'wb') as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes())
    print(name,round(len(x)/SR,2),'s')
def ring(freqs,d,decay,amps=None):
    x=t(d);y=np.zeros_like(x)
    for i,f in enumerate(freqs):y+=(amps[i] if amps else 1/(i+1))*np.sin(2*np.pi*f*x+rng.uniform(0,6))*np.exp(-x/decay*(1+.4*i))
    return y
def clunk():
    d=.9;x=t(d)
    thump=np.sin(2*np.pi*(70*np.exp(-x*9)+48)*x)*np.exp(-x*14)
    click=hp(noise(d),1800)*np.exp(-x*60)*.6
    metal=ring([312,861,1527,2390],d,.22,[.5,.35,.22,.12])
    second=np.roll(ring([290,790],d,.12,[.3,.2])+hp(noise(d),2500)*np.exp(-x*80)*.3,int(.11*SR));second[:int(.11*SR)]=0
    save('Clunk',thump*1.2+click+metal+second)
def crane():
    d=3.4;x=t(d)
    motor=sweep(95,150,d,.7)*.5+sweep(190,300,d,.7)*.25+sweep(285,450,d,.7)*.12
    motor*=np.minimum(1,x/.25)*np.minimum(1,(d-x)/.4)
    chain=np.zeros_like(x)
    for k in np.arange(.1,d-.3,.075+0*x[0]):
        i=int(k*SR+rng.integers(0,300));seg=ring([2100+rng.uniform(-200,200),3400],.08,.02,[.4,.2])
        chain[i:i+len(seg)]+=seg[:len(chain)-i]
    hiss=lp(hp(noise(d),900),4000)*.08
    save('Crane',motor+chain*.5+hiss)
def pickup():
    d=1.3;x=t(d)
    n1=ring([659.3,1318.5,1977.8],d,.5,[.6,.2,.1]);n2=np.roll(ring([987.8,1975.5,2963],d,.6,[.55,.18,.08]),int(.09*SR));n2[:int(.09*SR)]=0
    sh=hp(noise(d),5000)*np.exp(-x*6)*.05
    save('Pickup',n1+n2+sh)
def powerup():
    d=2.8;x=t(d)
    s=sweep(110,880,d*.8,1.6);s=np.concatenate([s,np.sin(2*np.pi*880*t(d*.2+.01))])[:len(x)]
    body=(s+.4*np.sign(s)*.3)*np.minimum(1,x/.1)
    hum=np.sin(2*np.pi*55*x)*.25*np.minimum(1,x/1.)+np.sin(2*np.pi*110*x)*.12
    chord=sum(np.sin(2*np.pi*f*x) for f in (440,554.4,659.3,880))*.12*np.clip((x-2.)/.25,0,1)*np.exp(-np.maximum(0,x-2.2)*2.5)
    crack=hp(noise(d),3000)*(rng.random(len(x))>.997)*1.5
    save('PowerUp',lpv(body,300+3000*(x/d))*.6+hum+chord+crack*.3)
def charge():
    d=2.;x=t(d)
    w=sweep(220,1800,d,1.8)*(.6+.4*np.sin(2*np.pi*(6+24*x/d)*x))
    w+=.3*sweep(110,900,d,1.8)
    save('Charge',w*np.minimum(1,x/.15)*np.minimum(1,(d-x)/.05))
def blast():
    d=4.2;x=t(d)
    sub=np.sin(2*np.pi*(90*np.exp(-x*3)+32)*x)*np.exp(-x*1.4)
    burst=lpv(noise(d),800+9000*np.exp(-x*5))*np.exp(-x*2.2)
    debris=np.zeros_like(x)
    for i in range(140):
        p=int(SR*(.15+rng.exponential(.7)));
        if p>=len(x)-2000:continue
        seg=hp(noise(.05),800)*np.exp(-t(.05)*90)*rng.uniform(.1,.6)*np.exp(-p/SR*.8)
        debris[p:p+len(seg)]+=seg
    save('Blast',sub*1.3+burst*1.1+debris*.7)
def rumble():
    d=5.6;x=t(d)
    grind=lp(brown(d),400)*(.7+.3*np.sin(2*np.pi*3.1*x)*np.sin(2*np.pi*.7*x))
    low=np.sin(2*np.pi*38*x)*.5+np.sin(2*np.pi*57*x)*.2
    scrape=lpv(hp(noise(d),600),1200+600*np.sin(2*np.pi*.9*x))*.25
    e=np.minimum(1,x/.6)*np.minimum(1,(d-x)/.8)
    save('Rumble',(grind+low+scrape)*e)
def awaken():
    d=6.5;x=t(d)
    y=np.zeros_like(x)
    for f,a in [(55,1.),(82.4,.7),(110,.6),(138.6,.45),(164.8,.35),(220,.25)]:
        saw=sum(np.sin(2*np.pi*f*k*x+k)/k for k in range(1,9))
        y+=a*saw
    y=lpv(y,200+2600*np.clip(x/3.,0,1)**2)*np.minimum(1,x/2.2)*np.minimum(1,(d-x)/1.5)
    boom=np.sin(2*np.pi*(70*np.exp(-x*4)+36)*x)*np.exp(-x*1.2)
    save('Awaken',y*.6+boom*.9)
def stomp():
    d=1.4;x=t(d)
    save('Stomp',np.sin(2*np.pi*(60*np.exp(-x*6)+30)*x)*np.exp(-x*3.5)+lp(noise(d),500)*np.exp(-x*8)*.5+ring([180,410],d,.15,[.2,.1]))
def wind():
    d=24.;x=t(d)
    def ch(seed):
        r=np.random.default_rng(seed);n=r.standard_normal(len(x))
        gust=.55+.45*np.sin(2*np.pi*x/d*3+seed)*np.sin(2*np.pi*x/d*5+2*seed)
        b=lpv(hp(n,180),500+700*gust)*gust
        whistle=np.sin(2*np.pi*(620+40*np.sin(2*np.pi*x/d*2))*x)*.012*gust**3
        return b+whistle
    l=ch(1);r=ch(2)
    # loop seam: crossfade end into start
    f=int(SR*1.5);w=np.linspace(0,1,f)
    for a in (l,r):a[:f]=a[:f]*w+a[-f:]*(1-w)
    l=l[:-f];r=r[:-f]
    save('Wind',l,r,peak=.5)
def pad():
    # slow desert drone in D: bowed fifths + distant bell, 32 s loop
    d=32.;x=t(d)
    y=np.zeros_like(x);z=np.zeros_like(x)
    for f,a,ph in [(73.4,.5,0),(110,.35,1),(146.8,.25,2),(220,.12,3),(293.7,.06,4)]:
        m=.6+.4*np.sin(2*np.pi*x/d*2+ph)
        y+=a*m*np.sin(2*np.pi*f*x+.3*np.sin(2*np.pi*.11*x+ph))
        z+=a*m*np.sin(2*np.pi*f*1.002*x+.3*np.sin(2*np.pi*.13*x+ph+1))
    for k,(s,f) in enumerate([(2,587.3),(10,440),(18,659.3),(26,523.3)]):
        b=ring([f,f*2.76,f*5.4],6.,1.6,[.2,.06,.03]);i=int(s*SR)
        y[i:i+len(b)]+=b[:len(y)-i]*.8;z[i:i+len(b)]+=b[:len(z)-i]*.6
    f=int(SR*2);w=np.linspace(0,1,f)
    for a in (y,z):a[:f]=a[:f]*w+a[-f:]*(1-w)
    save('Pad',y[:-f],z[:-f],peak=.45)
if __name__=="__main__":
    for fn in (clunk,crane,pickup,powerup,charge,blast,rumble,awaken,stomp,wind,pad):fn()

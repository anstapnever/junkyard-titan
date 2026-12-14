# Junkyard Titan world shape. Centimetres, +X is the journey direction, Z up.
# Zone 1 junkyard basin x<13000, zone 2 canyon 15000..26000 (rockfall at ROCKFALL_X),
# zone 3 plaza 26000..30500, gate cliff at GATE_X, titan hall beyond, open dunes after HALL_END.
from math import sin,cos,pi,tau,sqrt,exp,floor as ffloor
from random import Random
rnd=Random(2026)
R=rnd.uniform
GATE_X=30600.;ROCKFALL_X=20800.;HALL_END=39500.;TITAN=(35200.,0.,0.)
PIT=(6260.,-1350.)  # small hollow under the container where the drive core lies
def clamp(v,a=0.,b=1.):return a if v<a else b if v>b else v
def smooth(a,b,v):
    t=clamp((v-a)/(b-a));return t*t*(3-2*t)
def hsh(a,b):
    z=sin(a*127.1+b*311.7)*43758.5453
    return z-ffloor(z)
def noise(x,y):
    i=ffloor(x);j=ffloor(y);u=x-i;v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v)
    return (hsh(i,j)*(1-u)+hsh(i+1,j)*u)*(1-v)+(hsh(i,j+1)*(1-u)+hsh(i+1,j+1)*u)*v
def fbm(x,y,o=5):
    s=0;a=.5
    for k in range(o):s+=a*noise(x,y);x=x*2.03+17.1;y=y*2.03-9.3;a*=.5
    return s
def path(x):
    # Canyon meanders, the basin and the hall stay centred.
    m=smooth(13000,16000,x)*(1-smooth(25500,28500,x))
    return m*1150*sin((x-13000)/2300)
def halfwidth(x):
    # Walkable half width of the valley floor.
    w=6200
    w+=(1150-6200)*smooth(11500,15500,x)
    w+=(3300-1150)*smooth(25000,27500,x)
    w+=(4300-3300)*smooth(GATE_X,GATE_X+1600,x)
    w+=(30000-4300)*smooth(HALL_END-400,HALL_END+3000,x)
    return w
def base(x):
    # Floor height along the journey.
    return 190*smooth(15000,26000,x)+60*sin(x/2700)-220*smooth(HALL_END,HALL_END+6000,x)
def wallheight(x):
    h=950
    h+=3250*smooth(11000,16000,x)
    h+=700*smooth(GATE_X-300,GATE_X+600,x)
    h-=3600*smooth(HALL_END-300,HALL_END+1800,x)
    return max(h,300)
def elev(x,y):
    d=abs(y-path(x));W=halfwidth(x)
    dunes=95*sin(x/1300+y/2100)+70*sin(y/900-x/2600)+120*(fbm(x/3100,y/3100,4)-.5)
    open_=1-smooth(W,W+900,d)
    z=base(x)+dunes*(.35+.65*smooth(400,1500,d))
    wall=smooth(W-150,W+1300+500*noise(x/2000,y/2000),d)
    # Terraced sandstone: ledges every ~520 cm.
    H=wallheight(x)*(.82+.36*fbm(x/2600,y/2600,3))
    t=wall*H/520.;k=ffloor(t);f=t-k
    terr=(k+smooth(.2,.75,f))*520.
    z+=terr*(.75+.25*noise(x/900,y/700))+wall*170*(fbm(x/700,y/900,3)-.5)
    # Basin rim dunes in the junkyard and behind the start.
    back=smooth(-1500,-5500,x)
    z+=back*(1800+600*noise(y/3000,1.3))
    # Gate cliff across the valley with a doorway gap.
    g=exp(-((x-GATE_X)/650.)**2)
    gap=smooth(760,1150,abs(y))
    z+=g*gap*(wallheight(GATE_X)+400)*(1.-.15*noise(y/800,4.))
    # Open dunes beyond the hall: large rolling dunes away from the walk-out lane.
    far=smooth(HALL_END,HALL_END+5000,x)
    z+=far*(420*sin(x/5200+y/7300)+300*sin(y/3600))*smooth(1800,5000,abs(y))
    # The hollow under the container: a soft dip with a little sand rim.
    r=sqrt((x-PIT[0])**2+(y-PIT[1])**2)
    if r<600:z+=-95*exp(-(r/120.)**2)+22*exp(-((r-175)/50.)**2)
    return z
def floorz(x,y=None):
    return elev(x,path(x) if y is None else y)
def wear(x,y):
    # Path wear mask: compacted darker sand along the route.
    d=abs(y-path(x))
    return 1-smooth(220,700+200*noise(x/1500,y/1500),d)
def add(a,b):return tuple(p+q for p,q in zip(a,b))
def mul(a,k):return tuple(p*k for p in a)
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(a):return mul(a,1/max(.001,sqrt(sum(p*p for p in a))))
class Mesh:
    def __init__(s):s.p=[];s.t=[];s.c=[]
    def v(s,p,c):
        s.p.append(p);s.c.append(c);return len(s.p)-1
    def quad(s,a,b,c,d):s.t.extend([(a,d,c),(c,b,a)])
    def grid(s,rows,flip=False):
        for a,b in zip(rows,rows[1:]):
            for i in range(len(a)-1):
                if flip:s.quad(b[i],b[i+1],a[i+1],a[i])
                else:s.quad(a[i],a[i+1],b[i+1],b[i])
    def rock(s,p,rad,c,n=12,jag=.22,profile=None,yaw=0.):
        profile=profile or [(-1,.05),(-.7,.78),(0,1),(.55,.86),(.9,.45),(1,.02)]
        rings=[];q=[R(1-jag,1+jag) for j in range(n)]
        for z,w in profile:
            ring=[]
            for j in range(n):
                a=j*tau/n+yaw;b=w*q[j]*R(1-jag*.5,1+jag*.5)
                ring.append(s.v(add(p,(rad[0]*b*cos(a),rad[1]*b*sin(a),rad[2]*(z+jag*w*R(-.6,.6)))),c))
            rings.append(ring)
        for a,b in zip(rings,rings[1:]):
            for i in range(n):
                j=(i+1)%n;s.quad(a[i],a[j],b[j],b[i])
        top=s.v(add(p,(0,0,rad[2]*profile[-1][0])),c)
        for i in range(n):s.t.append((rings[-1][(i+1)%n],rings[-1][i],top))
def xs():
    out=[];x=-9000.
    while x<=200000.:
        out.append(x)
        x+=100. if -3000<x<HALL_END+2500 else 250. if x<HALL_END+9000 else 700. if x<72000 else 1500.
    return out
def ys(x):
    W=halfwidth(x);c=path(x);out=[]
    d=0.
    vals=[]
    while d<=46000.:
        vals.append(d)
        d+=60. if d<W+1800 else 160. if d<W+5000 else 600. if d<16000 else 2500.
    return [c-v for v in reversed(vals[1:])]+[c+v for v in vals]
def terrain():
    m=Mesh();rows=[]
    for x in xs():
        row=[]
        for y in ys(x):
            z=elev(x,y)
            row.append(m.v((x,y,z),(wear(x,y),0.,clamp(noise(x/1900,y/1900)))))
        rows.append(row)
    # rows can differ in length; stitch by resampling to the max count per strip.
    out=Mesh();out.p=m.p;out.c=m.c
    for a,b in zip(rows,rows[1:]):
        if True:
            i=j=0
            pa=[m.p[k][1] for k in a];pb=[m.p[k][1] for k in b]
            while i<len(a)-1 or j<len(b)-1:
                if j>=len(b)-1 or (i<len(a)-1 and pa[i+1]<=pb[j+1]):
                    out.t.append((a[i],a[i+1],b[j]));i+=1
                else:
                    out.t.append((a[i],b[j+1],b[j]));j+=1
    return out
def mesas():
    # Distant silhouettes: layered buttes on the horizon all around.
    m=Mesh()
    for i in range(70):
        a=R(0,tau);r=R(52000,95000)
        x=26000+cos(a)*r*1.25;y=sin(a)*r
        if x<-4000 and abs(y)<30000:x-=20000
        w=R(2500,9000);h=R(3500,11000)
        prof=[(-1,1.15),(-.6,1.08),(-.2,1.),(.55,.92),(.8,.9),(.96,.86),(1,.0)] if i%3 else [(-1,1.3),(-.3,.8),(.4,.45),(.85,.3),(1,.0)]
        m.rock((x,y,-1500+h*.5),(w,w*R(.5,1.),h*.5),(0.,1.,R(.3,1.)),14,.12,prof,R(0,tau))
    return m

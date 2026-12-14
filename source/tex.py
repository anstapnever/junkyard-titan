# Tileable data textures for the desert (run with system python + numpy).
# T_DesertNoise: R strata warp, G/B fine slopes, A fBm.  T_Ripple: RG ripple slopes, B ripple height, A grain.
from pathlib import Path
import numpy as np,struct
here=Path(__file__).parent
rng=np.random.default_rng(1913)
def tga(path,rgba):
    n=rgba.shape[0]
    a=np.clip(rgba*255,0,255).astype('uint8')[:,:,[2,1,0,3]]
    path.write_bytes(struct.pack('<BBB5xHHHHBB',0,0,2,0,0,n,n,32,40)+a.tobytes())
def vnoise(k,X,Y):
    g=rng.standard_normal((k,k))
    i=(X*k).astype('int32')%k;j=(Y*k).astype('int32')%k
    u=(X*k)%1;v=(Y*k)%1
    u=u*u*(3-2*u);v=v*v*(3-2*v)
    return ((1-u)*g[j,i]+u*g[j,(i+1)%k])*(1-v)+((1-u)*g[(j+1)%k,i]+u*g[(j+1)%k,(i+1)%k])*v
def norm(z):return (z-z.mean())/z.std()
def slopes(h,k):
    return np.tanh((np.roll(h,1,1)-np.roll(h,-1,1))*k),np.tanh((np.roll(h,1,0)-np.roll(h,-1,0))*k)
n=1024
y,x=np.mgrid[0:n,0:n]/n
fbm=norm(sum(vnoise(2**i,x,y)*.62**(i-2) for i in range(2,10)))
warp=norm(sum(vnoise(3*2**i,(x+fbm*.02)%1,(y+fbm*.03)%1)*.55**i for i in range(6)))
grain=norm(sum(vnoise(2**i,x,y)*.8**(i-6) for i in range(6,10)))
dx,dy=slopes(fbm*.6+grain*.25,1.6)
tga(here/'T_DesertNoise.tga',np.stack((.5+.18*warp,.5+.45*dx,.5+.45*dy,.5+.17*fbm),axis=2))
# Wind ripples: asymmetric sawtooth crests, bent by low-frequency noise, broken up by grain.
bend=norm(sum(vnoise(2**i,x,y)*.6**i for i in range(1,5)))
ph=(y*48+bend*1.05+norm(vnoise(8,x,y))*.35)%1
saw=np.where(ph<.72,ph/.72,(1-ph)/.28)
h=saw*saw*(3-2*saw)
h=h*(.75+.25*norm(vnoise(16,x,y)).clip(-2,2)/2)+grain*.05
rx,ry=slopes(h,2.4)
tga(here/'T_Ripple.tga',np.stack((.5+.45*rx,.5+.45*ry,np.clip(h,0,1),.5+.2*grain),axis=2))
print('ok')

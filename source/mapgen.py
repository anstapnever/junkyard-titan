# Minimap art from the terrain function itself: shaded relief, sand floor, rock walls, the walked path.
# Image axes: up = +X (the journey), right = +Y. 50 cm per pixel, saved at 25 cm per pixel.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(__file__))
from land import elev,path,halfwidth,wear,PIT
from PIL import Image,ImageDraw,ImageFilter
X0,X1,Y0,Y1,S=-9000.,60000.,-14000.,14000.,50.
H=int((X1-X0)/S);W=int((Y1-Y0)/S)
z=np.zeros((H,W));wr=np.zeros((H,W));flo=np.zeros((H,W))
for r in range(H):
    x=X1-r*S;c=path(x);hw=halfwidth(x)
    for q in range(W):
        y=Y0+q*S
        z[r,q]=elev(x,y);wr[r,q]=wear(x,y);flo[r,q]=1.0 if abs(y-c)<hw+200 else 0.0
gy,gx=np.gradient(z,S)
light=np.clip(.55+(-gx*.7+gy*.7)*1.6,0,1.2)
sand=np.array([.86,.70,.47]);rock=np.array([.55,.30,.19]);trail=np.array([.95,.83,.62])
f=np.clip(flo,0,1)[...,None]
col=sand*f+rock*(1-f)
col=col*(1-wr[...,None]*.55)+trail*wr[...,None]*.55
col=col*(.45+.55*light[...,None])
# junk props as rust blobs, lanterns as warm dots
import re
src=open(os.path.join(os.path.dirname(__file__),'props.py'),encoding='utf-8').read()
jy=src[src.index('def junkyard'):src.index('def canyon')]
pts=[(float(a),float(b)) for a,b in re.findall(r"\((-?\d{3,6}),(-?\d{3,6})[,)]",jy)]
for a,b in re.findall(r"put\('\w+',(-?\d{3,6}),(-?\d{3,6})",jy):pts.append((float(a),float(b)))
def spot(x,y,rad,c,a):
    r0=(X1-x)/S;q0=(y-Y0)/S;R=rad/S
    for r in range(int(r0-R-1),int(r0+R+2)):
        for q in range(int(q0-R-1),int(q0+R+2)):
            if 0<=r<H and 0<=q<W:
                d=((r-r0)**2+(q-q0)**2)**.5;k=a*max(0.,min(1.,(R-d)+.5))
                col[r,q]=col[r,q]*(1-k)+np.array(c)*k
for x,y in pts:spot(x,y,260,(.32,.17,.1),.85)
side=1
for x in range(13900,30000,1150):
    spot(x,path(x)+side*(halfwidth(x)-130),90,(1.,.72,.35),1.);side=-side
img=Image.fromarray((np.clip(col,0,1)*255).astype('uint8')).resize((W*2,H*2),Image.BICUBIC).filter(ImageFilter.GaussianBlur(.6))
out=os.path.join(os.path.dirname(__file__),'ui');os.makedirs(out,exist_ok=True)
img.save(os.path.join(out,'T_Map.png'))
print('map',img.size)
# icons
def icon(name,sz,draw):
    im=Image.new('RGBA',(sz*4,sz*4),(0,0,0,0));d=ImageDraw.Draw(im);draw(d,sz*4);im=im.resize((sz,sz),Image.LANCZOS);im.save(os.path.join(out,name+'.png'))
icon('T_Arrow',64,lambda d,s:d.polygon([(s/2,s*.08),(s*.86,s*.9),(s/2,s*.7),(s*.14,s*.9)],fill=(255,240,215,255),outline=(40,20,10,255),width=int(s*.05)))
icon('T_Marker',64,lambda d,s:(d.ellipse([s*.1,s*.1,s*.9,s*.9],fill=(255,150,50,90)),d.polygon([(s/2,s*.2),(s*.78,s/2),(s/2,s*.8),(s*.22,s/2)],fill=(255,170,70,255),outline=(60,25,5,255),width=int(s*.05))))
def frame_rect(w,h):
    k=4;im=Image.new('RGBA',(w*k,h*k),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle([k*2,k*2,w*k-k*2,h*k-k*2],radius=k*6,outline=(255,190,110,235),width=k*4)
    d.rounded_rectangle([k*8,k*8,w*k-k*8,h*k-k*8],radius=k*3,outline=(30,14,6,160),width=k*2)
    im.resize((w,h),Image.LANCZOS).save(os.path.join(out,'T_MapFrame.png'))
frame_rect(420,260)
icon('T_Dot',16,lambda d,s:d.ellipse([0,0,s-1,s-1],fill=(255,255,255,255)))
print('icons ok')

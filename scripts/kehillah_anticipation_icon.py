"""Draw the Messianic Anticipation icon: a shofar in the metal of vanilla's Fervor flame.

It stands beside Fervor on the faith window (gui/window_faith.gui). Output:
gfx/interface/icons/kehillah_icon_anticipation.dds, 60x60 with mipmaps, in the
format of vanilla's icon_fervor.dds, whose colors and file header it reads.

Run from the repository root: python scripts/kehillah_anticipation_icon.py
"""
import math
from PIL import Image,ImageDraw,ImageFilter,ImageChops
V="E:/Program Files (x86)/Steam/steamapps/common/Crusader Kings III/game/gfx/interface/icons/icon_fervor.dds"
OUT="gfx/interface/icons/kehillah_icon_anticipation.dds"
S=8;N=60*S
def bez(t,p):
    u=1-t;return tuple(u**3*a+3*u*u*t*b+3*u*t*t*c+t**3*d for a,b,c,d in zip(*p))
P=((7,43),(24,55),(45,47),(46,17))
def rad(t): return 2.3+5.2*t+3.4*max(0,(t-.72)/.28)**1.6
m=Image.new("L",(N,N));d=ImageDraw.Draw(m)
sh=Image.new("L",(N,N),128);ds=ImageDraw.Draw(sh)
L=[];R=[];K=400
for i in range(K+1):
    t=i/K;x,y=bez(t,P);x2,y2=bez(min(1,t+.002),P);x1,y1=bez(max(0,t-.002),P)
    a=math.atan2(y2-y1,x2-x1);r=rad(t);nx,ny=-math.sin(a),math.cos(a)
    L.append(((x+nx*r)*S,(y+ny*r)*S));R.append(((x-nx*r)*S,(y-ny*r)*S))
for i in range(K):
    d.polygon([L[i],L[i+1],R[i+1],R[i]],fill=255)
    for j in range(24):   # shading across the horn, lit from the upper left
        f0,f1=j/24,(j+1)/24
        q=lambda A,B,f:(A[0]+(B[0]-A[0])*f,A[1]+(B[1]-A[1])*f)
        v=int(70+130*math.sin(math.pi*min(1,.15+f0*.8))**1.2)
        ds.polygon([q(L[i],R[i],f0),q(L[i+1],R[i+1],f0),q(L[i+1],R[i+1],f1),q(L[i],R[i],f1)],fill=v)
def dot(c,r,dr,v):
    x,y=c;dr.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=v)
dot(P[0],3.1,d,255);dot(P[0],3.1,ds,150)
# the open mouth of the horn
mx,my=P[3];w=rad(1)
bell=[(mx-w)*S,(my-3.6)*S,(mx+w)*S,(my+3.6)*S];d.ellipse(bell,fill=255);ds.ellipse(bell,fill=215)
ds.ellipse([(mx-w+1.9)*S,(my-2.1)*S,(mx+w-1.9)*S,(my+2.2)*S],fill=28)
for t in(.40,.47,.80):    # rings cut in the horn
    i=int(t*K);ds.line([L[i],R[i]],fill=45,width=int(1.0*S))
sh=sh.filter(ImageFilter.GaussianBlur(2))
f=Image.open(V).convert("RGBA")
px=[p[:3] for p in f.getdata() if p[3]>240];px.sort(key=sum)
ramp=[px[int(len(px)*q)] for q in(.03,.3,.65,.97)]
dark=tuple(int(c*.35) for c in ramp[0]);ramp=[dark]+ramp
def col(v):
    x=v/255*4;i=min(3,int(x));k=x-i;return tuple(int(a+(b-a)*k) for a,b in zip(ramp[i],ramp[i+1]))
lut=[col(v) for v in range(256)]
import random;random.seed(4)
g=Image.effect_noise((60,60),46).resize((N,N),Image.BICUBIC).filter(ImageFilter.GaussianBlur(5))
sh=ImageChops.add(sh,g,1.0,-128)
rgb=Image.merge("RGB",[sh.point([c[k] for c in lut]) for k in range(3)])
art=Image.new("RGBA",(N,N));sd=Image.new("L",(N,N));sd.paste(m,(S,int(1.5*S)));sd=sd.filter(ImageFilter.GaussianBlur(S*1.0)).point(lambda v:int(v*.75))
art=Image.merge("RGBA",(*Image.new("RGB",(N,N)).split(),sd))
top=rgb.convert("RGBA");top.putalpha(m);art=Image.alpha_composite(art,top)
head=open(V,"rb").read(128);levels=max(1,int.from_bytes(head[28:32],"little"))
assert head[12:20]==bytes([60,0,0,0,60,0,0,0]) and head[92:96]==bytes([0,0,255,0])  # BGRA order
data=head
for k in range(levels):
    s=max(1,60>>k);data+=art.convert("RGBa").resize((s,s),Image.LANCZOS).convert("RGBA").tobytes("raw","BGRA")
open(OUT,"wb").write(data)
print(OUT,len(data),"bytes")

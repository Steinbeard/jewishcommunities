"""Draw the title card of the release: gold menorah on a green banner, over the map of the 1066 start.

    python scripts/kehillah_make_title_card.py OUT WIDTH HEIGHT

Wide (1920 1080) for the first picture of the gallery, square (640 640) for docs/release/thumbnail.png.
It takes about a minute. The map is drawn by render_bookmark_art.py without the names of towns, so the
installed game is needed; the menorah is the mod's own emblem. OUT may be .png or .jpg.
Replaces kehillah_make_thumbnail.py (2026-12-31), whose picture still said "Pre-Alpha".
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage as nd

sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
import render_bookmark_art as bookmark

REPO=str(Path(__file__).resolve().parent.parent).replace("\\","/")+"/"
OUT,W,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
LINE="A Crusader Kings III mod"
S=2; w,h=W*S,H*S; wide=W>H*1.3
rng=np.random.default_rng(7)
f=lambda im:np.asarray(im,np.float32)
def noise(w,h,c,seed=0):
    r=np.random.default_rng(seed); return f(Image.fromarray((r.random((h//c+2,w//c+2))*255).astype(np.uint8)).resize((w,h),Image.BICUBIC))/255
# --- the map -----------------------------------------------------------------
key=next(k for k in bookmark.BOOKMARKS if "1066" in k)
bookmark.use_window(bookmark.BOOKMARKS[key])
drawn=bookmark.build_map()
drawn=drawn[0] if isinstance(drawn,tuple) else drawn
bm=Image.fromarray(np.asarray(drawn).clip(0,255).astype(np.uint8)).convert("RGB")
if wide: box=(200,0,200+1720,968)
else: box=(460,0,1460,1000)
bg=f(bm.crop(box).resize((w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3*S,60,2)))
lum=bg.mean(-1,keepdims=True)
bg=bg*.80+lum*.20
bg=bg*np.array((1.02,.93,.80))
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
cx=w*(.5); cy=h*.42
r=np.hypot((xx-cx)/(w*.62),(yy-cy)/(h*.78))
v=np.clip(1.06-.72*r**2,.10,1)[...,None]
bottom=np.clip((yy/h-.50)/.40,0,1)[...,None]
v=v*(1-.80*bottom**1.2)
img=bg*v*.86+np.array((14,10,8))*(1-v)
# --- helpers: relief gold ----------------------------------------------------
def relief(mask,depth,soft=1.0,seed=3,flat=False,base=((92,52,16),(196,138,54),(250,214,132),(255,246,208))):
    """Light a flat shape as if it were cast metal. mask 0..1"""
    d=nd.distance_transform_edt(mask>.5)
    z=(np.clip(d/depth,0,1) if flat else np.sqrt(np.clip(1-(1-np.clip(d/depth,0,1))**2,0,1)))*depth
    z=nd.gaussian_filter(z,soft*S)+noise(mask.shape[1],mask.shape[0],3*S,seed)*.16
    gy,gx=np.gradient(z); n=np.dstack((-gx,-gy,np.full_like(z,1.0))); n/=np.linalg.norm(n,axis=-1,keepdims=True)
    L=np.array((-.45,-.68,.58)); L/=np.linalg.norm(L)
    dif=np.clip((n*L).sum(-1),0,1); R=2*(n*L).sum(-1)[...,None]*n-L; spec=np.clip(R[...,2],0,1)**14
    t=np.clip(.12+.80*dif+.05*(noise(mask.shape[1],mask.shape[0],14*S,seed+1)-.5),0,1)
    c=np.array(base,np.float32); k=t*(len(c)-2); i=np.clip(k.astype(int),0,len(c)-2); fr=(k-i)[...,None]
    col=c[i]*(1-fr)+c[i+1]*fr
    return col+spec[...,None]*np.array((90,80,55))
def paste(col,mask,x,y):
    H_,W_=mask.shape; m=mask[...,None]; img[y:y+H_,x:x+W_]=img[y:y+H_,x:x+W_]*(1-m)+col*m
def shadow(mask,x,y,blur,dx,dy,a):
    full=np.zeros((h,w),np.float32); H_,W_=mask.shape; full[y:y+H_,x:x+W_]=mask
    full=nd.gaussian_filter(nd.shift(full,(dy,dx),order=0),blur)[...,None]*a
    img[:]=img*(1-full)
# --- the banner --------------------------------------------------------------
bh=int(h*(.585 if wide else .53)); bw=int(bh*.80); bx=(w-bw)//2; by=int(h*(.055 if wide else .05))
def shape(inset):
    m=Image.new("L",(bw,bh)); i=inset; k=i*.45
    ImageDraw.Draw(m).polygon([(i,i),(bw-1-i,i),(bw-1-i,bh*.71-k*.2),(bw/2,bh-1-i*1.35),(i,bh*.71-k*.2)],fill=255)
    return f(m.filter(ImageFilter.GaussianBlur(S*.5)))/255
outer,inner=shape(0),shape(int(bw*.035)); l1,l2=shape(int(bw*.066)),shape(int(bw*.078))
shadow(outer,bx,by,16*S,0,14*S,.78); shadow(outer,bx,by,4*S,0,4*S,.5)
paste(relief(np.clip(outer-inner,0,1),bw*.017,.8),outer,bx,by)
y2,x2=np.mgrid[0:bh,0:bw].astype(np.float32)
light=np.clip(1.18-1.0*np.hypot((x2-bw*.42)/bw,(y2-bh*.26)/bh)*1.15,.30,1.2)
weave=(np.sin(x2*2*np.pi/(3.2*S))*np.sin(y2*2*np.pi/(3.2*S)))*.035+(noise(bw,bh,5*S,5)-.5)*.10+(noise(bw,bh,60*S,6)-.5)*.16
fold=.05*np.sin(x2/bw*9.4+.6)
# damask: small repeated pomegranate-like lozenges, tone on tone
p=bw*.098; u=((x2-bw/2+p*50)/p)%1-.5; vv=((y2+(np.floor((x2-bw/2+p*50)/p)%2)*p*.62)/(p*1.24))%1-.5
loz=np.abs(u)*1.7+np.abs(vv)*1.45; dam=((loz<.46)&(loz>.36))|((loz<.18))
dam=nd.gaussian_filter(dam.astype(np.float32),S*.7)*.10
cloth=np.array((30,104,62),np.float32)*(light*(1+weave+fold+dam))[...,None]
edge=nd.gaussian_filter(1-inner,7*S)*inner; cloth*=(1-.75*edge)[...,None]
paste(cloth,inner,bx,by)
line=np.clip(l1-l2,0,1); paste(relief(line,bw*.006,.4),line,bx,by)
# --- the menorah -------------------------------------------------------------
a=Image.open(REPO+"gfx/coat_of_arms/colored_emblems/ce_kehillah_menorah_curved.dds").convert("RGBA").getchannel("A"); a=a.crop(a.getbbox())
mw=int(bw*.715); mh=int(mw*a.height/a.width); big=f(a.resize((mw,mh),Image.BICUBIC).filter(ImageFilter.GaussianBlur(mw/a.width*.55)))
m=np.clip((big-108)/40,0,1); pad=8*S; m=np.pad(m,pad)
mx,my=(w-m.shape[1])//2,by+int(bh*.412)-m.shape[0]//2
shadow(m,mx,my,5*S,3*S,7*S,.75); paste(relief(m,mw*.024,1.0,11),m,mx,my)
# flames
def flame(cx_,cy_,s):
    global img
    d=np.hypot((xx-cx_)/(s*3.4),(yy-cy_)/(s*3.6)); img+=np.clip(1-d,0,1)[...,None]**2.2*np.array((120,74,20))
    u=(yy-cy_)/s; half=np.clip(.62*np.sin(np.clip((u+1.55)/2.35,0,1)*np.pi)**1.0*(1.0-.42*np.clip(-u,0,1.6)/1.0*.5),0,1)
    q=np.clip(1.25-np.abs(xx-cx_)/np.maximum(half*s,1e-3),0,1)*(half>.02)
    q=nd.gaussian_filter(np.clip(q*2.2,0,1),.6*S)[...,None]; core=np.clip(1-np.hypot((xx-cx_)/(s*.34),(yy-cy_-s*.2)/(s*.75)),0,1)[...,None]
    img=img*(1-q)+(np.array((255,176,58))*(1-core)+np.array((255,246,205))*core)*q
top=m[pad:pad+int(mh*.02)+2].max(0); lab,n=nd.label(top>.5)
for j in range(1,n+1):
    xs=np.where(lab==j)[0]; flame(mx+xs.mean(),my+pad-mw*.026,mw*.026)
# --- words -------------------------------------------------------------------
def words(text,size,y,font,track=0,depth=None,plain=None):
    ft=ImageFont.truetype("C:/Windows/Fonts/"+font,int(size*S)); widths=[ft.getlength(c) for c in text]
    # keep the font's own kerning
    pos=[ft.getlength(text[:i+1])-ft.getlength(text[i]) + i*track*S for i in range(len(text))]
    tw=pos[-1]+widths[-1]; A,D=ft.getmetrics(); P=int(20*S); im=Image.new("L",(int(tw)+2*P,A+D+2*P)); dr=ImageDraw.Draw(im)
    for c,x in zip(text,pos): dr.text((P+x,P),c,font=ft,fill=255)
    mk=f(im)/255; X=(w-im.width)//2; Y=int(y*S)-P
    shadow(mk,X,Y,6*S,0,4*S,.95); shadow(mk,X,Y,1.5*S,1*S,2*S,.9)
    if plain is None: paste(relief(mk,depth*S,.42,21,True,((120,74,28),(214,164,84),(250,222,156),(255,248,220))),mk,X,Y)
    else: paste(np.ones(mk.shape+(3,),np.float32)*np.array(plain),mk,X,Y)
    return tw
def rule(y,half,gap):
    m=np.zeros((h,w),np.float32); y=int(y*S); t=max(2,int(1.1*S)); fade=np.clip((half*S-np.abs(xx[0]-w/2))/(half*S*.55),0,1)*(np.abs(xx[0]-w/2)>gap*S)
    m[y-t//2:y+t-t//2]=fade; d=np.abs(xx-w/2)+np.abs(yy-y); m=np.maximum(m,(d<6.5*S).astype(np.float32)); m=m[...,None]*.92
    img[:]=img*(1-m)+np.array((214,168,88))*m
if wide:
    words("Jewish Communities",H*.118,H*.672,"BOOKOSB.TTF",2,H*.0046)
    rule(H*.838,W*.21,W*.012)
    words(LINE,H*.040,H*.866,"pala.ttf",1.2,plain=(228,212,182))
else:
    words("Jewish",H*.093,H*.602,"BOOKOSB.TTF",1,H*.0036); words("Communities",H*.093,H*.698,"BOOKOSB.TTF",1,H*.0036)
    rule(H*.832,W*.20,W*.016)
    words(LINE,H*.040,H*.862,"pala.ttf",.6,plain=(228,212,182))
Image.fromarray(np.clip(img,0,255).astype(np.uint8)).resize((W,H),Image.LANCZOS).save(OUT,quality=93)
print(OUT)

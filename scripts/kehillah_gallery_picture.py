"""Cut a screenshot to a finished Workshop picture, with a caption strip in the style of the title card.

    python scripts/kehillah_gallery_picture.py SHOT.png OUT.jpg LEFT TOP WIDTH "One plain line."

LEFT, TOP and WIDTH are fractions of the screenshot (0 to 1); the height follows from the shape of the
picture. The result is 1920x1080 and stays under Steam's 1 MB. Take the screenshot at 2560x1440 and an
interface scale of 1.4, or the game's text is too small to read on the page.
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W,H,B=1920,1080,92; PH=H-B
f=lambda im:np.asarray(im,np.float32)
def band():
    y,x=np.mgrid[0:B,0:W].astype(np.float32); rng=np.random.default_rng(4)
    n=f(Image.fromarray((rng.random((B//3+2,W//3+2))*255).astype(np.uint8)).resize((W,B),Image.BICUBIC))/255-.5
    p=30; u=((x-W/2+p*99)/p)%1-.5; v=((y+(np.floor((x-W/2+p*99)/p)%2)*p*.62)/(p*1.24))%1-.5
    l=np.abs(u)*1.7+np.abs(v)*1.45; d=(((l<.46)&(l>.36))|(l<.18))*.10
    s=np.clip(1.08-.62*np.abs(x-W/2)/(W/2),.4,1.1)*(1-.25*y/B)
    a=np.array((22,72,44),np.float32)*(s*(1+d+n*.16))[...,None]
    g=np.array((206,154,72),np.float32)
    a[0:3]=g*np.array((1.15,.95,.6))[:,None,None]; a[3:5]*=.45; a[9:10]=a[9:10]*.45+g*.45
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))

def main():
    src,out,c=sys.argv[1],sys.argv[2],sys.argv[6]; l,t,w=map(float,sys.argv[3:6])
    im=Image.open(src).convert('RGB'); X,Y=im.size; h=w*(X/Y)/(W/PH)
    if l+w>1.0001 or t+h>1.0001: raise SystemExit(f"The cut leaves the screenshot: right {l+w:.3f}, bottom {t+h:.3f}")
    im=im.crop((round(l*X),round(t*Y),round((l+w)*X),round((t+h)*Y))).resize((W,PH),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.0,45,2))
    font=ImageFont.truetype("C:/Windows/Fonts/pala.ttf",38); b=band(); tw=ImageDraw.Draw(b).textlength(c,font=font)
    if tw>W-120: raise SystemExit("The caption is too long for one line")
    x,y=(W-tw)/2,25; shade=Image.new('L',b.size); ImageDraw.Draw(shade).text((x+1,y+2),c,font=font,fill=230)
    b.paste((0,0,0),(0,0),shade.filter(ImageFilter.GaussianBlur(2))); ImageDraw.Draw(b).text((x,y),c,font=font,fill=(240,222,180))
    o=Image.new('RGB',(W,H)); o.paste(im,(0,0)); o.paste(b,(0,PH))
    for q in range(93,60,-3):
        o.save(out,quality=q,optimize=True,subsampling=0 if q>84 else 2)
        if os.path.getsize(out)<1_000_000: break
    print(out,f"quality {q}, {os.path.getsize(out)//1000} KB")


if __name__ == "__main__":
    main()

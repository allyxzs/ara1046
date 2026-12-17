#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL) reflecting the dark UI."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
TITLE="Drinking Water Guide"; ACCENT="#22d3ee"; BG="#06202b"; HERO="trail"; NUM="1046"
def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def frame(t):
    im=Image.new("RGB",(1200,760),hx(BG)); d=ImageDraw.Draw(im,"RGBA"); a=hx(ACCENT)
    for i in range(6):
        x=(t*260+i*210)%1400-200; y=90+i*105
        d.line([(x,y),(x+170,y)],fill=a+(110,),width=3)
    d.rounded_rectangle([60,50,1140,710],32,fill=(255,255,255,18),outline=(255,255,255,60),width=2)
    d.text((100,85),f"ARA {NUM}",font=font(30),fill=a)
    d.text((100,125),TITLE,font=font(52),fill=(245,248,255))
    d.rounded_rectangle([880,85,1100,140],27,fill=a)
    d.text((915,98),"EN  PT  ES",font=font(26),fill=(10,12,30))
    if HERO=="wind":
        cx,cy=330,450
        for k in range(3):
            ang=t*2.2+k*2.094
            d.line([(cx,cy),(cx+150*math.cos(ang),cy+150*math.sin(ang))],fill=a,width=16)
        d.ellipse([cx-24,cy-24,cx+24,cy+24],fill=(240,171,252))
        pts=[(620+42*v,620-330*min(1,(v/12)**3)) for v in range(13)]
        d.line(pts,fill=a,width=6)
        d.text((620,250),"8.5 m/s",font=font(64),fill=(245,248,255))
    elif HERO=="gauges":
        vals=[("Cl 0.6",.45),("pH 7.2",.72),("NTU 0.8",.3),("Coli 0",.08)]
        for i,(lab,v) in enumerate(vals):
            x=110+i*265; h=int((140+220*v)*(0.75+0.25*math.sin(t*3+i)))
            d.rounded_rectangle([x,620-h,x+200,620],24,fill=a+(210,))
            d.text((x+18,640),lab,font=font(30),fill=(245,248,255))
    elif HERO=="trail":
        steps=["1","2","3","4","5"]
        for i,s in enumerate(steps):
            x=150+i*225; y=430-int(90*math.sin(t*2+i))
            d.ellipse([x-58,y-58,x+58,y+58],fill=a if i<=int(t*5)%6 else (255,255,255,40))
            d.text((x-14,y-26),s,font=font(48),fill=(8,20,30))
            if i<4: d.line([(x+62,y),(x+163,430-int(90*math.sin(t*2+i+1)))],fill=a,width=6)
        d.text((100,620),"filter -> boil -> store -> test",font=font(36),fill=(220,245,255))
    else:
        pts=[(180,320,94),(380,500,81),(560,380,88),(780,280,76),(700,580,58),(300,620,91),(930,470,69),(520,640,85)]
        for i in range(1,6):
            d.line([(100,200+i*90),(1100,200+i*90)],fill=(255,255,255,28),width=1)
            d.line([(100+i*170,220),(100+i*170,680)],fill=(255,255,255,28),width=1)
        for i,(x,y,q) in enumerate(pts):
            r=30+int(8*math.sin(t*4+i))
            d.ellipse([x-r,y-r,x+r,y+r],fill=a,outline=(240,244,255),width=3)
            d.text((x-18,y-16),str(q),font=font(28),fill=(10,12,30))
    return im
os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
frame(0.35).save(os.path.join(ROOT,"assets","print.png"))
frames=[frame(i/12) for i in range(24)]
frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=90,loop=0)
print("assets ok")

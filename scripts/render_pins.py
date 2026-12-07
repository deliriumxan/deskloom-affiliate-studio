#!/usr/bin/env python3
"""Original typography + vector-drawn desk scenes. Does not depict real products."""
from pathlib import Path
import argparse,json
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1]
P={"violet":((17,17,29),(61,42,90),(221,185,255)),
   "sage":((17,29,25),(37,68,61),(204,243,185)),
   "peach":((32,22,29),(93,55,72),(255,196,171)),
   "blue":((18,24,44),(48,69,117),(176,205,255)),
   "lilac":((23,23,42),(79,60,101),(233,189,255)),
   "amber":((34,24,27),(104,62,70),(255,216,157))}
def font(size,bold=False):
 p="/usr/share/fonts/truetype/dejavu/DejaVuSans"+("-Bold" if bold else "")+".ttf"
 try:return ImageFont.truetype(p,size)
 except OSError:return ImageFont.load_default()
def wrap(s,width,draw,f):
 lines=[];row=""
 for word in s.split():
  cand=(row+" "+word).strip()
  if row and draw.textbbox((0,0),cand,font=f)[2]>width:lines.append(row);row=word
  else:row=cand
 if row:lines.append(row)
 return lines
def make(p):
 base,mid,accent=P[p["hue"]]
 im=Image.new("RGB",(1000,1500),base);d=ImageDraw.Draw(im,"RGBA")
 for radius in range(1080,0,-12):
  alpha=max(0,int(16*(1-radius/1080)))
  d.ellipse((570-radius//2,530-radius//2,570+radius//2,530+radius//2),fill=(*mid,alpha))
 d.rounded_rectangle((56,56,944,1444),radius=42,outline=(*accent,95),width=3)
 d.rounded_rectangle((100,104,450,170),radius=34,fill=(*accent,30),outline=(*accent,110),width=2)
 d.text((127,125),p["label"],font=font(24,True),fill=accent)
 y=245
 for line in wrap(p["title"],810,d,font(64,True))[:4]:
  d.text((100,y),line,font=font(64,True),fill=(250,247,246));y+=91
 y+=15
 for line in wrap(p["subtitle"],790,d,font(28))[:2]:
  d.text((103,y),line,font=font(28),fill=accent);y+=43
 # original illustrated desk / monitor scene
 d.rounded_rectangle((134,820,870,1165),radius=32,fill=(10,13,24,255),outline=(*accent,180),width=5)
 d.rounded_rectangle((152,840,850,1139),radius=15,fill=(*mid,255))
 d.ellipse((390,885,590,1085),fill=(*accent,180))
 for j in range(5):
  d.arc((165,860+j*46,850,1080+j*46),0,180,fill=(*accent,85),width=5)
 d.rectangle((480,1162,520,1260),fill=(43,42,60,255))
 d.rounded_rectangle((336,1250,665,1272),radius=11,fill=(92,78,112,255))
 d.rounded_rectangle((95,1292,905,1320),radius=10,fill=(205,154,161,255))
 d.rounded_rectangle((325,1332,670,1386),radius=10,fill=(37,35,53,255),outline=(*accent,155),width=3)
 for r in range(3):
  for c in range(13):
   x=347+c*23;y=1344+r*12
   d.rounded_rectangle((x,y,x+16,y+7),radius=2,fill=(*accent,180))
 d.ellipse((734,1338,781,1390),fill=(*accent,200))
 d.text((100,1411),"DESKLOOM  /  ROOM FOR BETTER IDEAS",font=font(20,True),fill=accent)
 out=R/"generated_pins";out.mkdir(exist_ok=True)
 target=out/(p["slug"]+".png");im.save(target,optimize=True)
 print("Created:",target)
if __name__=="__main__":
 parser=argparse.ArgumentParser();parser.add_argument("--slug");a=parser.parse_args()
 pins=json.loads((R/"data/pins.json").read_text(encoding="utf-8"))
 found=False
 for p in pins:
  if a.slug and p["slug"]!=a.slug:continue
  found=True;make(p)
 if not found:raise SystemExit("Unknown slug")

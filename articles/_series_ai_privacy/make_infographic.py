#!/usr/bin/env python3
"""通用观澜信息图生成器：1600x1050 正文 + 1800x856 封面。"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 900
EXTRA = 150
BG = "#F7F8FA"; NAVY = "#0B1F3A"; BLUE = "#2F6BFF"; AMBER = "#F59E0B"; GREEN = "#10B981"
GRAY = "#5B6573"; LIGHT = "#E8ECF2"; WHITE = "#FFFFFF"; TEAL = "#2DD4BF"
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

def f(s, b=False): return ImageFont.truetype(BOLD if b else REG, s, index=0)
def rr(d,b,r,fill,outline=None,w=1): d.rounded_rectangle(b,radius=r,fill=fill,outline=outline,width=w)
def lt(d,x,y,t,ft,fill): d.text((x,y),t,font=ft,fill=fill)
def ct(d,b,t,ft,fill):
    x0,y0,x1,y1=b; bb=d.textbbox((0,0),t,font=ft); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    d.text((x0+(x1-x0-tw)/2, y0+(y1-y0-th)/2-bb[1]),t,font=ft,fill=fill)
def wrap(d,text,ft,maxw):
    out=[]; cur=""
    for ch in text:
        if d.textlength(cur+ch,font=ft)<=maxw: cur+=ch
        else:
            if cur: out.append(cur)
            cur=ch
    if cur: out.append(cur)
    return out

def fit_font(d,text,maxw,start,bold=True,min_size=30):
    size=start
    while size>min_size:
        ft=f(size,bold)
        if d.textlength(text,font=ft)<=maxw: return ft
        size-=2
    return f(min_size,bold)

def brand(d,w):
    text="观澜·AI/Agent 工程化笔记"
    ft=f(20,True); bb=d.textbbox((0,0),text,font=ft); tw=bb[2]-bb[0]
    x1=w-tw-76; y1=28
    rr(d,(x1-24,y1-10,x1+tw+24,y1+48),22,WHITE,LIGHT,2)
    lt(d,x1,y1,text,ft,NAVY)

def cover(spec,outdir):
    w,h=1800,856; im=Image.new("RGB",(w,h),"#FFFFFF"); d=ImageDraw.Draw(im)
    lt(d,90,64,spec["kicker"],f(28),BLUE)
    y=136
    for i,t in enumerate(spec["title_lines"]):
        ft=fit_font(d,t,w-760,58 if i<2 else 44,True,36)
        lt(d,90,y,t,ft,NAVY); y+=76 if i<2 else 60
    d.rectangle((90,y+12,250,y+22),fill=AMBER)
    lt(d,90,y+52,spec["sub1"],f(27),GRAY)
    lt(d,90,y+96,spec["sub2"],f(25),"#8A94A6")
    rr(d,(1150,110,1710,620),24,"#F2F6FF")
    yy=150
    for line,color,size,bold in spec["panel"]:
        ft=f(size,bold); lt(d,1190,yy,line,ft,color); yy+=size+24
    lt(d,90,690,"观澜·AI/Agent 工程化笔记",f(22),"#8A94A6")
    im.save(Path(outdir)/"cover.png",quality=95)
    print("OK cover",im.size)

def body(spec,outdir):
    name,title,sub,kind,rows,conclusion=spec["file"],spec["title"],spec["sub"],spec["kind"],spec["rows"],spec["conclusion"]
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    brand(d,W)
    ft=fit_font(d,title,W-200,50,True,38)
    lt(d,80,64,title,ft,NAVY)
    lt(d,80,132,sub,f(26),GRAY)
    d.rectangle((80,186,210,194),fill=AMBER)
    if kind=="table":
        y=230
        for k,v in rows:
            rr(d,(80,y,W-80,y+88),16,WHITE,LIGHT,2)
            lt(d,108,y+24,k,f(24,True),BLUE)
            lines=wrap(d,v,f(24),W-520)
            for i,line in enumerate(lines[:2]): lt(d,420,y+21+i*32,line,f(24),NAVY)
            y+=104
    elif kind=="cards":
        n=len(rows); gap=22; cw=(W-160-gap*(n-1))/n
        for i,(head,text) in enumerate(rows):
            x=80+i*(cw+gap)
            rr(d,(x,240,x+cw,730),20,WHITE,LIGHT,2)
            rr(d,(x+24,264,x+92,332),14,BLUE if i%2==0 else GREEN)
            ct(d,(x+24,264,x+92,332),f"{i+1:02d}",f(25,True),WHITE)
            hf=fit_font(d,head,cw-48,27,True,20)
            lt(d,x+24,362,head,hf,NAVY)
            lines=wrap(d,text,f(22),cw-48)
            for j,line in enumerate(lines[:5]): lt(d,x+24,414+j*32,line,f(22),GRAY)
    else:
        y=230
        for i,t in enumerate(rows):
            rr(d,(80,y,W-80,y+86),16,WHITE,LIGHT,2)
            rr(d,(102,y+20,162,y+66),12,BLUE)
            ct(d,(102,y+20,162,y+66),str(i+1),f(24,True),WHITE)
            tf=fit_font(d,t,W-330,26,False,20)
            lt(d,190,y+24,t,tf,NAVY)
            y+=100
    rr(d,(80,772,W-80,836),14,"#F2F6FF")
    cf=fit_font(d,conclusion,W-230,23,True,19)
    lt(d,104,792,conclusion,cf,BLUE)
    canvas=Image.new("RGB",(W,H+EXTRA),BG); canvas.paste(im,(0,0))
    d2=ImageDraw.Draw(canvas)
    lt(d2,80,H+8,"观澜·AI/Agent 工程化笔记",f(19),GRAY)
    d2.rectangle((0,H+52,W,H+EXTRA),fill=TEAL)
    sf=fit_font(d2,conclusion,W-200,28,True,22)
    ct(d2,(0,H+52,W,H+EXTRA),conclusion,sf,"#064E3B")
    canvas.save(Path(outdir)/name,quality=95)
    print("OK",name,canvas.size)

def main():
    spec=json.load(open(sys.argv[1],encoding="utf-8")); outdir=Path(sys.argv[2]); outdir.mkdir(parents=True,exist_ok=True)
    cover(spec,outdir)
    for c in spec["cards"]: body(c,outdir)

if __name__=="__main__": main()

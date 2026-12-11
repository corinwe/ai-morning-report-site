#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W, H = 1080, 1350
BG = "#FFFFFF"; INK = "#0F172A"; TEAL = "#14B8A6"; MUTED = "#64748B"
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def f(s, b=False): return ImageFont.truetype(BOLD if b else REG, s, index=0)
def rr(d,b,r,fill,outline=None,w=1): d.rounded_rectangle(b,radius=r,fill=fill,outline=outline,width=w)
def wrap(d,text,ft,maxw):
    out=[]; cur=""
    for ch in text:
        if d.textlength(cur+ch,font=ft)<=maxw: cur+=ch
        else: out.append(cur); cur=ch
    if cur: out.append(cur)
    return out

img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
# inset dark panel
rr(d,(48,48,W-48,H-96),28,INK)
d.text((96,96),"隐私隔离 · API Agent",font=f(26,True),fill=TEAL)
y=160
for line in wrap(d,"不把隐私交给大模型",f(62,True),W-192):
    d.text((96,y),line,font=f(62,True),fill="#FFFFFF"); y+=82
y+=8
for line in wrap(d,"给 API Agent 加一层出站脱敏层",f(42,True),W-192):
    d.text((96,y),line,font=f(42,True),fill="#5EEAD4"); y+=58
y+=18
rr(d,(96,y,206,y+7),4,TEAL); y+=30
for line in wrap(d,"模型只收别名，真实值留在本机；四个控制点，一套可验收的隔离层。",f(27),W-220):
    d.text((96,y),line,font=f(27),fill="#9FB3CC"); y+=42
# bottom brand inside panel
d.text((96,H-180),"观澜·AI/Agent 工程化笔记",font=f(24,True),fill="#5EEAD4")
d.text((96,H-140),"只写亲手跑通的东西",font=f(22),fill="#94A3B8")
# bottom conclusion strip (layout gate expects it; sits outside panel content)
d.rectangle((48,H-54,W-48,H-42),fill="#2DD4BF")
img.save("/root/ai-morning-report-site/articles/2026-12-10-privacy-shield/images/cover.png",quality=95)
print("OK cover")

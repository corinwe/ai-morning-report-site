#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W, H = 1600, 900
BG = "#F7F8FA"; NAVY = "#0B1F3A"; BLUE = "#2F6BFF"; AMBER = "#F59E0B"
GRAY = "#5B6573"; LIGHT = "#E8ECF2"; WHITE = "#FFFFFF"
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def f(s,b=False): return ImageFont.truetype(BOLD if b else REG, s, index=0)
def rr(d,b,r,fill,outline=None,w=1): d.rounded_rectangle(b,radius=r,fill=fill,outline=outline,width=w)
def ct(d,b,t,ft,fill):
    x0,y0,x1,y1=b; bb=d.textbbox((0,0),t,font=ft); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    d.text((x0+(x1-x0-tw)/2, y0+(y1-y0-th)/2-bb[1]), t, font=ft, fill=fill)
def lt(d,x,y,t,ft,fill): d.text((x,y),t,font=ft,fill=fill)
def footer(d,t): lt(d,80,H-55,t,f(20),GRAY)

out=Path("/root/ai-morning-report-site/articles/2026-12-09-agentic-token/images-en"); out.mkdir(parents=True,exist_ok=True)

# Fig 1
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
lt(d,80,65,"Agentic share of tokens: 19% → 79% in one year",f(44,True),NAVY)
lt(d,80,128,"Share of tokens sent by OpenRouter agentic API keys; Dec 2025 → Nov 2026",f(24),GRAY)
base=720; bw=250; x1,x2=300,1040
h1=160; rr(d,(x1,base-h1,x1+bw,base),18,"#C9D3E3")
ct(d,(x1,base-h1-66,x1+bw,base-h1-8),"19%",f(54,True),NAVY)
ct(d,(x1,base+18,x1+bw,base+62),"Dec 2025",f(24),GRAY)
h2=520; rr(d,(x2,base-h2,x2+bw,base),18,BLUE)
ct(d,(x2,base-h2-78,x2+bw,base-h2-12),"79%",f(54,True),BLUE)
ct(d,(x2,base+18,x2+bw,base+62),"Nov 2026",f(26),GRAY)
d.line((x1+bw+45,base-95,x2-40,base-95),fill=AMBER,width=8)
d.polygon([(x2-40,base-95),(x2-70,base-113),(x2-70,base-77)],fill=AMBER)
lt(d,665,545,"4.2×",f(42,True),AMBER); lt(d,590,600,"in one year",f(24),GRAY)
rr(d,(1260,250,1540,530),24,WHITE,LIGHT,2)
ct(d,(1270,280,1530,350),"86,200",f(42,True),NAVY)
ct(d,(1270,360,1530,400),"tokens / request",f(18),GRAY)
ct(d,(1270,430,1530,475),"24× human",f(26,True),AMBER)
footer(d,"Source: OpenRouter State of AI 2026; Guanlan AI Morning Report 2026-12-09")
img.save(out/"fig1-agentic-token-share.png",quality=95)

# Fig 2
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
lt(d,80,65,"Agent economics: usage up, unit price down",f(48,True),NAVY)
lt(d,80,128,"Full-year 2026; agent requests carry far more context than human chats",f(24),GRAY)
cards=[("25×","annual token growth",BLUE),("9×","annual spend growth","#10B981"),("-84%","price per token",AMBER),("73%","open-source token share",NAVY)]
x0,y0,cw,ch,gap=90,250,330,300,30
for i,(big,label,color) in enumerate(cards):
    x=x0+i*(cw+gap); rr(d,(x,y0,x+cw,y0+ch),26,WHITE,LIGHT,2)
    ct(d,(x,y0+42,x+cw,y0+138),big,f(60,True),color)
    ct(d,(x,y0+165,x+cw,y0+215),label,f(20),GRAY)
rr(d,(90,620,1510,790),24,NAVY)
lt(d,130,655,"Unit price fell 84%, but one agent request still consumes 86,200 tokens",f(28,True),WHITE)
lt(d,130,712,"The cost problem is not the price. It is task-level context, retries and verification.",f(22),"#C9D3E3")
footer(d,"Source: OpenRouter State of AI 2026; Guanlan AI Morning Report 2026-12-09")
img.save(out/"fig2-agent-economics.png",quality=95)

# Fig 3
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
lt(d,80,65,"Three gates before an agent reaches production",f(44,True),NAVY)
lt(d,80,128,"Stronger capability demands stronger engineering constraints",f(24),GRAY)
items=[("01","Security & permissions","Least privilege, sandboxing,\nhuman approval",BLUE),
       ("02","Cost & context","86,200 tokens/request;\ncontext, caching, routing, evals",AMBER),
       ("03","Accountability","Evidence for every claim;\nauditable, reversible, attributable","#10B981")]
y=260
for num,title,desc,color in items:
    rr(d,(90,y,1510,y+175),24,WHITE,LIGHT,2)
    rr(d,(120,y+35,220,y+140),18,color); ct(d,(120,y+35,220,y+140),num,f(38,True),WHITE)
    lt(d,260,y+30,title,f(34,True),NAVY)
    for j,line in enumerate(desc.split("\n")): lt(d,260,y+92+j*34,line,f(23),GRAY)
    y+=205
footer(d,"Guanlan AI Morning Report 2026-12-09 | Anthropic, Microsoft, OpenRouter")
img.save(out/"fig3-three-gates.png",quality=95)

# Fig 4
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
lt(d,80,65,"From chat to agent: the difference is the loop",f(48,True),NAVY)
lt(d,80,128,"Chat delivers text; an agent delivers a verifiable result",f(24),GRAY)
rr(d,(90,240,720,765),26,WHITE,LIGHT,2)
lt(d,130,275,"Chat",f(38,True),NAVY); lt(d,130,340,"Prompt",f(26),GRAY)
rr(d,(130,395,680,470),16,"#EEF3FF"); ct(d,(130,395,680,470),"User question",f(26,True),BLUE)
d.line((405,470,405,530),fill=BLUE,width=6); d.polygon([(405,530),(390,505),(420,505)],fill=BLUE)
rr(d,(130,530,680,605),16,"#EEF3FF"); ct(d,(130,530,680,605),"Model answer",f(26,True),BLUE)
lt(d,130,650,"Ends with text",f(24,True),GRAY)
rr(d,(760,240,1510,765),26,NAVY)
lt(d,800,275,"Agent",f(38,True),WHITE)
steps=["Goal","Plan","Act","Observe","Verify","Audit"]; sx,sy=820,380
for i,s in enumerate(steps):
    x=sx+(i%3)*210; y=sy+(i//3)*150
    rr(d,(x,y,x+170,y+88),16,"#17335A"); ct(d,(x,y,x+170,y+88),s,f(24,True),WHITE)
    if i<len(steps)-1:
        if i%3<2: d.line((x+170,y+44,x+205,y+44),fill=AMBER,width=5)
        else: d.line((x+85,y+88,x+85,y+112),fill=AMBER,width=5)
lt(d,800,690,"Loop: result + evidence + rollback",f(24,True),"#C9D3E3")
footer(d,"Guanlan AI Morning Report 2026-12-09 | The product logic of the agent year")
img.save(out/"fig4-chat-vs-agent.png",quality=95)
print("done", sorted(p.name for p in out.glob("*.png")))

#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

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
        else: out.append(cur); cur=ch
    if cur: out.append(cur)
    return out
def brand(d,w):
    text="观澜·AI/Agent 工程化笔记"
    ft=f(20,True); bb=d.textbbox((0,0),text,font=ft); tw=bb[2]-bb[0]
    x1=w-tw-76; y1=28
    rr(d,(x1-24,y1-10,x1+tw+24,y1+48),22,WHITE,LIGHT,2)
    lt(d,x1,y1,text,ft,NAVY)
def body(name,title,sub,kind,rows,conclusion):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    brand(d,W)
    lt(d,80,64,title,f(50,True),NAVY)
    lt(d,80,132,sub,f(26),GRAY)
    d.rectangle((80,186,210,194),fill=AMBER)
    if kind=="table":
        y=240
        for k,v in rows:
            rr(d,(80,y,W-80,y+92),16,WHITE,LIGHT,2)
            lt(d,110,y+24,k,f(26,True),BLUE)
            lines=wrap(d,v,f(25),W-430)
            for i,line in enumerate(lines[:2]): lt(d,430,y+22+i*34,line,f(25),NAVY)
            y+=108
    elif kind=="cards":
        n=len(rows); gap=22; cw=(W-160-gap*(n-1))/n
        for i,(head,body) in enumerate(rows):
            x=80+i*(cw+gap)
            rr(d,(x,245,x+cw,720),20,WHITE,LIGHT,2)
            rr(d,(x+26,270,x+96,340),14,BLUE if i%2==0 else GREEN)
            ct(d,(x+26,270,x+96,340),f"{i+1:02d}",f(26,True),WHITE)
            lt(d,x+26,370,head,f(28,True),NAVY)
            lines=wrap(d,body,f(23),cw-52)
            for j,line in enumerate(lines[:4]): lt(d,x+26,425+j*34,line,f(23),GRAY)
    else: # steps
        y=240
        for i,t in enumerate(rows):
            rr(d,(80,y,W-80,y+86),16,WHITE,LIGHT,2)
            rr(d,(102,y+20,162,y+66),12,BLUE)
            ct(d,(102,y+20,162,y+66),str(i+1),f(24,True),WHITE)
            lt(d,190,y+24,t,f(26),NAVY)
            y+=102
    # note
    rr(d,(80,780,W-80,842),14,"#F2F6FF")
    lt(d,104,802,conclusion,f(23,True),BLUE)
    # append bottom strip
    canvas=Image.new("RGB",(W,H+EXTRA),BG); canvas.paste(im,(0,0))
    d2=ImageDraw.Draw(canvas)
    lt(d2,80,H+10,"本文实测 · privacy-shield v0.1.0",f(20),GRAY)
    d2.rectangle((0,H+56,W,H+EXTRA),fill=TEAL)
    ct(d2,(0,H+56,W,H+EXTRA),conclusion,f(28,True),"#064E3B")
    canvas.save(Path("/root/ai-morning-report-site/articles/2026-12-10-privacy-shield/images")/name,quality=95)
    print("OK",name,canvas.size)

# cover in same 1800x856 style as previous article
def cover():
    w,h=1800,856; im=Image.new("RGB",(w,h),"#FFFFFF"); d=ImageDraw.Draw(im)
    lt(d,90,70,"隐私隔离 · API Agent",f(28),BLUE)
    lines=["不把隐私交给","大模型","给 API Agent 加一层","出站脱敏层"]
    y=140
    for i,t in enumerate(lines):
        lt(d,90,y,t,f(60 if i<2 else 46,True),NAVY); y+=84 if i<2 else 64
    d.rectangle((90,485,250,495),fill=AMBER)
    lt(d,90,525,"模型只收别名，真实值留在本机。",f(27),GRAY)
    lt(d,90,570,"四个控制点，一套可验收的出站隔离层。",f(25),"#8A94A6")
    rr(d,(1160,120,1710,610),24,"#F2F6FF")
    lt(d,1200,160,"8/8",f(90,True),BLUE)
    lt(d,1200,275,"验收全过",f(28,True),NAVY)
    lt(d,1200,330,"P1–P8",f(28,True),NAVY)
    lt(d,1200,390,"请求 / 工具 / 结果 / 输出",f(24),GRAY)
    lt(d,1200,440,"fail-closed",f(24),AMBER)
    lt(d,1200,490,"别名 = 最小暴露面",f(24),GRAY)
    lt(d,90,700,"观澜·AI/Agent 工程化笔记",f(22),"#8A94A6")
    im.save("/root/ai-morning-report-site/articles/2026-12-10-privacy-shield/images/cover.png",quality=95)
    print("OK cover",im.size)

cover()
body("card1-model-sees.png","模型收到的不是原文","请求出站前，真实值已经换成了别名","table",[
 ("真实值","姓名 / 电话 / 客户 / 运价"),
 ("模型看到","人物A / 电话A / 机构A / 金额A"),
 ("本机保留","加密映射库，工具执行时还原"),
 ("关键","模型不知道是谁，工具能办对事")],
 "模型只拿别名，工具在本机还原。")
body("card2-four-hops.png","四个控制点","少一个，闭环就漏","cards",[
 ("请求替换","messages / system / tools 里的敏感值"),
 ("工具还原","执行前把参数换回真实值"),
 ("结果再脱敏","工具结果返回模型前再替换"),
 ("输出还原","回复用户前恢复真实值")],
 "少一个控制点，闭环就漏。")
body("card3-alias-collision.png","别名撞名，最危险","以为替换了，其实真名漏了过去","table",[
 ("问题","别名和真实联系人同名"),
 ("后果","历史别名被保护，真名漏检"),
 ("修复一","改用不携带姓名信息的合成代号"),
 ("修复二","整请求先扫人名，再统一分配")],
 "别让别名和真名相等。")
body("card4-fail-closed.png","失败要关闭，不是放行","脱敏器异常时的默认动作","cards",[
 ("正常","替换后发送"),
 ("脱敏异常","阻断请求，不发送原文"),
 ("结果异常","不回传原文给模型"),
 ("原则","可见失败 > 静默泄露")],
 "可见失败，好过静默泄露。")
body("card5-verification.png","8 项验收，全过才开","请求、工具、结果、输出四个方向","table",[
 ("P1–P2","姓名/电话/邮箱/证件；公司/金额/合同/密钥"),
 ("P3–P4","请求体无原文；工具参数能还原"),
 ("P5–P6","工具结果再脱敏；最终输出还原"),
 ("P7–P8","业务规则胶囊；插件注册")],
 "四个方向都要闭环。")
body("card6-boundaries.png","边界：它不是银弹","能验证的写进验收，不能验证的写进边界","cards",[
 ("图片","暂不做图像脱敏，视觉不关闭"),
 ("工具外发","搜索/浏览器/邮件会拿到还原值"),
 ("供应商留存","取决于合同，本机无法证明删除"),
 ("识别漏检","生僻名、外文名、简称要补词典")],
 "能验证的写进验收，不能验证的写进边界。")
body("card7-start.png","怎么开始","不需要先买 GPU，也不需要本地大模型","steps",[
 "盘点 system prompt / memory / 工具参数",
 "建家人、客户、代理、供应商词典",
 "加中间件，先 observe 只统计",
 "合成样本验收，再切 enforce",
 "小流量观察误杀和漏检"],
 "先 observe，再 enforce。")

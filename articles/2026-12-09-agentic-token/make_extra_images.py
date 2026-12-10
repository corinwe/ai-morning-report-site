#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W, H = 1600, 900
BG = "#F7F8FA"; NAVY = "#0B1F3A"; BLUE = "#2F6BFF"; AMBER = "#F59E0B"
GREEN = "#10B981"; GRAY = "#5B6573"; LIGHT = "#E8ECF2"; WHITE = "#FFFFFF"
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def f(s, b=False): return ImageFont.truetype(BOLD if b else REG, s, index=0)
def rr(d, b, r, fill, outline=None, w=1): d.rounded_rectangle(b, radius=r, fill=fill, outline=outline, width=w)
def ct(d, b, t, ft, fill):
    x0,y0,x1,y1=b; bb=d.textbbox((0,0),t,font=ft); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    d.text((x0+(x1-x0-tw)/2, y0+(y1-y0-th)/2-bb[1]), t, font=ft, fill=fill)
def lt(d,x,y,t,ft,fill): d.text((x,y),t,font=ft,fill=fill)

out = Path("/root/ai-morning-report-site/articles/2026-12-09-agentic-token/images")
out.mkdir(parents=True, exist_ok=True)

# Fig 5: three signals
img = Image.new("RGB", (W,H), BG); d = ImageDraw.Draw(img)
lt(d,80,65,"同一天的三条信号，指向同一个缺口",f(46,True),NAVY)
lt(d,80,128,"能力越界、责任上移、创造者下放——三条新闻，一个结论",f(24),GRAY)
cards = [
    ("01","Anthropic","限制 Claude 用于破解\n广泛部署的密码学系统","模型能力有边界",BLUE),
    ("02","Microsoft","Brad Smith：AI 正在失控\n呼吁 2027 上半年安全立法","企业治理要上移",AMBER),
    ("03","Knuth / HN","“田野 Vibe 编程”：生态学家、\n农场经理用 Agent 自建工具","创造者下放到懂业务的人",GREEN),
]
x0,y0,cw,gap=90,245,450,30
for i,(num,who,what,why,color) in enumerate(cards):
    x=x0+i*(cw+gap)
    rr(d,(x,y0,x+cw,y0+430),24,WHITE,LIGHT,2)
    rr(d,(x+30,y0+30,x+110,y0+105),16,color); ct(d,(x+30,y0+30,x+110,y0+105),num,f(30,True),WHITE)
    lt(d,x+130,y0+30,who,f(28,True),NAVY)
    for j,line in enumerate(what.split("\n")): lt(d,x+30,y0+150+j*40,line,f(23),GRAY)
    rr(d,(x+30,y0+330,x+cw-30,y0+390),14,"#F2F6FF")
    ct(d,(x+30,y0+330,x+cw-30,y0+390),why,f(21,True),color)
lt(d,80,760,"同一周：模型更强，但“能不能被信任地执行”成为主问题。",f(26,True),NAVY)
img.save(out/"fig5-three-signals.png", quality=95)

# Fig 6: scoreboard
img = Image.new("RGB", (W,H), BG); d = ImageDraw.Draw(img)
lt(d,80,65,"Chat 和 Agent 的记分牌不是同一张",f(48,True),NAVY)
lt(d,80,128,"一个卖注意力，一个卖结果；指标必须分开",f(24),GRAY)
rr(d,(90,240,760,720),26,WHITE,LIGHT,2)
lt(d,140,275,"Chat",f(40,True),NAVY)
chat = ["DAU / 会话数","回答质量","点击率 / 停留","用户满意度"]
for i,t in enumerate(chat):
    lt(d,140,350+i*72,"•  "+t,f(28),GRAY)
rr(d,(840,240,1510,720),26,NAVY)
lt(d,890,275,"Agent",f(40,True),WHITE)
agent = ["任务完成率","单任务成本","人工接管率","审计覆盖率"]
for i,t in enumerate(agent):
    lt(d,890,350+i*72,"•  "+t,f(28),WHITE)
lt(d,90,780,"Chat 的“好”是感觉；Agent 的“好”是可验证的结果。",f(26,True),BLUE)
img.save(out/"fig6-scoreboard.png", quality=95)

# Fig 7: where opportunity is not
img = Image.new("RGB", (W,H), BG); d = ImageDraw.Draw(img)
lt(d,80,65,"机会不在通用 Personal Agent",f(48,True),NAVY)
lt(d,80,128,"平台用分发、身份和默认入口打仗；创业者要避开正面战场",f(24),GRAY)
rr(d,(90,240,670,720),26,"#FFF7ED",AMBER,2)
lt(d,130,275,"不要做",f(32,True),AMBER)
for i,t in enumerate(["通用个人助理","靠“更聪明”做差异","没有行业数据的入口","补贴换活跃"]):
    lt(d,130,355+i*78,"•  "+t,f(25),GRAY)
rr(d,(720,240,1510,720),26,WHITE,LIGHT,2)
lt(d,760,275,"可以做",f(32,True),GREEN)
for i,t in enumerate(["垂直行业 Agent：入驻、培训、交付","推理效率：把单任务成本打下来","Agent 安全 / 评测 / 监控","AI 数字人 + Agent 的业务闭环"]):
    lt(d,760,355+i*78,"•  "+t,f(24),GRAY)
lt(d,90,780,"护城河不是模型，是行业语义 + 数据 + 证据链。",f(26,True),NAVY)
img.save(out/"fig7-opportunity.png", quality=95)

# Fig 8: four moves
img = Image.new("RGB", (W,H), BG); d = ImageDraw.Draw(img)
lt(d,80,65,"四个工程动作，把 Agent 从 Demo 推到生产",f(44,True),NAVY)
lt(d,80,128,"不是再改一版提示词，而是补四个工程件",f(24),GRAY)
items = [
    ("01","把“完成”定义成任务结果","完成率 / 单任务成本 / 时延 / 接管率"),
    ("02","权限与审计第一天就建","工具注册表 / 最小权限 / 审批 / 日志"),
    ("03","把上下文当预算管理","检索 / 摘要 / 缓存 / 路由 / 拆任务"),
    ("04","建立评测集","20–50 个 golden tasks / 回归 / 红队"),
]
y=230
for i,(num,title,desc) in enumerate(items):
    rr(d,(90,y,1510,y+140),22,WHITE,LIGHT,2)
    rr(d,(120,y+35,205,y+105),14,BLUE); ct(d,(120,y+35,205,y+105),num,f(28,True),WHITE)
    lt(d,240,y+28,title,f(28,True),NAVY); lt(d,240,y+82,desc,f(23),GRAY)
    y+=160
lt(d,90,790,"先定义完成，再谈自动化。",f(28,True),AMBER)
img.save(out/"fig8-four-moves.png", quality=95)

# Fig 9: cost formula
img = Image.new("RGB", (W,H), BG); d = ImageDraw.Draw(img)
lt(d,80,65,"别只看 token 单价，算“单任务成本”",f(46,True),NAVY)
lt(d,80,128,"一个能跑的成本模型，比一轮模型选型争论更有用",f(24),GRAY)
rr(d,(90,235,1510,560),26,NAVY)
lt(d,130,275,"cost_per_completed_task",f(32,True),WHITE)
lt(d,130,345,"= tokens / 1M × price × attempts",f(28),WHITE)
lt(d,130,405,"+ human_minutes / 60 × hourly_rate",f(28),WHITE)
lt(d,130,480,"示例：86,200 tokens · 2.5 元/M · 1.4 次 · 12 分钟 · 120 元/时",f(22),"#C9D3E3")
rr(d,(90,610,760,760),22,WHITE,LIGHT,2)
lt(d,125,640,"便宜但失败 3 次",f(26,True),AMBER)
lt(d,125,700,"可能比贵但一次做对更贵",f(22),GRAY)
rr(d,(840,610,1510,760),22,WHITE,LIGHT,2)
lt(d,875,640,"优化单位是任务",f(26,True),GREEN)
lt(d,875,700,"不是 token，也不是单次调用",f(22),GRAY)
img.save(out/"fig9-cost.png", quality=95)

# Fig 10: year of proof
img = Image.new("RGB", (W,H), BG); d = ImageDraw.Draw(img)
lt(d,80,65,"2027：从“能回答”到“能交付”",f(48,True),NAVY)
lt(d,80,128,"Agent 的终局不是更像人，而是更可验证",f(24),GRAY)
qs = [("它做了什么？","动作与结果"),("为什么这么做？","依据与决策链"),("能证明、能撤回吗？","证据与回滚")]
x0=90
for i,(q,a) in enumerate(qs):
    x=x0+i*510
    rr(d,(x,260,x+460,560),24,WHITE,LIGHT,2)
    ct(d,(x+20,300,x+440,370),q,f(32,True),NAVY)
    ct(d,(x+20,410,x+440,470),a,f(24),GRAY)
lt(d,90,650,"模型是发动机，Agent 是车，任务是路。",f(34,True),BLUE)
lt(d,90,710,"能完整走完一趟的人，才有资格进入 2027。",f(28),GRAY)
img.save(out/"fig10-year-of-proof.png", quality=95)

print("extra images", sorted(p.name for p in out.glob("fig[5-9]*.png")) + sorted(p.name for p in out.glob("fig10*.png")))

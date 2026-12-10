#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W, H = 1600, 900
BG = "#F7F8FA"
NAVY = "#0B1F3A"
BLUE = "#2F6BFF"
AMBER = "#F59E0B"
GREEN = "#10B981"
GRAY = "#5B6573"
LIGHT = "#E8ECF2"
WHITE = "#FFFFFF"

FONT_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size, index=0)

def rounded(draw, box, r, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def center_text(draw, box, text, f, fill):
    x0,y0,x1,y1=box
    b=draw.textbbox((0,0), text, font=f)
    tw,th=b[2]-b[0],b[3]-b[1]
    draw.text((x0+(x1-x0-tw)/2, y0+(y1-y0-th)/2-b[1]), text, font=f, fill=fill)

def left_text(draw, x, y, text, f, fill):
    draw.text((x,y), text, font=f, fill=fill)

def footer(draw, text):
    left_text(draw, 80, H-60, text, font(22), GRAY)

out = Path("/root/ai-morning-report-site/articles/2026-12-09-agentic-token/images")
out.mkdir(parents=True, exist_ok=True)

# Fig 1: 19% -> 79%
img = Image.new("RGB", (W,H), BG)
d = ImageDraw.Draw(img)
left_text(d, 80, 70, "Agentic Token 占比：一年从 19% 到 79%", font(52, True), NAVY)
left_text(d, 80, 140, "按 OpenRouter Agentic API key 发送的 token 计；2025-12 → 2026-11", font(26), GRAY)

# chart area
base_y = 720
bar_w = 260
x1, x2 = 300, 1040
# 2025 bar
h1 = 160
rounded(d, (x1, base_y-h1, x1+bar_w, base_y), 18, "#C9D3E3")
center_text(d, (x1, base_y-h1-70, x1+bar_w, base_y-h1-10), "19%", font(56, True), NAVY)
center_text(d, (x1, base_y+20, x1+bar_w, base_y+70), "2025-12", font(26), GRAY)
# 2026 bar
h2 = 520
rounded(d, (x2, base_y-h2, x2+bar_w, base_y), 18, BLUE)
center_text(d, (x2, base_y-h2-80, x2+bar_w, base_y-h2-15), "79%", font(56, True), BLUE)
center_text(d, (x2, base_y+20, x2+bar_w, base_y+70), "2026-11", font(26), GRAY)
# arrow
d.line((x1+bar_w+50, base_y-90, x2-40, base_y-90), fill=AMBER, width=8)
d.polygon([(x2-40, base_y-90), (x2-70, base_y-108), (x2-70, base_y-72)], fill=AMBER)
left_text(d, 690, 560, "4.2×", font(40, True), AMBER)
left_text(d, 630, 610, "一年翻 4 倍", font(24), GRAY)
# key stat
rounded(d, (1300, 250, 1500, 520), 24, WHITE, LIGHT, 2)
center_text(d, (1310, 280, 1490, 350), "86,200", font(46, True), NAVY)
center_text(d, (1310, 360, 1490, 400), "tokens / 请求", font(22), GRAY)
center_text(d, (1310, 430, 1490, 470), "24× 人类", font(28, True), AMBER)
footer(d, "数据来源：OpenRouter State of AI 2026；观澜 AI 晨报 2026-12-09")
img.save(out/"fig1-agentic-token-share.png", quality=95)

# Fig 2: economics stat cards
img = Image.new("RGB", (W,H), BG)
d = ImageDraw.Draw(img)
left_text(d, 80, 70, "Agent 经济学：用量暴涨，单价暴跌", font(52, True), NAVY)
left_text(d, 80, 140, "2026 年全年变化；Agent 请求的平均上下文远大于人类对话", font(26), GRAY)
cards = [
    ("25×", "全年 token 增长", BLUE),
    ("9×", "全年支出增长", GREEN),
    ("-84%", "单位 token 均价", AMBER),
    ("73%", "开源模型 token 占比", NAVY),
]
x0, y0, cw, ch, gap = 90, 260, 330, 300, 30
for i,(big,label,color) in enumerate(cards):
    x = x0 + i*(cw+gap)
    rounded(d, (x,y0,x+cw,y0+ch), 26, WHITE, LIGHT, 2)
    center_text(d, (x, y0+45, x+cw, y0+140), big, font(64, True), color)
    center_text(d, (x, y0+165, x+cw, y0+215), label, font(24), GRAY)
# bottom insight
rounded(d, (90, 630, 1510, 790), 24, NAVY)
left_text(d, 130, 665, "单价下降 84%，但 Agent 单次请求消耗 86,200 tokens", font(32, True), WHITE)
left_text(d, 130, 720, "成本问题不在单价，而在任务级的上下文、重试与验证。", font(26), "#C9D3E3")
footer(d, "数据来源：OpenRouter State of AI 2026；观澜 AI 晨报 2026-12-09")
img.save(out/"fig2-agent-economics.png", quality=95)

# Fig 3: three gates
img = Image.new("RGB", (W,H), BG)
d = ImageDraw.Draw(img)
left_text(d, 80, 70, "Agent 落地的三道闸门", font(52, True), NAVY)
left_text(d, 80, 140, "能力越强，越需要工程约束；这三件事决定 Agent 能不能进生产", font(26), GRAY)
items = [
    ("01", "安全与权限", "Agent 能执行动作，就必须有\n最小权限、沙箱、人工确认", BLUE),
    ("02", "成本与上下文", "86,200 tokens/请求；\n上下文工程、缓存、路由、验证", AMBER),
    ("03", "责任与可验证", "每个结论要有证据链；\n可审计、可回滚、可追责", GREEN),
]
y = 270
for num,title,desc,color in items:
    rounded(d, (90, y, 1510, y+170), 24, WHITE, LIGHT, 2)
    rounded(d, (120, y+35, 220, y+135), 18, color)
    center_text(d, (120, y+35, 220, y+135), num, font(40, True), WHITE)
    left_text(d, 260, y+35, title, font(38, True), NAVY)
    # multiline
    for j,line in enumerate(desc.split("\n")):
        left_text(d, 260, y+92+j*36, line, font(26), GRAY)
    y += 200
footer(d, "观澜 AI 晨报 2026-12-09｜Anthropic 限权、Microsoft 预警、OpenRouter 数据")
img.save(out/"fig3-three-gates.png", quality=95)

# Fig 4: chat vs agent loop
img = Image.new("RGB", (W,H), BG)
d = ImageDraw.Draw(img)
left_text(d, 80, 70, "从 Chat 到 Agent：差别不在模型，而在闭环", font(52, True), NAVY)
left_text(d, 80, 140, "Chat 交付一段文字；Agent 交付一个可验证的结果", font(26), GRAY)
# left panel
rounded(d, (90, 250, 720, 760), 26, WHITE, LIGHT, 2)
left_text(d, 130, 285, "Chat", font(40, True), NAVY)
left_text(d, 130, 350, "Prompt", font(28), GRAY)
rounded(d, (130, 400, 680, 480), 16, "#EEF3FF")
center_text(d, (130, 400, 680, 480), "用户提问", font(28, True), BLUE)
d.line((405, 480, 405, 540), fill=BLUE, width=6)
d.polygon([(405,540),(390,515),(420,515)], fill=BLUE)
rounded(d, (130, 540, 680, 620), 16, "#EEF3FF")
center_text(d, (130, 540, 680, 620), "模型回答", font(28, True), BLUE)
left_text(d, 130, 660, "结束：一段文本", font(26, True), GRAY)
# right panel
rounded(d, (760, 250, 1510, 760), 26, NAVY)
left_text(d, 800, 285, "Agent", font(40, True), WHITE)
steps = ["目标", "计划", "执行", "观察", "验证", "审计"]
sx, sy = 820, 380
for i,s in enumerate(steps):
    x = sx + (i%3)*210
    y = sy + (i//3)*150
    rounded(d, (x, y, x+170, y+90), 16, "#17335A")
    center_text(d, (x, y, x+170, y+90), s, font(28, True), WHITE)
    if i < len(steps)-1:
        # simple arrows
        if i%3 < 2:
            d.line((x+170, y+45, x+205, y+45), fill=AMBER, width=5)
        else:
            d.line((x+85, y+90, x+85, y+115), fill=AMBER, width=5)
left_text(d, 800, 690, "闭环：结果 + 证据 + 可回滚", font(26, True), "#C9D3E3")
footer(d, "观澜 AI 晨报 2026-12-09｜Agent 落地年的产品逻辑")
img.save(out/"fig4-chat-vs-agent.png", quality=95)

print("generated", sorted(p.name for p in out.glob("*.png")))

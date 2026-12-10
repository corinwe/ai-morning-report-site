from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W, H = 1800, 766
BG = "#FFFFFF"
NAVY = "#0B1F3A"
BLUE = "#2F6BFF"
AMBER = "#F59E0B"
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

def f(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size, index=0)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
d.text((90, 80), "观澜 AI 晨报 · 2026-12-09", font=f(28), fill=BLUE)
lines = ["当 79% 的 Token", "交给 Agent", "AI 竞争开始从“模型”", "转向“任务闭环”"]
y = 145
for i, line in enumerate(lines):
    d.text((90, y), line, font=f(60 if i < 3 else 48, True), fill=NAVY)
    y += 86 if i < 3 else 0
d.rectangle((90, 500, 250, 510), fill=AMBER)
d.text((90, 540), "能回答问题的模型很多，能交付结果的 Agent 很少。", font=f(26), fill="#5B6573")
d.text((90, 590), "Anthropic 限权 · Microsoft 预警 · OpenRouter 79% 数据", font=f(24), fill="#8A94A6")
d.rounded_rectangle((1160, 130, 1710, 620), radius=24, fill="#F2F6FF")
d.text((1200, 170), "79%", font=f(96, True), fill=BLUE)
d.text((1200, 290), "Agentic token 占比", font=f(26), fill=NAVY)
d.text((1200, 340), "19% → 79%", font=f(34, True), fill=NAVY)
d.text((1200, 405), "86,200 tokens / 请求", font=f(24), fill="#5B6573")
d.text((1200, 450), "24× 人类请求", font=f(24), fill="#5B6573")
d.text((1200, 495), "单价 -84%", font=f(24), fill=AMBER)
d.text((90, 690), "观澜·AI/Agent 工程化笔记", font=f(22), fill="#8A94A6")
out = Path("/root/ai-morning-report-site/articles/2026-12-09-agentic-token/images/cover.png")
img.save(out, quality=95)
print(out, img.size)

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W, H = 1800, 766
BG = "#F7F8FA"
NAVY = "#0B1F3A"
BLUE = "#2F6BFF"
AMBER = "#F59E0B"
TEAL = "#2DD4BF"
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

def f(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size, index=0)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
# inner dark panel with 60px margin
d.rounded_rectangle((60, 60, W-60, H-60), radius=28, fill=NAVY)
# kicker
d.text((110, 105), "AI 晨报 · 2026-12-09", font=f(28), fill=TEAL)
# title lines
lines = ["当 79% 的 Token", "交给 Agent", "AI 竞争开始从“模型”", "转向“任务闭环”"]
y = 165
for i, line in enumerate(lines):
    d.text((110, y), line, font=f(58 if i < 3 else 46, True), fill="#FFFFFF")
    y += 82 if i < 3 else 0
# accent line
d.rectangle((110, 520, 260, 530), fill=AMBER)
# subtitle
d.text((110, 560), "能回答问题的模型很多，能交付结果的 Agent 很少。", font=f(26), fill="#C9D3E3")
d.text((110, 610), "Anthropic 限权 · Microsoft 预警 · OpenRouter 79% 数据", font=f(24), fill="#8FA3BF")
# footer
d.text((110, 675), "观澜·AI/Agent 工程化笔记", font=f(22), fill="#8FA3BF")
# right data block
d.rounded_rectangle((1180, 150, 1690, 590), radius=24, fill="#17335A")
d.text((1220, 185), "79%", font=f(92, True), fill=TEAL)
d.text((1220, 300), "Agentic token 占比", font=f(26), fill="#FFFFFF")
d.text((1220, 350), "19% → 79%", font=f(34, True), fill="#FFFFFF")
d.text((1220, 410), "86,200 tokens / 请求", font=f(24), fill="#C9D3E3")
d.text((1220, 455), "24× 人类请求", font=f(24), fill="#C9D3E3")
d.text((1220, 500), "单价 -84%", font=f(24), fill=AMBER)
out = Path("/root/ai-morning-report-site/articles/2026-12-09-agentic-token/images/cover.png")
img.save(out, quality=95)
print(out, img.size)

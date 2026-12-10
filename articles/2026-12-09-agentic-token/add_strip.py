#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

base = Path("/root/ai-morning-report-site/articles/2026-12-09-agentic-token/images")
font_path = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
f = ImageFont.truetype(font_path, 28, index=0)
small = ImageFont.truetype(font_path, 20, index=0)
BG = "#F7F8FA"
TEAL = "#2DD4BF"
INK = "#064E3B"

for p in sorted(base.glob("fig*.png")):
    im = Image.open(p).convert("RGB")
    w, h = im.size
    extra = 150
    canvas = Image.new("RGB", (w, h + extra), BG)
    canvas.paste(im, (0, 0))
    d = ImageDraw.Draw(canvas)
    # source line in white gap
    d.text((80, h + 8), "观澜 AI 晨报 2026-12-09 · 数据来源：OpenRouter State of AI 2026", font=small, fill="#5B6573")
    # teal conclusion bar
    bar_top = h + extra - 90
    d.rectangle((0, bar_top, w, h + extra), fill=TEAL)
    text = "结论：Agent 落地，关键不在模型，而在任务闭环。"
    b = d.textbbox((0, 0), text, font=f)
    tw, th = b[2]-b[0], b[3]-b[1]
    d.text(((w-tw)/2, bar_top + (90-th)/2 - b[1]), text, font=f, fill=INK)
    canvas.save(p, quality=95)
    print("updated", p.name, canvas.size)

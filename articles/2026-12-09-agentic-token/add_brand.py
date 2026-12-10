#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

def add_label(path: Path, text: str, font_size: int = 18, box_w: int = 360):
    im = Image.open(path).convert("RGB")
    W, H = im.size
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(BOLD, font_size, index=0)
    x1, y1 = W - box_w - 40, 24
    x2, y2 = W - 40, y1 + 48
    d.rounded_rectangle((x1, y1, x2, y2), radius=24, fill="#FFFFFF", outline="#D8DEE9", width=1)
    bb = d.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text((x1 + (box_w - tw) / 2, y1 + (48 - th) / 2 - bb[1]), text, font=f, fill="#0B1F3A")
    im.save(path, quality=95)
    print(path.name, im.size)

base = Path("/root/ai-morning-report-site/articles/2026-12-09-agentic-token")
for p in sorted((base / "images").glob("*.png")):
    add_label(p, "观澜·AI/Agent 工程化笔记", 18, 360)
for p in sorted((base / "images-en").glob("*.png")):
    add_label(p, "Guanlan · AI/Agent Engineering Notes", 15, 390)

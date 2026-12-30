#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成站点用的图片素材：社交分享封面 og-cover.png 与 iOS 图标 apple-touch-icon.png。
运行：python3 tools/make-assets.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

FONT_CANDIDATES = [
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/System/Library/Fonts/Supplemental/Songti.ttc",
    "/System/Library/Fonts/PingFang.ttc",
]

BG = (247, 245, 240)
INK = (52, 49, 61)
HEAD = (44, 54, 96)
ACCENT = (255, 90, 31)
ROSE = (233, 30, 99)


def font(size: int):
    for p in FONT_CANDIDATES:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()


def linear_gradient(w, h, c1, c2, horizontal=True):
    base = Image.new("RGB", (w, h), c1)
    top = Image.new("RGB", (w, h), c2)
    mask = Image.new("L", (w, h))
    md = ImageDraw.Draw(mask)
    for i in range(w if horizontal else h):
        v = int(255 * i / max(1, (w if horizontal else h) - 1))
        if horizontal:
            md.line([(i, 0), (i, h)], fill=v)
        else:
            md.line([(0, i), (w, i)], fill=v)
    base.paste(top, (0, 0), mask)
    return base


def make_og():
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # 右上角柔和色块
    blob = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blob)
    bd.ellipse([W - 520, -260, W + 120, 380], fill=(255, 110, 60, 42))
    bd.ellipse([W - 340, -120, W + 260, 480], fill=(123, 31, 162, 30))
    blob = blob.filter(ImageFilter.GaussianBlur(60))
    img = Image.alpha_composite(img.convert("RGBA"), blob).convert("RGB")
    d = ImageDraw.Draw(img)

    # 左侧竖条
    stripe = linear_gradient(10, 260, ACCENT, ROSE, horizontal=False)
    img.paste(stripe, (96, 186))

    d.text((136, 178), "个人主页 · 正在探索 AI", font=font(28), fill=ACCENT)
    d.text((132, 222), "张三", font=font(132), fill=HEAD)
    d.text((136, 392), "关于我 · AI 探索 · 合作交流 · 联系我", font=font(34), fill=(110, 104, 119))
    d.text((136, 462), "A personal site by Zhang San", font=font(26), fill=(154, 147, 163))

    # 右下角字标
    mark = Image.new("RGBA", (240, 240), (0, 0, 0, 0))
    md = ImageDraw.Draw(mark)
    md.rounded_rectangle([0, 0, 239, 239], radius=56, fill=(255, 255, 255, 235))
    md.text((120, 132), "张", font=font(112), fill=HEAD, anchor="mm")
    img.paste(mark, (W - 300, H - 300), mark)

    out = ASSETS / "og-cover.png"
    img.save(out, optimize=True)
    print("saved", out, out.stat().st_size // 1024, "KB")


def make_icon():
    S = 360
    grad = linear_gradient(S, S, ACCENT, (123, 31, 162), horizontal=False)
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1], radius=84, fill=255)
    icon = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    icon.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(icon)
    d.text((S / 2, S / 2 + 6), "张", font=font(196), fill=(255, 255, 255), anchor="mm")
    out = ASSETS / "apple-touch-icon.png"
    icon.save(out, optimize=True)
    print("saved", out, out.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    make_og()
    make_icon()

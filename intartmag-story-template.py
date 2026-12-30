#!/usr/bin/env python3
"""@intartmag Story template (approved 2026-12-29, 66 Books).

1080x1920 canvas: blurred/darkened artwork background, artwork centered,
two wide white pills on top (black text), verified tags as smaller
(~33% below native mention size) white pills with black @ at the bottom.
No site/link tag unless Adam asks.

Usage:
  python3 intartmag-story-template.py ARTWORK.jpg OUT.jpg \
    "Hook line" "Artist — Title (Year) · Fair" @tag1 @tag2 ...
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

W, H = 1080, 1920
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(sz): return ImageFont.truetype(FONT, sz)

def pill(d, text, y, sz, padx=28, pady=14):
    f = font(sz); tw = d.textlength(text, font=f); x = (W - tw) / 2
    d.rounded_rectangle([x - padx, y - pady, x + tw + padx, y + sz + pady],
                        radius=18, fill="white")
    d.text((x, y), text, font=f, fill="black")

def main():
    art_path, out, hook, sub, tags = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5:]
    im = Image.open(art_path).convert("RGB")
    bg = im.resize((W, int(W * im.height / im.width)))
    top = max(0, (bg.height - H) // 2)
    bg = bg.crop((0, top, W, top + H)).filter(ImageFilter.GaussianBlur(45))
    bg = ImageEnhance.Brightness(bg).enhance(0.45)
    art = im.copy(); art.thumbnail((920, 1248))
    bg.paste(art, ((W - art.width) // 2, 300))
    d = ImageDraw.Draw(bg)
    pill(d, hook, 70, 52)          # top line 1: hook, wide, one line
    pill(d, sub, 165, 36)          # top line 2: artist — title (year) · fair
    y = 1560 - max(0, len(tags) - 5) * 72
    for t in tags:                 # bottom: all verified tags, clean, small
        pill(d, t, y, 44, padx=24, pady=10); y += 72
    bg.save(out, quality=92)
    print(out)

if __name__ == "__main__":
    main()

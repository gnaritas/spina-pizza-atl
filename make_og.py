#!/usr/bin/env python3
"""make_og.py — deterministic 1200x630 share card for Spina Pizza.
Flamingo-pink field, ink serif headline "Spina Pizza", cream hairline rules,
Reynoldstown dateline. Geometry asserts guarantee the headline fits its box
and no text crosses the bottom margin. No phone digits drawn by code.
Run: python3 make_og.py  -> public/og.png  +  public/favicon.png
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
FAV = os.path.join(HERE, "public", "favicon.png")

W, H = 1200, 630
PINK = (255, 92, 158)      # flamingo hot pink (press: "a lot of pink")
PINK_DK = (233, 59, 122)
INK = (34, 25, 29)
CREAM = (255, 246, 241)

SERIF = ["/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
         "/System/Library/Fonts/Supplemental/Georgia.ttf",
         "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf"]
SANS = ["/System/Library/Fonts/SFNS.ttf",
        "/System/Library/Fonts/Supplemental/Helvetica.ttc",
        "/Library/Fonts/Arial.ttf"]


def load(paths, size):
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()


def fit_font(fonts, text, max_w, start, floor):
    size = start
    while size > floor:
        f = load(fonts, size)
        w = f.getlength(text)
        if w <= max_w:
            return f, size, w
        size -= 4
    f = load(fonts, floor)
    assert f.getlength(text) <= max_w, "headline never fits"
    return f, floor, f.getlength(text)


def main():
    img = Image.new("RGB", (W, H), PINK)
    d = ImageDraw.Draw(img)

    # subtle deeper-pink corner wash (oven-glow feel), keeps ink ratio lively
    glow = Image.new("RGB", (W, H), PINK)
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-350, 250, 700, 1150), fill=PINK_DK)
    glow = glow.filter(ImageFilter.GaussianBlur(260))
    img = Image.blend(img, glow, 0.45)
    d = ImageDraw.Draw(img)

    margin = 90
    box_w = W - 2 * margin

    # dateline label
    lab = load(SANS, 26)
    label = "REYNOLDSTOWN  ·  ATLANTA DAIRIES  ·  GEORGIA"
    assert lab.getlength(label) <= box_w, "dateline too wide"

    # headline
    head_f, head_size, head_w = fit_font(SERIF, "Spina Pizza", box_w, 150, 60)
    # subhead
    sub_f, sub_size, sub_w = fit_font(SANS, "Wood-fired pies · Italian-American kitchen · Natural wine", box_w, 34, 18)
    tag_f = load(SERIF, 34)
    tag = "Late-night slices · Fridays & Saturdays"
    assert tag_f.getlength(tag) <= box_w, "tag line too wide"

    y = 118
    d.text((margin, y), label, font=lab, fill=INK)

    y0 = 186
    d.text((margin, y0), "Spina Pizza", font=head_f, fill=INK)
    head_bottom = y0 + int(head_size * 1.12)

    # cream hairline under headline
    d.rectangle((margin, head_bottom + 8, margin + min(head_w, 430), head_bottom + 13), fill=CREAM)

    y1 = head_bottom + 44
    d.text((margin, y1), "Wood-fired pies · Italian-American kitchen · Natural wine", font=sub_f, fill=CREAM)
    y2 = y1 + 58
    d.text((margin, y2), tag, font=tag_f, fill=INK)

    bottom_text_y = y2 + 40
    assert bottom_text_y < H - 55, f"text crosses bottom margin: {bottom_text_y}"
    assert head_w <= box_w and sub_w <= box_w

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print("OG OK", OUT, os.path.getsize(OUT), "bytes", "| headline", head_size, "px")

    # favicon: pink rounded square, cream serif S
    F = 64
    fav = Image.new("RGBA", (F, F), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fav)
    fd.rounded_rectangle((0, 0, F - 1, F - 1), radius=14, fill=PINK)
    fs = load(SERIF, 46)
    st = "S"
    sw = fs.getlength(st)
    fd.text(((F - sw) / 2, 4), st, font=fs, fill=INK)
    fav.save(FAV, "PNG")
    print("FAV OK", FAV, os.path.getsize(FAV), "bytes")


if __name__ == "__main__":
    main()

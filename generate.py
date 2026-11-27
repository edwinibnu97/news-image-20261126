#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news poster (1024x1024 PNG).

A newspaper front page for one day: a masthead naming the date, one
lead story (the Thanksgiving storm that grounded the Macy's parade)
and four panels for the day's other big stories, plus a footer strip
of three more headlines. Flat vector shapes and big bold type, so the
poster stays readable when it is shown small.
"""
import random

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
NAVY = (20, 33, 61)
GOLD = (232, 182, 76)
PAPER = (246, 241, 231)
INK = (24, 24, 24)

rng = random.Random(20261126)


def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_c(d, cx, y, s, fnt, fill):
    d.text((cx - d.textlength(s, font=fnt) / 2, y), s, font=fnt, fill=fill)


def storm_sky(d, box):
    x0, y0, x1, y1 = box
    top, bot = (43, 58, 85), (96, 116, 145)
    bands = 28
    for i in range(bands):
        t = i / (bands - 1)
        col = tuple(int(top[c] + (bot[c] - top[c]) * t) for c in range(3))
        yy0 = y0 + (y1 - y0) * i // bands
        yy1 = y0 + (y1 - y0) * (i + 1) // bands
        d.rectangle([x0, yy0, x1, yy1], fill=col)
    # clouds
    for cx, cy, rx, ry in [(180, 205, 130, 34), (420, 190, 160, 38),
                           (700, 210, 140, 32), (900, 195, 120, 30)]:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(30, 42, 66))
        d.ellipse([cx - rx + 40, cy - ry + 12, cx + rx - 30, cy + ry + 8],
                  fill=(36, 50, 76))
    # rain
    for _ in range(46):
        x = rng.randint(x0 + 10, x1 - 10)
        y = rng.randint(y0 + 10, y1 - 60)
        d.line([x, y, x - 12, y + 26], fill=(174, 191, 214), width=3)
    # lightning
    bolt = [(330, 210), (306, 268), (326, 268), (296, 336),
            (352, 250), (332, 250), (356, 210)]
    d.polygon(bolt, fill=(255, 214, 10), outline=(224, 170, 0))


def balloon(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(214, 40, 40),
              outline=(140, 20, 20), width=4)
    d.ellipse([cx - r + 26, cy - r + 22, cx - r + 78, cy - r + 62],
              fill=(238, 96, 96))
    d.ellipse([cx - 52, cy - 18, cx - 28, cy + 6], fill=(20, 33, 61))
    d.ellipse([cx + 28, cy - 18, cx + 52, cy + 6], fill=(20, 33, 61))
    d.arc([cx - 42, cy - 8, cx + 42, cy + 66], 20, 160,
          fill=(20, 33, 61), width=6)
    # tethers end at the bottom of the sky, not dangling in the strip
    d.line([cx - 40, cy + r - 6, cx - 70, 424],
           fill=(20, 33, 61), width=4)
    d.line([cx + 40, cy + r - 6, cx + 70, 424],
           fill=(20, 33, 61), width=4)
    # 100th badge
    d.ellipse([cx + r - 52, cy - r - 6, cx + r + 28, cy - r + 74],
              fill=GOLD, outline=(120, 84, 20), width=3)
    text_c(d, cx + r - 12, cy - r + 10, "100", font(26), NAVY)


def flames(d, x, y, s):
    d.polygon([(x, y + 3 * s), (x + s, y), (x + 2 * s, y + 3 * s)],
              fill=(234, 88, 12))
    d.polygon([(x + int(0.3 * s), y + 3 * s), (x + s, y + int(0.9 * s)),
               (x + int(1.7 * s), y + 3 * s)], fill=(250, 204, 21))
    d.polygon([(x + int(0.6 * s), y + 3 * s), (x + s, y + int(1.8 * s)),
               (x + int(1.4 * s), y + 3 * s)], fill=(254, 249, 195))


def containers(d, x, y):
    cols = [(212, 160, 23), (180, 130, 16), (146, 102, 10)]
    for i, c in enumerate(cols):
        yy = y + i * 34
        xx = x + (14 if i == 1 else 0)  # stagger the middle row
        d.rectangle([xx, yy, xx + 118, yy + 30], fill=c,
                    outline=(90, 62, 4), width=2)
        for k in range(1, 4):
            d.line([xx + k * 29, yy, xx + k * 29, yy + 30],
                   fill=(90, 62, 4), width=2)


def missiles(d, x, y):
    for i, (dx, dy) in enumerate([(0, 0), (26, 26), (52, 6)]):
        d.arc([x + dx, y + dy, x + dx + 90, y + dy + 60], 200, 330,
              fill=(255, 255, 255), width=5)
        d.ellipse([x + dx + 78, y + dy + 6, x + dx + 92, y + dy + 20],
                  fill=(255, 214, 10))
    d.polygon([(x + 96, y - 6), (x + 106, y + 12), (x + 118, y - 4),
               (x + 108, y + 14), (x + 116, y + 26), (x + 100, y + 20),
               (x + 92, y + 32), (x + 92, y + 14), (x + 80, y + 10),
               (x + 94, y + 4)], fill=(255, 214, 10))


def skyline(d, x, y):
    # keep the art inside its ~160px zone so it never touches the title
    heights = [80, 110, 88, 118]
    bx = x
    for h in heights:
        d.rectangle([bx, y + 118 - h, bx + 30, y + 118], fill=(15, 23, 42))
        for wy in range(y + 128 - h, y + 110, 16):
            for wx in (bx + 6, bx + 17):
                d.rectangle([wx, wy, wx + 5, wy + 8], fill=(232, 182, 76))
        bx += 36
    d.polygon([(x + 108, y + 2), (x + 115, y + 16), (x + 126, y + 10),
               (x + 118, y + 22), (x + 124, y + 32), (x + 112, y + 26),
               (x + 106, y + 36), (x + 104, y + 22), (x + 94, y + 18),
               (x + 106, y + 12)], fill=(249, 115, 22))
    for dx, dy in [(24, 26), (76, 12), (118, 44)]:
        d.ellipse([x + dx, y + dy, x + dx + 7, y + dy + 7],
                  fill=(255, 255, 255))


def story_panel(d, box, bg, art, title, sub):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=16, fill=bg)
    art(d, x0 + 18, y0 + 22)
    tx = x0 + 190
    lines = wrap(d, title, font(31), x1 - tx - 14)
    yy = y0 + 18
    for ln in lines:
        d.text((tx, yy), ln, font=font(31), fill=(255, 255, 255))
        yy += 36
    sub_lines = wrap(d, sub, font(19, bold=False), x1 - tx - 14)
    for ln in sub_lines:
        d.text((tx, yy + 2), ln, font=font(19, bold=False),
               fill=(235, 235, 235))
        yy += 24


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=6)

    # masthead
    d.rectangle([0, 0, W, 148], fill=NAVY)
    text_c(d, W // 2, 20, "T H E   W O R L D   I N   O N E   D A Y",
           font(27), GOLD)
    text_c(d, W // 2, 58, "THURSDAY 26 NOVEMBER 2026", font(54), (255, 255, 255))
    d.rectangle([0, 148, W, 154], fill=GOLD)

    # lead story: the storm that grounded the parade
    d.rounded_rectangle([24, 170, 1000, 560], radius=18, fill=(255, 255, 255),
                        outline=NAVY, width=3)
    storm_sky(d, (24, 170, 1000, 428))
    balloon(d, 800, 300, 104)
    d.rectangle([24, 428, 1000, 560], fill=(255, 255, 255))
    text_c(d, W // 2, 442, "PARADE GROUNDED", font(58), NAVY)
    text_c(d, W // 2, 506,
           "Macy's Thanksgiving parade postponed \u2014 first time in 100 years",
           font(22, bold=False), INK)
    text_c(d, W // 2, 534, "Thanksgiving storm cuts power to 900,000 across the US",
           font(20, bold=False), (90, 90, 90))

    # four panels
    story_panel(d, (24, 576, 504, 716), (183, 121, 31),
                lambda dd, x, y: containers(dd, x, y + 6),
                "TARIFFS ON 14 NATIONS", "US hits China 20%, allies 15%")
    story_panel(d, (520, 576, 1000, 716), (127, 29, 29),
                lambda dd, x, y: flames(dd, x + 20, y + 18, 30),
                "CAIRO TANKER FIRE", "Fuel truck blast kills 31")
    story_panel(d, (24, 732, 504, 872), (19, 78, 94),
                lambda dd, x, y: missiles(dd, x + 6, y + 22),
                "MISSILES OVER RIYADH", "Houthi strikes hit Saudi ports")
    story_panel(d, (520, 732, 1000, 872), (55, 65, 81),
                lambda dd, x, y: skyline(dd, x - 6, y - 4),
                "KYIV MALL HIT", "113 drones in one night")

    # footer strip
    d.rectangle([0, 888, W, 1000], fill=NAVY)
    text_c(d, W // 2, 900,
           "KIM INSPECTS NUCLEAR SITES  \u2022  SPACEX CLEARED FOR 1M SATELLITES",
           font(23), (255, 255, 255))
    text_c(d, W // 2, 934,
           "MUMBAI MARKS 26/11, 18 YEARS ON  \u2022  UK MIGRATION LOWEST SINCE 1997",
           font(23), GOLD)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

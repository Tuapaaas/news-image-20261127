#!/usr/bin/env python3
"""Render entry.png: a newspaper front page summing up world news of
Friday 27 November 2026. Pure Pillow + DejaVu fonts. Deterministic output.
Run: python3 tools/render.py  -> writes entry.png (1024x1024)."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 239)
NAVY = (20, 36, 62)
NAVY2 = (28, 52, 88)
GOLD = (232, 184, 75)
RED = (179, 39, 30)
INK = (24, 24, 24)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
LINE = (200, 192, 178)

F = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = F + "DejaVuSerif-Bold.ttf"
SANS_B = F + "DejaVuSans-Bold.ttf"
SANS = F + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning list of lines fitting max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, y, text, fnt, fill, cx=W // 2):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 148], fill=NAVY)
d.rectangle([0, 148, W, 156], fill=GOLD)
draw_centered(d, 14, "THE WORLD IN ONE DAY", font(SERIF_B, 62), (255, 255, 255))
draw_centered(d, 92, "FRIDAY  •  27 NOVEMBER 2026", font(SANS_B, 40), GOLD)

# ---------- lead story: Thanksgiving storm ----------
# storm scene panel on the left
px0, py0, px1, py1 = 28, 176, 400, 440
d.rectangle([px0, py0, px1, py1], fill=(58, 74, 102))
# rain slashes
for x in range(px0 + 14, px1 - 10, 26):
    d.line([(x, py0 + 96), (x - 12, py0 + 150)], fill=(150, 170, 205), width=4)
    d.line([(x, py0 + 170), (x - 12, py0 + 224)], fill=(120, 145, 185), width=4)
# cloud
for cx, cy, r in [(120, 240, 46), (180, 225, 56), (250, 240, 48), (310, 235, 40)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(35, 48, 70))
d.rectangle([90, 235, 340, 270], fill=(35, 48, 70))
# grounded balloon: big round balloon, resting low
d.ellipse([180, 280, 320, 420], fill=(214, 48, 49))
d.ellipse([180, 280, 320, 420], outline=(140, 20, 25), width=4)
d.ellipse([200, 296, 232, 328], fill=(232, 90, 90))
d.text((216, 326), "100", font=font(SANS_B, 44), fill=(255, 255, 255))
d.line([(250, 420), (236, 436)], fill=(220, 220, 220), width=3)
d.line([(250, 420), (264, 436)], fill=(220, 220, 220), width=3)
# ground line
d.line([(px0, 436), (px1, 436)], fill=(150, 170, 205), width=3)

# lead text on the right
tx = 424
d.text((tx, 178), "STORM GROUNDS", font=font(SANS_B, 46), fill=RED)
d.text((tx, 228), "100TH MACY'S PARADE", font=font(SANS_B, 40), fill=NAVY)
lead_body = ("A powerful nor'easter forces New York to postpone "
             "the Thanksgiving parade for the first time ever. "
             "Half a million homes lose power; hundreds of flights "
             "are cancelled as 80 million Americans travel.")
y = 282
for line in wrap(d, lead_body, font(SANS, 25), W - tx - 28):
    d.text((tx, y), line, font=font(SANS, 25), fill=INK)
    y += 31

# ---------- 2x2 story cards ----------
cards = [
    ("TRADE WAR FLARES", "TRUMP'S NEW TARIFFS RATTLE ASIA",
     "Fresh US tariffs rattle Asia. "
     "China vows countermeasures; India warns 500,000 jobs are at risk.",
     "ship"),
    ("CAIRO, EGYPT", "TANKER FIRE KILLS 31",
     "A fuel tanker overturns on the Ring Road and bursts into flames: "
     "31 dead, 21 hurt. Egypt mourns; MPs demand answers.",
     "flame"),
    ("BANGKOK, THAILAND", "BLAST AT OIL REFINERY",
     "An explosion rocks the Bangchak refinery; nine workers are hurt, "
     "three critically, and all units are shut down.",
     "refinery"),
    ("WELLINGTON, N.Z.", "FINAL VOTE COUNT DECIDES PARLIAMENT",
     "Final results land today. The coalition's slim 67-of-131 "
     "majority hangs on 400,000 special votes.",
     "ballot"),
]
cx0, cy0 = 28, 456
cw, chh, gap = 476, 192, 14
for i, (kicker, head, body, icon) in enumerate(cards):
    x = cx0 + (i % 2) * (cw + gap)
    yy = cy0 + (i // 2) * (chh + gap)
    d.rectangle([x, yy, x + cw, yy + chh], fill=CARD, outline=LINE, width=2)
    d.rectangle([x, yy, x + 8, yy + chh], fill=NAVY)
    # icon square
    ix, iy, iw = x + 20, yy + 18, 74
    d.rectangle([ix, iy, ix + iw, iy + iw], fill=NAVY2)
    if icon == "ship":
        d.rectangle([ix + 12, iy + 44, ix + 62, iy + 58], fill=GOLD)  # hull
        d.rectangle([ix + 18, iy + 30, ix + 32, iy + 44], fill=RED)
        d.rectangle([ix + 34, iy + 30, ix + 48, iy + 44], fill=(255, 255, 255))
        d.rectangle([ix + 50, iy + 30, ix + 58, iy + 44], fill=(90, 160, 90))
        d.line([(ix + 12, iy + 62), (ix + 62, iy + 62)], fill=(150, 170, 205), width=3)
    elif icon == "flame":
        d.polygon([(ix + 37, iy + 8), (ix + 58, iy + 38), (ix + 50, iy + 52),
                   (ix + 58, iy + 62), (ix + 37, iy + 70), (ix + 16, iy + 62),
                   (ix + 24, iy + 52), (ix + 16, iy + 38)], fill=(232, 110, 30))
        d.polygon([(ix + 37, iy + 30), (ix + 50, iy + 50), (ix + 37, iy + 66),
                   (ix + 24, iy + 50)], fill=(255, 210, 60))
    elif icon == "refinery":
        d.rectangle([ix + 14, iy + 30, ix + 26, iy + 66], fill=GOLD)
        d.rectangle([ix + 30, iy + 22, ix + 44, iy + 66], fill=(255, 255, 255))
        d.rectangle([ix + 48, iy + 38, ix + 60, iy + 66], fill=RED)
        for sx, sy in [(54, 12), (60, 4), (48, 4)]:
            d.ellipse([sx, sy, sx + 12, sy + 12], fill=(180, 180, 180))
    else:  # ballot
        d.rectangle([ix + 12, iy + 26, ix + 62, iy + 64], fill=(255, 255, 255),
                    outline=GOLD, width=3)
        d.rectangle([ix + 22, iy + 14, ix + 52, iy + 26], fill=GOLD)
        d.line([(ix + 22, iy + 44), (ix + 32, iy + 56), (ix + 54, iy + 32)],
               fill=RED, width=6)
    tx2 = x + 108
    d.text((tx2, yy + 14), kicker, font=font(SANS_B, 20), fill=RED)
    hy = yy + 40
    for line in wrap(d, head, font(SANS_B, 26), cw - 128):
        d.text((tx2, hy), line, font=font(SANS_B, 26), fill=NAVY)
        hy += 30
    by = hy + 4
    for line in wrap(d, body, font(SANS, 20), cw - 128):
        d.text((tx2, by), line, font=font(SANS, 20), fill=INK)
        by += 25

# ---------- bottom strip: Europe + sport ----------
sy = 868
d.rectangle([28, sy, 500, sy + 88], fill=NAVY)
d.text((48, sy + 10), "EUROPE", font=font(SANS_B, 20), fill=GOLD)
for j, line in enumerate(wrap(d, "EU leaders weigh a €1.6 trillion budget and fresh Ukraine funding.",
                              font(SANS_B, 22), 500 - 40)):
    d.text((48, sy + 34 + j * 25), line, font=font(SANS_B, 22), fill=(255, 255, 255))
d.rectangle([524, sy, 996, sy + 88], fill=NAVY)
d.text((544, sy + 10), "SPORT", font=font(SANS_B, 20), fill=GOLD)
for j, line in enumerate(wrap(d, "Sinner out of Australian Open (knee); Sooryavanshi 204 off 53.",
                              font(SANS_B, 22), 996 - 544 - 20)):
    d.text((544, sy + 34 + j * 25), line, font=font(SANS_B, 22), fill=(255, 255, 255))

# ---------- footer ----------
d.rectangle([0, 968, W, H], fill=NAVY)
draw_centered(d, 980, "ALL STORIES AS REPORTED ON FRIDAY 27 NOVEMBER 2026",
              font(SANS_B, 21), (255, 255, 255))

img.save("entry.png", optimize=True)
print("saved entry.png")

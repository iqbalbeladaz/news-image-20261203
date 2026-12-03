#!/usr/bin/env python3
"""Render 'The World in One Day — Thursday, 3 December 2026' as a
1024x1024 broadsheet PNG. Pure Pillow, no network, deterministic: the
same input always writes the same bytes.
Run:  python3 generate.py   (writes entry.png next to this file)."""

import math
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# ---- palette ----
PAPER = (246, 241, 231)
INK = (22, 22, 22)
BODY = (52, 52, 52)
NAVY = (20, 38, 74)
NAVY_DK = (12, 24, 48)
GOLD = (198, 148, 52)
RED = (178, 34, 34)
CRIMSON = (140, 30, 60)
TEAL = (15, 110, 105)
UNBLUE = (0, 91, 172)
CARD = (255, 255, 255)
GREY = (96, 96, 96)
LINE = (205, 198, 184)
ORANGE = (232, 116, 30)
EMBER = (244, 164, 54)
CREAM = (250, 247, 240)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured with the real font; returns lines."""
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


def para(draw, xy, text, fnt, max_w, fill, leading=None):
    """Draw wrapped paragraph; returns y just below the last line."""
    x, y = xy
    leading = leading or int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color):
    """Small caps section label with a short rule under it."""
    f = font(SANS_B, 15)
    draw.text((x, y), text, font=f, fill=color)
    w = draw.textlength(text, font=f)
    draw.line([(x, y + 22), (x + w, y + 22)], fill=color, width=2)
    return y + 30


def burst(draw, cx, cy, r):
    """Starburst explosion in three rings."""
    for rr, col in [(r, ORANGE), (r * 0.68, EMBER), (r * 0.38, (255, 214, 120))]:
        pts = []
        for i in range(16):
            ang = math.pi * i / 8
            rad = rr if i % 2 == 0 else rr * 0.55
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        draw.polygon(pts, fill=col)


def drone(draw, cx, cy, s=1.0):
    """Small quad-drone silhouette."""
    draw.ellipse([cx - 26 * s, cy - 5 * s, cx + 26 * s, cy + 5 * s],
                 fill=(8, 8, 12))
    draw.ellipse([cx - 46 * s, cy - 13 * s, cx - 30 * s, cy - 2 * s],
                 fill=(8, 8, 12))
    draw.ellipse([cx + 30 * s, cy - 13 * s, cx + 46 * s, cy - 2 * s],
                 fill=(8, 8, 12))
    draw.line([(cx - 38 * s, cy - 7 * s), (cx - 24 * s, cy - 3 * s)],
              fill=(8, 8, 12), width=3)
    draw.line([(cx + 24 * s, cy - 3 * s), (cx + 38 * s, cy - 7 * s)],
              fill=(8, 8, 12), width=3)


def skyline(draw, x, y, w, h, base, buildings, fill):
    """Row of dark building blocks sitting on `base` (bottom y)."""
    for bx, bw, bh in buildings:
        draw.rectangle([x + bx, base - bh, x + bx + bw, base], fill=fill)


def card(img, draw, x, y, w, h, kicker_text, color, headline, headline_size,
         body, art=None):
    """White story card with a coloured top bar. `art` is an optional
    callable(panel, pw, ph) painting a small scene on a fresh panel image;
    the panel is pasted on the right, clipped to its own box, and the text
    takes the remaining width."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD,
                           outline=LINE, width=1)
    draw.rectangle([x, y, x + w, y + 5], fill=color)
    tx = x + 16
    text_w = w - 32
    if art is not None:
        pw, ph = 148, h - 32
        px, py = x + w - 16 - pw, y + 16
        panel = Image.new("RGB", (pw, ph), NAVY_DK)
        pd = ImageDraw.Draw(panel)
        art(pd, pw, ph)
        img.paste(panel, (px, py))
        text_w = w - 32 - pw - 16
    ky = kicker(draw, tx, y + 16, kicker_text, color)
    hy = para(draw, (tx, ky), headline, font(SERIF_B, headline_size),
              text_w, INK, leading=headline_size + 7)
    para(draw, (tx, hy + 5), body, font(SANS, 14), text_w, BODY,
         leading=19)
    return y + h


def art_beijing(draw, pw, ph):
    """Red dusk panel: the Great Hall's columns, a red star, a gold sun."""
    draw.rectangle([0, 0, pw, ph], fill=(122, 20, 26))
    # gold sun disc
    draw.ellipse([pw - 52, 12, pw - 12, 52], fill=(232, 180, 60))
    # red star
    cx, cy, r = 30, 30, 14
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + math.pi * i / 5
        rad = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=(250, 210, 90))
    # great hall columns
    base = ph
    for i in range(6):
        bx = 12 + i * 22
        draw.rectangle([bx, 78, bx + 10, base - 22], fill=(232, 180, 60))
    draw.rectangle([8, 70, pw - 8, 78], fill=(232, 180, 60))
    draw.rectangle([8, base - 22, pw - 8, base - 14], fill=(232, 180, 60))
    # train: low dark silhouette with lit windows
    draw.rectangle([0, ph - 14, pw, ph], fill=(60, 8, 12))
    for i in range(6):
        wx = 8 + i * 23
        draw.rectangle([wx, ph - 11, wx + 12, ph - 4], fill=(255, 214, 120))


def art_orbit(draw, pw, ph):
    """Dark space panel: Earth curve, orbit ring, satellite."""
    draw.rectangle([0, 0, pw, ph], fill=NAVY_DK)
    # stars
    for sx, sy, sr in [(14, 18, 2), (44, 10, 1), (86, 26, 2), (120, 12, 1),
                       (30, 52, 1), (104, 58, 2), (128, 84, 1), (18, 96, 1)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                     fill=(220, 228, 245))
    # earth curve at the bottom
    draw.ellipse([-60, ph - 34, pw + 60, ph + 90], fill=(28, 84, 150))
    draw.arc([-60, ph - 34, pw + 60, ph + 90],
             start=200, end=340, fill=(120, 190, 230), width=3)
    # orbit ring
    draw.ellipse([16, 26, pw - 16, 92], outline=(200, 210, 230), width=2)
    # satellite on the ring
    sx, sy = pw - 40, 34
    draw.rectangle([sx - 12, sy - 6, sx + 12, sy + 6], fill=(200, 210, 230))
    draw.rectangle([sx - 26, sy - 3, sx - 12, sy + 3], fill=(140, 160, 200))
    draw.rectangle([sx + 12, sy - 3, sx + 26, sy + 3], fill=(140, 160, 200))
    draw.line([(sx - 12, sy), (sx + 12, sy)], fill=(232, 116, 30), width=2)
    draw.text((pw // 2, ph - 22), "LOW-EARTH ORBIT",
              font=font(SANS_B, 10), fill=(200, 210, 230), anchor="ma")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ================= masthead =================
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=GOLD)
    d.text((512, 16), "THE WORLD IN ONE DAY",
           font=font(SERIF_B, 58), fill=CREAM, anchor="ma")
    d.text((512, 84),
           "THURSDAY, 3 DECEMBER 2026  ·  ONE PAGE, SIX STORIES, THE WHOLE DAY",
           font=font(SANS_B, 16), fill=GOLD, anchor="ma")

    # ================= lead story: Kyiv =================
    lx, ly, lw, lh = 24, 138, 976, 214
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=6, fill=CARD,
                        outline=LINE, width=1)
    d.rectangle([lx, ly, lx + lw, ly + 5], fill=RED)
    # drawn scene panel on the right: Kyiv at night
    px, py, pw, ph = lx + lw - 316, ly + 16, 300, 182
    d.rectangle([px, py, px + pw, py + ph], fill=NAVY_DK)
    # golden-domed church + skyline
    base = py + ph
    skyline(d, px, py, pw, ph, base,
            [(0, 46, 52), (52, 30, 78), (88, 40, 60), (134, 34, 88),
             (174, 44, 58), (224, 30, 74), (260, 40, 50)],
            (30, 52, 96))
    # golden dome on the opera-house block
    d.ellipse([px + 128, py + ph - 118, px + 172, py + ph - 78],
              fill=GOLD)
    d.rectangle([px + 146, py + ph - 126, px + 154, py + ph - 112],
                fill=GOLD)
    # smoke plume
    for i, (sx, sy, sr) in enumerate([(196, 52, 16), (208, 40, 20),
                                      (222, 52, 14), (188, 66, 12)]):
        d.ellipse([px + sx - sr, py + sy - sr, px + sx + sr, py + sy + sr],
                  fill=(70, 76, 92) if i % 2 else (88, 92, 108))
    # explosion burst over the rooftops
    burst(d, px + 150, py + 78, 34)
    # drone above the burst
    drone(d, px + 150, py + 26, s=0.9)
    d.text((px + pw // 2, py + ph - 22), "KYIV · NIGHT",
           font=font(SANS_B, 11), fill=(200, 210, 230), anchor="ma")

    tx = lx + 20
    kicker(d, tx, ly + 18, "LEAD  ·  UKRAINE", RED)
    hy = para(d, (tx, ly + 48),
              "Russian drones strike Kyiv's heart — 25 killed across Ukraine",
              font(SERIF_B, 29), 620, INK, leading=35)
    para(d, (tx, hy + 6),
         "The German embassy is damaged and the National Opera hit as a "
         "wave of strikes terrorises the capital — a day after the British "
         "ambassador's residence was struck.",
         font(SANS, 16), 620, BODY, leading=22)

    # ================= story cards, row 1 =================
    y1 = 368
    card(img, d, 24, y1, 480, 176, "BEIJING  ·  DIPLOMACY", RED,
         "Kim's first state visit to China", 22,
         "Xi pledges “unwavering support” as Kim arrives by armoured train "
         "— first such visit since 1982.",
         art=art_beijing)
    card(img, d, 520, y1, 480, 176, "SPACE  ·  ARMS RACE", NAVY,
         "China tested a weapon in orbit", 22,
         "The Pentagon confirms a kinetic weapon, tested in late October, "
         "that can strike satellites.",
         art=art_orbit)

    # ================= story cards, row 2 =================
    y2 = 560
    card(img, d, 24, y2, 480, 176, "GENEVA  ·  UNITED NATIONS", UNBLUE,
         "UN: Israel likely committed war crimes in Lebanon", 24,
         "A UN report finds reasonable grounds for war crimes and possible "
         "crimes against humanity; Hezbollah is blamed too. 3,798 killed, "
         "March–June.")
    card(img, d, 520, y2, 480, 176, "CAPE TOWN  ·  CRIME", (96, 48, 120),
         "122 bodies found in Cape Town funeral fraud", 24,
         "Police recover remains from cemeteries and a storage unit; "
         "families were given wood ash instead of their loved ones. "
         "30 identified so far.")

    # ================= wide card: El Salvador =================
    y3 = 752
    d.rounded_rectangle([24, y3, 1000, y3 + 104], radius=6, fill=CARD,
                        outline=LINE, width=1)
    d.rectangle([24, y3, 1000, y3 + 5], fill=CRIMSON)
    d.text((44, y3 + 30), "564", font=font(SERIF_B, 40), fill=CRIMSON)
    para(d, (216, y3 + 16),
         "EL SALVADOR — Mass trial opens in the mega-prison",
         font(SERIF_B, 24), 760, INK, leading=30)
    para(d, (216, y3 + 50),
         "Alleged Barrio 18 leaders face 14,000+ crimes; 470 are in custody "
         "and about 90 tried in absentia. The second mass trial this year.",
         font(SANS, 15), 760, BODY, leading=20)

    # ================= the day in numbers =================
    y4 = 872
    d.text((24, y4), "THE DAY IN NUMBERS", font=font(SANS_B, 15), fill=NAVY)
    d.line([(24, y4 + 22), (1000, y4 + 22)], fill=NAVY, width=2)
    nums = [
        ("25", "killed across\nUkraine"),
        ("564", "alleged gang\nmembers on trial"),
        ("122", "bodies in the\nCape Town probe"),
        ("3,798", "killed in Lebanon,\nMarch–June"),
        ("1982", "last North Korean\nstate visit"),
        ("11", "US states with\nAR-15 bans at stake"),
    ]
    cw = 976 // 6
    for i, (big, label) in enumerate(nums):
        cx0 = 24 + i * cw
        d.text((cx0 + cw // 2, y4 + 32), big, font=font(SERIF_B, 30),
               fill=NAVY, anchor="ma")
        for j, ln in enumerate(label.split("\n")):
            d.text((cx0 + cw // 2, y4 + 70 + j * 16), ln,
                   font=font(SANS, 12), fill=GREY, anchor="ma")
        if i:
            d.line([(cx0, y4 + 34), (cx0, y4 + 100)], fill=LINE, width=1)

    # ================= also today band =================
    y5 = 974
    d.rectangle([0, y5, W, y5 + 30], fill=NAVY)
    d.text((512, y5 + 7),
           "ALSO TODAY:  US Supreme Court split on AR-15 bans  •  Harry & Meghan denied extra police protection  •  Tributes continue for Buffett, 96, and Caine, 93",
           font=font(SANS, 13), fill=(235, 238, 245), anchor="ma")

    # footer
    d.text((512, 1008),
           "Sources: BBC · Reuters · AP · OHCHR · SAPS — the stories leading Thursday 3 December 2026",
           font=font(SANS, 11), fill=GREY, anchor="ma")

    img.save(OUT, "PNG", optimize=True)


if __name__ == "__main__":
    main()
    print("wrote", OUT)

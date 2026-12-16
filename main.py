#!/usr/bin/env python3
"""Snowman on his first beach job: the melting ice-cream seller.

One-glance gag: he is proudly scooping the ice cream out of his own
belly, grinning like nothing is wrong while his boots float away
in the puddle he is becoming. Drawn with Pillow at 2x, downscaled
to a clean 1024x1024 PNG at /output/entry.png.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor
W = 1024 * S
OUT = "/output/entry.png"

INK = (43, 74, 103)
SNOW = (255, 255, 255)
SNOW_SHADE = (205, 232, 248)
MELT = (168, 216, 246)
RED = (232, 72, 72)
RED_DARK = (196, 44, 54)
CREAM = (255, 246, 224)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


def vgrad(d, y0, y1, top, bottom, x0=0, x1=1024):
    for y in range(int(y0), int(y1)):
        t = (y - y0) / max(1, (y1 - y0))
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([sc(x0), sc(y), sc(x1), sc(y)], fill=c, width=S + 1)


def ell(d, cx, cy, rx, ry, fill, outline=None, width=5):
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=fill,
              outline=outline, width=sc(width) if outline else 1)


def circ(d, cx, cy, r, fill, outline=None, width=5):
    ell(d, cx, cy, r, r, fill, outline, width)


def line(d, seq, fill, width=6):
    d.line(pts(seq), fill=fill, width=sc(width), joint="curve")
    for x, y in (seq[0], seq[-1]):
        circ(d, x, y, width / 2, fill)


def droplet(d, cx, cy, r, fill=MELT, outline=INK):
    d.polygon(pts([(cx, cy - r * 1.7), (cx - r * 0.75, cy + r * 0.35),
                   (cx + r * 0.75, cy + r * 0.35)]), fill=fill)
    circ(d, cx, cy + r * 0.35, r * 0.78, fill)
    d.arc(box(cx - r * 0.78, cy - r * 0.43, cx + r * 0.78, cy + r * 1.13),
          20, 160, fill=outline, width=sc(3))


def cloud(d, cx, cy, k=1.0):
    for dx, dy, r in [(-70, 10, 42), (-25, -14, 55), (30, -8, 48), (75, 12, 38)]:
        circ(d, cx + dx * k, cy + dy * k, r * k, (255, 255, 255))
    ell(d, cx, cy + 22 * k, 105 * k, 30 * k, (255, 255, 255))


def draw():
    img = Image.new("RGB", (W, W), (140, 205, 250))
    d = ImageDraw.Draw(img, "RGBA")
    random.seed(7)

    # ---- sky, sun, clouds, gull ----
    vgrad(d, 0, 500, (96, 186, 246), (214, 244, 255))
    for i in range(12):
        a = i * math.pi / 6
        line(d, [(862 + 96 * math.cos(a), 138 + 96 * math.sin(a)),
                 (862 + 128 * math.cos(a), 138 + 128 * math.sin(a))],
             (255, 190, 60), 13)
    circ(d, 862, 138, 84, (255, 214, 84), (240, 160, 40), 6)
    circ(d, 838, 126, 9, INK)
    circ(d, 886, 126, 9, INK)
    d.arc(box(832, 128, 892, 178), 15, 165, fill=INK, width=sc(6))
    ell(d, 812, 152, 16, 10, (255, 170, 130))
    ell(d, 912, 152, 16, 10, (255, 170, 130))
    cloud(d, 190, 120, 1.0)
    cloud(d, 560, 78, 0.7)
    # gull
    line(d, [(96, 268), (128, 246), (158, 264)], INK, 6)
    line(d, [(158, 264), (188, 244), (218, 262)], INK, 6)

    # ---- sea and sand ----
    vgrad(d, 478, 656, (24, 164, 196), (94, 214, 220))
    for _ in range(46):
        x, y = random.uniform(20, 1000), random.uniform(500, 630)
        ln = random.uniform(18, 46)
        line(d, [(x, y), (x + ln, y)], (210, 250, 252), 5)
    vgrad(d, 640, 1024, (250, 226, 168), (244, 198, 128))
    for x in range(-40, 1080, 64):  # foam scallops
        ell(d, x, 648, 44, 15, (255, 255, 255))
    for _ in range(130):
        x, y = random.uniform(10, 1014), random.uniform(680, 1010)
        circ(d, x, y, random.uniform(2, 4.5), (226, 176, 108))

    # ---- beach umbrella, left background ----
    line(d, [(196, 700), (150, 430)], (150, 104, 64), 10)
    for i in range(6):
        a0 = math.pi + i * math.pi / 6
        a1 = math.pi + (i + 1) * math.pi / 6
        cx, cy, r = 150, 438, 168
        d.pieslice(box(cx - r, cy - r * 0.72, cx + r, cy + r * 0.72),
                   180 + i * 30, 180 + (i + 1) * 30,
                   fill=RED if i % 2 == 0 else (255, 255, 255), outline=INK, width=sc(4))
    circ(d, 150, 316, 11, RED_DARK, INK, 4)
    # towel
    d.polygon(pts([(66, 806), (238, 780), (286, 856), (104, 884)]),
              fill=(64, 170, 220), outline=INK, width=sc(4))
    d.polygon(pts([(96, 798), (252, 774), (272, 806), (112, 832)]), fill=(255, 255, 255))

    # ---- the puddle he is becoming (drawn before the body) ----
    ell(d, 512, 946, 336, 58, MELT, INK, 5)
    ell(d, 512, 938, 300, 46, (196, 232, 252))
    for x, y, rx in [(330, 942, 60), (700, 952, 74), (512, 962, 88)]:
        d.arc(box(x - rx, y - 16, x + rx, y + 16), 10, 170, fill=(120, 190, 235), width=sc(5))
    # his red boots, floating away
    for bx, by, flip in [(238, 930, 1), (792, 942, -1)]:
        d.polygon(pts([(bx, by - 46), (bx + 44 * flip, by - 46), (bx + 44 * flip, by - 6),
                       (bx + 78 * flip, by + 8), (bx + 78 * flip, by + 26),
                       (bx, by + 26)]), fill=RED, outline=INK, width=sc(5))
        line(d, [(bx, by - 46), (bx + 44 * flip, by - 46)], RED_DARK, 12)

    # ---- snowman body ----
    ell(d, 512, 772, 238, 202, SNOW, INK, 6)          # belly
    ell(d, 512, 800, 238, 174, SNOW_SHADE)            # soft bottom shade
    ell(d, 512, 758, 232, 196, SNOW)
    circ(d, 512, 438, 178, SNOW, INK, 6)              # head
    ell(d, 452, 372, 96, 66, (255, 255, 255))         # head highlight
    # melting drips down the belly sides: rounded blobs, not spikes
    for dx in (-198, 198):
        ell(d, 512 + dx, 838, 26, 92, (186, 226, 250), INK, 4)
        circ(d, 512 + dx, 922, 21, (186, 226, 250), INK, 4)
        ell(d, 512 + dx - 6, 820, 9, 62, (226, 244, 255))

    # apron with red trim and a pocket of spare cones
    d.polygon(pts([(420, 648), (604, 648), (648, 884), (376, 884)]),
              fill=CREAM, outline=INK, width=sc(5))
    line(d, [(420, 648), (604, 648)], RED, 12)
    line(d, [(392, 856), (632, 856)], RED, 8)
    d.rounded_rectangle(box(468, 768, 556, 842), radius=sc(14),
                        fill=(255, 255, 255), outline=INK, width=sc(4))
    for px in (492, 522):
        d.polygon(pts([(px - 13, 778), (px + 13, 778), (px, 824)]),
                  fill=(222, 158, 84), outline=INK, width=sc(3))

    # THE GAG: a fresh scoop crater in his own belly, shavings flying
    circ(d, 346, 724, 68, (178, 218, 248), INK, 6)
    circ(d, 346, 724, 49, (212, 238, 252))
    for r in (38, 25, 13):
        d.arc(box(346 - r, 724 - r, 346 + r, 724 + r), 300, 200,
              fill=(128, 188, 236), width=sc(7))
    for sx, sy, sr in [(272, 656, 10), (250, 700, 8), (282, 792, 9), (416, 664, 8)]:
        circ(d, sx, sy, sr, SNOW, INK, 3)
    droplet(d, 322, 822, 14)

    # stick arms: left digs the scoop, right serves the cone
    line(d, [(338, 632), (246, 584), (212, 648)], (122, 82, 48), 13)
    line(d, [(246, 584), (222, 546)], (122, 82, 48), 9)
    line(d, [(690, 636), (792, 578), (848, 606)], (122, 82, 48), 13)
    line(d, [(792, 578), (806, 534)], (122, 82, 48), 9)
    # metal scoop in the left twigs, heaped with snow, biting the crater
    line(d, [(212, 648), (272, 686)], (110, 126, 144), 15)
    ell(d, 296, 700, 42, 32, (170, 188, 206), INK, 5)
    circ(d, 296, 680, 32, SNOW, INK, 4)
    circ(d, 282, 664, 12, (240, 250, 255))
    # served cone in the right twigs: big scoop + cherry
    d.polygon(pts([(812, 560), (906, 560), (859, 700)]),
              fill=(232, 172, 92), outline=INK, width=sc(5))
    for t in (-30, 0, 30):
        line(d, [(859 + t, 566), (859 + t // 3, 668)], (188, 126, 58), 5)
        line(d, [(826, 592 + abs(t)), (892, 592 + abs(t))], (188, 126, 58), 5)
    circ(d, 859, 522, 58, SNOW, INK, 5)
    for dx, dy, dr in [(-34, 556, 17), (0, 566, 19), (34, 556, 17)]:
        circ(d, 859 + dx, dy, dr, SNOW, INK, 4)
    ell(d, 859, 548, 52, 22, SNOW)
    circ(d, 859, 458, 17, RED, INK, 4)
    line(d, [(859, 444), (878, 424)], (70, 140, 70), 6)

    # ---- face: brave grin, drooping carrot, flying sweat ----
    circ(d, 452, 420, 15, INK)
    circ(d, 568, 420, 15, INK)
    circ(d, 447, 414, 5, (255, 255, 255))
    circ(d, 563, 414, 5, (255, 255, 255))
    d.arc(box(420, 372, 486, 414), 200, 330, fill=INK, width=sc(8))   # brows up
    d.arc(box(536, 372, 602, 414), 210, 340, fill=INK, width=sc(8))
    # big open grin, pretending everything is fine
    d.pieslice(box(428, 478, 596, 606), 8, 172, fill=(120, 44, 52), outline=INK, width=sc(6))
    d.pieslice(box(462, 522, 562, 600), 0, 180, fill=(244, 128, 140))
    d.polygon(pts([(444, 508), (580, 508), (572, 534), (452, 534)]), fill=(255, 255, 255))
    ell(d, 398, 500, 34, 21, (255, 168, 168))
    ell(d, 646, 484, 27, 18, (255, 168, 168))
    # carrot nose last, wilting downward in the heat over the grin
    d.polygon(pts([(498, 446), (622, 544), (506, 494)]),
              fill=(246, 128, 44), outline=INK, width=sc(5))
    line(d, [(540, 484), (548, 502)], (204, 92, 28), 6)
    line(d, [(574, 508), (582, 524)], (204, 92, 28), 6)
    droplet(d, 626, 574, 11)
    droplet(d, 340, 340, 17, (120, 196, 246))
    droplet(d, 680, 316, 14, (120, 196, 246))
    droplet(d, 512, 626, 13)  # chin drip

    # paper soda-jerk hat, sliding off in the heat
    d.polygon(pts([(408, 322), (596, 282), (622, 196), (452, 222)]),
              fill=(255, 255, 255), outline=INK, width=sc(6))
    d.polygon(pts([(420, 298), (606, 258), (614, 224), (434, 262)]), fill=RED)
    line(d, [(408, 322), (596, 282)], INK, 7)

    # bow tie + coal buttons above the apron
    d.polygon(pts([(512, 618), (448, 588), (448, 648)]), fill=RED, outline=INK, width=sc(5))
    d.polygon(pts([(512, 618), (576, 588), (576, 648)]), fill=RED, outline=INK, width=sc(5))
    circ(d, 512, 618, 17, RED_DARK, INK, 5)

    # ---- wooden ICE CREAM sign planted in the sand ----
    line(d, [(884, 1010), (884, 862)], (150, 104, 64), 14)
    d.rounded_rectangle(box(764, 742, 1004, 872), radius=sc(18),
                        fill=(255, 250, 236), outline=INK, width=sc(6))
    line(d, [(764, 778), (1004, 778)], RED, 8)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sc(46))
    except OSError:
        font = ImageFont.load_default()
    d.text((sc(884), sc(812)), "ICE", font=font, fill=INK, anchor="mm")
    d.text((sc(884), sc(848)), "CREAM", font=font, fill=RED_DARK, anchor="mm")

    # ---- small crab customer, bottom left, holding a tiny cone ----
    ell(d, 150, 956, 56, 38, (244, 110, 76), INK, 5)
    for sx in (-1, 1):
        line(d, [(150 + 22 * sx, 928), (150 + 30 * sx, 896)], INK, 6)
        circ(d, 150 + 32 * sx, 890, 13, (255, 255, 255), INK, 4)
        circ(d, 150 + 32 * sx, 892, 6, INK)
        circ(d, 84 if sx < 0 else 216, 922, 24, (244, 110, 76), INK, 5)
        for lx in (0, 26, 52):
            line(d, [(150 + (44 + lx) * sx, 978), (150 + (78 + lx) * sx, 1000)], INK, 7)
    d.arc(box(128, 944, 172, 976), 15, 165, fill=INK, width=sc(5))
    d.polygon(pts([(204, 884), (240, 884), (222, 930)]),
              fill=(232, 172, 92), outline=INK, width=sc(4))
    circ(d, 222, 872, 21, SNOW, INK, 4)

    return img.resize((1024, 1024), Image.LANCZOS)


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img = draw()
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {img.size[0]}x{img.size[1]} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()

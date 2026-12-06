#!/usr/bin/env python3
"""news-image-20261205 — three variants of a 1024x1024 picture-editor summary
of Saturday 5 December 2026 world news. Drawn with PIL only; all
illustration is shapes, no photos, no real people depicted.

Stories (verified by web search, 6 Dec 2026):
 1. Russia strikes Ukraine: >=12 killed; missiles hit Kyiv and a Dnipro
    dam; 123 drones + 25 cruise missiles overnight.
 2. Reko Diq mine siege ends, Pakistan: 8 hostages dead (1 Australian,
    2 South Africans, 5 Pakistanis); all 7 gunmen killed.
 3. Fort Hood execution: Nidal Hasan executed by firing squad; US
    military's first execution in 60+ years.
 4. Hormuz standoff: Iran claims 5 tankers hit; US F-16 crashed near
    Hormuz, Iran says shot down by another US jet; Doha Forum warns.
 5. Trump names Mike Waltz White House press secretary (from 1 Jan 2027).
 6. China's Tianwen-2 samples asteroid Kamo'oalewa (2016 HO3).
 7. Gambia votes: presidential election, marbles into drums; Barrow
    seeks a third term.
 8. MI6 chief warns of 'potentially catastrophic' AI risks; calls for
    an AI hotline with China.
 9. Fujian tunnel fire, China: truck fire kills 26.
10. Migrant boat sinks off Tunisia: >=23 dead, incl. 4 children.
11. Nvidia misses SEC filing deadline amid probe.
12. Hadjar takes first F1 pole at Abu Dhabi GP.
13. $40 HIV drug lenacapavir reaches Zambia.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)          # noqa: E731
F_SANS = lambda s: font("DejaVuSans-Bold.ttf", s)            # noqa: E731
F_REG = lambda s: font("DejaVuSans.ttf", s)                  # noqa: E731
F_SERIF_REG = lambda s: font("DejaVuSerif.ttf", s)           # noqa: E731


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, text, fnt, max_w, fill, spacing=3, align="left"):
    for line in wrap(d, text, fnt, max_w):
        if align == "center":
            d.text((x + (max_w - d.textlength(line, font=fnt)) / 2, y), line,
                   font=fnt, fill=fill)
        else:
            d.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def rule(d, x0, y, x1, w=2, fill=(17, 17, 17)):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


# ---------------------------------------------------------------- vA
def variant_a():
    PAPER = (247, 243, 234); INK = (17, 17, 17); RED = (166, 25, 46)
    BLUE = (31, 78, 121); GREY = (96, 92, 84); LIGHT = (228, 222, 210)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36
    # masthead
    d.text((M, 22), "THE WORLD", font=F_SERIF(64), fill=INK)
    d.text((W - M - d.textlength("SATURDAY", font=F_SANS(20)), 30),
           "SATURDAY", font=F_SANS(20), fill=RED)
    d.text((W - M - d.textlength("5 DECEMBER 2026", font=F_SANS(20)), 56),
           "5 DECEMBER 2026", font=F_SANS(20), fill=INK)
    rule(d, M, 108, W - M, 3)
    d.text((M, 116), "ONE DAY  \u00b7  ONE IMAGE  \u00b7  THE NEWS THAT MATTERED",
           font=F_SANS(14), fill=GREY)
    rule(d, M, 140, W - M, 1)
    # ---- lead art: Kyiv skyline at night under missiles, dam below
    ax, ay, aw, ah = M, 152, W - 2 * M, 250
    sky = (16, 24, 48)
    for i in range(ah):
        t = i / ah
        d.line([(ax, ay + i), (ax + aw, ay + i)],
               fill=(int(16 + 26 * t), int(24 + 30 * t), int(48 + 44 * t)))
    # stars
    for (sx, sy) in [(70, 170), (200, 165), (330, 185), (520, 168), (700, 175),
                     (830, 165), (900, 190), (430, 160), (610, 190)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(230, 230, 200))
    # missile streaks
    for (x0, y0, x1, y1) in [(620, 165, 700, 230), (760, 160, 830, 235),
                             (300, 170, 360, 225)]:
        d.line([(x0, y0), (x1, y1)], fill=(255, 190, 90), width=4)
        d.ellipse([x1 - 5, y1 - 5, x1 + 7, y1 + 7], fill=(255, 140, 40))
    # skyline
    base = ay + ah
    for (bx, bw, bh) in [(0, 70, 90), (75, 55, 130), (135, 80, 70),
                         (220, 50, 150), (275, 65, 100), (345, 90, 60),
                         (440, 55, 140), (500, 70, 85), (575, 60, 120),
                         (640, 80, 65), (725, 55, 135), (785, 75, 95),
                         (865, 87, 70)]:
        d.rectangle([ax + bx, base - bh, ax + bx + bw, base], fill=(8, 12, 26))
        for wy in range(base - bh + 10, base - 8, 18):
            for wx in range(ax + bx + 8, ax + bx + bw - 6, 16):
                d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 205, 110))
    # dam + river at bottom of art
    d.rectangle([ax, base - 26, ax + aw, base], fill=(40, 60, 90))
    d.rectangle([ax, base - 30, ax + aw, base - 26], fill=(120, 130, 140))
    for wx in range(ax + 20, ax + aw - 20, 60):
        d.line([(wx, base - 14), (wx + 26, base - 14)], fill=(150, 190, 230), width=2)
    d.rectangle([ax, ay + ah - 34, ax + 330, ay + ah], fill=RED)
    d.text((ax + 12, ay + ah - 30), "UKRAINE UNDER FIRE",
           font=F_SANS(17), fill=(255, 255, 255))
    # lead headline + deck
    y = ay + ah + 16
    y = block(d, M, y, "Russia strikes Kyiv and a Dnipro dam \u2014 at least 12 killed",
              F_SERIF(34), W - 2 * M, INK, spacing=2)
    y = block(d, M, y + 2,
              "123 drones and 25 cruise missiles overnight; a key dam at Kharkiv "
              "is damaged as the war grinds into another winter.",
              F_REG(17), W - 2 * M, GREY, spacing=2)
    rule(d, M, y + 8, W - M, 1)
    # ---- 3x3 grid of stories
    stories = [
        ("PAKISTAN", "Mine siege ends: 8 hostages dead",
         "Reko Diq gunmen killed; 1,000 staff evacuated."),
        ("UNITED STATES", "Fort Hood shooter executed",
         "Firing squad ends 17-year wait; first US military execution in 60+ years."),
        ("THE GULF", "Hormuz on edge",
         "Iran claims five tankers hit; a US F-16 is down near the Strait."),
        ("WASHINGTON", "Waltz named press secretary",
         "Trump picks his UN ambassador for the podium from 1 January."),
        ("SPACE", "China samples an asteroid",
         "Tianwen-2 touches Kamo'oalewa, the smallest body ever sampled."),
        ("GAMBIA", "Marbles decide a presidency",
         "Voters drop marbles into drums as Barrow seeks a third term."),
        ("LONDON", "MI6 warns of AI catastrophe",
         "Spy chief urges an AI crisis hotline with China."),
        ("CHINA", "Tunnel fire kills 26",
         "A truck blaze traps drivers in a Fujian expressway tunnel."),
        ("TUNISIA", "Migrant boat sinks: 23 dead",
         "Four children among the dead off the North African coast."),
    ]
    gx, gy = M, y + 20
    cw, ch = (W - 2 * M - 2 * 18) // 3, 128
    for i, (kick, head, deck) in enumerate(stories):
        cx = gx + (i % 3) * (cw + 18)
        cy = gy + (i // 3) * (ch + 10)
        d.rectangle([cx, cy, cx + cw, cy + ch], outline=LIGHT, width=1)
        d.rectangle([cx, cy, cx + cw, cy + 4], fill=RED if i % 3 == 0 else BLUE)
        d.text((cx + 10, cy + 12), kick, font=F_SANS(12), fill=RED)
        block(d, cx + 10, cy + 32, head, F_SANS(16), cw - 20, INK, spacing=1)
        block(d, cx + 10, cy + 76, deck, F_REG(12), cw - 20, GREY, spacing=1)
    fy = gy + 3 * ch + 2 * 10 + 12
    rule(d, M, fy, W - M, 1)
    d.text((M, fy + 8), "ALSO TODAY:  ",
           font=F_SANS(13), fill=RED)
    also = ("Nvidia misses its SEC filing deadline  \u00b7  Hadjar takes a first "
            "F1 pole in Abu Dhabi  \u00b7  A $40 HIV drug reaches Zambia")
    d.text((M + d.textlength("ALSO TODAY:  ", font=F_SANS(13)), fy + 8),
           also, font=F_REG(13), fill=INK)
    rule(d, M, H - 26, W - M, 1)
    d.text((M, H - 20), "Sources: Reuters, AP, BBC, AFP \u2014 Saturday 5 December 2026",
           font=F_REG(11), fill=GREY)
    return img


# ---------------------------------------------------------------- vB
def variant_b():
    BG = (12, 16, 28); INK = (245, 242, 235); RED = (220, 60, 60)
    GOLD = (232, 185, 90); GREY = (170, 175, 190)
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    M = 40
    d.text((M, 34), "THE WORLD IN ONE DAY", font=F_SERIF(44), fill=INK)
    rule(d, M, 96, W - M, 2, fill=GOLD)
    d.text((M, 108), "SATURDAY \u00b7 5 DECEMBER 2026",
           font=F_SANS(19), fill=GOLD)
    # hero art: night sky, dam, missile arcs
    ax, ay, aw, ah = M, 150, W - 2 * M, 300
    for i in range(ah):
        t = i / ah
        d.line([(ax, ay + i), (ax + aw, ay + i)],
               fill=(int(30 + 40 * t), int(20 + 30 * t), int(50 + 60 * t)))
    for (sx, sy) in [(90, 175), (250, 165), (480, 180), (700, 168), (880, 178)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(240, 240, 220))
    for (x0, y0, x1, y1) in [(560, 175, 660, 260), (740, 170, 830, 255),
                             (180, 185, 260, 250)]:
        d.line([(x0, y0), (x1, y1)], fill=(255, 170, 80), width=5)
        d.ellipse([x1 - 6, y1 - 6, x1 + 8, y1 + 8], fill=(255, 120, 30))
    base = ay + ah
    for (bx, bw, bh) in [(0, 90, 110), (95, 70, 160), (170, 100, 85),
                         (275, 60, 180), (340, 80, 120), (425, 100, 75),
                         (530, 70, 165), (605, 90, 100), (700, 70, 150),
                         (775, 90, 80), (870, 74, 120)]:
        d.rectangle([ax + bx, base - bh, ax + bx + bw, base], fill=(6, 8, 18))
        for wy in range(base - bh + 12, base - 10, 20):
            for wx in range(ax + bx + 10, ax + bx + bw - 8, 18):
                d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 205, 110))
    d.rectangle([ax, base - 30, ax + aw, base], fill=(28, 52, 84))
    d.rectangle([ax, base - 34, ax + aw, base - 30], fill=(140, 150, 160))
    # big headline
    y = ay + ah + 22
    y = block(d, M, y, "KYIV UNDER FIRE", F_SERIF(58), W - 2 * M, INK, spacing=0)
    y = block(d, M, y + 4,
              "At least 12 killed as Russian missiles hit the capital and a "
              "Dnipro dam \u2014 123 drones and 25 cruise missiles in one night.",
              F_REG(19), W - 2 * M, GREY, spacing=3)
    rule(d, M, y + 10, W - M, 1, fill=(90, 95, 115))
    # cover lines
    lines = [
        ("PAKISTAN", "Mine siege ends: 8 hostages dead at Reko Diq"),
        ("USA", "Fort Hood shooter executed by firing squad"),
        ("THE GULF", "Hormuz on edge as Iran claims tankers hit"),
        ("WASHINGTON", "Trump names Waltz press secretary"),
        ("SPACE", "China samples asteroid Kamo'oalewa"),
        ("GAMBIA", "Marbles decide a presidency"),
    ]
    y += 22
    for kick, head in lines:
        d.rectangle([M, y + 2, M + 10, y + 12], fill=RED)
        d.text((M + 20, y), kick + "  \u2014  ", font=F_SANS(16), fill=GOLD)
        kx = M + 20 + d.textlength(kick + "  \u2014  ", font=F_SANS(16))
        d.text((kx, y), head, font=F_SANS(16), fill=INK)
        y += 34
    rule(d, M, y + 6, W - M, 1, fill=(90, 95, 115))
    d.text((M, y + 16),
           "Also: MI6 warns of catastrophic AI risks \u00b7 Fujian tunnel fire kills 26 "
           "\u00b7 23 migrants die off Tunisia",
           font=F_REG(14), fill=GREY)
    d.text((M, H - 34), "A picture-editor's summary of the day's world news  \u00b7  "
           "Sources: Reuters, AP, BBC, AFP", font=F_REG(12), fill=GREY)
    return img


# ---------------------------------------------------------------- vC
def variant_c():
    PAPER = (250, 248, 242); INK = (17, 17, 17); RED = (166, 25, 46)
    BLUE = (31, 78, 121); TEAL = (18, 110, 105); GREY = (96, 92, 84)
    OCEAN = (198, 222, 238); LAND = (232, 226, 205)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36
    d.text((M, 24), "THE WORLD  \u2014  5 DECEMBER 2026",
           font=F_SERIF(40), fill=INK)
    d.text((M, 76), "SATURDAY'S NEWS, PLOTTED ON THE MAP",
           font=F_SANS(15), fill=RED)
    rule(d, M, 104, W - M, 2)
    # schematic world map
    mx, my, mw, mh = M, 116, W - 2 * M, 300
    d.rectangle([mx, my, mx + mw, my + mh], fill=OCEAN)
    d.rectangle([mx, my, mx + mw, my + mh], outline=INK, width=2)
    # rough continents as polygons (schematic, not to scale)
    def poly(pts, fill=LAND):
        d.polygon([(mx + x, my + y) for x, y in pts], fill=fill,
                  outline=(150, 145, 125))
    poly([(60, 60), (150, 30), (230, 45), (250, 90), (210, 130), (140, 120),
          (90, 100)])                                   # N. America
    poly([(210, 150), (250, 145), (270, 180), (250, 215), (215, 200)])  # S. Am.
    poly([(420, 55), (500, 35), (560, 60), (540, 110), (470, 120),
          (430, 95)])                                   # Europe
    poly([(440, 140), (520, 130), (560, 170), (530, 230), (470, 220),
          (445, 175)])                                  # Africa
    poly([(580, 40), (820, 30), (880, 80), (840, 140), (700, 150),
          (620, 110)])                                  # Asia
    poly([(700, 200), (780, 195), (800, 230), (730, 240)])  # SE Asia/Ind.
    poly([(800, 250), (880, 245), (890, 275), (820, 280)])  # Australia
    # pins: (x, y, number, label side)
    pins = [(505, 78, "1"), (700, 95, "2"), (640, 90, "3"), (480, 165, "4"),
            (255, 95, "5"), (760, 80, "6"), (215, 165, "7"), (470, 120, "8"),
            (560, 60, "9"), (820, 260, "10")]
    for (px, py, n) in pins:
        d.ellipse([mx + px - 13, my + py - 13, mx + px + 13, my + py + 13],
                  fill=RED, outline=(255, 255, 255), width=2)
        tw = d.textlength(n, font=F_SANS(14))
        d.text((mx + px - tw / 2, my + py - 10), n, font=F_SANS(14),
               fill=(255, 255, 255))
    d.text((mx + 10, my + mh - 26), "Schematic map \u2014 not to scale",
           font=F_REG(11), fill=GREY)
    # numbered list
    items = [
        ("1", "UKRAINE", "Russia strikes Kyiv and a Dnipro dam \u2014 at least 12 killed; 123 drones, 25 cruise missiles overnight."),
        ("2", "PAKISTAN", "Reko Diq mine siege ends: 8 hostages dead, all 7 gunmen killed; 1,000 staff evacuated."),
        ("3", "THE GULF", "Hormuz on edge: Iran claims five tankers hit; a US F-16 is down near the Strait."),
        ("4", "GAMBIA", "Marbles decide a presidency: voters drop marbles into drums as Barrow seeks a third term."),
        ("5", "UNITED STATES", "Fort Hood shooter Nidal Hasan executed by firing squad \u2014 first US military execution in 60+ years."),
        ("6", "SPACE", "China's Tianwen-2 samples asteroid Kamo'oalewa, the smallest body ever sampled."),
        ("7", "WASHINGTON", "Trump names UN ambassador Mike Waltz his press secretary, from 1 January 2027."),
        ("8", "LONDON", "MI6 chief warns of 'potentially catastrophic' AI risks and urges a hotline with China."),
        ("9", "CHINA", "Truck fire in a Fujian expressway tunnel kills 26."),
        ("10", "TUNISIA", "Migrant boat sinks off the coast: at least 23 dead, including four children."),
    ]
    y = my + mh + 18
    for n, kick, text in items:
        d.ellipse([M, y, M + 26, y + 26], fill=RED)
        tw = d.textlength(n, font=F_SANS(14))
        d.text((M + 13 - tw / 2, y + 4), n, font=F_SANS(14), fill=(255, 255, 255))
        d.text((M + 36, y), kick + "  \u2014  ", font=F_SANS(15), fill=RED)
        kx = M + 36 + d.textlength(kick + "  \u2014  ", font=F_SANS(15))
        block(d, kx, y, text, F_REG(14), W - M - kx, INK, spacing=1)
        y += 52
    rule(d, M, H - 40, W - M, 1)
    d.text((M, H - 32),
           "Also today: Nvidia misses its SEC filing deadline \u00b7 Hadjar takes a "
           "first F1 pole in Abu Dhabi \u00b7 A $40 HIV drug reaches Zambia",
           font=F_REG(12), fill=GREY)
    return img


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    out = sys.argv[2] if len(sys.argv) > 2 else "."
    for name, fn in (("a", variant_a), ("b", variant_b), ("c", variant_c)):
        if which in ("all", name):
            p = os.path.join(out, f"variant-{name}.png")
            fn().save(p, optimize=True)
            print(p, os.path.getsize(p), "bytes")

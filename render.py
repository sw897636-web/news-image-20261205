#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261205.

One image summing up the world's news of Saturday 5 December 2026.
Every fact and figure comes from research-news-image-20261205.md
(verified 5 Dec 2026, cutoff ~21:00 CST).

Two scheduled events whose outcomes were NOT yet known at draw time
(Hasan firing-squad execution, F1 Abu Dhabi qualifying) are NOT presented
as results. They appear only as scheduled items in ALSO ON. Their main
slots are filled by the research file's suggested replacements:
crypto wipe ($400B, ALSO ON 4) and the Riyadh intercept (ALSO ON 7).

v2: every story cell carries a photo band (Wikimedia Commons CC /
public-domain photos, see photos.md); the cell layout was re-flowed to
fit the pictures without dropping any text.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = os.path.expanduser(
    "~/workspace/makefun/news-image-20261122-review/"
    "dejavu-fonts-ttf-2.37/ttf")


def _font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def F_SERIF_B(s):
    return _font("DejaVuSerifCondensed-Bold.ttf", s)


def F_B(s):
    return _font("DejaVuSansCondensed-Bold.ttf", s)


def F_R(s):
    return _font("DejaVuSansCondensed.ttf", s)


BG = (247, 243, 232)
INK = (26, 26, 26)
BLUE = (20, 38, 76)
BLUE2 = (29, 78, 158)
RED = (158, 27, 27)
CELL_BG = (255, 255, 255)
CELL_BORDER = (201, 194, 178)
GRAY = (102, 102, 102)
GREEN = (30, 122, 52)
AMBER = (154, 106, 0)
ICON_BG = (220, 230, 242)
MAP_BG = (233, 237, 240)
LAND = (143, 163, 181)
LAND_EDGE = (110, 132, 150)
STRIP_BG = (237, 230, 211)
GRID = (216, 210, 192)

# ---------------------------------------------------------------- stories
# n, region, icon, badge, headline, fact, why, source
STORIES = [
    (1, "CHINA", "flame", "CONFIRMED",
     "Tunnel fire kills 26",
     "Bus trapped by fire; 26 dead",
     "WHY: Deadliest China road disaster in years",
     "CCTV, first reported Sat Dec 5 \u00b7 Reuters"),
    (2, "PAKISTAN", "bars", "CONFIRMED",
     "30 hostages held",
     "BLF raid: 5 dead, 30 held",
     "WHY: Hostage crisis at a giant copper mine",
     "Barrick + AFP/DFAT, Sat Dec 5"),
    (3, "SAUDI ARABIA", "missile", "OFFICIAL",
     "Saudi port hit",
     "Missile hits pier, none hurt",
     "WHY: Red Sea war reaches a Saudi port",
     "Coalition statement, 09:05 UTC Sat"),
    (4, "USA", "lectern", "CONFIRMED",
     "Trump taps Waltz",
     "Waltz to podium from Jan 1",
     "WHY: Loyalty pick for the toughest podium job",
     "Reuters, 04:36 UTC Sat Dec 5"),
    (5, "IRAN / USA", "plane", "CLAIM",
     "Iran: US own goal",
     "Iran: US jet hit by own side",
     "WHY: Tehran rewrites the downed-jet story",
     "Khatam al-Anbiya via WION, 13:44 UTC"),
    (6, "SAUDI ARABIA", "shield", "OFFICIAL",
     "Riyadh intercept",
     "Riyadh attack intercepted",
     "WHY: Houthis now target the Saudi capital",
     "Coalition statement, early Sat Dec 5"),
    (7, "MARKETS", "chart", "CONFIRMED",
     "$400B crypto wipe",
     "$400B wiped in 2 days",
     "WHY: The rout's scale, not just BTC's price",
     "Horizon digest, Sat Dec 5"),
    (8, "ITALY", "column", "CONFIRMED",
     "Cistern opens",
     "Cistern opens in Rome",
     "WHY: 1,900-year-old plumbing opens to public",
     "AP; opening Sat Dec 5"),
    (9, "ISRAEL", "building", "CONFIRMED",
     "Eisenkot's vow",
     "Vows emergency govt",
     "WHY: Israel's next govt fought in public",
     "Jerusalem Post live, Sat Dec 5"),
    (10, "MARKETS", "bitcoin", "CONFIRMED",
     "BTC at $45,194",
     "BTC $45,194, down 12.18%",
     "WHY: The crash did not stop at Friday's close",
     "Horizon digest, Sat Dec 5"),
    (11, "UK / TECH", "robot", "CONFIRMED",
     "Extinction warning",
     "Tallinn: AI extinction warning",
     "WHY: An AI backer wants training paused now",
     "BBC, published Sat Dec 5"),
    (12, "PACIFIC", "island", "CONFIRMED",
     "Nauru HIV tests",
     "HIV tests for Fiji arrivals",
     "WHY: A border rule from a health emergency",
     "ABC Australia; WHO statement Dec 5"),
    (13, "SYRIA / ISRAEL", "globe", "CONFIRMED",
     "UN row on Syria",
     "UN row after border clash",
     "WHY: A border firefight becomes a UN row",
     "North Press + Shafaq, Sat Dec 5"),
]

NUMBERS = [
    ("26", "DEAD \u00b7 FUJIAN TUNNEL"),
    ("30", "HOSTAGES \u00b7 REKO DIQ"),
    ("950+", "SECURED \u00b7 REKO DIQ"),
    ("$45,194", "BITCOIN \u00b7 SATURDAY"),
    ("\u20ac3.23M", "ROME CISTERN RESTORATION"),
    ("$400B+", "CRYPTO WIPED \u00b7 2 DAYS"),
]

ALSO_ON = [
    "Trump confirms US pilot rescued after F-16 went down near Iran",
    "Pak PM Sharif: freeing Reko Diq hostages is 'top priority'",
    "IRGC claims three tankers hit mines in the Strait of Hormuz",
    "Trump administration blocked Anthropic's advanced AI model Mythos",
    "WHO: mandatory HIV tests for travel 'not an effective solution'",
    "Israel sweeps Wadi al-Raqad, recovers bodies of six killed Friday",
    "F1 decider: Abu Dhabi qualifying tonight \u2014 Russell 282, Norris 274",
    "Fort Hood: Hasan firing-squad execution set for 1 p.m. CT today",
]

BADGE_STYLE = {
    "CONFIRMED": GREEN,
    "OFFICIAL": BLUE2,
    "CLAIM": AMBER,
}

# ---------------------------------------------------------------- photos
# One Wikimedia Commons (CC / public-domain) photo per story, cropped to
# the 326x53 band at the top of each cell. Vertical focus (0=top, 1=bottom)
# for the centre crop; default 0.42 (slightly above centre, where the
# subject usually sits). See photos.md for source + license per file.
PHOTO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "photos")
PHOTO_FOCUS = {4: 0.55, 6: 0.45, 10: 0.5, 11: 0.18, 12: 0.5}


def _load_photos():
    photos = {}
    for n in range(1, 14):
        path = os.path.join(PHOTO_DIR, "%02d.jpg" % n)
        if not os.path.exists(path):
            print("MISSING photo #%d: %s" % (n, path))
            continue
        im = Image.open(path).convert("RGB")
        w, h = im.size
        tw, th = 326, 53
        scale = max(tw / w, th / h)
        nw, nh = int(w * scale + 0.5), int(h * scale + 0.5)
        im = im.resize((nw, nh), Image.LANCZOS)
        cx0 = (nw - tw) // 2
        focus = PHOTO_FOCUS.get(n, 0.42)
        cy0 = int((nh - th) * focus)
        cy0 = max(0, min(nh - th, cy0))
        photos[n] = im.crop((cx0, cy0, cx0 + tw, cy0 + th))
    return photos


PHOTOS = _load_photos()

# ---------------------------------------------------------------- icons
def draw_icon(d, kind, x, y, s=22, color=BLUE):
    """Draw a small pictogram in a s x s box at (x, y)."""
    if kind == "flame":
        d.polygon([(x + 11, y + 1), (x + 14, y + 7), (x + 18, y + 6),
                   (x + 20, y + 12), (x + 16, y + 20), (x + 6, y + 20),
                   (x + 2, y + 12), (x + 6, y + 8), (x + 8, y + 4)],
                  fill=RED)
    elif kind == "bars":
        for bx in (4, 10, 16):
            d.rectangle([x + bx, y + 3, x + bx + 2, y + 19], fill=color)
    elif kind == "missile":
        d.polygon([(x + 11, y + 1), (x + 14, y + 6), (x + 14, y + 13),
                   (x + 11, y + 20), (x + 8, y + 13), (x + 8, y + 6)],
                  fill=color)
        d.polygon([(x + 8, y + 13), (x + 3, y + 18), (x + 8, y + 16)],
                  fill=color)
        d.polygon([(x + 14, y + 13), (x + 19, y + 18), (x + 14, y + 16)],
                  fill=color)
    elif kind == "lectern":
        d.polygon([(x + 6, y + 20), (x + 16, y + 20), (x + 14, y + 9),
                   (x + 8, y + 9)], fill=color)
        d.line([x + 11, y + 9, x + 11, y + 4], fill=color, width=2)
        d.ellipse([x + 10, y + 2, x + 12, y + 4], fill=color)
    elif kind == "plane":
        d.polygon([(x + 2, y + 12), (x + 8, y + 10), (x + 18, y + 3),
                   (x + 20, y + 5), (x + 12, y + 12), (x + 20, y + 14),
                   (x + 18, y + 17), (x + 9, y + 14), (x + 4, y + 17),
                   (x + 2, y + 13)], fill=color)
    elif kind == "shield":
        d.polygon([(x + 11, y + 2), (x + 19, y + 5), (x + 19, y + 11),
                   (x + 11, y + 20), (x + 3, y + 11), (x + 3, y + 5)],
                  outline=color, width=2)
        d.line([x + 7, y + 11, x + 10, y + 14, x + 15, y + 7],
               fill=color, width=2)
    elif kind == "chart":
        d.line([x + 3, y + 19, x + 3, y + 4], fill=color, width=2)
        d.line([x + 3, y + 19, x + 19, y + 19], fill=color, width=2)
        d.line([x + 4, y + 6, x + 9, y + 10, x + 13, y + 8, x + 18, y + 15],
               fill=RED, width=2)
        d.polygon([(x + 18, y + 15), (x + 14, y + 14), (x + 18, y + 18)],
                  fill=RED)
    elif kind == "column":
        d.rectangle([x + 5, y + 3, x + 17, y + 5], fill=color)
        d.rectangle([x + 8, y + 5, x + 14, y + 18], fill=color)
        d.rectangle([x + 5, y + 18, x + 17, y + 21], fill=color)
    elif kind == "building":
        d.polygon([(x + 3, y + 10), (x + 11, y + 3), (x + 19, y + 10)],
                  fill=color)
        for bx in (5, 10, 15):
            d.rectangle([x + bx, y + 11, x + bx + 2, y + 18], fill=color)
        d.rectangle([x + 3, y + 18, x + 19, y + 21], fill=color)
    elif kind == "bitcoin":
        d.ellipse([x + 2, y + 2, x + 20, y + 20], outline=color, width=2)
        d.text((x + 11, y + 11), "B", font=F_B(14), fill=color,
               anchor="mm")
    elif kind == "robot":
        d.rounded_rectangle([x + 4, y + 6, x + 18, y + 19], radius=3,
                            outline=color, width=2)
        d.line([x + 11, y + 6, x + 11, y + 2], fill=color, width=2)
        d.ellipse([x + 10, y + 1, x + 12, y + 3], fill=color)
        d.ellipse([x + 7, y + 10, x + 9, y + 12], fill=color)
        d.ellipse([x + 13, y + 10, x + 15, y + 12], fill=color)
        d.line([x + 8, y + 16, x + 14, y + 16], fill=color, width=2)
    elif kind == "island":
        d.ellipse([x + 3, y + 13, x + 19, y + 19], fill=color)
        d.line([x + 11, y + 13, x + 11, y + 5], fill=color, width=2)
        d.line([x + 11, y + 5, x + 6, y + 9], fill=color, width=2)
        d.line([x + 11, y + 5, x + 16, y + 9], fill=color, width=2)
        d.line([x + 11, y + 5, x + 11, y + 2], fill=color, width=2)
    elif kind == "globe":
        d.ellipse([x + 2, y + 2, x + 20, y + 20], outline=color, width=2)
        d.ellipse([x + 7, y + 2, x + 15, y + 20], outline=color, width=1)
        d.line([x + 2, y + 11, x + 20, y + 11], fill=color, width=1)


# ---------------------------------------------------------------- map
# Simplified continent outlines as (lon, lat) points.
NORTH_AMERICA = [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-115, 73),
                 (-105, 73), (-95, 80), (-85, 75), (-80, 73), (-75, 71),
                 (-65, 62), (-55, 52), (-60, 46), (-65, 44), (-70, 42),
                 (-75, 36), (-80, 32), (-81, 26), (-85, 29), (-90, 21),
                 (-94, 18), (-97, 16), (-100, 17), (-105, 20), (-110, 23),
                 (-114, 28), (-120, 34), (-124, 40), (-124, 48), (-130, 55),
                 (-140, 60), (-150, 59), (-158, 58), (-165, 60)]
GREENLAND = [(-55, 60), (-45, 60), (-40, 64), (-32, 68), (-22, 70),
             (-25, 74), (-35, 77), (-50, 77), (-58, 74), (-58, 68),
             (-55, 64)]
SOUTH_AMERICA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12),
                 (-71, -18), (-70, -24), (-70, -32), (-72, -40), (-73, -46),
                 (-70, -52), (-66, -55), (-65, -48), (-60, -40), (-53, -33),
                 (-48, -28), (-41, -22), (-37, -13), (-35, -7), (-40, -3),
                 (-44, -2), (-50, 0), (-54, 4), (-59, 8), (-64, 10),
                 (-70, 11), (-77, 8)]
AFRICA = [(-17, 15), (-16, 21), (-11, 28), (-6, 33), (-1, 35), (9, 37),
          (11, 34), (20, 32), (30, 31), (33, 30), (35, 28), (38, 22),
          (40, 18), (43, 12), (48, 11), (51, 10), (46, 2), (41, -2),
          (40, -10), (36, -16), (33, -24), (29, -31), (25, -34), (19, -35),
          (16, -30), (14, -22), (12, -14), (9, -4), (9, 4), (-6, 5),
          (-12, 8), (-16, 12)]
EURASIA = [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-1, 50),
           (2, 51), (4, 53), (8, 55), (8, 57), (10, 59), (6, 61), (10, 64),
           (14, 67), (19, 69), (25, 71), (30, 70), (33, 68), (38, 66),
           (42, 67), (48, 68), (54, 69), (60, 69), (66, 71), (72, 72),
           (78, 73), (85, 75), (95, 76), (104, 77), (112, 74), (120, 73),
           (128, 72), (136, 72), (144, 71), (152, 70), (158, 69), (162, 66),
           (169, 66), (178, 65), (178, 62), (170, 60), (162, 59), (158, 55),
           (156, 51), (142, 54), (141, 48), (139, 44), (136, 42), (132, 38),
           (129, 34), (127, 35), (126, 38), (124, 39), (121, 38), (120, 35),
           (122, 31), (120, 28), (118, 25), (115, 22), (110, 20), (108, 18),
           (106, 16), (104, 12), (103, 8), (101, 7), (99, 9), (98, 12),
           (97, 16), (94, 17), (92, 21), (90, 22), (88, 22), (86, 20),
           (84, 18), (81, 16), (80, 13), (77, 8), (75, 11), (73, 15),
           (71, 19), (68, 22), (66, 24), (64, 25), (61, 25), (58, 26),
           (56, 27), (54, 27), (52, 26), (50, 26), (48, 28), (48, 30),
           (50, 29), (52, 25), (55, 22), (57, 20), (55, 17), (52, 15),
           (48, 14), (45, 13), (43, 12), (42, 15), (40, 18), (38, 21),
           (36, 24), (34, 27), (33, 29), (32, 31), (34, 31), (36, 36),
           (33, 36), (30, 36), (27, 37), (26, 38), (23, 36), (22, 37),
           (21, 38), (19, 40), (18, 40), (16, 38), (15, 38), (12, 42),
           (10, 44), (8, 44), (6, 43), (3, 43), (0, 40), (-2, 37),
           (-5, 36)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
             (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
             (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (0, 53), (1, 51), (-3, 50)]
JAPAN = [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (140, 39),
         (141, 41), (142, 43), (143, 44), (141, 45), (140, 42), (139, 38),
         (136, 36), (133, 35), (131, 33)]
NEW_GUINEA = [(131, -1), (136, -2), (141, -3), (146, -6), (150, -8),
              (147, -9), (142, -8), (138, -8), (134, -4), (131, -2)]
BORNEO = [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (113, -3),
          (110, -2), (109, 0)]
SUMATRA = [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (104, -5),
           (101, -1), (98, 2)]
JAVA = [(105, -6), (110, -7), (114, -8), (114, -9), (108, -8), (105, -7)]
NEW_ZEALAND = [(167, -45), (170, -43), (173, -41), (175, -38), (178, -38),
               (175, -40), (172, -42), (168, -46)]
CONTINENTS = [NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA,
              AUSTRALIA, UK, JAPAN, NEW_GUINEA, BORNEO, SUMATRA, JAVA,
              NEW_ZEALAND]

# pin number -> (lon, lat, label dx, label dy)
PINS = {
    1: (119, 26, 0, 0),
    2: (62, 29, 10, -16),
    3: (42, 16.7, -12, 16),
    4: (-77, 39, -16, 0),
    5: (56, 26, 16, 8),
    6: (46.7, 24.6, 0, -18),
    7: (-74, 40.7, 0, -18),
    8: (12.5, 42, 0, 0),
    9: (35.2, 31.8, -14, -14),
    10: (-0.1, 51.5, 0, 0),
    11: (24.7, 59.4, 0, 0),
    12: (166.9, -0.5, 0, 0),
    13: (36.3, 33.5, 12, 14),
}


# ---------------------------------------------------------------- checks
def check_widths():
    """Print any text that would overflow its box. Returns warning count."""
    warns = 0

    def w(text, f):
        return f.getlength(text)

    for (n, region, icon, badge, headline, fact, why, src) in STORIES:
        if w(headline, F_B(27)) > 316:
            print("OVERFLOW headline #%d: %r = %.0fpx" %
                  (n, headline, w(headline, F_B(27))))
            warns += 1
        if w(fact, F_R(19)) > 316:
            print("OVERFLOW fact #%d: %r = %.0fpx" %
                  (n, fact, w(fact, F_R(19))))
            warns += 1
        if w(why, F_R(13)) > 316:
            print("OVERFLOW why #%d: %r = %.0fpx" %
                  (n, why, w(why, F_R(13))))
            warns += 1
        if w(src, F_R(11)) > 316:
            print("OVERFLOW source #%d: %r = %.0fpx" %
                  (n, src, w(src, F_R(11))))
            warns += 1
        chip = "SAT \u00b7 " + region
        chip_w = w(chip, F_B(13)) + 12
        badge_w = w(badge, F_B(11)) + 12
        row = 30 + chip_w + 4 + badge_w
        if row > 322:
            print("OVERFLOW chip row #%d: %.0fpx" % (n, row))
            warns += 1
    sub = ("Tunnel fire kills 26  \u00b7  30 hostages at mine  \u00b7  "
           "Trump taps Waltz  \u00b7  BTC $45,194")
    if w(sub, F_R(15)) > 1000:
        print("OVERFLOW subhead: %.0fpx" % w(sub, F_R(15)))
        warns += 1
    for i, item in enumerate(ALSO_ON, 1):
        if w("\u2022 " + item, F_R(13)) > 494:
            print("OVERFLOW also-on #%d: %.0fpx" %
                  (i, w("\u2022 " + item, F_R(13))))
            warns += 1
    foot1 = ("DATE CHECK \u2014 EXCLUDED, NOT 5 DEC: Abby Choi verdict "
             "\u00b7 BTC $51,575 \u00b7 Woolworths hack \u00b7 Riyadh "
             "intercept \u00b7 Sydney 41.7\u00b0C \u00b7 Papua riots "
             "\u00b7 Gonz\u00e1lez returns \u00b7 'Netflix tax' "
             "\u2014 all Dec 4")
    foot2 = ("F-16 crash & rescue \u00b7 Bolton sentenced \u00b7 Huang "
             "transcript \u00b7 US payrolls -6,000 \u2014 Dec 4  \u00b7  "
             "F1 race \u2014 Dec 6  \u00b7  BTC Sat $45,194, -12.18% "
             "(Horizon)")
    foot3 = ("CONFIRMED \u2014 two sources    \u00b7    OFFICIAL \u2014 "
             "official statement    \u00b7    CLAIM \u2014 one side's claim")
    for j, line in enumerate((foot1, foot2, foot3), 1):
        if w(line, F_R(12)) > 1000:
            print("OVERFLOW footer line %d: %.0fpx" % (j, w(line, F_R(12))))
            warns += 1
    print("width check: %d warnings" % warns)
    return warns


# ---------------------------------------------------------------- draw
def draw_masthead(d):
    d.rectangle([0, 0, W, 88], fill=BLUE)
    d.text((W // 2, 8), "THE WORLD IN ONE DAY", font=F_SERIF_B(40),
           fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 50), "SATURDAY, 5 DECEMBER 2026", font=F_B(20),
           fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 72),
           "Tunnel fire kills 26  \u00b7  30 hostages at mine  \u00b7  "
           "Trump taps Waltz  \u00b7  BTC $45,194",
           font=F_R(15), fill=(200, 210, 230), anchor="ma")


def draw_numbers(d):
    d.rectangle([0, 88, W, 130], fill=STRIP_BG)
    d.line([0, 88, W, 88], fill=CELL_BORDER, width=1)
    d.line([0, 130, W, 130], fill=CELL_BORDER, width=1)
    col_w = W // 6
    for i, (value, label) in enumerate(NUMBERS):
        cx = col_w * i + col_w // 2
        d.text((cx, 92), value, font=F_B(24), fill=BLUE, anchor="ma")
        d.text((cx, 116), label, font=F_B(11), fill=INK, anchor="ma")
        if i:
            d.line([col_w * i, 94, col_w * i, 124], fill=CELL_BORDER,
                   width=1)


def draw_cell(img, d, story):
    n, region, icon, badge, headline, fact, why, src = story
    col = (n - 1) % 3
    row = (n - 1) // 3
    cx = 12 + col * 336
    cy = 130 + row * 136
    d.rectangle([cx, cy, cx + 328, cy + 136], fill=CELL_BG,
                outline=CELL_BORDER, width=1)
    # photo band across the top of the cell
    photo = PHOTOS.get(n)
    if photo is not None:
        img.paste(photo, (cx + 1, cy + 1))
    else:
        d.rectangle([cx + 1, cy + 1, cx + 327, cy + 54], fill=ICON_BG)
        draw_icon(d, icon, cx + 150, cy + 16)
    # number circle, overlaid on the photo with a white ring
    d.ellipse([cx + 3, cy + 3, cx + 25, cy + 25], fill=BLUE,
              outline=(255, 255, 255), width=2)
    d.text((cx + 14, cy + 14), str(n), font=F_B(14),
           fill=(255, 255, 255), anchor="mm")
    # date chip, overlaid on the photo
    chip = "SAT \u00b7 " + region
    chip_w = F_B(13).getlength(chip) + 12
    d.rectangle([cx + 30, cy + 3, cx + 30 + chip_w, cy + 23], fill=RED)
    d.text((cx + 36, cy + 13), chip, font=F_B(13),
           fill=(255, 255, 255), anchor="lm")
    # badge pill, right aligned, overlaid on the photo
    bc = BADGE_STYLE[badge]
    bw = F_B(11).getlength(badge) + 12
    bx1 = cx + 328 - 6
    bx0 = bx1 - bw
    d.rounded_rectangle([bx0, cy + 3, bx1, cy + 23], radius=10,
                        fill=(255, 255, 255), outline=bc, width=1)
    d.text(((bx0 + bx1) // 2, cy + 13), badge, font=F_B(11), fill=bc,
           anchor="mm")
    # headline, fact, why, source
    d.text((cx + 6, cy + 57), headline, font=F_B(27), fill=INK)
    d.text((cx + 6, cy + 86), fact, font=F_R(19), fill=INK)
    d.text((cx + 6, cy + 107), "WHY:", font=F_B(13), fill=BLUE2)
    why_rest = why[4:]
    d.text((cx + 6 + F_B(13).getlength("WHY:"), cy + 107), why_rest,
           font=F_R(13), fill=(68, 68, 68))
    d.text((cx + 6, cy + 121), src, font=F_R(11), fill=GRAY)


def draw_tonight(d):
    # Fill the two empty slots in the last grid row (row 5, cols 2-3).
    x, y, w, h = 348, 674, 664, 136
    d.rectangle([x, y, x + w, y + h], fill=MAP_BG, outline=BLUE, width=1)
    d.text((x + 10, y + 10), "STILL TO COME TONIGHT", font=F_B(17),
           fill=BLUE)
    d.text((x + 10, y + 38),
           "F1 Abu Dhabi qualifying, 22:00\u201323:00 CST \u2014 "
           "Russell 282, Norris 274",
           font=F_R(15), fill=INK)
    d.text((x + 10, y + 62),
           "Fort Hood: Hasan firing-squad execution, 1 p.m. CT",
           font=F_R(15), fill=INK)
    d.text((x + 10, y + 90), "Outcomes unknown at press time.",
           font=F_R(13), fill=GRAY)
    d.text((x + 10, y + 110),
           "Both events are listed under ALSO ON below.",
           font=F_R(13), fill=GRAY)


def draw_map(d):
    d.text((12, 814), "WHERE IT HAPPENED \u2014 13 STORIES PINNED",
           font=F_B(16), fill=BLUE)
    mx0, my0, mx1, my1 = 12, 832, 1012, 908
    d.rectangle([mx0, my0, mx1, my1], fill=MAP_BG, outline=CELL_BORDER,
                width=1)

    def px(lon):
        return mx0 + (lon + 180.0) / 360.0 * (mx1 - mx0)

    def py(lat):
        return my1 - (lat + 40.0) / 118.0 * (my1 - my0)

    # graticule
    for lon in range(-150, 180, 30):
        d.line([px(lon), my0, px(lon), my1], fill=GRID, width=1)
    for lat in (-30, 0, 30, 60):
        d.line([mx0, py(lat), mx1, py(lat)], fill=GRID, width=1)
    # continents
    for poly in CONTINENTS:
        pts = [(px(lon), py(lat)) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    # pins
    for n in sorted(PINS):
        lon, lat, dx, dy = PINS[n]
        x, y = px(lon), py(lat)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=RED)
        lx, ly = x + dx, y + dy
        if dx or dy:
            d.line([x, y, lx, ly], fill=RED, width=1)
        d.ellipse([lx - 9, ly - 9, lx + 9, ly + 9], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((lx, ly), str(n), font=F_B(12), fill=(255, 255, 255),
               anchor="mm")


def draw_also_on(d):
    d.text((12, 912), "ALSO ON SATURDAY 5 DECEMBER \u00b7 8 MORE",
           font=F_B(17), fill=BLUE)
    for i, item in enumerate(ALSO_ON):
        col = i % 2
        row = i // 2
        x = 12 + col * 506
        y = 930 + row * 12
        d.text((x, y), "\u2022 " + item, font=F_R(13), fill=INK)


def draw_footer(d):
    d.line([0, 984, W, 984], fill=CELL_BORDER, width=1)
    d.text((12, 986),
           "DATE CHECK \u2014 EXCLUDED, NOT 5 DEC: Abby Choi verdict "
           "\u00b7 BTC $51,575 \u00b7 Woolworths hack \u00b7 Riyadh "
           "intercept \u00b7 Sydney 41.7\u00b0C \u00b7 Papua riots "
           "\u00b7 Gonz\u00e1lez returns \u00b7 'Netflix tax' "
           "\u2014 all Dec 4",
           font=F_R(12), fill=INK)
    d.text((12, 998),
           "F-16 crash & rescue \u00b7 Bolton sentenced \u00b7 Huang "
           "transcript \u00b7 US payrolls -6,000 \u2014 Dec 4  \u00b7  "
           "F1 race \u2014 Dec 6  \u00b7  BTC Sat $45,194, -12.18% "
           "(Horizon)",
           font=F_R(12), fill=INK)
    d.text((12, 1010),
           "CONFIRMED \u2014 two sources    \u00b7    OFFICIAL \u2014 "
           "official statement    \u00b7    CLAIM \u2014 one side's claim",
           font=F_R(12), fill=GRAY)


def main():
    check_widths()
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_numbers(d)
    for story in STORIES:
        draw_cell(img, d, story)
    draw_tonight(d)
    draw_map(d)
    draw_also_on(d)
    draw_footer(d)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, "PNG")
    print("saved", out, img.size)


if __name__ == "__main__":
    main()

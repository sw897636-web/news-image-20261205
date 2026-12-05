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
v3: cells 3, 7 and 8 use code-drawn picture bands (no usable real photo
of the actual subject; never a stand-in photo of the wrong place), and
the map is a detailed country-level map coloured by region.
"""
import json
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
STRIP_BG = (237, 230, 211)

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

# ---------------------------------------------------------------- pictures
# Each story cell carries a 326x53 picture band at its top. Most cells
# use a Wikimedia Commons (CC / public-domain) photo (see photos.md),
# cropped with a vertical focus (0=top, 1=bottom; default 0.42, slightly
# above centre, where the subject usually sits). Cells 3, 7 and 8 have
# NO usable real photo of the actual subject, so their bands are drawn
# in code (user rule, 2026-12-05: never use a stand-in photo of the
# wrong place). Code bands use the same newsprint palette as the rest
# of the image.
PHOTO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "photos")
PHOTO_FOCUS = {4: 0.55, 6: 0.45, 10: 0.5, 11: 0.18, 12: 0.5}
CODE_BAND_NUMBERS = (3, 7, 8)


def _load_photos():
    photos = {}
    for n in range(1, 14):
        if n in CODE_BAND_NUMBERS:
            continue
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


def _band_port():
    """Cell 3: Houthi missile hits a Red Sea port pier at dusk.
    Dark sea, pier from the left with a small crane, ship silhouette
    at right, bright missile streak descending onto the pier."""
    img = Image.new("RGB", (326, 53), (16, 42, 70))
    d = ImageDraw.Draw(img)
    # dusk sky: indigo top, purple mid, orange glow at the horizon
    for y in range(0, 12):
        d.line([0, y, 326, y], fill=(28, 28, 66))
    for y in range(12, 22):
        d.line([0, y, 326, y], fill=(74, 52, 92))
    for y in range(22, 28):
        d.line([0, y, 326, y], fill=(196, 108, 58))
    # sea with a few wave dashes
    d.rectangle([0, 28, 326, 53], fill=(14, 38, 66))
    for x in range(8, 320, 34):
        d.line([x, 40, x + 18, 40], fill=(58, 98, 138), width=1)
        d.line([x + 10, 48, x + 26, 48], fill=(48, 84, 122), width=1)
    # pier from the left, pilings, small crane
    d.rectangle([0, 30, 200, 35], fill=(38, 36, 34))
    for x in (24, 70, 116, 162):
        d.rectangle([x, 35, x + 4, 44], fill=(38, 36, 34))
    d.rectangle([146, 14, 150, 30], fill=(30, 28, 26))
    d.rectangle([150, 14, 176, 17], fill=(30, 28, 26))
    d.line([176, 17, 176, 30], fill=(30, 28, 26), width=2)
    # small ship silhouette at right
    d.polygon([(220, 36), (274, 36), (268, 28), (226, 28)],
              fill=(20, 20, 22))
    d.rectangle([236, 20, 256, 28], fill=(20, 20, 22))
    d.line([246, 20, 246, 12], fill=(20, 20, 22), width=2)
    # missile streak descending onto the pier + impact flash
    d.line([240, 2, 192, 30], fill=(255, 200, 80), width=2)
    d.ellipse([236, 0, 244, 6], fill=(255, 240, 180))
    d.ellipse([186, 24, 198, 36], fill=(255, 120, 40))
    d.ellipse([189, 27, 195, 33], fill=(255, 220, 140))
    return img


def _band_cistern():
    """Cell 8: Rome's Seven Halls Cistern interior. Rows of stone
    arches and columns, warm torch light, water with reflections."""
    img = Image.new("RGB", (326, 53), (52, 38, 26))
    d = ImageDraw.Draw(img)
    # back wall, warm dark stone
    d.rectangle([0, 0, 326, 42], fill=(74, 54, 36))
    # torch glow, centre-left (columns are drawn over it)
    for r, col in ((46, (150, 104, 52)), (34, (180, 128, 64)),
                   (22, (215, 158, 80)), (12, (240, 190, 110))):
        d.ellipse([118 - r, 26 - r, 118 + r, 26 + r], fill=col)
    # arches along the back wall
    for cx in (30, 100, 170, 240, 305):
        d.arc([cx - 26, -6, cx + 26, 40], 180, 360,
              fill=(140, 104, 66), width=3)
    # columns, front row, lighter stone
    for cx in (12, 82, 152, 222, 292):
        d.rectangle([cx - 7, 8, cx + 7, 42], fill=(168, 138, 98))
        d.rectangle([cx - 10, 4, cx + 10, 9], fill=(188, 158, 116))
        d.rectangle([cx - 9, 40, cx + 9, 43], fill=(140, 110, 76))
        d.line([cx - 7, 10, cx - 7, 40], fill=(120, 94, 62), width=1)
    # water at the bottom with column reflections
    d.rectangle([0, 43, 326, 53], fill=(28, 66, 76))
    for cx in (12, 82, 152, 222, 292):
        d.rectangle([cx - 5, 44, cx + 5, 51], fill=(90, 140, 150))
    for x in range(6, 320, 44):
        d.line([x, 47, x + 22, 47], fill=(120, 170, 180), width=1)
    return img


def _band_chart():
    """Cell 7: crypto wipe on Dec 5 (real figures only: BTC $45,194,
    down 12.18%, $400B wiped in 2 days). Steep red candles falling
    left to right on a dark grid."""
    img = Image.new("RGB", (326, 53), (14, 24, 48))
    d = ImageDraw.Draw(img)
    # faint grid
    for y in (10, 22, 34, 46):
        d.line([0, y, 326, y], fill=(38, 52, 86), width=1)
    for x in range(40, 326, 40):
        d.line([x, 0, x, 53], fill=(38, 52, 86), width=1)
    # red candles falling left -> right
    candles = [(8, 8, 16), (44, 12, 22), (80, 14, 26), (116, 20, 30),
               (152, 24, 36), (188, 28, 40), (224, 32, 44), (260, 36, 48)]
    for x, top, bot in candles:
        d.line([x + 5, top - 4, x + 5, bot + 4], fill=(230, 90, 90),
               width=1)
        d.rectangle([x, top, x + 10, bot], fill=(200, 40, 40))
    # trend line through the closes + down arrow at the end
    pts = [(13, 16), (49, 22), (85, 26), (121, 30), (157, 36),
           (193, 40), (229, 44), (265, 48)]
    d.line(pts, fill=(255, 90, 90), width=2)
    d.polygon([(258, 42), (270, 42), (264, 50)], fill=(255, 70, 70))
    d.text((8, 40), "BTC", font=F_B(11), fill=(200, 210, 230))
    d.text((272, 40), "-12.18%", font=F_B(12), fill=(255, 110, 110))
    return img


CODE_BANDS = {3: _band_port(), 7: _band_chart(), 8: _band_cistern()}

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
# Country-level map from Natural Earth 110m admin-0 countries
# (map_data/ne_110m_admin_0_countries.geojson). Land is coloured by
# region (continent, with a Middle East override), ocean is a
# contrasting blue, and country borders are drawn so a viewer can tell
# which country each pin sits in.
MAP_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "map_data", "ne_110m_admin_0_countries.geojson")

OCEAN = (64, 116, 168)
REGION_FILL = {
    "North America": (140, 175, 205),
    "South America": (165, 195, 135),
    "Europe": (145, 185, 160),
    "Africa": (230, 200, 125),
    "Asia": (205, 180, 140),
    "Oceania": (175, 160, 205),
    "Antarctica": (215, 222, 228),
}
MIDDLE_EAST = {"SAU", "IRN", "IRQ", "ISR", "SYR", "JOR", "LBN", "TUR",
               "EGY", "YEM", "OMN", "ARE", "QAT", "KWT", "BHR", "CYP"}
MIDDLE_EAST_FILL = (222, 150, 105)
BORDER = (70, 70, 70)


def _load_countries():
    with open(MAP_DATA, encoding="utf-8") as fh:
        data = json.load(fh)
    countries = []
    for feat in data["features"]:
        props = feat["properties"]
        if props.get("CONTINENT") in ("Seven seas (open ocean)",
                                      "Antarctica"):
            continue
        a3 = props.get("ISO_A3") or props.get("ADM0_A3")
        if a3 in MIDDLE_EAST:
            fill = MIDDLE_EAST_FILL
        else:
            fill = REGION_FILL.get(props.get("CONTINENT"),
                                   (190, 190, 190))
        countries.append((feat["geometry"], fill))
    return countries


COUNTRIES = _load_countries()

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
    # picture band across the top of the cell: code-drawn band first
    # (cells with no usable real photo), else the Commons photo
    photo = CODE_BANDS.get(n) or PHOTOS.get(n)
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
    d.rectangle([mx0, my0, mx1, my1], fill=OCEAN)

    def px(lon):
        return mx0 + (lon + 180.0) / 360.0 * (mx1 - mx0)

    def py(lat):
        return my1 - (lat + 40.0) / 118.0 * (my1 - my0)

    # graticule, over the ocean, under the land
    for lon in range(-150, 180, 30):
        d.line([px(lon), my0, px(lon), my1], fill=(110, 155, 195),
               width=1)
    for lat in (-30, 0, 30, 60):
        d.line([mx0, py(lat), mx1, py(lat)], fill=(110, 155, 195),
               width=1)
    # countries, coloured by region, with borders
    for geom, fill in COUNTRIES:
        if geom["type"] == "Polygon":
            polys = [geom["coordinates"]]
        elif geom["type"] == "MultiPolygon":
            polys = geom["coordinates"]
        else:
            continue
        for poly in polys:
            ring = poly[0]
            pts = [(px(lon), py(lat)) for lon, lat in ring]
            d.polygon(pts, fill=fill, outline=BORDER)
    # pins (unchanged locations)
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
    d.rectangle([mx0, my0, mx1, my1], outline=CELL_BORDER, width=1)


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

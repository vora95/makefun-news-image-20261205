#!/usr/bin/env python3
"""Render the front page for Saturday 5 December 2026.

Draws THE WORLD IN ONE DAY as a 1024x1024 newspaper front page with PIL:
masthead, lead story, 11 featured stories, a world map with 24 datelines,
17 ALSO ON stories, a markets strip (Friday 4 Dec close) and a sources footer.

Deterministic: stdlib + PIL only, no network, no clock, no randomness.
Running it twice produces byte-identical PNG output.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (178, 34, 34)
GREY = (110, 104, 92)
LAND = (216, 210, 196)
LAND_EDGE = (122, 114, 100)
MAP_BG = (238, 234, 224)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def rule(draw, y, weight=1, x0=28, x1=996):
    draw.line([(x0, y), (x1, y)], fill=INK, width=weight)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, 1017, 1017], outline=INK, width=2)

    # ---- Masthead -------------------------------------------------------
    f_title = font(SERIF_B, 52)
    d.text((512, 20), "THE WORLD IN ONE DAY", font=f_title, fill=INK, anchor="ma")
    f_sub = font(SANS_B, 15)
    d.text((512, 78), "SATURDAY 5 DECEMBER 2026  ·  29 STORIES  ·  SIX CONTINENTS",
           font=f_sub, fill=INK, anchor="ma")
    rule(d, 100, 3)
    rule(d, 105, 1)

    # ---- Lead -----------------------------------------------------------
    f_kick = font(SANS_B, 12)
    d.text((28, 112), "LEAD — FORT HOOD, TEXAS", font=f_kick, fill=RED)
    f_lead = font(SERIF_B, 29)
    lead_lines = wrap(d, "Firing squad ends 64-year wait as Fort Hood gunman is executed",
                      f_lead, 968)
    y = 132
    for ln in lead_lines:
        d.text((28, y), ln, font=f_lead, fill=INK)
        y += 34
    f_deck = font(SANS, 14)
    deck = ("Nidal Hasan, who fatally shot 13 people in the 2009 attack, is put to "
            "death — the US military's first execution since 1961, and its first "
            "by firing squad since 1945.")
    y = 196
    for ln in wrap(d, deck, f_deck, 968):
        d.text((28, y), ln, font=f_deck, fill=INK)
        y += 18
    rule(d, 246, 1)

    # ---- Featured -------------------------------------------------------
    f_fhead = font(SANS_B, 14)
    d.text((28, 254), "THE DAY IN FULL", font=f_fhead, fill=INK)
    d.text((996, 254), "11 FEATURED STORIES", font=f_fhead, fill=GREY, anchor="ra")

    featured = [
        ("RIYADH — Saudis announce military response to Houthi attacks",
         "Riyadh says a missile aimed at the capital region was intercepted."),
        ("FUJIAN — Truck fire in highway tunnel kills 26",
         "One of China's deadliest road disasters in years."),
        ("REKO DIQ — Gunmen storm copper-gold mine; 5 killed, hostages taken",
         "1,251 people later freed, authorities say; two Australians held."),
        ("HORMUZ — US F-16 crashes over the strait; pilot rescued",
         "Jet went down on Friday; the pilot was picked up off Oman."),
        ("KYIV — Russian attacks kill four more, Zelenskyy says",
         "Energy sites still the main target as the strikes grind on."),
        ("BANJUL — Gambia votes as Barrow seeks a third term",
         "Prices, jobs and migration dominate the presidential poll."),
        ("SPACE — Tianwen-2 samples asteroid Kamo'oalewa",
         "Smallest body ever sampled; material due back on Earth in 2027."),
        ("LUSAKA — Twice-yearly HIV jab reaches Zambia at $40 a year",
         "Generic lenacapavir is nearly 100% effective; Uganda, Zimbabwe next."),
        ("LONDON — MI6 chief warns of \u2018severe\u2019 AI risks",
         "Blaise Metreweli urges global cooperation on AI and hybrid threats."),
        ("MANCHESTER — United end winless run after bus protest",
         "Cunha double seals 3\u20131 over Coventry; Pochettino's first win."),
        ("TECH — Cognition raises $3bn; Nvidia delays its 10-Q",
         "Devin valued at $78bn as Huang faces Congress over China chips."),
    ]
    f_fh = font(SANS_B, 13)
    f_fd = font(SANS, 11)
    col_x = [28, 524]
    col_w = 472
    row_h = 44
    for i, (head, deck) in enumerate(featured):
        cx = col_x[i % 2]
        cy = 276 + (i // 2) * row_h
        lines = wrap(d, head, f_fh, col_w)[:2]
        ly = cy
        for ln in lines:
            d.text((cx, ly), ln, font=f_fh, fill=INK)
            ly += 15
        d.text((cx, ly + 1), deck, font=f_fd, fill=GREY)
    rule(d, 560, 1)

    # ---- Map ------------------------------------------------------------
    d.text((28, 568), "WHERE IT HAPPENED — 24 DATELINES", font=f_fhead, fill=INK)
    mx0, my0, mx1, my1 = 28, 588, 996, 758
    d.rectangle([mx0, my0, mx1, my1], fill=MAP_BG, outline=INK, width=1)

    def px(lon, lat):
        x = mx0 + (lon + 170.0) / 360.0 * (mx1 - mx0)
        y = my0 + (85.0 - lat) / 145.0 * (my1 - my0)
        return x, y

    continents = [
        # North America
        [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
         (-80, 73), (-75, 72), (-70, 62), (-65, 60), (-60, 55), (-55, 47),
         (-60, 45), (-65, 44), (-70, 42), (-75, 38), (-80, 32), (-81, 26),
         (-84, 30), (-90, 29), (-97, 26), (-105, 20), (-110, 23), (-115, 28),
         (-120, 34), (-125, 40), (-125, 49), (-130, 55), (-140, 60),
         (-155, 58), (-165, 60)],
        # Greenland
        [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-22, 70), (-25, 76),
         (-40, 80), (-58, 78), (-60, 74)],
        # South America
        [(-80, 10), (-75, 10), (-70, 12), (-62, 10), (-55, 6), (-50, 0),
         (-44, -3), (-35, -8), (-40, -20), (-48, -27), (-55, -35), (-65, -41),
         (-70, -50), (-73, -54), (-70, -40), (-70, -30), (-75, -20),
         (-80, -12), (-80, -5)],
        # Africa
        [(-10, 35), (-5, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
         (37, 22), (40, 15), (43, 11), (48, 10), (51, 12), (45, 5), (40, -5),
         (40, -15), (35, -25), (32, -29), (25, -34), (18, -35), (15, -27),
         (12, -18), (9, -1), (4, 6), (-8, 5), (-13, 8), (-17, 15), (-16, 20),
         (-15, 28)],
        # Eurasia
        [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (5, 53), (8, 57),
         (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (32, 70),
         (40, 68), (50, 69), (60, 70), (70, 72), (80, 73), (90, 75), (100, 76),
         (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 70),
         (170, 67), (178, 65), (170, 60), (162, 56), (158, 52), (150, 59),
         (142, 55), (140, 50), (135, 45), (130, 42), (127, 40), (122, 38),
         (120, 32), (115, 23), (110, 20), (105, 10), (103, 5), (100, 8),
         (98, 12), (95, 16), (92, 20), (90, 22), (86, 20), (80, 15), (76, 10),
         (72, 20), (66, 25), (60, 25), (57, 26), (52, 28), (50, 29), (48, 30),
         (44, 29), (40, 31), (36, 36), (30, 36), (26, 38), (23, 36), (19, 40),
         (15, 44), (12, 44), (8, 44), (3, 42), (0, 39), (-2, 37), (-6, 36)],
        # United Kingdom
        [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
        # Australia
        [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
         (135, -35), (140, -38), (145, -38), (150, -37), (153, -32),
         (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
         (137, -12), (135, -15), (132, -12), (130, -13), (126, -14),
         (122, -17), (118, -20)],
        # Japan
        [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (140, 39),
         (141, 41), (142, 44), (144, 44), (141, 42), (140, 38), (138, 35),
         (135, 33), (131, 31)],
        # Sumatra
        [(95, 5), (100, 0), (104, -3), (106, -6), (103, -5), (99, 0)],
        # Borneo
        [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (113, -4), (109, -1)],
        # New Guinea
        [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (146, -8),
         (141, -8), (136, -4)],
        # New Zealand
        [(167, -45), (170, -42), (173, -40), (175, -38), (178, -38),
         (175, -40), (172, -43), (168, -46)],
    ]
    for poly in continents:
        d.polygon([px(lon, lat) for lon, lat in poly], fill=LAND,
                  outline=LAND_EDGE)

    # datelines: numbered dots; the legend below the map names each number.
    # (Direct labels overlap in the Europe / Gulf clusters, so numbers win.)
    spots = [
        ("Fort Hood", -97.8, 31.1), ("Washington", -77.0, 38.9),
        ("New York", -74.0, 40.7), ("Manchester", -2.2, 53.5),
        ("London", -0.1, 51.5), ("Brussels", 4.35, 50.85),
        ("Berlin", 13.4, 52.5), ("Paris", 2.35, 48.85),
        ("Athens", 23.7, 38.0), ("Kyiv", 30.5, 50.45),
        ("Riyadh", 46.7, 24.6), ("Fujairah", 56.3, 25.1),
        ("Hormuz", 56.5, 27.5), ("Doha", 51.5, 25.3),
        ("Beirut", 35.5, 33.9), ("Gaza", 34.45, 31.5),
        ("Banjul", -16.6, 13.45), ("Addis Ababa", 38.7, 9.0),
        ("Abuja", 7.5, 9.0), ("Tunis", 10.2, 36.8),
        ("Lusaka", 28.3, -15.4), ("Reko Diq", 62.0, 29.0),
        ("Fujian", 119.3, 26.1), ("Wellington", 174.8, -41.3),
    ]
    f_num = font(SANS_B, 8)
    for i, (name, lon, lat) in enumerate(spots, start=1):
        x, y = px(lon, lat)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=RED, outline=INK, width=1)
        d.text((x, y - 5), str(i), font=f_num, fill=(255, 255, 255),
               anchor="ma")
    f_leg = font(SANS, 9)
    leg1 = ("1 Fort Hood \u00b7 2 Washington \u00b7 3 New York \u00b7 4 Manchester \u00b7 "
            "5 London \u00b7 6 Brussels \u00b7 7 Berlin \u00b7 8 Paris \u00b7 9 Athens \u00b7 "
            "10 Kyiv \u00b7 11 Riyadh \u00b7 12 Fujairah")
    leg2 = ("13 Hormuz \u00b7 14 Doha \u00b7 15 Beirut \u00b7 16 Gaza \u00b7 17 Banjul \u00b7 "
            "18 Addis Ababa \u00b7 19 Abuja \u00b7 20 Tunis \u00b7 21 Lusaka \u00b7 "
            "22 Reko Diq \u00b7 23 Fujian \u00b7 24 Wellington")
    d.text((512, 762), leg1, font=f_leg, fill=INK, anchor="ma")
    d.text((512, 774), leg2, font=f_leg, fill=INK, anchor="ma")

    # ---- ALSO ON --------------------------------------------------------
    d.text((28, 792), "ALSO ON — 17 MORE STORIES", font=f_fhead, fill=INK)
    also = [
        ("FUJAIRAH", "Tanker attacked; crew safe."),
        ("DOHA", "Qatar mediates US\u2013Iran talks."),
        ("BEIRUT", "Hezbollah blocks roads over disarmament."),
        ("GAZA", "Floods wreck ~40,000 shelters since Nov."),
        ("BRUSSELS", "De Wever calls budget talks for Monday."),
        ("BERLIN", "AfD seeks first state premier."),
        ("PARIS", "France to halve Russian tourist visas."),
        ("ATHENS", "Tax portal offline after cyberattack."),
        ("ADDIS ABABA", "Abiy set for executive presidency."),
        ("ABUJA", "Deadly attacks in Plateau State."),
        ("TUNIS", "23 migrants dead off the coast."),
        ("WELLINGTON", "Recount confirms Labour electorate win."),
        ("CARACAS", "Machado convoy attacked."),
        ("BRAS\u00cdLIA", "Court reviews Bolsonaro sentence law."),
        ("HAVANA", "Plane drops leaflets calling for vote."),
        ("TUAM", "21 infant remains found at old home."),
        ("WASHINGTON", "Waltz to be press secretary; Lagarde offered WEF chair."),
    ]
    f_ao = font(SANS, 12)
    f_aob = font(SANS_B, 12)
    for i, (place, text) in enumerate(also):
        cx = col_x[i % 2]
        cy = 812 + (i // 2) * 16
        d.text((cx, cy), place + " — ", font=f_aob, fill=INK)
        pw = d.textlength(place + " — ", font=f_aob)
        d.text((cx + pw, cy), text, font=f_ao, fill=INK)

    # ---- Markets strip --------------------------------------------------
    d.rectangle([28, 962, 996, 988], fill=INK)
    f_mk = font(SANS_B, 9)
    markets = ("MARKETS \u00b7 FRIDAY CLOSE 4 DEC \u00b7 S&P 500 7,297.07 \u22121.47% \u00b7 "
               "NASDAQ 24,186.78 \u22122.37% \u00b7 DOW 50,760.79 \u22120.77% \u00b7 "
               "GOLD $3,810 +1% \u00b7 BTC $48,300 \u22128.5% \u00b7 "
               "JOBS \u22126,000 \u00b7 VIX +17.7%")
    d.text((512, 968), markets, font=f_mk, fill=(255, 255, 255), anchor="ma")

    # ---- Footer ---------------------------------------------------------
    f_ft = font(SANS, 10)
    d.text((512, 996), "Sources: Reuters \u00b7 BBC \u00b7 AP \u00b7 The Star \u00b7 NBC Sports \u00b7 "
           "TRT World \u00b7 Open Chronicle \u00b7 The News Observatory \u2014 "
           "All stories verified live, 5 Dec 2026.",
           font=f_ft, fill=GREY, anchor="ma")

    img.save(OUT, "PNG")
    print("wrote %s" % OUT)


if __name__ == "__main__":
    main()

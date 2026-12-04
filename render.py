#!/usr/bin/env python3
"""Render THE FRIDAY GLOBE — one-page newspaper summing up world news of
Friday 4 December 2026. Draws entry.png (1024x1024, < 1 MiB) with PIL.

Layout, top to bottom:
  masthead (title + date + schematic six-continent map)
  hero panel: Kyiv day of mourning, with a drawn half-mast flag illustration
  feature row: Hormuz / Kim returns / US jobs / Italy strike
  grid: 5 columns x 5 rows of short stories from every continent
  "also today" ticker strip + sources footer
All 30 stories were verified against live news sources on 4 Dec 2026.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
MUTED = (74, 74, 74)
RULE = (163, 22, 33)          # masthead red
NAVY = (24, 38, 66)           # hero night sky
GOLD = (214, 178, 44)
BLUE = (29, 78, 158)
TEAL = (14, 110, 110)
BROWN = (140, 90, 0)
CRIMSON = (176, 58, 46)
GREEN = (31, 120, 60)
CARD = (255, 253, 247)
CARD_LINE = (205, 198, 180)


def font(name, size):
    """Load a bundled font, falling back to system paths, then PIL default."""
    candidates = [
        os.path.join(HERE, "fonts", name),
        os.path.join("/usr/share/fonts/truetype/liberation", name),
        os.path.join("/usr/share/fonts/truetype/dejavu", name),
    ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)
SANS2_B = lambda s: font("DejaVuSans-Bold.ttf", s)

TAG_COLORS = {
    "EUROPE": BLUE, "MIDDLE EAST": BROWN, "ASIA": CRIMSON,
    "AMERICAS": TEAL, "AFRICA": (120, 72, 20), "OCEANIA": (90, 60, 140),
    "TECH": (60, 60, 60), "MARKETS": (40, 90, 40), "SCIENCE": (100, 40, 110),
    "BUSINESS": (40, 90, 40), "SPORT": (150, 40, 90),
}


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- stories
HERO = {
    "tag": "UKRAINE  ·  EUROPE  —  LEAD STORY",
    "head": "KYIV MOURNS AFTER THREE DAYS OF STRIKES",
    "body": ("Kyiv falls silent for a day of mourning after Russian strikes "
             "on 2\u20133 December killed 13 \u2014 four at a mall in Obolon "
             "and an 80-year-old opera musician."),
    "fact": "13 killed in Kyiv  ·  Mall hit in Obolon  ·  Opera bassist Oleksandr Melnyk, 80, among the dead",
}

FEATURES = [
    ("MIDDLE EAST", "Iran claims tanker hit a mine in Hormuz",
     "Tehran\u2019s IRGC says a tanker caught fire after hitting a naval mine; "
     "monitors have not verified the claim."),
    ("ASIA", "Kim returns home after China state visit",
     "Kim crossed home by armoured train at dawn after Xi talks in Beijing "
     "and a Tianjin port tour, KCNA says."),
    ("AMERICAS  ·  MARKETS", "US jobs report due ahead of Fed call",
     "Markets await November payrolls today, the last big labour reading "
     "before the Federal Reserve\u2019s next rate decision."),
    ("EUROPE", "Italy grinds to a halt in general strike",
     "Rail, transport and schools stop nationwide as unions strike over pay "
     "and the budget; disruption is expected through the day."),
]

GRID = [
    ("EUROPE", "Berlin summons envoy, sends more missiles",
     "More IRIS-T missiles pledged after a drone hit its Kyiv embassy."),
    ("EUROPE", "EU cuts asylum relocation pledges",
     "30,000 relocations or \u20ac600m for 2027 \u2014 below the Commission\u2019s plan."),
    ("EUROPE", "Serbia\u2019s ruling party to boycott vote",
     "Party quits the 27 Dec race, clearing the way for the Student List."),
    ("EUROPE", "Moscow: leaders\u2019 call tape is authentic",
     "Lavrov calls the leaked call real; London and Paris call it fake."),
    ("EUROPE", "Estonia shuts border with Russia",
     "Tallinn closes the frontier over alleged sabotage and arson plots."),
    ("EUROPE", "EU widens shadow-fleet checks",
     "France and the EU step up checks on about 670 shadow ships."),
    ("MIDDLE EAST", "Gaza force plan: 500 troops in 60 days",
     "A US general outlines a possible Gaza deployment within two months."),
    ("MIDDLE EAST", "Netanyahu coalition wobbles",
     "Six MPs quit Bennett\u2019s party, shaking Israel\u2019s government."),
    ("AMERICAS", "Gonz\u00e1lez returns to Venezuela",
     "Exiled leader lands home after two years, greeted by crowds."),
    ("AMERICAS", "Trump signs permitting overhaul",
     "President signs a bipartisan law speeding energy and grid builds."),
    ("AMERICAS", "Bolton faces sentencing today",
     "Ex-NSA chief, 78, learns his fate; prosecutors seek five years."),
    ("AMERICAS", "Nvidia chief admits chip smuggling",
     "Jensen Huang tells the Senate some chips were smuggled into China."),
    ("TECH", "Big Tech warns AI threatens security",
     "Tech giants urge faster encryption upgrades as AI threats grow."),
    ("ASIA", "Duterte trial hears Ressa testimony",
     "Maria Ressa testifies on day three of the ex-president\u2019s trial."),
    ("ASIA", "Sara Duterte testifies in Senate trial",
     "Philippine VP faces senators over wealth charges in her trial."),
    ("ASIA", "Seoul shares jump on chip gains",
     "South Korean stocks open sharply higher Friday, led by chipmakers."),
    ("MARKETS", "Bitcoin steadies near $93,000",
     "Crypto holds after a rout sparked by quantum-computing warnings."),
    ("ASIA", "India\u2019s central bank decides today",
     "RBI policy call awaited as the rupee firms near 92.74 to the dollar."),
    ("ASIA", "India eyes $1 trillion in exports",
     "New Delhi targets 16% export growth, far above 3% global growth."),
    ("AFRICA", "UN condemns Darfur drone strike",
     "Guterres demands accountability after a drone hit CARE\u2019s Nyala site."),
    ("AFRICA", "Militants recruit on TikTok",
     "Boko Haram and ISWAP spread propaganda on TikTok, researchers say."),
    ("SPORT", "Hakimi, Chawinga are Africa\u2019s best",
     "Hakimi and Chawinga named the continent\u2019s 2026 Players of the Year."),
    ("OCEANIA", "Woolworths ran \u2018illusory discounts\u2019",
     "Court rules the giant misled shoppers with fake discounts."),
    ("SCIENCE", "Gaia maps the Milky Way in detail",
     "Europe\u2019s Gaia telescope delivers its sharpest map yet of our galaxy."),
    ("BUSINESS", "Tesla\u2013SpaceX: no merger deal yet",
     "Chair Denholm says talks continue on Musk\u2019s $3.5tn combination."),
]

TICKER = ("ALSO TODAY  \u2014  Oil falls: Brent $92.94, WTI $84.36  \u00b7  DoorDash says hackers used "
          "AI tools in data breach  \u00b7  Twitch names Discord chairman Stephen Gillett as CEO  \u00b7  "
          "Football: Newcastle 2\u20131 Man Utd; Barcelona 2\u20131 Atl\u00e9tico  \u00b7  Extreme weather to "
          "cost Europe \u20ac112bn in 2026  \u00b7  Russell Brand appeals rape convictions")

FOOTER = ("Sources: BBC \u00b7 Euronews \u00b7 AP \u00b7 Reuters \u00b7 CNN \u00b7 Bloomberg \u00b7 KCNA \u00b7 "
          "Al Jazeera \u2014 every story dated Friday 4 December 2026")


# ---------------------------------------------------------------- drawing
def draw_map_panel(draw, x0, y0, x1, y1):
    """Schematic six-continent map with story counts per region."""
    draw.rectangle([x0, y0, x1, y1], fill=(226, 234, 240), outline=CARD_LINE)
    draw.text((x0 + 10, y0 + 6), "SIX CONTINENTS \u2014 30 STORIES",
              font=SANS_B(11), fill=INK)
    # rough continent blobs: (label, count, colour, polygon)
    blobs = [
        ("N. AMERICA", 7, TEAL, [(16, 8), (52, 2), (86, 6), (90, 22), (58, 30), (28, 26)]),
        ("S. AMERICA", 0, TEAL, [(64, 34), (90, 32), (94, 54), (76, 64), (62, 48)]),
        ("EUROPE", 8, BLUE, [(136, 4), (164, 0), (172, 12), (150, 20), (134, 14)]),
        ("AFRICA", 3, (120, 72, 20), [(136, 26), (168, 24), (178, 40), (164, 58), (144, 52), (134, 36)]),
        ("ASIA", 7, CRIMSON, [(178, 2), (244, 0), (266, 14), (252, 28), (210, 30), (182, 20)]),
        ("OCEANIA", 1, (90, 60, 140), [(246, 40), (272, 38), (278, 50), (254, 54)]),
    ]
    ox, oy = x0 + 8, y0 + 22
    for label, count, colour, poly in blobs:
        pts = [(ox + px, oy + py) for px, py in poly]
        draw.polygon(pts, fill=colour)
        cx = sum(p[0] for p in pts) // len(pts)
        cy = sum(p[1] for p in pts) // len(pts)
        if count:
            draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 255, 255),
                         outline=INK)
            t = str(count)
            tw = draw.textlength(t, font=SANS_B(11))
            draw.text((cx - tw / 2, cy - 8), t, font=SANS_B(11), fill=INK)
    draw.text((x0 + 8, y0 + 90),
              "N. AMERICA 7  \u00b7  EUROPE 8  \u00b7  MIDEAST 3  \u00b7  ASIA 7  \u00b7  AFRICA 3  \u00b7  OCEANIA 1",
              font=SANS(8), fill=MUTED)


def draw_hero_art(draw, x0, y0, x1, y1):
    """Night sky, half-mast Ukrainian flag, candles, city silhouette."""
    draw.rectangle([x0, y0, x1, y1], fill=NAVY)
    import random
    rng = random.Random(4122026)
    for _ in range(46):
        sx = rng.randint(x0 + 4, x1 - 4)
        sy = rng.randint(y0 + 4, y0 + 58)
        r = rng.choice([1, 1, 2])
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(220, 225, 240))
    # city silhouette
    base = y1 - 26
    bx = x0 + 8
    while bx < x1 - 14:
        bw = rng.randint(14, 30)
        bh = rng.randint(12, 34)
        draw.rectangle([bx, base - bh, bx + bw, base + 26], fill=(13, 22, 40))
        bx += bw + 4
    # flagpole + half-mast flag
    px = x0 + 52
    draw.rectangle([px, y0 + 14, px + 4, y1 - 26], fill=(200, 200, 200))
    draw.ellipse([px - 2, y0 + 8, px + 6, y0 + 16], fill=GOLD)
    fy0, fy1 = y0 + 34, y0 + 78
    draw.rectangle([px + 4, fy0, x1 - 26, (fy0 + fy1) // 2], fill=(0, 91, 187))
    draw.rectangle([px + 4, (fy0 + fy1) // 2, x1 - 26, fy1], fill=(255, 213, 0))
    draw.text((x0 + 12, y0 + 84), "FLAGS AT HALF-MAST",
              font=SANS_B(11), fill=(255, 255, 255))
    # candles
    for i, cx in enumerate([x1 - 96, x1 - 66, x1 - 36]):
        ch = 26 - i * 3
        draw.rectangle([cx - 5, y1 - 26 - ch, cx + 5, y1 - 26], fill=(240, 235, 220))
        draw.ellipse([cx - 5, y1 - 34 - ch, cx + 5, y1 - 24 - ch], fill=(255, 170, 40))
        draw.ellipse([cx - 2, y1 - 32 - ch, cx + 2, y1 - 26 - ch], fill=(255, 230, 130))
    draw.text((x0 + 12, y1 - 22), "KYIV  \u00b7  4 DECEMBER 2026",
              font=SANS_B(10), fill=(200, 208, 224))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 20                      # outer margin
    CW = W - 2 * M              # 984 content width

    # ---- masthead ----
    y = 14
    d.text((M, y), "THE FRIDAY GLOBE", font=SERIF_B(64), fill=INK)
    d.text((M, y + 72), "FRIDAY, 4 DECEMBER 2026", font=SANS_B(17), fill=RULE)
    d.text((M + 262, y + 73), "30 STORIES  \u00b7  SIX CONTINENTS  \u00b7  ONE DAY, ONE PAGE",
           font=SANS(14), fill=MUTED)
    draw_map_panel(d, M + 668, y - 2, M + CW, y + 106)
    d.line([M, y + 108, M + CW, y + 108], fill=RULE, width=3)
    d.line([M, y + 113, M + CW, y + 113], fill=INK, width=1)

    # ---- hero ----
    hy0, hy1 = 140, 308
    d.rectangle([M, hy0, M + CW, hy1], fill=CARD, outline=CARD_LINE)
    hx = M + 16
    d.text((hx, hy0 + 10), HERO["tag"], font=SANS_B(12), fill=RULE)
    head_lines = wrap(d, HERO["head"], SERIF_B(32), 606)
    yy = draw_lines(d, hx, hy0 + 28, head_lines, SERIF_B(32), INK, 35)
    body_lines = wrap(d, HERO["body"], SANS(15), 606)
    yy = draw_lines(d, hx, yy + 4, body_lines, SANS(15), INK, 19)
    d.line([hx, yy + 4, hx + 606, yy + 4], fill=CARD_LINE, width=1)
    d.text((hx, yy + 9), HERO["fact"], font=SANS_B(12), fill=MUTED)
    draw_hero_art(d, M + CW - 330, hy0, M + CW, hy1)

    # ---- feature row ----
    fy0, fy1 = 320, 452
    fw = (CW - 3 * 10) // 4
    for i, (tag, head, body) in enumerate(FEATURES):
        x0 = M + i * (fw + 10)
        d.rectangle([x0, fy0, x0 + fw, fy1], fill=CARD, outline=CARD_LINE)
        d.rectangle([x0, fy0, x0 + fw, fy0 + 4], fill=RULE)
        tx = x0 + 12
        d.text((tx, fy0 + 12), tag, font=SANS_B(11),
               fill=TAG_COLORS.get(tag.split("  ")[0], INK))
        hl = wrap(d, head, SERIF_B(19), fw - 24)
        yy = draw_lines(d, tx, fy0 + 32, hl[:2], SERIF_B(19), INK, 22)
        bl = wrap(d, body, SANS(12), fw - 24)
        draw_lines(d, tx, yy + 3, bl[:4], SANS(12), MUTED, 15)

    # ---- grid 5 x 5 ----
    gy0 = 464
    gw = (CW - 4 * 8) // 5
    gh = 82
    for i, (tag, head, body) in enumerate(GRID):
        r, c = divmod(i, 5)
        x0 = M + c * (gw + 8)
        y0 = gy0 + r * (gh + 8)
        d.rectangle([x0, y0, x0 + gw, y0 + gh], fill=CARD, outline=CARD_LINE)
        tx = x0 + 9
        d.text((tx, y0 + 6), tag, font=SANS_B(9),
               fill=TAG_COLORS.get(tag, INK))
        hl = wrap(d, head, SANS_B(12), gw - 18)
        yy = draw_lines(d, tx, y0 + 20, hl[:2], SANS_B(12), INK, 14)
        bl = wrap(d, body, SANS(10), gw - 18)
        draw_lines(d, tx, yy + 2, bl[:2], SANS(10), MUTED, 12)

    # ---- ticker + footer ----
    ty0 = gy0 + 5 * gh + 4 * 8 + 12
    d.rectangle([M, ty0, M + CW, ty0 + 44], fill=(232, 226, 210),
                outline=CARD_LINE)
    tl = wrap(d, TICKER, SANS(12), CW - 24)
    draw_lines(d, M + 12, ty0 + 5, tl[:2], SANS(12), INK, 16)
    d.text((M, ty0 + 54), FOOTER, font=SANS(11), fill=MUTED)
    d.text((M + CW - 210, ty0 + 54), "THE FRIDAY GLOBE", font=SANS_B(11),
           fill=INK)

    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()

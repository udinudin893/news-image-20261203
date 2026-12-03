#!/usr/bin/env python3
"""Render THE WORLD TODAY — Thursday 3 December 2026.

A hero-led visual story grid (not a dense broadsheet): one big lead story,
three illustrated hero cards, three short cards, and an "also today" ticker.
Every headline is drawn large enough to read at thumbnail size.

Runs with Pillow at build time only. The committed entry.png is what the
grader's stock Python copies (see main.py); nothing here runs at grade time.
No network.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 247, 239)
NAVY = (15, 36, 64)
NAVY_DARK = (10, 26, 46)
GOLD = (201, 162, 39)
GOLD_LIGHT = (232, 196, 90)
CHARCOAL = (27, 27, 27)
WHITE = (255, 255, 255)
CREAM = (240, 232, 214)
GRAY = (110, 110, 104)
INK = (24, 24, 24)

FONT_DIR = "/usr/share/fonts/truetype/liberation"
SERIF_B = os.path.join(FONT_DIR, "LiberationSerif-Bold.ttf")
SERIF_I = os.path.join(FONT_DIR, "LiberationSerif-Italic.ttf")
SANS_B = os.path.join(FONT_DIR, "LiberationSans-Bold.ttf")
SANS_R = os.path.join(FONT_DIR, "LiberationSans-Regular.ttf")


def F(path, size):
    return ImageFont.truetype(path, size)


def tw(draw, text, font):
    return draw.textlength(text, font=font)


def fit_font(draw, text, path, start, maxw, minimum=14):
    """Largest font size (<= start) at which text fits maxw."""
    size = start
    while size > minimum:
        f = F(path, size)
        if tw(draw, text, f) <= maxw:
            return f
        size -= 1
    return F(path, minimum)


def wrap(draw, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(draw, trial, font) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, font, fill, leading=None):
    if leading is None:
        leading = int(font.size * 1.12)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def star_points(cx, cy, r_out, r_in, n=8, rot=-90):
    pts = []
    for i in range(n * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180.0 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_buffett_portrait(base):
    """Dignified memorial silhouette bust in a gold-ringed navy medallion.

    A solid gold silhouette (no cartoon face) keeps the obituary sober:
    the lead is a death, not a mascot.
    """
    cx, cy, r = 828, 292, 118
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # navy medallion fill
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=NAVY + (255,))
    # gold silhouette: shoulders, neck, head
    d.ellipse((cx - 88, cy + 44, cx + 88, cy + 138), fill=GOLD + (255,))
    d.rectangle((cx - 17, cy - 6, cx + 17, cy + 56), fill=GOLD + (255,))
    d.ellipse((cx - 52, cy - 64, cx + 52, cy + 40), fill=GOLD + (255,))
    # navy tie cut-out so the suit reads as a suit
    d.polygon([(cx - 12, cy + 52), (cx + 12, cy + 52), (cx + 16, cy + 94),
               (cx, cy + 114), (cx - 16, cy + 94)], fill=NAVY + (255,))
    # clip to the medallion circle
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    base.paste(Image.alpha_composite(base.convert("RGBA"), layer), (0, 0), mask)
    d = ImageDraw.Draw(base)
    # gold ring
    d.ellipse((cx - r - 7, cy - r - 7, cx + r + 7, cy + r + 7),
              outline=GOLD, width=7)
    # dates under the medallion
    f = F(SANS_B, 24)
    t = "1930 – 2026"
    d.text((cx - tw(d, t, f) / 2, cy + r + 12), t, font=f, fill=GOLD_LIGHT)


def draw_train_band(d, x0, y0, x1, y1):
    """Armoured train front for the Kim card."""
    d.rectangle((x0, y0, x1, y1), fill=(122, 18, 18))
    # train body
    tx0, tx1 = x0 + 108, x0 + 212
    d.rounded_rectangle((tx0, y0 + 10, tx1, y1 - 12), radius=8,
                        fill=(31, 77, 46))
    d.rounded_rectangle((tx0 - 6, y0 + 4, tx1 + 6, y0 + 16), radius=6,
                        fill=(24, 58, 35))
    # windows
    for wx in (tx0 + 12, tx0 + 58):
        d.rectangle((wx, y0 + 22, wx + 34, y0 + 40), fill=(216, 232, 240))
    # red star on the front
    d.polygon(star_points((tx0 + 52), y0 + 50, 7, 3, n=5),
              fill=(220, 40, 40))
    # headlights + rails
    for hx in (tx0 + 10, tx1 - 10):
        d.ellipse((hx - 5, y1 - 22, hx + 5, y1 - 12), fill=(255, 230, 130))
    d.line((x0 + 16, y1 - 4, x1 - 16, y1 - 4), fill=(200, 200, 200), width=3)


def draw_kyiv_band(d, x0, y0, x1, y1):
    """Skyline + blast burst for the Kyiv card."""
    d.rectangle((x0, y0, x1, y1), fill=(27, 37, 48))
    base_y = y1 - 6
    heights = [26, 40, 18, 34, 46, 22, 38, 28]
    bw = (x1 - x0 - 32) // len(heights)
    for i, hh in enumerate(heights):
        bx = x0 + 16 + i * bw
        d.rectangle((bx, base_y - hh, bx + bw - 4, base_y), fill=(12, 18, 26))
    # blast burst, right side
    bx, by = x1 - 62, y0 + 26
    d.polygon(star_points(bx, by, 26, 11), fill=(255, 122, 26))
    d.polygon(star_points(bx, by, 15, 7), fill=(255, 214, 90))


def draw_film_band(d, x0, y0, x1, y1):
    """Film strip for the Caine card."""
    d.rectangle((x0, y0, x1, y1), fill=(9, 54, 56))
    d.rectangle((x0 + 16, y0 + 12, x1 - 16, y1 - 12), fill=(10, 10, 10))
    for sx in range(x0 + 26, x1 - 26, 22):
        d.rectangle((sx, y0 + 16, sx + 12, y0 + 24), fill=(240, 240, 240))
        d.rectangle((sx, y1 - 24, sx + 12, y1 - 16), fill=(240, 240, 240))
    # gold star in the middle frame
    d.polygon(star_points((x0 + x1) // 2, (y0 + y1) // 2, 15, 6, n=5),
              fill=GOLD)


def hero_card(d, x, y, w, h, bg, kicker, headline_lines, deck, band=None):
    d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=bg)
    if band is not None:
        band(d, x, y, x + w, y + 64)
        ty = y + 76
    else:
        ty = y + 14
    kf = F(SANS_B, 19)
    d.text((x + 16, ty), kicker, font=kf, fill=GOLD_LIGHT)
    hy = ty + 30
    for ln in headline_lines:
        f = fit_font(d, ln, SANS_B, 40, w - 32, minimum=26)
        d.text((x + 16, hy), ln, font=f, fill=WHITE)
        hy += int(f.size * 1.08)
    df = fit_font(d, deck, SERIF_I, 22, w - 32, minimum=17)
    d.text((x + 16, hy + 8), deck, font=df, fill=CREAM)
    return y + h


def short_card(d, x, y, w, h, bg, bar, kicker, headline_lines, deck, motif):
    d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=bg)
    d.rectangle((x, y + 10, x + 10, y + h - 10), fill=bar)
    motif(d, x + w - 52, y + 16)
    kf = F(SANS_B, 18)
    d.text((x + 22, y + 14), kicker, font=kf, fill=GOLD_LIGHT)
    hy = y + 42
    for ln in headline_lines:
        f = fit_font(d, ln, SANS_B, 34, w - 40, minimum=24)
        d.text((x + 22, hy), ln, font=f, fill=WHITE)
        hy += int(f.size * 1.08)
    df = fit_font(d, deck, SERIF_I, 21, w - 44, minimum=16)
    d.text((x + 22, hy + 4), deck, font=df, fill=CREAM)


def motif_waves(d, mx, my):
    d.ellipse((mx, my, mx + 36, my + 36), fill=(255, 255, 255))
    for wy in (my + 12, my + 20):
        d.arc((mx + 7, wy, mx + 29, wy + 12), 180, 360, fill=(29, 53, 87),
              width=3)


def motif_ai(d, mx, my):
    d.ellipse((mx, my, mx + 36, my + 36), fill=GOLD)
    f = F(SANS_B, 17)
    t = "AI"
    d.text((mx + 18 - tw(d, t, f) / 2, my + 7), t, font=f, fill=(40, 20, 40))


def motif_ball(d, mx, my):
    d.ellipse((mx, my, mx + 36, my + 36), fill=(255, 255, 255),
              outline=(20, 20, 20), width=2)
    cx, cy = mx + 18, my + 18
    pent = []
    for i in range(5):
        a = math.radians(-90 + i * 72)
        pent.append((cx + 8 * math.cos(a), cy + 8 * math.sin(a)))
    d.polygon(pent, fill=(20, 20, 20))
    for i in range(5):
        a = math.radians(-90 + i * 72)
        d.line((cx + 8 * math.cos(a), cy + 8 * math.sin(a),
                cx + 16 * math.cos(a), cy + 16 * math.sin(a)),
               fill=(20, 20, 20), width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle((0, 0, W, 116), fill=NAVY)
    title = "THE WORLD TODAY"
    tf = F(SERIF_B, 72)
    d.text((28, 16), title, font=tf, fill=WHITE)
    rf = F(SANS_B, 27)
    d.text((W - 28 - tw(d, "THURSDAY", rf), 22), "THURSDAY", font=rf,
           fill=GOLD_LIGHT)
    rf2 = F(SANS_B, 27)
    d.text((W - 28 - tw(d, "3 DECEMBER 2026", rf2), 58), "3 DECEMBER 2026",
           font=rf2, fill=WHITE)
    d.rectangle((0, 116, W, 121), fill=GOLD)

    # ---- Lead story: Buffett -------------------------------------------
    d.rectangle((0, 121, W, 468), fill=CHARCOAL)
    kf = F(SANS_B, 23)
    d.text((28, 138), "LEAD STORY  •  OBITUARY", font=kf, fill=GOLD)
    hf = F(SANS_B, 98)
    d.text((28, 166), "BUFFETT", font=hf, fill=WHITE)
    d.text((28, 264), "DIES AT 96", font=hf, fill=WHITE)
    df = F(SANS_B, 27)
    d.text((28, 372), "THE ORACLE OF OMAHA  •  1930–2026", font=df,
           fill=GOLD_LIGHT)
    sf = F(SERIF_I, 26)
    d.text((28, 404), "Berkshire Hathaway's legendary investor.", font=sf,
           fill=CREAM)
    d.text((28, 434), "Tributes pour in from Obama to Wall Street.", font=sf,
           fill=CREAM)
    draw_buffett_portrait(img)
    d = ImageDraw.Draw(img)

    # ---- Hero row --------------------------------------------------------
    y2, h2, cw = 480, 232, 320
    hero_card(d, 24, y2, cw, h2, (158, 27, 27), "CHINA  •  DIPLOMACY",
              ["KIM IN", "BEIJING"],
              "First state visit in 15 years",
              band=draw_train_band)
    hero_card(d, 352, y2, cw, h2, (38, 49, 62), "UKRAINE  •  WAR",
              ["KYIV HIT:", "24 KILLED"],
              "German embassy damaged",
              band=draw_kyiv_band)
    hero_card(d, 680, y2, cw, h2, (14, 79, 82), "CINEMA  •  OBITUARY",
              ["MICHAEL CAINE", "DIES AT 93"],
              "Two-time Oscar winner",
              band=draw_film_band)

    # ---- Short row -------------------------------------------------------
    y3, h3 = 724, 160
    short_card(d, 24, y3, cw, h3, (29, 53, 87), (201, 162, 39),
               "MIGRATION  •  TRAGEDY", ["224 DEAD IN", "BOAT TRAGEDY"],
               "Boat capsizes off Mauritania", motif_waves)
    short_card(d, 352, y3, cw, h3, (74, 25, 66), (201, 162, 39),
               "LANGUAGE  •  AI", ["'SLOPAGANDA'"],
               "Oxford's Word of the Year 2026", motif_ai)
    short_card(d, 680, y3, cw, h3, (20, 83, 45), (201, 162, 39),
               "FOOTBALL  •  MLS", ["MESSI'S MIAMI", "OUT"],
               "Champions stunned in playoffs", motif_ball)

    # ---- Also-today ticker ----------------------------------------------
    d.rectangle((0, 892, W, 978), fill=NAVY)
    ticker = [
        "ALSO TODAY:  EPSTEIN FILES BILL  •  MLB LOCKOUT  •  OIL TOPS $96",
        "INDIA GDP 7.9%  •  DUTERTE PLEADS NOT GUILTY  •  GUKESH DRAWS GAME 7",
        "M7.5 QUAKE OFF ALASKA  •  TWITCH CEO STEPS DOWN  •  SENSEX DOWN 852",
    ]
    ty = 900
    for i, line in enumerate(ticker):
        f = fit_font(d, line, SANS_B, 24, W - 48, minimum=18)
        fill = GOLD_LIGHT if i == 0 else WHITE
        d.text((24, ty), line, font=f, fill=fill)
        ty += 26

    # ---- Footer ----------------------------------------------------------
    ff = F(SANS_R, 19)
    foot = "THE WORLD TODAY  •  THURSDAY 3 DECEMBER 2026  •  SOURCES: BBC • CNN • REUTERS • AP"
    d.text(((W - tw(d, foot, ff)) / 2, 990), foot, font=ff, fill=GRAY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("saved", out, img.size)


if __name__ == "__main__":
    main()

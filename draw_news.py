#!/usr/bin/env python3
"""Draw the Aica News front page for Friday 4 December 2026.

Fresh, self-contained drawing code: a 1024x1024 newspaper front page
built only from PIL primitives (rectangles, polygons, ellipses, lines)
and DejaVu fonts. Writes entry.png next to this file.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (163, 18, 18)
BLUE = (31, 78, 121)
GREY = (90, 86, 76)
SKY = (178, 214, 235)
SEA = (64, 120, 160)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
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


def draw_lines(draw, lines, x, y, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_train_panel(draw, x0, y0, x1, y1):
    """Armoured train crossing a bridge, under the flags of China and the DPRK."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY, outline=INK, width=2)
    # sun
    draw.ellipse([x1 - 78, y0 + 14, x1 - 28, y0 + 64], fill=(240, 196, 66),
                 outline=(200, 150, 30), width=2)
    # distant hills
    draw.polygon([(x0, y1 - 90), (x0 + 90, y1 - 150), (x0 + 190, y1 - 90)],
                 fill=(150, 185, 140))
    draw.polygon([(x0 + 150, y1 - 90), (x0 + 260, y1 - 165), (x1, y1 - 90)],
                 fill=(128, 168, 128))
    # river
    draw.rectangle([x0, y1 - 78, x1, y1], fill=SEA)
    draw.line([(x0 + 12, y1 - 52), (x0 + 90, y1 - 52)], fill=(255, 255, 255), width=3)
    draw.line([(x0 + 150, y1 - 34), (x0 + 260, y1 - 34)], fill=(255, 255, 255), width=3)
    # bridge deck and pillars
    deck_y = y1 - 78
    draw.rectangle([x0, deck_y - 8, x1, deck_y], fill=(120, 84, 52))
    for px in (x0 + 60, x0 + 170, x0 + 280):
        draw.rectangle([px, deck_y, px + 12, y1], fill=(96, 66, 40))
    # train: two cars, dark green
    ty = deck_y - 8
    for cx in (x0 + 22, x0 + 168):
        draw.rectangle([cx, ty - 62, cx + 132, ty], fill=(38, 84, 52),
                       outline=INK, width=2)
        for wx0 in (10, 52, 94):
            draw.rectangle([cx + wx0, ty - 52, cx + wx0 + 30, ty - 26],
                           fill=(200, 225, 240), outline=INK, width=1)
        for wx in (cx + 22, cx + 66, cx + 110):
            draw.ellipse([wx - 9, ty - 10, wx + 9, ty + 8], fill=INK)
    # locomotive nose
    draw.polygon([(x0 + 300, ty - 62), (x0 + 322, ty - 40), (x0 + 322, ty)],
                 fill=(30, 66, 42), outline=INK)
    # flags on poles above the train
    for fx, flag in ((x0 + 40, "cn"), (x0 + 110, "kp")):
        draw.line([(fx, y0 + 18), (fx, ty - 66)], fill=INK, width=3)
        if flag == "cn":
            draw.polygon([(fx, y0 + 18), (fx + 52, y0 + 28), (fx, y0 + 40)],
                         fill=(222, 41, 16), outline=INK)
            draw.ellipse([fx + 8, y0 + 23, fx + 14, y0 + 29], fill=(255, 222, 0))
        else:
            draw.polygon([(fx, y0 + 18), (fx + 52, y0 + 28), (fx, y0 + 40)],
                         fill=(200, 40, 40), outline=INK)
            draw.rectangle([fx, y0 + 26, fx + 52, y0 + 33], fill=(255, 255, 255))
            draw.ellipse([fx + 20, y0 + 22, fx + 32, y0 + 34], fill=(30, 60, 160))


def draw_parliament(draw, x, y, w, h):
    """Simple domed parliament building, fits inside (x, y, w, h)."""
    base = y + h - 4
    draw.rectangle([x, base, x + w, base + 4], fill=INK)
    for i in range(5):
        cx = x + 12 + i * (w - 24) // 4
        draw.rectangle([cx - 4, y + h // 2, cx + 4, base], fill=INK)
    cx = x + w // 2
    draw.pieslice([cx - 16, y + 2, cx + 16, y + 30], 180, 360, fill=RED)
    draw.rectangle([cx - 16, y + 16, cx + 16, y + h // 2], fill=RED)


def draw_document(draw, x, y, w, h):
    """A pardons document with a ribbon seal, fits inside (x, y, w, h)."""
    draw.rectangle([x + 8, y, x + w - 8, y + h], fill=(255, 255, 255),
                   outline=INK, width=2)
    ly = y + 10
    while ly < y + h - 24:
        draw.line([(x + 18, ly), (x + w - 30, ly)], fill=GREY, width=2)
        ly += 9
    draw.ellipse([x + w - 36, y + h - 22, x + w - 12, y + h + 2],
                 fill=RED, outline=INK, width=2)


def draw_ship(draw, x, y, w, h):
    """A naval ship on waves, fits inside (x, y, w, h)."""
    base = y + h - 4
    draw.rectangle([x, base - 8, x + w, base + 4], fill=SEA)
    for i in range(3):
        wx = x + 8 + i * (w // 3)
        draw.arc([wx, base - 8, wx + 34, base + 6], 0, 180,
                 fill=(255, 255, 255), width=3)
    draw.polygon([(x + 6, base - 8), (x + w - 6, base - 8),
                  (x + w - 22, base + 2), (x + 22, base + 2)], fill=(70, 70, 78))
    cx = x + w // 2
    draw.rectangle([cx - 26, y + 14, cx + 22, base - 8], fill=(90, 90, 100))
    draw.line([(cx, y + 2), (cx, y + 14)], fill=INK, width=3)
    draw.polygon([(cx, y + 2), (cx + 24, y + 8), (cx, y + 14)], fill=RED)


def draw_sun_waves(draw, x, y, w, h):
    """A blazing sun over ocean waves, fits inside (x, y, w, h)."""
    cx, cy = x + w // 2, y + 16
    for a in range(0, 360, 30):
        x1 = cx + 16 * math.cos(math.radians(a))
        y1 = cy + 16 * math.sin(math.radians(a))
        x2 = cx + 23 * math.cos(math.radians(a))
        y2 = cy + 23 * math.sin(math.radians(a))
        draw.line([(x1, y1), (x2, y2)], fill=(240, 170, 40), width=3)
    draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(240, 196, 66),
                 outline=(200, 150, 30), width=2)
    for wy in (y + h - 12, y + h - 4):
        draw.arc([x, wy - 6, x + w, wy + 6], 180, 360, fill=SEA, width=3)


ICON_H = 44


def story(draw, x, y, w, kicker, headline, body, icon):
    """One story: small icon left, kicker right of it, headline + body below.
    Returns the bottom y used."""
    f_kick = font(SANS_B, 17)
    f_head = font(SERIF_B, 27)
    f_body = font(SERIF, 18)
    icon(draw, x, y, 120, ICON_H)
    draw.text((x + 132, y + 12), kicker, font=f_kick, fill=RED)
    hy = y + ICON_H + 8
    hlines = wrap(draw, headline, f_head, w)
    hy = draw_lines(draw, hlines, x, hy, f_head, leading=33)
    by = hy + 6
    blines = wrap(draw, body, f_body, w)
    by = draw_lines(draw, blines, x, by, f_body, leading=24)
    return by


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)

    # masthead
    f_mast = font(SERIF_B, 78)
    title = "AICA NEWS"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 26), title, font=f_mast, fill=INK)
    rule(d, 36, W - 36, 118, width=3)
    f_date = font(SANS_B, 27)
    date = "FRIDAY  4  DECEMBER  2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 128), date, font=f_date, fill=RED)
    f_tag = font(SERIF, 19)
    tag = "One day's world news, in one page"
    tgw = d.textlength(tag, font=f_tag)
    d.text(((W - tgw) / 2, 164), tag, font=f_tag, fill=GREY)
    rule(d, 36, W - 36, 196, width=4)

    # ---- lead story: Kim ----
    ly = 212
    f_kick = font(SANS_B, 18)
    d.text((36, ly), "BEIJING  •  PYONGYANG", font=f_kick, fill=RED)
    f_head = font(SERIF_B, 34)
    head = "KIM HEADS HOME AFTER FIRST STATE VISIT TO CHINA IN 44 YEARS"
    hlines = wrap(d, head, f_head, 600)
    hy = ly + 30
    hy = draw_lines(d, hlines, 36, hy, f_head, leading=42)
    f_body = font(SERIF, 20)
    deck = ("North Korea's leader crossed back into his country at dawn "
            "on Friday, state media said, hailing a trip that took ties "
            "with Beijing to a \u201cnew higher stage\u201d.")
    dlines = wrap(d, deck, f_body, 600)
    dy = draw_lines(d, dlines, 36, hy + 8, f_body, leading=27)
    sub = "21-gun salute  •  talks with Xi Jinping  •  first such visit since 1982"
    d.text((36, dy + 6), sub, font=font(SANS, 15), fill=GREY)
    assert dy + 26 <= 520, "lead overflows: %s" % dy
    draw_train_panel(d, 648, 212, 988, 500)

    rule(d, 36, W - 36, 520, width=2)

    # ---- row 2: India | Trump ----
    y2 = 536
    b_l = story(d, 36, y2, 452, "NEW DELHI",
                "India clears women's quota and redraws its map",
                "Parliament passed bills reserving a third of seats "
                "for women and lifting the Lok Sabha ceiling to 850, "
                "by 177 votes to 65 in the upper house.",
                draw_parliament)
    b_r = story(d, 536, y2, 452, "WASHINGTON",
                "Trump signs 63 pardons in his biggest clemency batch",
                "The pardons and commutations cover drug and Clean "
                "Air Act cases; the White House has yet to publish "
                "the full list of recipients.",
                draw_document)
    assert max(b_l, b_r) <= 744, "row 2 overflows: %s %s" % (b_l, b_r)
    d.line([(512, y2), (512, max(b_l, b_r) - 4)], fill=GREY, width=1)

    rule(d, 36, W - 36, 744, width=2)

    # ---- row 3: Syria | El Nino ----
    y3 = 758
    b_l2 = story(d, 36, y3, 452, "RIYADH  •  DAMASCUS",
                 "Syria's navy chief killed in Saudi Arabia",
                 "Four Syrian officers died at a Saudi naval base; "
                 "officials blame a Houthi strike, the two governments "
                 "a training error.",
                 draw_ship)
    b_r2 = story(d, 536, y3, 452, "GENEVA",
                 "Strongest El Ni\u00f1o on record to peak in Dec\u2013Jan",
                 "The UN weather agency says Pacific seas are running "
                 "3.7\u00b0C above normal, and 2027 is set to be even "
                 "hotter than 2026.",
                 draw_sun_waves)
    assert max(b_l2, b_r2) <= 960, "row 3 overflows: %s %s" % (b_l2, b_r2)
    d.line([(512, y3), (512, max(b_l2, b_r2) - 4)], fill=GREY, width=1)

    rule(d, 36, W - 36, 960, width=2)

    # ---- also today strip (one line) ----
    ay = 974
    d.text((36, ay), "ALSO TODAY", font=font(SANS_B, 16), fill=RED)
    strip = ("M5.5 quake shakes Turkey, felt in Ankara  •  Nepal flood toll "
             "5,366  •  Gukesh draws Game 7")
    d.text((172, ay), strip, font=font(SERIF, 16), fill=INK)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()

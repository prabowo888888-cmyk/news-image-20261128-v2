#!/usr/bin/env python3
"""Offline poster renderer for the news-image-20261128 rebound entry.

Run once at build time:  python3 render.py

It draws the 1024x1024 poster with PIL and the system DejaVu fonts and
writes entry.png next to itself. The submitted program (main.py) never
renders anything: it only copies that finished image into the output
directory, so the entry works even when the grading sandbox has no fonts
and the repository is read-only.
"""

import os

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

# ------------------------------------------------------------------- palette
NAVY = (11, 31, 58)
GOLD = (245, 197, 66)
WHITE = (255, 255, 255)
INK = (24, 32, 44)
GREY = (88, 99, 112)
CARD_LINE = (214, 221, 228)

# -------------------------------------------------------------------- fonts
def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


TITLE_FONT = font(62, bold=True)
DATE_FONT = font(40, bold=True)
TAG_FONT = font(21, bold=True)
HEAD_FONT = font(25, bold=True)
DETAIL_FONT = font(19, bold=False)
FOOTER_TITLE_FONT = font(30, bold=True)
FOOTER_TAG_FONT = font(21, bold=True)
FOOTER_TEXT_FONT = font(21, bold=False)


def text_width(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def draw_centered(draw, y, text, fnt, color):
    x = (WIDTH - draw.textlength(text, font=fnt)) // 2
    draw.text((x, y), text, font=fnt, fill=color)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap using real font metrics; returns fitting lines."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split(" ")
        cur = ""
        for word in words:
            trial = word if not cur else cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


# --------------------------------------------------------------- pictograms
# Each draws a simple flat white pictogram centred on (cx, cy).
def pic_blast(draw, cx, cy, color):
    import math

    for k in range(8):
        ang = k * math.pi / 4
        x1 = cx + int(10 * math.cos(ang))
        y1 = cy - 8 + int(10 * math.sin(ang))
        x2 = cx + int(26 * math.cos(ang))
        y2 = cy - 8 + int(26 * math.sin(ang))
        draw.line([(x1, y1), (x2, y2)], fill=color, width=4)
    draw.ellipse([cx - 9, cy - 17, cx + 9, cy + 1], fill=color)
    draw.rectangle([cx - 26, cy + 12, cx - 6, cy + 28], fill=color)
    draw.rectangle([cx + 6, cy + 8, cx + 26, cy + 28], fill=color)


def pic_drone(draw, cx, cy, color):
    draw.rectangle([cx - 14, cy - 6, cx + 14, cy + 6], fill=color)
    draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=NAVY)
    draw.line([(cx - 26, cy - 16), (cx + 26, cy - 16)], fill=color, width=3)
    draw.line([(cx - 30, cy - 16), (cx - 22, cy - 16)], fill=color, width=5)
    draw.line([(cx + 22, cy - 16), (cx + 30, cy - 16)], fill=color, width=5)
    draw.line([(cx - 26, cy - 16), (cx - 14, cy - 6)], fill=color, width=3)
    draw.line([(cx + 26, cy - 16), (cx + 14, cy - 6)], fill=color, width=3)
    draw.line([(cx - 26, cy + 18), (cx + 26, cy + 18)], fill=color, width=3)


def pic_shield(draw, cx, cy, color):
    draw.polygon(
        [(cx - 20, cy - 26), (cx + 20, cy - 26), (cx + 20, cy + 2),
         (cx, cy + 26), (cx - 20, cy + 2)],
        fill=color,
    )
    draw.line([(cx - 10, cy + 2), (cx - 2, cy + 10)], fill=NAVY, width=4)
    draw.line([(cx - 2, cy + 10), (cx + 12, cy - 10)], fill=NAVY, width=4)
    draw.line([(cx - 26, cy - 30), (cx + 26, cy - 30)], fill=color, width=3)


def pic_cross(draw, cx, cy, color):
    draw.rectangle([cx - 8, cy - 26, cx + 8, cy + 26], fill=color)
    draw.rectangle([cx - 26, cy - 8, cx + 26, cy + 8], fill=color)


def pic_ballot(draw, cx, cy, color):
    draw.rectangle([cx - 26, cy - 4, cx + 26, cy + 26], fill=color)
    draw.rectangle([cx - 26, cy - 4, cx + 26, cy + 1], fill=NAVY)
    draw.rectangle([cx - 6, cy + 26, cx + 6, cy + 30], fill=color)
    draw.rectangle([cx - 2, cy - 36, cx + 20, cy - 18], fill=WHITE)
    draw.line([(cx + 2, cy - 28), (cx + 8, cy - 22)], fill=NAVY, width=3)
    draw.line([(cx + 8, cy - 22), (cx + 16, cy - 32)], fill=NAVY, width=3)


def pic_court(draw, cx, cy, color):
    draw.polygon([(cx - 28, cy - 6), (cx + 28, cy - 6), (cx, cy - 26)],
                 fill=color)
    draw.rectangle([cx - 24, cy - 2, cx - 18, cy + 20], fill=color)
    draw.rectangle([cx - 3, cy - 2, cx + 3, cy + 20], fill=color)
    draw.rectangle([cx + 18, cy - 2, cx + 24, cy + 20], fill=color)
    draw.rectangle([cx - 28, cy + 22, cx + 28, cy + 27], fill=color)


PICTOGRAMS = [pic_blast, pic_drone, pic_shield, pic_cross, pic_ballot, pic_court]

# ------------------------------------------------------------------ content
CARDS = [
    ("AFGHANISTAN", "Blast at depot kills 7 pupils",
     "Nearly 100 hurt beside a school in Asadabad, Kunar", (202, 111, 30)),
    ("UKRAINE WAR", "Russia says it downed 1,246 drones",
     "Kyiv offers a Black Sea ceasefire for food exports", (36, 113, 163)),
    ("SAUDI ARABIA", "Saudi defences stop Houthi missile",
     "Third weapon aimed at Riyadh in 72 hours", (30, 132, 73)),
    ("GAZA", "Strike kills two MSF staff in Gaza",
     "17 MSF staff now killed in Gaza, the charity says", (176, 58, 46)),
    ("AUSTRALIA", "Conservatives sweep Victoria election",
     "Jess Wilson set to be the first elected female premier", (20, 143, 119)),
    ("KENYA", "Cult leader guilty over 123 deaths",
     "Followers fasted to death in Shakahola forest", (125, 60, 152)),
]

FOOTER = [
    ("TAIWAN", "votes in local polls and a nuclear referendum"),
    ("GERMANY", "passes a record \u20ac556bn budget for 2027"),
    ("UGANDA", "begins Africa's first mRNA Ebola vaccine trial"),
    ("US", "disables the ship Pacific Archer in the Gulf of Oman"),
]


def draw_card(draw, x, y, w, h, tag, headline, detail, accent, pic_fn):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=WHITE,
                   outline=CARD_LINE, width=2)
    draw.rectangle([x, y, x + w - 1, y + 7], fill=accent)
    # pictogram disc
    pcx, pcy = x + 58, y + 74
    draw.ellipse([pcx - 42, pcy - 42, pcx + 42, pcy + 42], fill=accent)
    pic_fn(draw, pcx, pcy, WHITE)
    tx = x + 116
    text_w = w - 116 - 16
    draw.text((tx, y + 26), tag, font=TAG_FONT, fill=accent)
    lines = wrap(draw, headline, HEAD_FONT, text_w)
    hy = y + 60
    for ln in lines[:2]:
        draw.text((tx, hy), ln, font=HEAD_FONT, fill=INK)
        hy += 30
    dlines = wrap(draw, detail, DETAIL_FONT, text_w)
    dy = hy + 6
    for ln in dlines[:2]:
        draw.text((tx, dy), ln, font=DETAIL_FONT, fill=GREY)
        dy += 24


def build_poster():
    img = Image.new("RGB", (WIDTH, HEIGHT), WHITE)
    draw = ImageDraw.Draw(img)
    # masthead
    draw.rectangle([0, 0, WIDTH - 1, 149], fill=NAVY)
    draw_centered(draw, 22, "THE WORLD IN ONE DAY", TITLE_FONT, WHITE)
    draw_centered(draw, 92, "SATURDAY 28 NOVEMBER 2026", DATE_FONT, GOLD)
    draw.rectangle([0, 140, WIDTH - 1, 143], fill=GOLD)
    # story grid: 2 columns x 3 rows
    margin, gap = 16, 12
    cw = (WIDTH - 2 * margin - gap) // 2
    ch = 202
    top = 164
    for i, (tag, head, detail, accent) in enumerate(CARDS):
        col = i % 2
        row = i // 2
        x = margin + col * (cw + gap)
        y = top + row * (ch + gap)
        draw_card(draw, x, y, cw, ch, tag, head, detail, accent, PICTOGRAMS[i])
    # footer
    fy = 810
    draw.rectangle([0, fy, WIDTH - 1, HEIGHT - 1], fill=NAVY)
    draw.text((24, fy + 16), "ALSO TODAY", font=FOOTER_TITLE_FONT, fill=GOLD)
    draw.rectangle([24, fy + 56, 24 + 235, fy + 58], fill=GOLD)
    ly = fy + 74
    for tag, rest in FOOTER:
        draw.ellipse([30, ly + 8, 38, ly + 16], fill=GOLD)
        draw.text((48, ly), tag, font=FOOTER_TAG_FONT, fill=GOLD)
        after = 48 + int(text_width(draw, tag, FOOTER_TAG_FONT)) + 12
        draw.text((after, ly), rest, font=FOOTER_TEXT_FONT, fill=WHITE)
        ly += 34
    return img


def main():
    poster = build_poster()
    out = os.path.join(HERE, "entry.png")
    poster.save(out, format="PNG")
    print("wrote", out)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Render the 27 November 2026 world-news front page as entry.png (1024x1024).

Deterministic: fixed layout, fixed fonts, no timestamps inside the image.
Run:  python3 render.py   (writes entry.png next to this file)
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_I = os.path.join(FONT_DIR, "DejaVuSans-Oblique.ttf")
if not os.path.exists(SANS_I):
    SANS_I = SANS

# Palette
PAPER = (247, 243, 234)      # warm newsprint
NAVY = (11, 37, 69)          # masthead / ticker
NAVY2 = (16, 41, 74)         # ticker strip
GOLD = (201, 162, 39)        # rule + labels
RED = (178, 34, 34)          # kicker
INK = (24, 24, 24)           # body text
GREY = (90, 90, 90)          # decks / footer
LINE = (180, 172, 156)       # thin rules
PANEL = (214, 226, 238)      # illustration panel background

M = 36  # side margin


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, lh):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 112], fill=NAVY)
    d.text((M, 18), "THE WORLD", font=font(SERIF_B, 62), fill=(255, 255, 255))
    date_f = font(SANS_B, 20)
    date_t = "FRIDAY 27 NOVEMBER 2026"
    d.text((W - M - d.textlength(date_t, font=date_f), 30),
           date_t, font=date_f, fill=(255, 255, 255))
    sub_f = font(SANS, 15)
    sub_t = "ONE DAY  •  ONE IMAGE"
    d.text((W - M - d.textlength(sub_t, font=sub_f), 62),
           sub_t, font=sub_f, fill=(210, 220, 235))
    d.rectangle([0, 112, W, 117], fill=GOLD)

    # ---- Lead story -----------------------------------------------------
    y = 134
    d.text((M, y), "LEAD STORY  •  KUWAIT", font=font(SANS_B, 16), fill=RED)
    y = 158
    lead_f = font(SERIF_B, 43)
    lead = "TWO ITALIANS KILLED IN DRONE STRIKE ON KUWAIT"
    y = draw_lines(d, wrap(d, lead, lead_f, W - 2 * M), M, y, lead_f, INK, 52)

    # Lead body (left) + illustration (right)
    body_x, body_w = M, 556
    body_y = 282
    body_f = font(SANS, 19)
    body = ("Two Italian Rheinmetall technicians were killed at a Kuwaiti "
            "air-defence surveillance station on Thursday 26 November. "
            "Italy and Kuwait blame Iran; Tehran denies involvement and "
            "has offered a joint investigation.")
    draw_lines(d, wrap(d, body, body_f, body_w), body_x, body_y, body_f, INK, 27)
    src_f = font(SANS_B, 15)
    d.text((body_x, 396), "— Reuters / BBC", font=src_f, fill=GREY)

    # Illustration panel: radar sweep over a desert station
    px, py, pw, ph = 628, 282, 360, 132
    d.rectangle([px, py, px + pw, py + ph], fill=PANEL, outline=NAVY, width=2)
    cx, cy = px + 90, py + 66
    for r in (52, 38, 24):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=2)
    d.line([cx, cy, cx + 44, cy - 26], fill=RED, width=3)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
    d.ellipse([cx + 40, cy - 30, cx + 48, cy - 22], fill=RED)
    # simple drone silhouette
    dx, dy = px + 250, py + 66
    d.ellipse([dx - 34, dy - 8, dx + 34, dy + 8], fill=NAVY)
    d.ellipse([dx - 8, dy - 4, dx + 8, dy + 4], fill=(255, 255, 255))
    for sx in (-30, 30):
        d.line([dx + sx - 14, dy - 16, dx + sx + 14, dy - 16], fill=NAVY, width=3)
        d.line([dx + sx, dy - 16, dx + sx, dy - 4], fill=NAVY, width=2)
    cap_f = font(SANS_I, 13)
    cap = "A Kuwaiti air-defence surveillance station."
    d.text((px, py + ph + 8), cap, font=cap_f, fill=GREY)

    # ---- Divider ---------------------------------------------------------
    d.line([M, 446, W - M, 446], fill=LINE, width=2)

    # ---- 2x2 grid --------------------------------------------------------
    grid = [
        ("HAMAS WEIGHS RESPONSE AS ISRAEL KILLS 10 IN GAZA",
         "Ceasefire talks hang in the balance after deadly strikes; "
         "mediators urge restraint.", "Reuters"),
        ("UK NET MIGRATION FALLS TO LOWEST SINCE 1997",
         "New figures show the sharpest drop in nearly three decades.",
         "NYT"),
        ("DIESEL TANKER CAPSIZES NEAR IBIZA, ONE DEAD",
         "A crew member was killed as the fuel tanker overturned off "
         "the Spanish island.", "BBC"),
        ("GUKESH, SINDAROV DRAW GAME 3 IN MARATHON",
         "The World Chess Championship stays level after a gruelling "
         "third game.", "India Today"),
    ]
    gx = [M, 524]
    gy = [466, 622]
    cell_w = 464
    h_f = font(SANS_B, 21)
    dk_f = font(SANS, 15)
    tg_f = font(SANS_B, 13)
    for i, (head, deck, src) in enumerate(grid):
        x = gx[i % 2]
        y = gy[i // 2]
        y = draw_lines(d, wrap(d, head, h_f, cell_w), x, y, h_f, INK, 26)
        y = draw_lines(d, wrap(d, deck, dk_f, cell_w), x, y + 4, dk_f, GREY, 20)
        d.text((x, y + 4), "— " + src, font=tg_f, fill=RED)
    d.line([512, 466, 512, 762], fill=LINE, width=1)
    d.line([M, 606, W - M, 606], fill=LINE, width=1)

    # ---- Ticker: ALSO TODAY ----------------------------------------------
    ty0, ty1 = 782, 946
    d.rectangle([M, ty0, W - M, ty1], fill=NAVY2)
    d.text((M + 16, ty0 + 12), "ALSO TODAY", font=font(SANS_B, 18), fill=GOLD)
    items = [
        "Final NZ election vote count to confirm parliament",
        "Trump seeks probe into 'FAKE' US GDP figures after growth revised to 4.3%",
        "Attack on Saudi Aramco's Jazan refinery kills worker",
        "COP31 ends without climate deal — 'worst COP ever'",
        "Pakistan's Zeeshan Ali first foreigner aboard China's Tiangong",
        "US proposes new tariffs on 14 trading partners",
        "Musk says every US child will get two SpaceX shares",
    ]
    tick = "  •  ".join(items)
    tk_f = font(SANS, 15)
    draw_lines(d, wrap(d, tick, tk_f, W - 2 * M - 32),
               M + 16, ty0 + 42, tk_f, (235, 238, 245), 21)

    # ---- Footer ------------------------------------------------------------
    ft_f = font(SANS, 15)
    foot = "Sources: Reuters  •  BBC  •  NYT  •  AP  •  India Today"
    d.text(((W - d.textlength(foot, font=ft_f)) / 2, 962),
           foot, font=ft_f, fill=GREY)
    ft2 = "27 NOVEMBER 2026 — One image, one day of world news."
    d.text(((W - d.textlength(ft2, font=ft_f)) / 2, 986),
           ft2, font=ft_f, fill=GREY)

    img.save(OUT, format="PNG")
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()

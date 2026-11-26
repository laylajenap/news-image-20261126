#!/usr/bin/env python3
"""Draw the front page of 26 November 2026's world news as one image.

Runs with Pillow in this session and writes entry.png (1024x1024, PNG).
The shipped program (main.py) only copies that image to /output/entry.png,
because the grading sandbox runs the entry with the standard library only.

Stories (all reported on Thursday 26 November 2026):
  1. US proposes new tariffs on 14 trading partners (up to 35%)
  2. Fuel tanker fire kills at least 31 on Cairo's ring road
  3. Houthis strike Saudi ports and the Ras Tanura refinery
  4. First Pakistani astronaut boards China's Tiangong station
  5. Colombian police free 76 hostages after a 17-hour supermarket siege
Plus a ticker: SpaceX 1m-satellite approval, Nasdaq AI sell-off,
Kim Jong Un's nuclear build-up, Macy's Thanksgiving parade postponed.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (20, 20, 20)
RED = (180, 35, 24)
NAVY = (31, 56, 100)
GOLD = (201, 162, 39)
GREY = (90, 88, 82)

FONT_DIR = "/usr/share/fonts/truetype/liberation"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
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


def text_block(draw, x, y, text, fnt, color, max_w, leading):
    """Draw wrapped text; returns the y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, x1, y, color=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(draw, x, y, text):
    draw.text((x, y), text, font=SANS_B(19), fill=RED)
    return y + 26


def story(draw, img, x, y, w, panel, headline, deck, head_size=27, deck_size=19):
    """One column story: illustration panel, headline + deck. Returns bottom y."""
    panel(draw, img, x, y, w)
    y += 112
    y = text_block(draw, x, y + 6, headline, SERIF_B(head_size), INK, w,
                   head_size + 4)
    y = text_block(draw, x, y + 3, deck, SANS(deck_size), (52, 52, 48), w,
                   deck_size + 4)
    return y


# ---------------------------------------------------------------- panels
def panel_tariffs(d, img, x, y, w):
    h = 280
    d.rectangle([x, y, x + w, y + h], fill=(191, 217, 232))
    d.rectangle([x, y + 220, x + w, y + h], fill=(46, 107, 138))  # sea
    d.ellipse([x + w - 70, y + 18, x + w - 18, y + 70], fill=(247, 201, 72))
    # rising tariff bars in the sky
    for i, bh in enumerate((36, 58, 84)):
        bx = x + 24 + i * 52
        d.rectangle([bx, y + 100 - bh, bx + 34, y + 100], fill=RED)
    d.text((x + 24, y + 106), "TARIFFS UP TO 35%", font=SANS_B(19), fill=INK)
    # container ship: hull + stacked containers
    d.polygon([(x + 20, y + 208), (x + w - 20, y + 208), (x + w - 48, y + 260),
               (x + 48, y + 260)], fill=(28, 42, 60))  # hull
    cols = [(180, 35, 24), (31, 56, 100), (201, 162, 39), (60, 120, 70)]
    for r in range(2):
        for c in range(4):
            cx = x + 52 + c * 62
            cy = y + 132 + r * 38
            d.rectangle([cx, cy, cx + 56, cy + 34],
                        fill=cols[(r * 4 + c) % 4], outline=(20, 20, 20))
    d.rectangle([x + w - 84, y + 108, x + w - 60, y + 132],
                fill=(240, 240, 235))  # bridge
    d.rectangle([x + w - 78, y + 94, x + w - 66, y + 108],
                fill=(240, 240, 235))


def panel_cairo(d, img, x, y, w):
    h = 112
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 54))  # night
    for sx, sy in [(30, 14), (120, 28), (250, 12), (360, 24), (430, 12)]:
        d.ellipse([x + sx, y + sy, x + sx + 4, y + sy + 4], fill=(255, 255, 255))
    d.rectangle([x, y + 88, x + w, y + h], fill=(52, 52, 56))  # road
    d.line([(x, y + 88), (x + w, y + 88)], fill=(220, 200, 90), width=3)
    # tanker truck
    d.rectangle([x + 150, y + 52, x + 330, y + 84], fill=(200, 200, 195),
                outline=(20, 20, 20))  # tank
    d.line([(x + 210, y + 52), (x + 210, y + 84)], fill=(20, 20, 20), width=2)
    d.line([(x + 270, y + 52), (x + 270, y + 84)], fill=(20, 20, 20), width=2)
    d.rectangle([x + 330, y + 62, x + 372, y + 84], fill=(180, 35, 24))  # cab
    d.ellipse([x + 180, y + 84, x + 204, y + 100], fill=(15, 15, 15))
    d.ellipse([x + 330, y + 84, x + 354, y + 100], fill=(15, 15, 15))
    # flames
    flame = [(x + 60, y + 88), (x + 80, y + 40), (x + 96, y + 66),
             (x + 112, y + 34), (x + 128, y + 64), (x + 146, y + 46),
             (x + 160, y + 88)]
    d.polygon(flame, fill=(240, 120, 20))
    flame2 = [(x + 84, y + 88), (x + 98, y + 56), (x + 112, y + 74),
              (x + 126, y + 52), (x + 140, y + 88)]
    d.polygon(flame2, fill=(247, 201, 72))
    # smoke
    for sx, sy, r in [(100, 26, 12), (122, 16, 15), (146, 24, 11)]:
        d.ellipse([x + sx - r, y + sy - r, x + sx + r, y + sy + r],
                  fill=(120, 120, 125))


def panel_houthi(d, img, x, y, w):
    h = 112
    d.rectangle([x, y, x + w, y + h], fill=(232, 163, 76))  # dusk
    d.ellipse([x + 24, y + 10, x + 62, y + 48], fill=(247, 201, 72))  # sun
    d.rectangle([x, y + 88, x + w, y + h], fill=(70, 60, 52))  # ground
    # refinery towers
    for tx, th in [(40, 56), (120, 70), (220, 60), (330, 48)]:
        d.rectangle([x + tx, y + 88 - th, x + tx + 34, y + 88],
                    fill=(60, 60, 66))
        d.line([(x + tx + 17, y + 88 - th), (x + tx + 17, y + 88 - th - 12)],
               fill=(60, 60, 66), width=6)
    # flare flame on the tallest tower, inside the panel
    d.polygon([(x + 128, y + 18), (x + 137, y + 2), (x + 146, y + 18)],
              fill=(240, 120, 20))
    d.polygon([(x + 133, y + 18), (x + 137, y + 8), (x + 141, y + 18)],
              fill=(247, 201, 72))
    # incoming missile streaks (upper right sky)
    d.line([(x + 300, y + 12), (x + 372, y + 34)], fill=(255, 255, 255),
           width=4)
    d.ellipse([x + 370, y + 30, x + 382, y + 42], fill=(240, 120, 20))
    d.line([(x + 250, y + 30), (x + 312, y + 50)], fill=(255, 255, 255),
           width=4)
    d.ellipse([x + 310, y + 46, x + 322, y + 58], fill=(240, 120, 20))


def panel_space(d, img, x, y, w):
    h = 112
    # draw on a panel-sized temp so the Earth arc cannot bleed outside it
    tmp = Image.new("RGB", (w, h), (11, 37, 69))
    t = ImageDraw.Draw(tmp)
    for sx, sy in [(24, 16), (90, 36), (180, 12), (300, 28), (380, 14),
                   (430, 42), (60, 56), (250, 52)]:
        t.ellipse([sx, sy, sx + 4, sy + 4], fill=(255, 255, 255))
    # Earth arc
    t.ellipse([-60, 78, w + 60, 220], fill=(46, 107, 138))
    t.ellipse([-60, 78, w + 60, 220], outline=(120, 190, 220), width=3)
    # station: core + modules + solar panels
    t.rectangle([150, 44, 330, 66], fill=(220, 220, 215), outline=(20, 20, 20))
    t.rectangle([220, 34, 260, 76], fill=(200, 200, 195), outline=(20, 20, 20))
    for px in (96, 336):
        t.rectangle([px, 50, px + 48, 62], fill=(31, 90, 160),
                    outline=(200, 220, 255))
    # astronaut
    t.ellipse([400, 22, 414, 36], fill=(255, 255, 255), outline=(20, 20, 20))
    t.rectangle([398, 36, 416, 54], fill=(255, 255, 255), outline=(20, 20, 20))
    t.line([(392, 32), (398, 28)], fill=(255, 255, 255), width=3)
    img.paste(tmp, (x, y))


def panel_colombia(d, img, x, y, w):
    h = 112
    d.rectangle([x, y, x + w, y + h], fill=(174, 214, 238))  # day sky
    d.ellipse([x + 30, y + 10, x + 66, y + 46], fill=(247, 201, 72))
    # storefront
    d.rectangle([x + 60, y + 36, x + w - 60, y + h], fill=(240, 235, 225),
                outline=(20, 20, 20))
    for i in range(6):  # striped awning
        c = RED if i % 2 == 0 else (240, 240, 235)
        d.rectangle([x + 60 + i * 59, y + 36, x + 60 + (i + 1) * 59, y + 58],
                    fill=c)
    d.text((x + 120, y + 62), "SUPERMARKET", font=SANS_B(24), fill=INK)
    d.rectangle([x + 110, y + 88, x + w - 110, y + h], fill=(120, 170, 210),
                outline=(20, 20, 20))
    # police shields
    for sx in (36, w - 66):
        d.polygon([(x + sx, y + 74), (x + sx + 30, y + 74),
                   (x + sx + 30, y + 94), (x + sx + 15, y + 106),
                   (x + sx, y + 94)], fill=(31, 56, 100),
                  outline=(255, 255, 255))
        d.text((x + sx + 10, y + 78), "*", font=SANS_B(16), fill=(255, 255, 255))


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30  # margin

    # masthead
    rule(d, mx, W - mx, 16, RED, 4)
    d.text((W // 2, 26), "THE WORLD TODAY", font=SERIF_B(66), fill=INK,
           anchor="ma")
    rule(d, mx, W - mx, 104, INK, 2)
    d.text((mx, 114), "THURSDAY, 26 NOVEMBER 2026", font=SANS_B(26), fill=RED)
    d.text((W - mx, 116), "ONE DAY  •  FIVE STORIES", font=SANS_B(19),
           fill=GREY, anchor="ra")
    rule(d, mx, W - mx, 146, INK, 2)

    # ---- lead story: US tariffs
    px, py, pw = 640, 158, 354
    panel_tariffs(d, img, px, py, pw)
    y = 158
    y = kicker(d, mx, y, "TRADE  •  WASHINGTON")
    y = text_block(d, mx, y + 4, "US proposes new tariffs on 14 trading partners",
                   SERIF_B(47), INK, 590, 53)
    y = text_block(d, mx, y + 8,
                   "China, the EU, Japan and India are among 14 economies facing "
                   "duties of up to 35%, in a move that rattled markets worldwide.",
                   SANS(21), (52, 52, 48), 590, 28)
    lead_bottom = max(y, py + 280)
    rule(d, mx, W - mx, lead_bottom + 10, INK, 2)

    # ---- row 2
    y2 = lead_bottom + 20
    b1 = story(d, img, mx, y2, 472, panel_cairo,
               "Fuel tanker fire kills at least 31 in Cairo",
               "Tanker overturns on the ring road and bursts into flames; "
               "21 hurt, ministry says.")
    b2 = story(d, img, 522, y2, 472, panel_houthi,
               "Houthis strike Saudi ports and oil refinery",
               "Attacks hit the Ras Tanura refinery and the Red Sea ports "
               "of Jeddah and Jazan.")
    row2_bottom = max(b1, b2)
    rule(d, mx, W - mx, row2_bottom + 8, INK, 2)

    # ---- row 3
    y3 = row2_bottom + 18
    b3 = story(d, img, mx, y3, 472, panel_space,
               "First Pakistani astronaut boards China's space station",
               "Muhammad Zeeshan Ali reaches Tiangong on Shenzhou-24 \u2014 "
               "the first foreign visitor.")
    b4 = story(d, img, 522, y3, 472, panel_colombia,
               "76 hostages freed after 17-hour supermarket siege",
               "Colombian police storm a Cartagena store; every hostage "
               "rescued alive.")
    row3_bottom = max(b3, b4)
    assert row3_bottom <= 958, f"row 3 overflows ticker: {row3_bottom}"

    # ---- ticker
    d.rectangle([0, 962, W, H], fill=NAVY)
    d.text((W // 2, 970), "ALSO TODAY:  FCC clears SpaceX plan for 1m satellites",
           font=SANS_B(19), fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 994),
           "Nasdaq slides in AI sell-off  •  Kim orders wider nuclear build-up  "
           "•  Macy's parade postponed",
           font=SANS(18), fill=(220, 225, 235), anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

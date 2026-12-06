#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Stories (all reported on / about 6 Dec 2026):
  1. Fort Hood gunman Nidal Hasan executed by firing squad (Sat 5 Dec, Texas)
  2. Tunnel fire in Fujian, China kills 26
  3. Militant attack on Reko Diq mine, Pakistan: 8 killed, hostages taken
  4. US F-16 crashes near Strait of Hormuz, pilot rescued
  5. UK spy chief: over 600,000 Russian troops killed in Ukraine
  6. Democrats win 258 House seats (largest majority since 1992)
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 243, 230)
INK = (25, 25, 25)
RED = (163, 22, 33)
MUTED = (90, 83, 72)
PANEL = (255, 253, 246)
BORDER = (216, 207, 184)
ACCENT = (31, 78, 121)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_flag(d, x, y, w, h):
    # simple US flag motif: stripes + blue canton with dots
    for i in range(7):
        d.rectangle([x, y + i * h // 7, x + w, y + (i + 1) * h // 7],
                    fill=RED if i % 2 == 0 else (255, 255, 255))
    d.rectangle([x, y, x + int(w * 0.4), y + int(h * 4 / 7)], fill=ACCENT)
    for r in range(3):
        for c in range(4):
            d.ellipse([x + 8 + c * 22, y + 8 + r * 16, x + 16 + c * 22, y + 16 + r * 16],
                      fill=(255, 255, 255))


def draw_flame(d, cx, cy, s):
    pts = [(cx, cy - s), (cx + s * 0.55, cy - s * 0.2), (cx + s * 0.75, cy + s * 0.35),
           (cx + s * 0.35, cy + s * 0.8), (cx, cy + s * 0.55), (cx - s * 0.35, cy + s * 0.8),
           (cx - s * 0.75, cy + s * 0.35), (cx - s * 0.55, cy - s * 0.2)]
    d.polygon(pts, fill=(214, 90, 20))
    d.polygon([(cx, cy - s * 0.25), (cx + s * 0.3, cy + s * 0.25), (cx, cy + s * 0.6),
               (cx - s * 0.3, cy + s * 0.25)], fill=(240, 180, 40))


def draw_mountain(d, x, y, w, h):
    d.polygon([(x, y + h), (x + w * 0.5, y), (x + w, y + h)], fill=(120, 110, 95))
    d.polygon([(x + w * 0.32, y + h * 0.42), (x + w * 0.5, y), (x + w * 0.68, y + h * 0.42)],
              fill=(255, 255, 255))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(70, 60, 45))


def draw_jet(d, x, y, w, h):
    # side-view jet silhouette: nose right, tail fin left, swept wing below
    pts = [(x + w * 0.02, y + h * 0.42), (x + w * 0.18, y + h * 0.30),
           (x + w * 0.62, y + h * 0.30), (x + w * 0.98, y + h * 0.46),
           (x + w * 0.62, y + h * 0.56), (x + w * 0.38, y + h * 0.56),
           (x + w * 0.26, y + h * 0.82), (x + w * 0.14, y + h * 0.56)]
    d.polygon(pts, fill=ACCENT)
    # tail fin
    d.polygon([(x + w * 0.06, y + h * 0.40), (x + w * 0.10, y + h * 0.10),
               (x + w * 0.20, y + h * 0.32)], fill=ACCENT)
    # cockpit window
    d.polygon([(x + w * 0.72, y + h * 0.34), (x + w * 0.84, y + h * 0.40),
               (x + w * 0.72, y + h * 0.42)], fill=(255, 255, 255))
    for i in range(3):
        d.arc([x + i * 26, y + h - 12, x + 40 + i * 26, y + h + 12], 180, 360, fill=ACCENT, width=4)


def draw_shield(d, x, y, w, h):
    d.polygon([(x, y), (x + w, y), (x + w, y + h * 0.55), (x + w / 2, y + h), (x, y + h * 0.55)],
              fill=ACCENT)
    d.text((x + w / 2, y + h * 0.42), "600k", font=font(SANS, 22), fill=(255, 255, 255),
           anchor="mm")


def panel(d, x, y, w, h, kicker, headline, caption, icon=None):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=PANEL, outline=BORDER, width=2)
    pad = 16
    ix, iy = x + pad, y + pad
    if icon == "flag":
        draw_flag(d, ix, iy, 92, 62)
    elif icon == "flame":
        draw_flame(d, ix + 46, iy + 34, 34)
    elif icon == "mountain":
        draw_mountain(d, ix, iy + 6, 92, 56)
    elif icon == "jet":
        draw_jet(d, ix, iy + 8, 92, 48)
    elif icon == "shield":
        draw_shield(d, ix + 10, iy, 72, 66)
    tx = x + pad + 108
    tw = x + w - pad - tx
    d.text((tx, y + pad + 2), kicker, font=font(SANS, 20), fill=RED)
    hl = wrap(d, headline, font(SANS, 27), tw)
    yy = y + pad + 30
    for line in hl:
        d.text((tx, yy), line, font=font(SANS, 27), fill=INK)
        yy += 32
    yy += 4
    for line in wrap(d, caption, font(SANS_R, 20), tw):
        d.text((tx, yy), line, font=font(SANS_R, 20), fill=MUTED)
        yy += 25


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 36
    # ---- masthead ----
    d.text((W // 2, 58), "THE WORLD IN ONE DAY", font=font(SERIF, 62), fill=INK, anchor="mt")
    d.line([(m, 108), (W - m, 108)], fill=RED, width=5)
    d.line([(m, 116), (W - m, 116)], fill=INK, width=2)
    d.text((W // 2, 148), "SUNDAY  6  DECEMBER  2026", font=font(SANS, 34), fill=RED, anchor="mt")
    d.text((W // 2, 192), "Six stories that defined the day — from Fort Hood to Fujian",
           font=font(SERIF_R, 24), fill=MUTED, anchor="mt")
    d.line([(m, 228), (W - m, 228)], fill=INK, width=2)

    # ---- hero: Fort Hood ----
    y = 244
    hh = 218
    d.rounded_rectangle([m, y, W - m, y + hh], radius=10, fill=PANEL, outline=BORDER, width=2)
    draw_flag(d, m + 18, y + 24, 150, 100)
    d.text((m + 18, y + 138), "UNITED STATES", font=font(SANS, 20), fill=RED)
    tx = m + 196
    tw = W - m - 18 - tx
    d.text((tx, y + 18), "FORT HOOD GUNMAN EXECUTED", font=font(SANS, 40), fill=INK)
    d.text((tx, y + 66), "Firing squad carries out sentence", font=font(SERIF, 27), fill=MUTED)
    cap = ("Former Army Maj. Nidal Hasan was executed by firing squad on Saturday "
           "at Fort Hood, Texas — 17 years after he killed 13 people there.")
    yy = y + 108
    for line in wrap(d, cap, font(SANS_R, 23), tw):
        d.text((tx, yy), line, font=font(SANS_R, 23), fill=INK)
        yy += 29

    # ---- 2x2 grid ----
    gy = y + hh + 16
    gw = (W - 2 * m - 16) // 2
    gh = 196
    stories = [
        ("CHINA", "Tunnel fire kills 26", "A truck caught fire in the Jikeng tunnel on the Shenyang–Haikou expressway in Fujian.", "flame"),
        ("PAKISTAN", "Mine attack kills 8, hostages taken", "Militants stormed the Reko Diq copper mine in Balochistan; foreign staff among the dead.", "mountain"),
        ("STRAIT OF HORMUZ", "US F-16 down, pilot rescued", "The jet crashed near the Strait of Hormuz on Friday as Gulf tensions with Iran ran high.", "jet"),
        ("UKRAINE", "600,000 Russian troops killed", "Britain's spy chief puts Russia's dead in Ukraine above 600,000 in a rare public tally.", "shield"),
    ]
    for i, (kick, head, cap, icon) in enumerate(stories):
        px = m + (i % 2) * (gw + 16)
        py = gy + (i // 2) * (gh + 16)
        panel(d, px, py, gw, gh, kick, head, cap, icon)

    # ---- ticker strip (auto-shrink to fit) ----
    ty = gy + 2 * gh + 16 + 16
    d.rounded_rectangle([m, ty, W - m, ty + 64], radius=10, fill=INK, outline=INK)
    ticker = ("ALSO:  Democrats win 258 House seats — biggest majority since 1992  •  "
              "Putin to skip G20 in Florida")
    tsize = 21
    while d.textlength(ticker, font=font(SANS, tsize)) > W - 2 * m - 40 and tsize > 12:
        tsize -= 1
    d.text((m + 20, ty + 32), ticker, font=font(SANS, tsize), fill=(255, 255, 255), anchor="lm")
    d.text((W // 2, 1002), "Compiled from the day's reporting  •  6 December 2026",
           font=font(SANS_R, 16), fill=MUTED, anchor="mb")
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()

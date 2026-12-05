#!/usr/bin/env python3
"""Render entry.png for the make.fun bounty news-image-20261205 (revision 2).

A one-page newspaper front page summing up Saturday 5 December 2026:
32 stories, 6 regions, 13 drawn scenes, a world map with numbered pins,
a day-in-numbers strip, a UTC timeline, and a date-check strip naming
what was left out because it happened on another day.

Everything is drawn with PIL primitives (flat shapes, no photos, no
network). Deterministic: the same input always produces the same bytes.
Run: python3 render.py  ->  writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------- palette ----------
NAVY = (22, 38, 66)
NAVY2 = (30, 52, 88)
PAPER = (247, 242, 231)
CREAM = (250, 246, 236)
INK = (26, 26, 26)
GREY = (90, 90, 90)
RED = (178, 34, 34)
DARKRED = (140, 20, 20)
GOLD = (212, 175, 55)
GOLD_BG = (232, 196, 90)
BORDER = (200, 190, 170)
GREEN = (46, 125, 50)
BLUE = (21, 101, 192)
AMBER = (150, 100, 10)
PURPLE = (110, 60, 140)
SLATE = (70, 70, 70)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


F_TOP = F(SANS_B, 13)
F_MAST = F(SERIF_B, 57)
F_SUB = F(SANS_B, 15)
F_NUM = F(SANS_B, 24)
F_NUML = F(SANS, 11)
F_TIME = F(SANS_B, 12)
F_TAG = F(SANS_B, 10)
F_HL_A = F(SANS_B, 17)
F_HL_B = F(SANS_B, 15)
F_BODY = F(SANS, 11)
F_BODY_A = F(SANS, 12)
F_SRC = F(SANS_I, 9)
F_MAP_T = F(SANS_B, 13)
F_LIST = F(SANS, 10)
F_LIST_B = F(SANS_B, 10)
F_DATE = F(SANS_B, 11)
F_FOOT = F(SANS, 10)
F_BOT = F(SANS_B, 13)
F_PIN = F(SANS_B, 9)


def wrap(text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, font, fill, maxw, lh, maxlines=None):
    lines = wrap(text, font, maxw)
    if maxlines is not None:
        lines = lines[:maxlines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


STATUS_FILL = {
    "OFFICIAL": GREEN,
    "CONFIRMED": BLUE,
    "REPORTED": AMBER,
    "CLAIM": PURPLE,
    "TODAY": SLATE,
}


def status_pill(d, x_right, y, status):
    f = F(SANS_B, 9)
    tw = f.getlength(status)
    w = int(tw) + 10
    x0 = x_right - w
    d.rounded_rectangle([x0, y, x_right, y + 13], radius=6,
                        fill=STATUS_FILL[status])
    d.text((x0 + 5, y + 2), status, font=f, fill=(255, 255, 255))
    return x0


# ---------- scene illustrations (flat shapes, drawn not photographed) ----------

def scene_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(135, 190, 230))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 170, 90))
    # three ballot drums
    for i, col in enumerate([(46, 125, 50), (212, 175, 55), (178, 34, 34)]):
        cx = x + w * (0.22 + 0.28 * i)
        d.rectangle([cx - 26, y + 14, cx + 26, y + h - 26], fill=col)
        d.ellipse([cx - 26, y + 8, cx + 26, y + 20], fill=(255, 255, 255))
        d.ellipse([cx - 26, y + h - 32, cx + 26, y + h - 20], fill=(60, 60, 60))
    # marbles dropping in
    for mx, my in [(0.22, 0.10), (0.50, 0.06), (0.78, 0.12)]:
        d.ellipse([x + w * mx - 4, y + h * my, x + w * mx + 4, y + h * my + 8],
                  fill=(255, 255, 255), outline=(60, 60, 60))
    # bell
    d.polygon([(x + w - 18, y + 6), (x + w - 8, y + 6), (x + w - 13, y + 16)],
              fill=GOLD)


def scene_f16(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(150, 200, 235))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(30, 90, 150))
    d.ellipse([x + w - 30, y + 4, x + w - 10, y + 24], fill=(255, 220, 120))
    # jet silhouette (airborne, above the horizon)
    cx, cy = x + w * 0.42, y + h * 0.26
    d.polygon([(cx - 42, cy), (cx + 32, cy - 10), (cx + 50, cy - 5),
               (cx + 32, cy + 3), (cx - 12, cy + 12), (cx - 38, cy + 10)],
              fill=(50, 50, 60))
    d.polygon([(cx - 8, cy - 3), (cx - 28, cy - 22), (cx - 14, cy - 3)],
              fill=(50, 50, 60))
    d.polygon([(cx + 30, cy - 4), (cx + 44, cy - 14), (cx + 40, cy - 2)],
              fill=(50, 50, 60))
    # parachute + pilot
    px, py = x + w * 0.80, y + h * 0.22
    d.pieslice([px - 16, py - 12, px + 16, py + 12], 180, 360, fill=(255, 255, 255))
    d.line([px - 14, py + 2, px, py + 18], fill=(255, 255, 255), width=1)
    d.line([px + 14, py + 2, px, py + 18], fill=(255, 255, 255), width=1)
    d.line([px, py + 2, px, py + 18], fill=(255, 255, 255), width=1)
    d.ellipse([px - 3, py + 16, px + 3, py + 22], fill=(40, 40, 40))
    # waves
    for wy in (0.62, 0.78, 0.92):
        d.arc([x + 6, y + h * wy - 6, x + w - 6, y + h * wy + 6], 200, 340,
              fill=(200, 230, 250), width=2)


def scene_flags(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    # EU, Ukraine, France, Germany, Italy, Poland, UK
    flags = [
        [(30, 60, 160), (255, 215, 0)],
        [(0, 90, 180), (255, 215, 0)],
        [(0, 60, 140), (255, 255, 255), (200, 30, 30)],
        [(0, 0, 0), (200, 0, 0), (255, 200, 0)],
        [(0, 140, 60), (255, 255, 255), (200, 30, 30)],
        [(255, 255, 255), (200, 30, 30)],
        [(20, 40, 120), (255, 255, 255)],
    ]
    fw, fh = (w - 16) // 7, h - 18
    for i, cols in enumerate(flags):
        fx = x + 8 + i * fw
        fy = y + 9
        n = len(cols)
        for j, c in enumerate(cols):
            if n == 2 and i in (0, 1):
                d.rectangle([fx, fy + (fh // 2) * j, fx + fw - 3,
                             fy + (fh // 2) * (j + 1)], fill=c)
            elif n == 3:
                d.rectangle([fx + (fw - 3) * j // 3, fy,
                             fx + (fw - 3) * (j + 1) // 3, fy + fh], fill=c)
            else:
                d.rectangle([fx, fy + (fh // 2) * j, fx + fw - 3,
                             fy + (fh // 2) * (j + 1)], fill=c)
        if i == 0:
            for sx in (4, 12, 20):
                for sy in (5, 13, 21):
                    d.ellipse([fx + sx - 1, fy + sy - 1, fx + sx + 1, fy + sy + 1],
                              fill=(255, 215, 0))
        if i == 6:
            d.line([fx, fy, fx + fw - 3, fy + fh], fill=(255, 255, 255), width=2)
            d.line([fx + fw - 3, fy, fx, fy + fh], fill=(255, 255, 255), width=2)


def scene_hack(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 30, 52))
    # capitol dome
    cx = x + w * 0.30
    d.rectangle([cx - 26, y + h - 22, cx + 26, y + h - 6], fill=(220, 220, 220))
    d.pieslice([cx - 20, y + 8, cx + 20, y + 34], 180, 360, fill=(240, 240, 240))
    d.rectangle([cx - 2, y + 4, cx + 2, y + 10], fill=(240, 240, 240))
    for i in range(4):
        d.rectangle([cx - 22 + i * 12, y + h - 34, cx - 16 + i * 12, y + h - 22],
                    fill=(200, 200, 200))
    # matrix dots
    for r in range(4):
        for c in range(5):
            d.ellipse([x + w * 0.62 + c * 11, y + 8 + r * 11,
                       x + w * 0.62 + c * 11 + 5, y + 13 + r * 11],
                      fill=(60, 200, 90) if (r + c) % 3 else (30, 120, 60))
    # padlock
    lx, ly = x + w - 34, y + h - 30
    d.arc([lx, ly - 8, lx + 20, ly + 8], 180, 360, fill=(220, 60, 60), width=3)
    d.rounded_rectangle([lx - 2, ly, lx + 22, ly + 18], radius=3, fill=(220, 60, 60))


def scene_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 28, 58))
    # skyline
    for i, bh in enumerate([0.45, 0.65, 0.38, 0.75, 0.5, 0.6]):
        bx = x + 6 + i * (w - 12) // 6
        bw = (w - 12) // 6 - 4
        d.rectangle([bx, y + h - h * bh - 8, bx + bw, y + h - 8], fill=(40, 55, 90))
        for wy in range(2):
            d.rectangle([bx + 4, y + h - h * bh + 4 + wy * 10, bx + 8,
                         y + h - h * bh + 8 + wy * 10], fill=(255, 210, 90))
    # interceptor arc + burst
    d.arc([x + w * 0.35, y - 6, x + w + 30, y + h * 0.7], 200, 300,
          fill=(255, 255, 255), width=2)
    d.ellipse([x + w * 0.72 - 7, y + 8, x + w * 0.72 + 7, y + 22],
              fill=(255, 160, 40))
    d.ellipse([x + w * 0.72 - 3, y + 12, x + w * 0.72 + 3, y + 18],
              fill=(255, 240, 180))


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.5], fill=(210, 160, 110))
    d.rectangle([x, y + h * 0.5, x + w, y + h], fill=(120, 110, 100))
    # damaged building
    bx, by = x + w * 0.12, y + h * 0.28
    bw, bh = w * 0.55, h * 0.62
    d.polygon([(bx, by + bh), (bx, by + 8), (bx + bw * 0.4, by),
               (bx + bw * 0.55, by + 10), (bx + bw, by + 4), (bx + bw, by + bh)],
              fill=(90, 85, 80))
    for r in range(2):
        for c in range(4):
            d.rectangle([bx + 6 + c * 16, by + 16 + r * 14, bx + 14 + c * 16,
                         by + 26 + r * 14], fill=(30, 30, 34))
    # smoke
    for sx, sy, sr in [(0.78, 0.25, 9), (0.84, 0.15, 11), (0.90, 0.28, 8)]:
        d.ellipse([x + w * sx - sr, y + h * sy - sr, x + w * sx + sr,
                   y + h * sy + sr], fill=(150, 145, 140))
    # searchlight beam
    d.polygon([(x + w - 8, y + h - 4), (x + w * 0.55, y + 4),
               (x + w * 0.68, y + 10), (x + w - 2, y + h - 4)],
              fill=(255, 240, 180))


def scene_papua(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.45], fill=(170, 210, 235))
    d.ellipse([x + w - 28, y + 4, x + w - 8, y + 24], fill=(255, 230, 140))
    d.polygon([(x, y + h), (x, y + h * 0.55), (x + w * 0.45, y + h * 0.35),
               (x + w * 0.8, y + h * 0.6), (x + w, y + h * 0.5), (x + w, y + h)],
              fill=(70, 140, 70))
    d.polygon([(x, y + h), (x + w * 0.3, y + h * 0.62), (x + w * 0.65, y + h * 0.7),
               (x + w, y + h * 0.62), (x + w, y + h)], fill=(50, 115, 55))
    # town
    for i, bh in enumerate([0.16, 0.24, 0.18, 0.28]):
        bx = x + 8 + i * 22
        d.rectangle([bx, y + h - h * bh - 12, bx + 16, y + h - 12],
                    fill=(120, 90, 70))
        d.polygon([(bx - 2, y + h - h * bh - 12), (bx + 8, y + h - h * bh - 20),
                   (bx + 18, y + h - h * bh - 12)], fill=(150, 60, 50))
    # smoke plume
    for sx, sy, sr in [(0.72, 0.30, 7), (0.76, 0.20, 9), (0.80, 0.32, 6)]:
        d.ellipse([x + w * sx - sr, y + h * sy - sr, x + w * sx + sr,
                   y + h * sy + sr], fill=(140, 135, 130))


def scene_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 244, 220))
    cx, cy = x + w * 0.28, y + h * 0.52
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(247, 147, 26))
    d.text((cx, cy), "B", font=F(SERIF_B, 30), fill=(255, 255, 255), anchor="mm")
    # falling chart
    pts = [(x + w * 0.52, y + 10), (x + w * 0.62, y + 18), (x + w * 0.70, y + 14),
           (x + w * 0.80, y + 30), (x + w * 0.90, y + 26), (x + w * 0.97, y + h - 10)]
    d.line(pts, fill=(178, 34, 34), width=3)
    d.polygon([(x + w * 0.97, y + h - 10), (x + w * 0.90, y + h - 16),
               (x + w * 0.90, y + h - 4)], fill=(178, 34, 34))


def scene_jobs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 238, 230))
    bars = [0.75, 0.62, 0.55, 0.38, 0.22]
    bw = (w - 20) // 5
    for i, bh in enumerate(bars):
        bx = x + 10 + i * bw
        d.rectangle([bx, y + h - 8 - h * bh, bx + bw - 6, y + h - 8],
                    fill=(30, 90, 160) if i < 4 else (178, 34, 34))
    d.line([(x + 8, y + 10), (x + w - 8, y + h - 14)], fill=(178, 34, 34), width=3)
    d.polygon([(x + w - 8, y + h - 14), (x + w - 18, y + h - 18),
               (x + w - 16, y + h - 6)], fill=(178, 34, 34))


def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    cx = x + w * 0.5
    d.polygon([(cx - 44, y + 16), (cx + 44, y + 16), (cx, y + 4)], fill=(200, 195, 180))
    d.rectangle([cx - 40, y + 16, cx + 40, y + 20], fill=(180, 175, 160))
    for i in range(4):
        px = cx - 34 + i * 20
        d.rectangle([px, y + 20, px + 8, y + h - 12], fill=(230, 225, 210))
    d.rectangle([cx - 44, y + h - 12, cx + 44, y + h - 8], fill=(180, 175, 160))
    # small US flag
    fx, fy = x + w - 30, y + 6
    for s in range(5):
        d.rectangle([fx, fy + s * 3, fx + 22, fy + s * 3 + 2],
                    fill=(178, 34, 34) if s % 2 == 0 else (255, 255, 255))
    d.rectangle([fx, fy, fx + 9, fy + 8], fill=(30, 50, 110))


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 235, 220))
    s = min(w, h) - 16
    ox, oy = x + (w - s) // 2, y + (h - s) // 2
    cs = s // 4
    for r in range(4):
        for c in range(4):
            fill = (240, 235, 220) if (r + c) % 2 == 0 else (60, 55, 50)
            d.rectangle([ox + c * cs, oy + r * cs, ox + (c + 1) * cs,
                         oy + (r + 1) * cs], fill=fill)
    # king + queen
    for px, py, col, out in [(0.5, 0.5, (255, 255, 255), (60, 55, 50)),
                             (2.5, 2.5, (40, 40, 40), (255, 255, 255))]:
        cx, cy = ox + px * cs, oy + py * cs
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=col, outline=out, width=2)
        d.text((cx, cy), "+", font=F(SANS_B, 12), fill=out, anchor="mm")


def scene_protest(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 240, 225))
    # flags
    for fx, col in [(0.18, (0, 140, 60)), (0.82, (255, 215, 0))]:
        px = x + w * fx
        d.line([px, y + 6, px, y + h * 0.55], fill=(80, 70, 60), width=2)
        d.polygon([(px, y + 6), (px + 18, y + 12), (px, y + 18)], fill=col)
    # crowd
    skins = [(220, 180, 140), (190, 150, 110), (235, 200, 165), (170, 130, 95)]
    for i in range(6):
        cx = x + 10 + i * (w - 20) // 6 + 6
        cy = y + h * 0.72
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=skins[i % 4])
        d.pieslice([cx - 12, cy + 6, cx + 12, cy + 26], 180, 360,
                   fill=(90, 90, 110) if i % 2 else (140, 60, 60))


def scene_sydney(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.6], fill=(255, 190, 90))
    d.rectangle([x, y + h * 0.6, x + w, y + h], fill=(120, 90, 70))
    d.ellipse([x + w * 0.62, y + 2, x + w * 0.62 + 30, y + 32], fill=(255, 220, 60))
    # skyline
    for i, bh in enumerate([0.3, 0.45, 0.25, 0.4]):
        bx = x + 6 + i * (w - 12) // 4
        d.rectangle([bx, y + h - h * bh - 4, bx + (w - 12) // 4 - 5, y + h - 4],
                    fill=(70, 55, 50))
    # thermometer
    tx, ty = x + 8, y + 6
    d.rounded_rectangle([tx, ty, tx + 10, ty + 30], radius=5, fill=(255, 255, 255))
    d.rectangle([tx + 3, ty + 12, tx + 7, ty + 28], fill=(200, 30, 30))
    d.ellipse([tx - 3, ty + 26, tx + 13, ty + 40], fill=(200, 30, 30))


SCENES = {
    1: scene_gambia, 2: scene_f16, 3: scene_flags, 4: scene_hack,
    5: scene_riyadh, 6: scene_kyiv, 7: scene_papua, 8: scene_bitcoin,
    9: scene_jobs, 10: scene_court, 11: scene_chess, 12: scene_protest,
    13: scene_sydney,
}

# ---------- story data (all events happened or first reported 5 Dec 2026) ----------
# headline + body are written fresh for this page; facts verified against
# live reporting (AP/Reuters/BBC/WSJ/CNN, 5 Dec 2026).

CARDS_A = [
    dict(num=1, cat="AFRICA · VOTE", status="TODAY",
         hl="Gambia votes with marbles and bells",
         body="1.15m voters drop glass marbles into drums; Barrow seeks a third term. No run-off: most votes wins.",
         src="IEC / Reuters", scene=1),
    dict(num=2, cat="MIDDLE EAST · STRAIT", status="REPORTED",
         hl="US F-16 goes down near Strait of Hormuz; pilot rescued",
         body="Jet goes down on Friday; a drone boat pulls the pilot from the sea. Cause unconfirmed.",
         src="WSJ / CNN", scene=2),
    dict(num=3, cat="EUROPE · BRUSSELS–KYIV", status="REPORTED",
         hl="Europe, Ukraine issue joint statement: “prepared for peace talks”",
         body="EU, NATO, Ukraine and five European powers say they are fully aligned and ready for talks.",
         src="Kyiv Independent / Interfax", scene=3),
]

CARDS_B = [
    dict(num=4, cat="AMERICAS · WASHINGTON", status="REPORTED",
         hl="China-linked hackers breach US agencies",
         body="Hackers with an AI tool got into CIA, FBI and Agriculture systems.",
         src="NY Times", scene=4),
    dict(num=5, cat="MIDDLE EAST · RIYADH", status="CONFIRMED",
         hl="Coalition intercepts Houthi missile fired at Riyadh",
         body="Coalition says air defences destroyed the missile; no casualties.",
         src="Reuters / Al Jazeera", scene=5),
    dict(num=6, cat="EUROPE · KYIV", status="REPORTED",
         hl="Rescuers search Kyiv homes hit by missiles",
         body="Six residential buildings hit late on Friday; at least 2 killed, 12 injured.",
         src="Kyiv Independent", scene=6),
    dict(num=7, cat="ASIA · PAPUA", status="OFFICIAL",
         hl="Death toll from Papua unrest reaches 62",
         body="Police count 62 dead, 39 in Wamena; 69 hurt, 11,111 displaced.",
         src="Police / AP", scene=7),
    dict(num=8, cat="MARKETS · CRYPTO", status="CONFIRMED",
         hl="Bitcoin falls below $50,000",
         body="The coin hits a two-year low as AI-encryption fears rattle markets.",
         src="WSJ", scene=8),
]

CARDS_C = [
    dict(num=9, cat="N. AMERICA · JOBS", status="OFFICIAL",
         hl="US sheds 6,000 jobs in surprise November fall",
         body="Payrolls fell against +90,000 expected; jobless rate 4.0%.",
         src="BLS / Reuters", scene=9),
    dict(num=10, cat="N. AMERICA · LAW", status="TODAY",
         hl="Firing squad due today at Fort Hood",
         body="Court refuses a stay; Hasan faces the first execution since 1961.",
         src="AP / Reuters", scene=10),
    dict(num=11, cat="SPORT · CHESS", status="OFFICIAL",
         hl="Gukesh and Sindarov draw Game 9 in Geneva",
         body="A 41-move draw leaves Sindarov two points ahead.",
         src="FIDE / Reuters", scene=11),
    dict(num=12, cat="MIDEAST · PROTEST", status="CONFIRMED",
         hl="Hezbollah protests spread; three soldiers hurt",
         body="Grenade wounds troops on Beirut airport road; PM cancels Qatar trip.",
         src="Al Jazeera", scene=12),
    dict(num=13, cat="OCEANIA · HEAT", status="CONFIRMED",
         hl="Sydney swelters at 40°C in first heatwave",
         body="Fire bans across Greater Sydney; libraries open late as cooling hubs.",
         src="BOM / Reuters", scene=13),
]

ALSO = [
    ("LATIN AM.", "Cuba condemns leaflet plane", "BBC"),
    ("N. AMERICA", "Bolton jailed six months", "AP"),
    ("N. AMERICA", "Trump pardons Billie Holiday", "Reuters"),
    ("DIPLOMACY", "Kim ends first state visit to China", "Reuters"),
    ("DIPLOMACY", "Carney welcomes Modi to Canada", "New Kerala"),
    ("S. AMERICA", "Lula warns Mercosur at ‘red line’", "Reuters"),
    ("EUROPE", "Paris vows tougher fleet boardings", "AP"),
    ("AFRICA", "Nigeria signs refinery deal", "Anadolu"),
    ("ASIA", "Sara Duterte testifies at trial", "Phil. Star"),
    ("ASIA", "SpiceJet suspends flights, 5–10 Dec", "PTI"),
    ("MARKETS", "Nvidia slides 9% as AI fears bite", "BBC / WSJ"),
    ("NATURE", "Four cheetah cubs born at Kuno", "PIB"),
    ("LAW", "Abby Choi’s killers convicted", "BBC"),
    ("SPORT", "Baroda and Andhra reach T20 final", "Cricbuzz"),
    ("SPORT", "South Africa clinch ODI series", "Dawn"),
    ("ASIA", "Philippines inflation 7.4% in Nov", "Phil. Star"),
    ("AFRICA", "Ebola: 12,515 cases in DR Congo", "Africa CDC"),
    ("EUROPE", "17,000 UK veterans reconnect", "Mirror"),
    ("WORLD", "World Soil Day and Volunteer Day", "UN"),
]

NUMBERS = [
    ("62", "killed in Papua unrest"),
    ("1.15M", "Gambia voters today"),
    ("−6,000", "US payrolls in Nov"),
    ("41", "moves, Game 9 chess draw"),
    ("<$50K", "Bitcoin, two-year low"),
    ("40°C", "Sydney heat, fire bans"),
]

MAP_PINS = [  # (scene num, lon, lat) — nudged slightly where pins cluster
    (1, -17, 13), (2, 60, 26), (3, 0, 55), (4, -77, 39), (5, 44, 20),
    (6, 34, 54), (7, 138, -4), (8, -68, 47), (9, -92, 48), (10, -102, 25),
    (11, 14, 42), (12, 40, 33), (13, 151, -34),
]

DATE_CHECK = ("Sarov blast, 5 dead (4 Dec) · RBI hike to 6.00% (4 Dec) · "
              "Kyiv embassy hit (2 Dec) · El Niño warning (3 Dec) · "
              "Horn of Africa $2.8bn appeal (2 Dec) · Epstein bill (2 Dec)")


def draw_card(d, x, y, w, h, card, big):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=CREAM,
                outline=BORDER, width=1)
    art_h = 58 if big else 56
    SCENES[card["num"]](d, x + 1, y + 1, w - 2, art_h)
    # number badge
    d.ellipse([x + 5, y + 5, x + 23, y + 23], fill=RED)
    d.text((x + 14, y + 14), str(card["num"]), font=F(SANS_B, 11),
           fill=(255, 255, 255), anchor="mm")
    ty = y + art_h + 6
    d.text((x + 6, ty), card["cat"], font=F_TAG, fill=RED)
    status_pill(d, x + w - 6, ty - 1, card["status"])
    hy = ty + 15
    hl_f = F_HL_A if big else F_HL_B
    hl_lh = 19 if big else 18
    text_block(d, x + 6, hy, card["hl"], hl_f, INK, w - 12, hl_lh, maxlines=2)
    by = hy + hl_lh * 2 + 3
    body_f = F_BODY_A if big else F_BODY
    body_lh = 14 if big else 13
    text_block(d, x + 6, by, card["body"], body_f, INK, w - 12, body_lh,
               maxlines=2)
    d.text((x + 6, y + h - 14), card["src"], font=F_SRC, fill=GREY)


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(225, 235, 245),
                outline=BORDER, width=1)
    d.text((x + 8, y + 6), "THE DAY ON THE MAP", font=F_MAP_T, fill=NAVY)
    d.text((x + w - 8, y + 7), "pins = scene numbers", font=F(SANS_I, 10),
           fill=GREY, anchor="ra")
    mx, my, mw, mh = x + 6, y + 26, w - 12, h - 34

    def px(lon):
        return mx + (lon + 170) / 360.0 * mw

    def py(lat):
        return my + (75 - lat) / 130.0 * mh

    land = (190, 200, 165)
    # North America
    d.polygon([(px(-168), py(66)), (px(-140), py(70)), (px(-120), py(72)),
               (px(-95), py(70)), (px(-80), py(60)), (px(-70), py(45)),
               (px(-80), py(30)), (px(-95), py(25)), (px(-105), py(20)),
               (px(-115), py(30)), (px(-125), py(40)), (px(-150), py(60))],
              fill=land)
    # Greenland
    d.polygon([(px(-55), py(76)), (px(-40), py(76)), (px(-35), py(70)),
               (px(-50), py(68))], fill=land)
    # South America
    d.polygon([(px(-80), py(10)), (px(-60), py(5)), (px(-40), py(-5)),
               (px(-35), py(-20)), (px(-50), py(-35)), (px(-65), py(-50)),
               (px(-70), py(-30)), (px(-75), py(-15))], fill=land)
    # Africa
    d.polygon([(px(-17), py(15)), (px(-10), py(30)), (px(10), py(35)),
               (px(30), py(30)), (px(43), py(10)), (px(40), py(-10)),
               (px(35), py(-30)), (px(20), py(-35)), (px(12), py(-20)),
               (px(8), py(0)), (px(-5), py(5))], fill=land)
    # Europe
    d.polygon([(px(-10), py(36)), (px(-5), py(44)), (px(0), py(50)),
               (px(10), py(55)), (px(20), py(60)), (px(30), py(70)),
               (px(40), py(68)), (px(35), py(55)), (px(25), py(45)),
               (px(15), py(40)), (px(5), py(38))], fill=land)
    # Asia
    d.polygon([(px(40), py(70)), (px(60), py(70)), (px(90), py(75)),
               (px(120), py(72)), (px(150), py(70)), (px(180), py(65)),
               (px(175), py(50)), (px(160), py(40)), (px(140), py(35)),
               (px(130), py(20)), (px(120), py(10)), (px(105), py(5)),
               (px(95), py(15)), (px(80), py(8)), (px(70), py(20)),
               (px(60), py(25)), (px(45), py(40)), (px(40), py(55))],
              fill=land)
    # SE Asia islands + Australia
    d.polygon([(px(95), py(0)), (px(110), py(-5)), (px(125), py(-5)),
               (px(140), py(-8)), (px(135), py(-2)), (px(110), py(5))],
              fill=land)
    d.polygon([(px(113), py(-12)), (px(130), py(-12)), (px(150), py(-20)),
               (px(153), py(-35)), (px(140), py(-38)), (px(120), py(-35)),
               (px(113), py(-25))], fill=land)
    for num, lon, lat in MAP_PINS:
        cx, cy = px(lon), py(lat)
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((cx, cy), str(num), font=F(SANS_B, 8), fill=(255, 255, 255),
               anchor="mm")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 0
    # ---- top bar (26) ----
    d.rectangle([0, y, W, y + 26], fill=NAVY)
    d.text((8, y + 13), "THE WORLD ON SATURDAY", font=F_TOP, fill=GOLD,
           anchor="lm")
    d.text((W - 8, y + 13), "32 STORIES · 6 REGIONS · 13 DRAWN SCENES",
           font=F_TOP, fill=(255, 255, 255), anchor="rm")
    y += 26
    # ---- masthead (70) ----
    d.rectangle([0, y, W, y + 70], fill=NAVY)
    d.text((W // 2, y + 35), "Saturday 5 December 2026", font=F_MAST,
           fill=(255, 255, 255), anchor="mm")
    y += 70
    # ---- sub-headline strip (18) ----
    d.rectangle([0, y, W, y + 18], fill=DARKRED)
    d.text((W // 2, y + 9),
           "Gambia votes  ·  Hormuz F-16 down  ·  US jobs fall  ·  "
           "Fort Hood firing squad  ·  Mercosur at a red line",
           font=F_SUB, fill=(255, 255, 255), anchor="mm")
    y += 18
    # ---- numbers strip (40) ----
    d.rectangle([0, y, W, y + 40], fill=NAVY2)
    colw = W // 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = colw * i + colw // 2
        d.text((cx, y + 1), num, font=F_NUM, fill=GOLD, anchor="ma")
        d.text((cx, y + 28), lab, font=F_NUML, fill=(220, 225, 235),
               anchor="ma")
        if i:
            d.line([colw * i, y + 6, colw * i, y + 34], fill=(90, 110, 150),
                   width=1)
    y += 40
    # ---- timeline strip (20) ----
    d.rectangle([0, y, W, y + 20], fill=GOLD_BG)
    d.text((W // 2, y + 10),
           "THE DAY IN UTC — 08:00 Gambia polls open · 12:30 GMT Chelsea v "
           "Liverpool · 13:00 CT Fort Hood execution due · 17:00 Gambia "
           "polls close · sundown Hanukkah, 2nd candle",
           font=F_TIME, fill=NAVY, anchor="mm")
    y += 20
    # ---- scene rows (164 each) ----
    margin, gut = 8, 6
    inner = W - 2 * margin
    for row, cards, big in ((CARDS_A, CARDS_A, True), (CARDS_B, CARDS_B, False),
                            (CARDS_C, CARDS_C, False)):
        n = len(cards)
        cw = (inner - (n - 1) * gut) // n
        for i, card in enumerate(cards):
            cx = margin + i * (cw + gut)
            draw_card(d, cx, y, cw, 164, card, big)
        y += 164
    # ---- map + also-on (226) ----
    map_w = 330
    draw_map(d, margin, y, map_w, 226)
    ax = margin + map_w + gut
    aw = W - margin - ax
    d.text((ax, y + 6), "ALSO ON SATURDAY 5 DECEMBER — 19 MORE STORIES",
           font=F_MAP_T, fill=RED)
    d.line([ax, y + 26, ax + aw, y + 26], fill=BORDER, width=1)
    col_w = (aw - 12) // 2
    for i, (reg, hl, src) in enumerate(ALSO):
        col = 0 if i < 10 else 1
        row = i if i < 10 else i - 10
        ix = ax + col * (col_w + 12)
        iy = y + 32 + row * 19
        d.text((ix, iy), f"{14 + i}.", font=F_LIST_B, fill=RED)
        prefix = f"{reg} — "
        px = ix + 22
        d.text((px, iy), prefix, font=F_LIST_B, fill=INK)
        src_txt = f"({src})"
        src_w = F_LIST.getlength(src_txt)
        hx = px + F_LIST_B.getlength(prefix)
        max_hl = col_w - 22 - F_LIST_B.getlength(prefix) - src_w - 8
        shown = hl
        while shown and F_LIST.getlength(shown) > max_hl:
            # cut at the last word boundary so no word is sliced in half
            cut = shown.rfind(" ", 0, len(shown) - 1)
            shown = shown[:cut] if cut > 0 else shown[:-1]
        if shown != hl:
            shown = shown.rstrip() + "…"
        d.text((hx, iy), shown, font=F_LIST, fill=INK)
        d.text((ix + col_w - 2, iy), src_txt, font=F_LIST, fill=GREY,
               anchor="ra")
    y += 226
    # ---- date check (38) ----
    d.rectangle([margin, y, W - margin, y + 38], outline=RED, width=2)
    d.text((margin + 8, y + 7), "DATE CHECK — NOT 5 DECEMBER, LEFT OUT:",
           font=F_DATE, fill=RED)
    text_block(d, margin + 8, y + 21, DATE_CHECK, F(SANS, 11), INK,
               W - 2 * margin - 16, 14, maxlines=1)
    y += 38
    # ---- footer legend (38) ----
    text_block(d, margin, y + 5,
               "Every story above happened or was first reported on Saturday "
               "5 December 2026 (any time zone). Scenes drawn, not "
               "photographs. OFFICIAL: an authority’s word · CONFIRMED: 2+ "
               "major outlets · REPORTED: one outlet · CLAIM: one side’s "
               "word, unverified · TODAY: scheduled for 5 Dec.",
               F_FOOT, GREY, W - 2 * margin, 13, maxlines=2)
    y += 38
    # ---- bottom bar (56) ----
    d.rectangle([0, y, W, H], fill=NAVY)
    d.text((W // 2, y + 16), "THE WORLD IN ONE DAY", font=F_BOT,
           fill=GOLD, anchor="ma")
    d.text((W // 2, y + 36),
           "All stories dated 5 December 2026 at their source — "
           "see the date check above.",
           font=F(SANS, 11), fill=(220, 225, 235), anchor="ma")
    assert y + 56 == H, f"layout ends at {y + 56}, expected {H}"
    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out}: {os.path.getsize(out)} bytes, {img.size}")


if __name__ == "__main__":
    main()

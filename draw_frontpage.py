#!/usr/bin/env python3
"""Draw the 29 November 2026 front page (1024x1024) with PIL.

Run on the author's machine only; the entry program (main.py, stdlib
only) just copies the finished entry.png. Every story below was first
reported on Sunday 29 November 2026, in some time zone; the DATE CHECK
box at the foot says what was left out and what is still only claimed.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
CREAM = (247, 242, 231)
INK = (26, 26, 26)
RED = (178, 34, 34)
BLUE = (28, 58, 110)
SKY = (178, 214, 235)
SAND = (232, 214, 170)
GREEN = (34, 110, 44)
AMBER = (176, 118, 0)
GREY = (110, 110, 110)


def font(name, size):
    return ImageFont.truetype(os.path.join(BASE, "fonts", name), size)


SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731
SANSB = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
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


def tag(draw, x, y, label, fill):
    f = SANSB(10)
    tw = draw.textlength(label, font=f) + 10
    draw.rounded_rectangle([x, y, x + tw, y + 15], radius=2, fill=fill)
    draw.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return tw


def tag_color(kind):
    return {"CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIMED": RED}.get(kind, GREY)


def hline(draw, y, color=INK, width=2):
    draw.line([(14, y), (W - 14, y)], fill=color, width=width)


def scene(draw, key, box):
    """A small drawn scene for a story, inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if key == "spain":
        draw.rectangle(box, fill=(250, 220, 120))
        draw.rectangle([x0, y0, x1, y0 + h * 0.33], fill=(200, 40, 40))
        draw.rectangle([x0, y1 - h * 0.33, x1, y1], fill=(200, 40, 40))
        draw.rectangle([cx - 34, cy - 18, cx + 34, cy + 26], fill=(240, 240, 240),
                       outline=INK, width=2)
        draw.rectangle([cx - 34, cy - 18, cx + 34, cy - 8], fill=INK)
        draw.ellipse([cx - 8, cy - 2, cx + 8, cy + 12], outline=INK, width=2)
        draw.line([cx - 8, cy + 5, cx + 8, cy + 5], fill=INK, width=2)
    elif key == "taiwan":
        draw.rectangle(box, fill=(200, 225, 240))
        for dx, tw in ((-52, 44), (8, 44)):
            tx = cx + dx
            draw.polygon([(tx, y1), (tx + 6, y0 + 14), (tx + tw - 6, y0 + 14),
                          (tx + tw, y1)], fill=(235, 235, 230), outline=INK)
            draw.ellipse([tx + 6, y0 + 6, tx + tw - 6, y0 + 22], fill=(120, 120, 120),
                         outline=INK)
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], outline=RED, width=3)
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)
        for a in range(0, 360, 60):
            r = math.radians(a)
            draw.line([cx, cy, cx + 22 * math.cos(r), cy + 22 * math.sin(r)],
                      fill=RED, width=2)
    elif key == "hormuz":
        draw.rectangle(box, fill=(150, 190, 220))
        draw.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(40, 90, 140))
        draw.polygon([(x0 + 18, y0 + h * 0.55), (x0 + 60, y0 + h * 0.55),
                      (x0 + 56, y0 + h * 0.42), (x0 + 26, y0 + h * 0.42)],
                     fill=(30, 30, 30))
        draw.rectangle([x0 + 60, y0 + h * 0.45, x0 + 150, y0 + h * 0.62],
                       fill=(60, 60, 60))
        draw.rectangle([x0 + 96, y0 + h * 0.28, x0 + 104, y0 + h * 0.45],
                       fill=(30, 30, 30))
        for mx, my in ((x0 + 170, y0 + 26), (x0 + 34, y0 + 18)):
            draw.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(20, 20, 20))
            for dx, dy in ((-9, 0), (9, 0), (0, -9), (0, 9), (-6, -6), (6, 6),
                           (-6, 6), (6, -6)):
                draw.line([mx, my, mx + dx, my + dy], fill=(20, 20, 20), width=2)
        for fx in (x0 + 74, x0 + 120):
            draw.polygon([(fx, y0 + h * 0.40), (fx + 6, y0 + h * 0.28),
                          (fx + 12, y0 + h * 0.40)], fill=(230, 120, 20))
    elif key == "bus":
        draw.rectangle(box, fill=(215, 225, 200))
        draw.polygon([(x0, y1), (x0 + w * 0.55, y0 + 12), (x1, y0 + 30), (x1, y1)],
                     fill=(150, 160, 130))
        draw.polygon([(x0, y0 + h * 0.72), (x0 + w * 0.45, y0 + 8),
                      (x0 + w * 0.62, y0 + 8), (x0 + w * 0.30, y0 + h * 0.72)],
                     fill=(90, 90, 90))
        draw.rounded_rectangle([x0 + 14, y0 + h * 0.30, x0 + 66, y0 + h * 0.58],
                               radius=4, fill=(200, 60, 40))
        draw.rectangle([x0 + 20, y0 + h * 0.34, x0 + 60, y0 + h * 0.44],
                       fill=(180, 220, 240))
    elif key == "clinic":
        draw.rectangle(box, fill=(225, 225, 215))
        draw.rectangle([cx - 40, y0 + 22, cx + 40, y1 - 8], fill=(245, 245, 240),
                       outline=INK, width=2)
        draw.rectangle([cx - 40, y0 + 22, cx + 40, y0 + 34], fill=RED)
        draw.rectangle([cx - 5, y1 - 34, cx + 5, y1 - 8], fill=(120, 90, 60))
        draw.rectangle([cx - 22, y0 + 46, cx - 8, y0 + 58], fill=(140, 180, 210))
        draw.rectangle([cx + 8, y0 + 46, cx + 22, y0 + 58], fill=(140, 180, 210))
        draw.ellipse([cx - 26, cy - 34, cx - 8, cy - 16], fill=(255, 220, 120),
                     outline=(200, 160, 40))
    elif key == "school":
        draw.rectangle(box, fill=(235, 220, 190))
        draw.rectangle([x0 + 16, y0 + 34, x1 - 16, y1 - 10], fill=(245, 235, 210),
                       outline=INK, width=2)
        draw.polygon([(x0 + 10, y0 + 36), (cx, y0 + 12), (x1 - 10, y0 + 36)],
                     fill=(150, 60, 50))
        for i in range(3):
            draw.rectangle([x0 + 26 + i * 34, y0 + 48, x0 + 46 + i * 34, y0 + 64],
                           fill=(140, 180, 210))
        for dx, dy in ((-16, -8), (16, -8), (0, -18), (-12, 8), (12, 8)):
            draw.line([cx + 60, cy - 6, cx + 60 + dx, cy - 6 + dy],
                      fill=(230, 120, 20), width=3)
        draw.ellipse([cx + 52, cy - 14, cx + 68, cy + 2], fill=(230, 120, 20))
    elif key == "quake":
        draw.rectangle(box, fill=(210, 210, 205))
        for bx in (x0 + 10, x0 + 44, x0 + 78):
            draw.rectangle([bx, y0 + 34, bx + 28, y1 - 8], fill=(90, 90, 95))
            for wy in range(y0 + 40, y1 - 12, 8):
                draw.rectangle([bx + 4, wy, bx + 10, wy + 4], fill=(220, 200, 100))
        pts = [(x0 + 120, y0 + 30), (x0 + 132, y0 + 52), (x0 + 140, y0 + 18),
               (x0 + 150, y0 + 58), (x0 + 160, y0 + 26), (x0 + 172, y0 + 50),
               (x0 + 184, y0 + 30)]
        draw.line(pts, fill=RED, width=3)
    elif key == "drone":
        draw.rectangle(box, fill=(140, 180, 210))
        draw.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(30, 80, 130))
        draw.ellipse([cx - 34, cy - 12, cx + 34, cy + 2], fill=(40, 40, 40))
        draw.ellipse([cx - 12, cy - 20, cx + 12, cy - 8], fill=(60, 60, 60))
        draw.line([cx - 44, cy - 8, cx + 44, cy - 8], fill=(40, 40, 40), width=3)
        draw.ellipse([cx - 52, cy - 12, cx - 40, cy - 4], fill=(80, 80, 80))
        draw.ellipse([cx + 40, cy - 12, cx + 52, cy - 4], fill=(80, 80, 80))
        draw.polygon([(x0 + 20, y0 + h * 0.62), (x0 + 34, y0 + h * 0.45),
                      (x0 + 48, y0 + h * 0.62)], fill=(230, 120, 20))
    elif key == "tennis":
        draw.rectangle(box, fill=(120, 170, 90))
        draw.rectangle([x0 + 12, y0 + 10, x1 - 12, y1 - 10], fill=(70, 120, 200),
                       outline=(255, 255, 255), width=2)
        draw.line([cx, y0 + 10, cx, y1 - 10], fill=(255, 255, 255), width=2)
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(220, 230, 60),
                     outline=INK)
        draw.arc([cx - 9, cy - 9, cx + 9, cy + 9], 300, 60, fill=INK, width=2)
    elif key == "parade":
        draw.rectangle(box, fill=(170, 205, 235))
        for bx in (x0 + 8, x0 + 52, x0 + 96, x0 + 140):
            draw.rectangle([bx, y1 - 26, bx + 34, y1], fill=(100, 100, 105))
        draw.ellipse([cx - 46, y0 + 8, cx - 6, y0 + 34], fill=(230, 90, 90))
        draw.ellipse([cx + 4, y0 + 14, cx + 40, y0 + 38], fill=(90, 140, 230))
        draw.ellipse([cx - 26, y0 + 30, cx + 10, y0 + 52], fill=(240, 200, 60))
    elif key == "births":
        draw.rectangle(box, fill=(240, 225, 210))
        draw.line([x0 + 14, y1 - 16, x1 - 10, y1 - 16], fill=INK, width=2)
        draw.line([x0 + 14, y1 - 16, x0 + 14, y0 + 12], fill=INK, width=2)
        pts = [(x0 + 22, y1 - 26), (x0 + 52, y1 - 30), (x0 + 82, y1 - 28),
               (x0 + 112, y1 - 34), (x0 + 142, y1 - 46), (x0 + 172, y1 - 58)]
        draw.line(pts, fill=GREEN, width=4)
        for px, py in pts:
            draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=GREEN)
        draw.ellipse([x1 - 34, y0 + 8, x1 - 12, y0 + 30], fill=(250, 200, 200),
                     outline=RED)
    elif key == "ballot":
        draw.rectangle(box, fill=(225, 225, 215))
        draw.rectangle([cx - 36, cy - 6, cx + 36, cy + 28], fill=(240, 240, 240),
                       outline=INK, width=2)
        draw.rectangle([cx - 36, cy - 6, cx + 36, cy + 4], fill=INK)
        draw.rectangle([cx - 20, cy - 26, cx + 20, cy - 8], fill=(255, 255, 255),
                       outline=INK, width=2)
        draw.line([cx - 14, cy - 14, cx - 4, cy - 4], fill=GREEN, width=3)
        draw.line([cx - 4, cy - 4, cx + 16, cy - 24], fill=GREEN, width=3)
    elif key == "cloud":
        draw.rectangle(box, fill=(200, 210, 225))
        for i in range(3):
            bx = x0 + 16 + i * 56
            draw.rectangle([bx, y0 + 14, bx + 44, y1 - 12], fill=(60, 70, 90))
            for ry in range(y0 + 20, y1 - 16, 10):
                draw.rectangle([bx + 5, ry, bx + 39, ry + 5], fill=(120, 200, 120))
        draw.polygon([(cx, y0 + 6), (cx + 16, y0 + 30), (cx - 16, y0 + 30)],
                     fill=(230, 180, 20), outline=INK)
        draw.text((cx - 3, y0 + 16), "!", font=SANSB(13), fill=INK)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- top bar
    d.text((14, 6), "ONE DAY  ·  ONE IMAGE  ·  THE WORLD, SUMMED UP",
           font=SANSB(11), fill=GREY)
    d.text((W - 14 - d.textlength("MAKE.FUN DAILY EDITION", font=SANSB(11)), 6),
           "MAKE.FUN DAILY EDITION", font=SANSB(11), fill=GREY)
    hline(d, 26)

    # ---- masthead
    title = "THE WORLD IN ONE DAY"
    tf = SERIF(58)
    d.text(((W - d.textlength(title, font=tf)) // 2, 30), title, font=tf, fill=INK)
    date = "SUNDAY  29  NOVEMBER  2026"
    df = SANSB(30)
    d.text(((W - d.textlength(date, font=df)) // 2, 92), date, font=df, fill=RED)
    sub = "38 STORIES  ·  10 REGIONS  ·  13 FIELDS  ·  EVERY ONE DATED SUN 29 NOV 2026"
    sf = SANSB(13)
    d.text(((W - d.textlength(sub, font=sf)) // 2, 126), sub, font=sf, fill=INK)
    hline(d, 146, width=3)

    # ---- UTC timeline
    d.text((14, 150), "THE DAY, HOUR BY HOUR — TIMES AS REPORTED",
           font=SANSB(12), fill=RED)
    tl = [("00:20 TPE", "Taiwan count confirmed"),
          ("05:24 ATH", "Honduras bus crash"),
          ("09:00 CET", "Spain polls open"),
          ("20:00 CET", "Spain polls close"),
          ("LATE CET", "First Spain results")]
    tx = 90
    d.line([(90, 186), (W - 90, 186)], fill=GREY, width=2)
    for t, label in tl:
        d.ellipse([tx - 5, 181, tx + 5, 191], fill=RED)
        d.text((tx - 34, 164), t, font=SANSB(11), fill=INK)
        lf = SANS(10)
        lw = d.textlength(label, font=lf)
        d.text((tx - lw / 2, 196), label, font=lf, fill=INK)
        tx += 190
    hline(d, 214)

    # ---- three lead panels
    leads = [
        ("spain", "EUROPE", "SPAIN VOTES IN SNAP ELECTION",
         "38.7m voters; PP leads final polls, may need Vox for 176. "
         "First far-right role since Franco.", "REPORTED"),
        ("taiwan", "EAST ASIA", "TAIWAN VOTES NUCLEAR BACK",
         "Final count: 7,434,677 YES vs 4,557,768 NO (62%). "
         "KMT takes 11 of 22 local posts.", "CONFIRMED"),
        ("hormuz", "MIDDLE EAST", "TWO TANKERS HIT MINES OFF HORMUZ",
         "IRGC Navy: explosions near Khasab; fires aboard both ships.",
         "CLAIMED"),
    ]
    px, pw, gap = 14, 322, 10
    for key, region, head, sub2, kind in leads:
        x0 = px
        d.rectangle([x0, 220, x0 + pw, 220 + 98], outline=INK, width=1)
        scene(d, key, (x0 + 1, 221, x0 + pw - 1, 220 + 98))
        rf = SANSB(11)
        rw = d.textlength(region, font=rf) + 10
        d.rectangle([x0, 220, x0 + rw, 220 + 18], fill=RED)
        d.text((x0 + 5, 222), region, font=rf, fill=(255, 255, 255))
        y = 322
        for line in wrap(d, head, SANSB(19), pw - 6):
            d.text((x0 + 2, y), line, font=SANSB(19), fill=INK)
            y += 22
        y += 2
        for line in wrap(d, sub2, SANS(12), pw - 6):
            d.text((x0 + 2, y), line, font=SANS(12), fill=INK)
            y += 15
        tag(d, x0 + 2, y + 2, kind, tag_color(kind))
        d.text((x0 + pw - 82, y + 3), "Reuters / CEC" if key == "taiwan" else
               ("RTVE / Yonhap" if key == "spain" else "IRGC / wires"),
               font=SANS(10), fill=GREY)
        px += pw + gap
    hline(d, 414)

    # ---- more of the day: 10 mini panels
    d.text((14, 420), "MORE OF THE DAY", font=SANSB(13), fill=RED)
    more = [
        ("bus", "HONDURAS", "BUS CRASH KILLS 9", "Bus falls into a ravine in Comayagua.", "CONFIRMED"),
        ("clinic", "GAZA", "MSF FUNERALS: 17 STAFF DEAD", "Two watchmen buried; toll of MSF staff rises.", "REPORTED"),
        ("school", "KUNAR", "SCHOOL BLAST KILLS 10", "110 hurt, most of them children.", "CONFIRMED"),
        ("quake", "CALIFORNIA", "M5 QUAKE SHAKES LA", "Shaking felt to LAX and Manhattan Beach.", "CONFIRMED"),
        ("drone", "UKRAINE", "SEA-DRONE SINKING WAS SOLO", "Zelensky: no coordination with Europe.", "REPORTED"),
        ("tennis", "DAVIS CUP", "SPAIN INTO FINAL, 2–0", "Alcaraz beats Fery 6-2, 6-1 in Bologna.", "CONFIRMED"),
        ("parade", "NEW YORK", "MACY'S 100TH PARADE", "Steps off a day late after the storm.", "CONFIRMED"),
        ("births", "JAPAN", "BIRTHS RISE AT LAST", "First rise in 11 years, officials say.", "REPORTED"),
        ("ballot", "VICTORIA", "LABOR ROUTED IN STATE VOTE", "Landslide defeat in Victoria election.", "CONFIRMED"),
        ("cloud", "TECH", "USAF CLOUD PLATFORM HACKED", "Cloud One breached, Reuters reports.", "REPORTED"),
    ]
    mx, mw = 14, 193
    for i, (key, region, head, sub2, kind) in enumerate(more):
        col, row = i % 5, i // 5
        x0 = mx + col * (mw + 8)
        y0 = 438 + row * 132
        d.rectangle([x0, y0, x0 + mw, y0 + 46], outline=INK, width=1)
        scene(d, key, (x0 + 1, y0 + 1, x0 + mw - 1, y0 + 45))
        d.text((x0 + 2, y0 + 50), region, font=SANSB(10), fill=RED)
        y = y0 + 64
        for line in wrap(d, head, SANSB(12), mw - 4):
            d.text((x0 + 2, y), line, font=SANSB(12), fill=INK)
            y += 14
        for line in wrap(d, sub2, SANS(10), mw - 4):
            d.text((x0 + 2, y), line, font=SANS(10), fill=INK)
            y += 12
        tag(d, x0 + 2, y + 1, kind, tag_color(kind))
    hline(d, 708)

    # ---- the rest: 25 more stories, 3 columns
    d.text((14, 714), "THE REST OF THE DAY — 25 MORE STORIES",
           font=SANSB(13), fill=RED)
    rest = [
        ("GERMANY", "Bundestag passes €556bn budget", "CONFIRMED"),
        ("POLAND", "Signs Palantir military-AI deal", "CONFIRMED"),
        ("NORWAY", "Court voids disputed oil licences", "CONFIRMED"),
        ("EU", "No deal on 2028–34 budget", "REPORTED"),
        ("TAIWAN", "KMT 11, DPP 10; Taipei stays KMT", "CONFIRMED"),
        ("TAIWAN", "Urges Beijing to talk", "REPORTED"),
        ("HONG KONG", "Checks after Tuen Mun fire", "REPORTED"),
        ("KARACHI", "Building collapse toll reaches 11", "CONFIRMED"),
        ("INDIA", "Gold crash cuts reserves $4bn", "REPORTED"),
        ("INDIA", "Two crashes kill 17 in a day", "CONFIRMED"),
        ("DELHI", "House fire kills 4; charger blamed", "REPORTED"),
        ("INDONESIA", "Boy rescued from 30m borehole", "CONFIRMED"),
        ("NZ", "Labour 29.88%, National 40 seats", "CONFIRMED"),
        ("AUSTRALIA", "Inglis, Carey put hosts on top", "REPORTED"),
        ("YEMEN", "Coalition hits Houthis overnight", "CLAIMED"),
        ("IRAN", "Starlink 'used in attacks on US'", "CLAIMED"),
        ("KUWAIT", "Drone debris kills 2 Italians", "CONFIRMED"),
        ("ISRAEL", "Netanyahu 'open' to rotation deal", "REPORTED"),
        ("PALESTINE", "Eight states urge Q1 2027 votes", "REPORTED"),
        ("UGANDA", "President raises succession query", "REPORTED"),
        ("KENYA", "293,600 Saudi jobs secured", "CONFIRMED"),
        ("GHANA", "Heritage banknotes unveiled", "CONFIRMED"),
        ("DRC", "Ebola toll over 5,300; law enacted", "REPORTED"),
        ("S. AFRICA", "Polls open; 4 ANC youths killed", "REPORTED"),
        ("PERU", "Defence confirms 8 troops dead", "CONFIRMED"),
    ]
    colw = 326
    for i, (region, head, kind) in enumerate(rest):
        col, row = i // 9, i % 9
        x0 = 14 + col * (colw + 8)
        y = 732 + row * 14
        num = f"{i + 14}."
        d.text((x0, y), num, font=SANSB(9), fill=INK)
        d.text((x0 + 22, y), region + " — ", font=SANSB(9), fill=RED)
        rw = d.textlength(region + " — ", font=SANSB(9))
        d.text((x0 + 22 + rw, y), head, font=SANS(9), fill=INK)
        hw = d.textlength(head, font=SANS(9))
        d.text((x0 + 22 + rw + hw + 4, y), "· " + kind, font=SANSB(9),
               fill=tag_color(kind))
    hline(d, 858)

    # ---- world map strip
    d.text((14, 864), "WHERE IT HAPPENED — 17 PLACES ON THE MAP",
           font=SANSB(12), fill=RED)
    mx0, my0, mx1, my1 = 14, 882, W - 14, 936
    d.rectangle([mx0, my0, mx1, my1], fill=SKY, outline=INK, width=1)
    # rough continents, equirectangular-ish
    def poly(pts, fill=SAND):
        d.polygon([(mx0 + x, my0 + y) for x, y in pts], fill=fill, outline=(150, 130, 90))
    poly([(30, 22), (70, 8), (150, 12), (180, 26), (150, 40), (80, 38), (40, 34)])   # N America
    poly([(210, 30), (250, 22), (280, 34), (260, 44), (225, 42)])                     # S America
    poly([(430, 10), (520, 6), (560, 18), (520, 34), (450, 30)])                     # Europe
    poly([(470, 34), (540, 32), (570, 48), (520, 54), (480, 46)])                    # Africa
    poly([(580, 8), (720, 6), (800, 16), (760, 34), (640, 30), (590, 20)])           # Asia
    poly([(850, 38), (900, 34), (920, 44), (880, 50), (850, 46)])                    # Oceania
    places = [
        (1, "MADRID", 452, 24), (2, "TAIPEI", 782, 26), (3, "KHASAB", 620, 26),
        (4, "COMAYAGUA", 128, 30), (5, "GAZA", 552, 28), (6, "KUNAR", 668, 22),
        (7, "KARACHI", 648, 30), (8, "DELHI", 676, 26), (9, "JAKARTA", 756, 40),
        (10, "TOKYO", 812, 18), (11, "HONG KONG", 770, 32), (12, "MELBOURNE", 896, 46),
        (13, "WELLINGTON", 936, 50), (14, "LOS ANGELES", 66, 26),
        (15, "NEW YORK", 168, 22), (16, "KAMPALA", 520, 42), (17, "NAIROBI", 540, 44),
    ]
    for n, name, px, py in places:
        d.ellipse([mx0 + px - 6, my0 + py - 6, mx0 + px + 6, my0 + py + 6],
                  fill=RED, outline=(255, 255, 255), width=1)
        d.text((mx0 + px - 3, my0 + py - 5), str(n), font=SANSB(8),
               fill=(255, 255, 255))
    legend = "  ".join(f"{n} {name}" for n, name, _, _ in places[:9])
    legend2 = "  ".join(f"{n} {name}" for n, name, _, _ in places[9:])
    d.text((14, 940), legend, font=SANS(9), fill=INK)
    d.text((14, 952), legend2, font=SANS(9), fill=INK)

    # ---- date check box
    d.rectangle([14, 968, W - 14, 1006], outline=RED, width=2)
    d.text((20, 972), "DATE CHECK", font=SANSB(11), fill=RED)
    dc = ("All stories first reported Sun 29 Nov 2026. LEFT OUT: Taiwan's vote was "
          "Sat 28 Nov — only its final count (00:20 Sun, Taipei) is today's news. "
          "Spain: voting under way at press time; no result claimed. Hormuz tanker "
          "strikes CLAIMED by the IRGC Navy, not independently confirmed.")
    y = 986
    for line in wrap(d, dc, SANS(10), W - 40):
        d.text((20, y), line, font=SANS(10), fill=INK)
        y += 12

    # ---- footer
    d.text((14, 1010), "Sources: Reuters · AP · AFP · BBC · CEC Taiwan · USGS · Yonhap — "
           "Hand-drawn; no photographs. · make.fun/news-image-20261129",
           font=SANS(9), fill=GREY)

    img.save(os.path.join(BASE, "entry.png"), optimize=True)
    print("saved", os.path.join(BASE, "entry.png"))


if __name__ == "__main__":
    main()

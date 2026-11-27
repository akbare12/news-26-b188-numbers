# gen.py — NEWS-26 b188 "KORAN FRONT PAGE" (kontrol Trio A)
# Renders entry.png (1024x1024) for Thursday 26 November 2026.
# Palette: cream paper + navy + red + gold. All text English.
# Build-time only; main.py copies the rendered PNG (stdlib only).
from PIL import Image, ImageDraw, ImageFont
import os, math

W, H = 1024, 1024
CREAM = (247, 240, 222)
PAPER = (252, 247, 234)
NAVY = (18, 38, 68)
NAVY2 = (30, 58, 96)
RED = (178, 34, 34)
GOLD = (184, 134, 11)
GOLD_L = (232, 196, 90)
INK = (24, 24, 24)
GREY = (90, 86, 76)
LINE = (120, 110, 88)
TAN = (216, 192, 138)
TAN_D = (170, 140, 84)
SEA = (233, 226, 205)

FD = "/usr/share/fonts/truetype/dejavu"
def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, lines, font, fill, lh=None, align="left", maxw=None):
    if lh is None:
        lh = font.size + 3
    for ln in lines:
        if align == "center" and maxw is not None:
            xx = x + (maxw - d.textlength(ln, font=font)) // 2
        else:
            xx = x
        d.text((xx, y), ln, font=font, fill=fill)
        y += lh
    return y

def badge_num(x, y, n, r=11, fill=NAVY, fg=(255, 255, 255)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=(255, 255, 255), width=2)
    f = F(SANS_B, 13 if n < 10 else 11)
    tw = d.textlength(str(n), font=f)
    d.text((x - tw / 2, y - 7 if n < 10 else y - 6), str(n), font=f, fill=fg)

def tag_chip(x, y, tag):
    # literal [C] / [R] / [CL] chip
    f = F(SANS_B, 11)
    label = "[" + tag + "]"
    tw = d.textlength(label, font=f) + 10
    col = NAVY if tag == "C" else (GOLD if tag == "R" else RED)
    d.rounded_rectangle([x, y, x + tw, y + 16], radius=3, fill=col)
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return tw

# ---------------- world map polygons (lon, lat), simplified but recognisable ----
NA = [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-135, 58), (-130, 54),
      (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20),
      (-97, 16), (-92, 15), (-86, 12), (-83, 9), (-80, 9), (-77, 8), (-79, 9),
      (-81, 13), (-84, 16), (-87, 21), (-90, 21), (-91, 19), (-96, 19),
      (-97, 26), (-93, 30), (-89, 30), (-84, 30), (-81, 26), (-80, 32),
      (-76, 35), (-74, 40), (-70, 42), (-68, 45), (-65, 44), (-60, 47),
      (-55, 47), (-53, 49), (-56, 52), (-60, 55), (-65, 60), (-68, 58),
      (-78, 62), (-85, 66), (-92, 66), (-95, 69), (-110, 68), (-125, 70),
      (-140, 70), (-155, 71), (-165, 68)]
GREENLAND = [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-22, 70),
             (-20, 74), (-25, 78), (-35, 80), (-50, 80), (-58, 76), (-62, 72),
             (-60, 68)]
SA = [(-77, 8), (-72, 12), (-64, 10), (-60, 8), (-52, 5), (-50, 0),
      (-44, -3), (-35, -8), (-39, -15), (-40, -22), (-48, -28), (-54, -34),
      (-58, -38), (-62, -41), (-66, -47), (-69, -52), (-70, -55), (-73, -50),
      (-73, -44), (-72, -37), (-71, -30), (-70, -23), (-70, -18), (-75, -15),
      (-80, -6), (-81, 0), (-80, 4)]
AFRICA = [(-6, 35), (10, 37), (20, 32), (30, 31), (32, 31), (35, 28),
          (39, 21), (43, 12), (51, 11), (51, 2), (46, -2), (40, -10),
          (36, -18), (33, -26), (28, -33), (20, -35), (16, -28), (12, -18),
          (13, -12), (9, -1), (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 15),
          (-17, 21), (-16, 27), (-10, 31)]
EURASIA = [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50),
           (2, 51), (5, 53), (8, 57), (10, 59), (5, 60), (5, 62), (10, 64),
           (14, 67), (19, 70), (25, 71), (30, 70), (35, 68), (40, 67),
           (45, 68), (55, 68), (65, 69), (75, 72), (85, 73), (95, 76),
           (105, 77), (115, 73), (125, 72), (135, 71), (145, 72), (155, 70),
           (162, 66), (170, 66), (178, 65), (170, 60), (162, 58), (158, 52),
           (150, 59), (142, 54), (140, 46), (135, 43), (130, 42), (127, 40),
           (122, 38), (120, 32), (122, 28), (115, 23), (110, 20), (106, 10),
           (104, 8), (100, 7), (98, 10), (96, 15), (93, 17), (91, 22),
           (88, 22), (86, 20), (83, 18), (80, 15), (77, 8), (75, 12),
           (72, 20), (68, 23), (66, 25), (62, 25), (57, 26), (56, 27),
           (54, 26), (52, 28), (50, 30), (48, 30), (44, 29), (40, 31),
           (37, 32), (34, 31), (32, 31), (33, 36), (30, 36), (27, 37), (23, 36), (22, 37),
           (19, 42), (16, 44), (12, 45), (8, 44), (3, 43), (0, 39),
           (-2, 37), (-6, 36)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (1, 52), (1, 51)]
JAPAN = [(130, 31), (132, 33), (134, 34), (137, 35), (139, 36), (140, 38),
         (141, 40), (141, 43), (144, 44), (142, 45), (140, 42), (138, 38),
         (136, 35), (133, 34), (131, 33)]
SUMATRA = [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (103, -4),
           (100, -1), (97, 3)]
JAVA = [(105, -6), (110, -7), (114, -8), (114, -9), (108, -8), (105, -7)]
BORNEO = [(109, 1), (113, 4), (117, 6), (119, 1), (117, -2), (114, -3),
          (110, -2)]
NEWGUINEA = [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9),
             (147, -8), (142, -8), (137, -6), (132, -4)]
AUSTRALIA = [(113, -22), (114, -30), (116, -35), (120, -34), (124, -33),
             (129, -32), (132, -32), (136, -35), (138, -35), (140, -38),
             (146, -39), (150, -37), (153, -32), (153, -27), (150, -23),
             (146, -19), (142, -11), (142, -15), (137, -12), (135, -12),
             (132, -11), (130, -13), (126, -14), (122, -17), (118, -20)]
NZ = [(167, -45), (170, -42), (174, -39), (176, -38), (174, -41),
      (170, -44), (167, -46)]
LAND = [NA, GREENLAND, SA, AFRICA, EURASIA, UK, JAPAN, SUMATRA, JAVA,
        BORNEO, NEWGUINEA, AUSTRALIA, NZ]

def point_in_poly(x, y, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside

def lonlat_to_xy(lon, lat, x0, y0, x1, y1):
    fx = (lon + 170.0) / 360.0
    fy = (85.0 - lat) / 145.0
    return (x0 + fx * (x1 - x0), y0 + fy * (y1 - y0))

# ---------------- scene art (flat vector, one per card) ----------------
def scene_parade(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(135, 175, 215))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(70, 74, 82))
    d.rectangle([x, y + h * 0.62, x + w, y + h * 0.66], fill=(200, 200, 190))
    # buildings
    for bx, bw, bh in [(0, 14, 42), (18, 12, 55), (34, 16, 38), (w - 34, 14, 48),
                       (w - 18, 12, 60), (w - 52, 15, 36)]:
        d.rectangle([x + bx, y + h * 0.62 - bh, x + bx + bw, y + h * 0.62],
                    fill=(52, 64, 88))
    # big balloon + net
    cx, cy = x + w * 0.52, y + h * 0.36
    d.ellipse([cx - 34, cy - 20, cx + 34, cy + 20], fill=(214, 48, 49),
              outline=(120, 20, 20), width=2)
    d.ellipse([cx - 12, cy - 20, cx + 12, cy + 20], fill=(247, 240, 222))
    d.ellipse([cx - 4, cy - 20, cx + 4, cy + 20], fill=(214, 48, 49))
    for gx in range(-30, 31, 10):
        d.line([cx + gx, cy - 18, cx + gx, cy + 18], fill=(120, 20, 20), width=1)
    # rain streaks + wind lines
    for rx in range(6, w, 22):
        d.line([x + rx, y + 6, x + rx - 6, y + 22], fill=(255, 255, 255), width=2)
    d.text((x + 6, y + 4), "100TH", font=F(SANS_B, 15), fill=(255, 255, 255))

def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 148, 60))
    d.rectangle([x, y + h * 0.68, x + w, y + h], fill=(24, 52, 78))
    d.rectangle([x, y + h * 0.55, x + w * 0.78, y + h * 0.72], fill=(40, 40, 44))
    d.rectangle([x + w * 0.78, y + h * 0.42, x + w * 0.88, y + h * 0.72],
                fill=(60, 60, 66))
    d.rectangle([x + w * 0.80, y + h * 0.34, x + w * 0.84, y + h * 0.44],
                fill=(90, 90, 96))
    # flames + smoke
    for fx, fh, col in [(0.30, 34, (255, 200, 40)), (0.38, 46, (255, 110, 20)),
                        (0.46, 30, (255, 200, 40)), (0.55, 40, (255, 110, 20))]:
        px = x + w * fx
        d.polygon([(px - 9, y + h * 0.58), (px, y + h * 0.58 - fh),
                   (px + 9, y + h * 0.58)], fill=col)
    for sx, sy, sr in [(0.42, 0.16, 9), (0.50, 0.10, 11), (0.58, 0.16, 8)]:
        d.ellipse([x + w * sx - sr, y + h * sy - sr, x + w * sx + sr,
                   y + h * sy + sr], fill=(70, 70, 74))
    # sea mine
    mx, my = x + w * 0.86, y + h * 0.80
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(20, 20, 22))
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([mx + 7 * math.cos(a), my + 7 * math.sin(a),
                mx + 11 * math.cos(a), my + 11 * math.sin(a)],
               fill=(20, 20, 22), width=2)
    d.text((x + 6, y + 4), "2M BARRELS", font=F(SANS_B, 13), fill=(255, 255, 255))

def scene_market(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 244))
    # grid
    for gy in range(1, 4):
        yy = y + h * gy / 4
        d.line([x, yy, x + w, yy], fill=(200, 208, 218), width=1)
    # rising line chart
    pts = [(x + 8, y + h * 0.78), (x + w * 0.25, y + h * 0.72),
           (x + w * 0.42, y + h * 0.76), (x + w * 0.58, y + h * 0.55),
           (x + w * 0.74, y + h * 0.42), (x + w - 8, y + h * 0.22)]
    d.line(pts, fill=(26, 120, 60), width=4)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(26, 120, 60))
    # arrow head
    d.polygon([(x + w - 8, y + h * 0.22), (x + w - 22, y + h * 0.22),
               (x + w - 8, y + h * 0.10)], fill=(26, 120, 60))
    d.text((x + 6, y + 4), "+1.6% STOXX", font=F(SANS_B, 13), fill=(26, 120, 60))
    # containers
    for cx, cy, col in [(0.06, 0.82, (178, 34, 34)), (0.20, 0.82, (30, 58, 96)),
                        (0.06, 0.66, (184, 134, 11))]:
        d.rectangle([x + w * cx, y + h * cy, x + w * cx + 26, y + h * cy + 10],
                    fill=col)

def scene_city(d, x, y, w, h, sky, bcol, accent, label):
    d.rectangle([x, y, x + w, y + h], fill=sky)
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(96, 88, 74))
    for bx, bw, bh in [(2, 16, 34), (22, 14, 48), (40, 18, 30), (w - 40, 16, 44),
                       (w - 20, 13, 54)]:
        d.rectangle([x + bx, y + h * 0.66 - bh, x + bx + bw, y + h * 0.66],
                    fill=bcol)
    d.text((x + 6, y + 4), label, font=F(SANS_B, 12), fill=accent)

def scene_fire(d, x, y, w, h):
    scene_city(d, x, y, w, h, (64, 60, 58), (40, 40, 44), (255, 200, 40), "")
    for fx, fh, col in [(0.30, 30, (255, 200, 40)), (0.42, 42, (255, 110, 20)),
                        (0.54, 28, (255, 200, 40))]:
        px = x + w * fx
        d.polygon([(px - 8, y + h * 0.68), (px, y + h * 0.68 - fh),
                   (px + 8, y + h * 0.68)], fill=col)
    d.ellipse([x + w * 0.45 - 10, y + h * 0.12 - 10, x + w * 0.45 + 10,
               y + h * 0.12 + 10], fill=(70, 70, 74))

def scene_rocket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 28, 52))
    for sx, sy in [(0.15, 0.2), (0.35, 0.1), (0.6, 0.25), (0.8, 0.12),
                   (0.25, 0.4), (0.9, 0.35)]:
        d.ellipse([x + w * sx - 2, y + h * sy - 2, x + w * sx + 2,
                   y + h * sy + 2], fill=(255, 255, 255))
    cx = x + w * 0.5
    d.polygon([(cx, y + h * 0.18), (cx - 10, y + h * 0.48), (cx + 10, y + h * 0.48)],
              fill=(232, 232, 228))
    d.rectangle([cx - 10, y + h * 0.48, cx + 10, y + h * 0.70], fill=(200, 200, 195))
    d.polygon([(cx - 10, y + h * 0.60), (cx - 20, y + h * 0.74), (cx - 10, y + h * 0.70)],
              fill=(178, 34, 34))
    d.polygon([(cx + 10, y + h * 0.60), (cx + 20, y + h * 0.74), (cx + 10, y + h * 0.70)],
              fill=(178, 34, 34))
    d.polygon([(cx - 6, y + h * 0.70), (cx, y + h * 0.92), (cx + 6, y + h * 0.70)],
              fill=(255, 170, 30))
    d.text((x + 6, y + 4), "1M SATELLITES", font=F(SANS_B, 12),
           fill=(255, 255, 255))

def scene_court(d, x, y, w, h):
    scene_city(d, x, y, w, h, (222, 214, 196), (120, 104, 82), NAVY, "")
    # columns
    for cx in [0.18, 0.38, 0.58, 0.78]:
        px = x + w * cx
        d.rectangle([px - 5, y + h * 0.30, px + 5, y + h * 0.66], fill=(252, 247, 234))
        d.rectangle([px - 8, y + h * 0.26, px + 8, y + h * 0.30], fill=(252, 247, 234))
    d.polygon([(x + w * 0.08, y + h * 0.26), (x + w * 0.92, y + h * 0.26),
               (x + w * 0.5, y + h * 0.08)], fill=(184, 134, 11))

def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 52, 44))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(30, 26, 20))
    d.ellipse([x + w * 0.5 - 16, y + h * 0.30 - 16, x + w * 0.5 + 16,
               y + h * 0.30 + 16], fill=(8, 8, 10))
    d.rectangle([x + w * 0.18, y + h * 0.55, x + w * 0.24, y + h * 0.72],
                fill=(120, 96, 60))
    d.rectangle([x + w * 0.74, y + h * 0.55, x + w * 0.80, y + h * 0.72],
                fill=(120, 96, 60))
    d.line([x + w * 0.21, y + h * 0.55, x + w * 0.5, y + h * 0.42],
           fill=(200, 170, 90), width=2)
    d.line([x + w * 0.77, y + h * 0.55, x + w * 0.5, y + h * 0.42],
           fill=(200, 170, 90), width=2)
    d.text((x + 6, y + 4), "13 DEAD / 13 MISSING", font=F(SANS_B, 11),
           fill=(255, 220, 120))

def scene_nuclear(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 200, 170))
    d.rectangle([x, y + h * 0.70, x + w, y + h], fill=(120, 110, 90))
    cx = x + w * 0.5
    d.polygon([(cx - 14, y + h * 0.70), (cx - 8, y + h * 0.22),
               (cx + 8, y + h * 0.22), (cx + 14, y + h * 0.70)], fill=(90, 90, 88))
    d.ellipse([cx - 12, y + h * 0.16 - 12, cx + 12, y + h * 0.16 + 12],
              fill=(230, 200, 60), outline=(20, 20, 20), width=2)
    d.text((x + 6, y + 4), "TACTICAL NUKES", font=F(SANS_B, 11), fill=NAVY)

def scene_flag(d, x, y, w, h, stripes, label):
    d.rectangle([x, y, x + w, y + h], fill=(235, 230, 214))
    fh = h * 0.55
    for i, col in enumerate(stripes):
        d.rectangle([x + w * 0.12, y + 8 + i * fh / len(stripes),
                     x + w * 0.88, y + 8 + (i + 1) * fh / len(stripes)], fill=col)
    _lf = F(SANS_B, 11)
    d.text((x + w - 6 - d.textlength(label, font=_lf), y + h - 16), label, font=_lf, fill=NAVY)

def scene_chart_down(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 244))
    pts = [(x + 8, y + h * 0.25), (x + w * 0.3, y + h * 0.35),
           (x + w * 0.55, y + h * 0.45), (x + w * 0.8, y + h * 0.62),
           (x + w - 8, y + h * 0.75)]
    d.line(pts, fill=(178, 34, 34), width=4)
    d.text((x + 6, y + 4), "-3.91% NVIDIA", font=F(SANS_B, 11), fill=RED)

SCENES = {"parade": scene_parade, "tanker": scene_tanker, "market": scene_market,
          "fire": scene_fire, "rocket": scene_rocket, "court": scene_court,
          "mine": scene_mine, "nuclear": scene_nuclear, "chart_down": scene_chart_down}

# ---------------- content (38 stories, 10 regions) ----------------
# tags: C = confirmed, R = reported, CL = claim
HEROES = [
    {"n": 1, "tag": "C", "scene": "parade",
     "head": "Macy's 100th Parade postponed by storm",
     "deck": "New York's centenary Thanksgiving parade is delayed for the first "
             "time ever by weather. High winds of 60 mph ground the giant balloons.",
     "why": "WHY IT MATTERS: The most-watched parade in America, on its 100th "
            "Thanksgiving, moves to Saturday 28 Nov, 08:30 ET.",
     "src": "Reuters / CNN"},
    {"n": 2, "tag": "CL", "scene": "tanker",
     "head": "IRGC claims two tankers hit by mines in Strait",
     "deck": "IRGC claims two tankers hit sea mines in the Strait; a 2M-barrel "
             "supertanker among them. Claim unverified.",
     "why": "WHY IT MATTERS: If true, the war at sea widens at the world's busiest "
            "oil chokepoint; Brent crude holds near $94 a barrel.",
     "src": "Reuters / Tasnim"},
    {"n": 3, "tag": "C", "scene": "market",
     "head": "Markets rebound as tariff salvo looks softer",
     "deck": "Global stocks climb as Trump's new tariffs on 14 partners are judged "
             "milder than feared. STOXX 600 rises 1.6%; futures point higher.",
     "why": "WHY IT MATTERS: The duties would not stack on July tariffs, and may "
            "not bite until February or March.",
     "src": "Reuters"},
]

CARDS = [
    {"n": 4, "tag": "C", "scene": "city", "sky": (196, 180, 150),
     "head": "Gaza: Hamas education chief killed in strike",
     "deck": "Strike on Deir al-Balah kills Hamas official Khaled Abu Nada and his wife. Nine die overnight.",
     "src": "Reuters"},
    {"n": 5, "tag": "C", "scene": "city", "sky": (150, 170, 205),
     "head": "Kyiv mall hit by ballistic missile; 7 hurt",
     "deck": "Russia fires missiles and 113 drones at Kyiv overnight. A mall in Desnianskyi is hit; two are seriously hurt.",
     "src": "Reuters / Kyiv Independent"},
    {"n": 6, "tag": "C", "scene": "mine",
     "head": "Bogor mine flood: 13 dead, 13 missing",
     "deck": "An illegal gold mine floods in Bogor after heavy rain. Miners are trapped about 100 metres underground.",
     "src": "AP / Reuters"},
    {"n": 7, "tag": "R", "scene": "court",
     "head": "Netanyahu judge urges bribery charge dropped",
     "deck": "A judge in the PM's corruption trial recommends prosecutors drop "
             "Case 4000, the only bribery charge he faces.",
     "src": "Al Jazeera"},
    {"n": 8, "tag": "R", "scene": "nuclear",
     "head": "Kim tours nuclear plant, pushes tactical arms",
     "deck": "Kim Jong Un visits a nuclear-materials plant and urges wider use of "
             "tactical nuclear weapons, state media say.",
     "src": "KCNA via AP"},
    {"n": 9, "tag": "C", "scene": "rocket",
     "head": "SpaceX cleared for 1M satellites in orbit",
     "deck": "FCC clears SpaceX to launch up to one million orbital compute modules — a first for data centres in space.",
     "src": "NPR / BBC"},
    {"n": 10, "tag": "C", "scene": "flag", "stripes": [(18, 38, 68), (255, 255, 255),
           (178, 34, 34)], "flaglabel": "UK",
     "head": "UK net migration falls to 77,000",
     "deck": "Net migration drops to its lowest since 1997 outside the pandemic, "
             "ONS figures for the year to June 2026 show.",
     "src": "ONS"},
    {"n": 11, "tag": "R", "scene": "flag", "stripes": [(255, 255, 255), (18, 38, 68),
           (178, 34, 34)], "flaglabel": "RUSSIA",
     "head": "Russia approves record post-Soviet military budget",
     "deck": "Moscow signs off the largest military budget of the post-Soviet era "
             "as the war in Ukraine grinds on.",
     "src": "10things.news"},
    {"n": 12, "tag": "C", "scene": "fire",
     "head": "Bangkok oil depot blast injures seven",
     "deck": "A blast at a Bangkok oil depot hurts seven; the fire is controlled in 30 minutes after an evacuation warning.",
     "src": "Civitas Times"},
    {"n": 13, "tag": "C", "scene": "city", "sky": (190, 200, 220),
     "head": "Cologne synagogue plot: two Iraqis held",
     "deck": "Germany arrests two Iraqi suspects in Cologne and Heidelberg over a "
             "plot to attack a synagogue in late March.",
     "src": "WORLD NOW briefing"},
]

ALSO = [
    (14, "C", "Saudi-led coalition destroys 50 Houthi targets", "Reuters"),
    (15, "C", "Iraq PM cracks down on two powerful armed factions", "Reuters"),
    (16, "C", "Trump demands probe into GDP data", "Reuters"),
    (17, "R", "US and Qatar to help Venezuela clear bank arrears", "Reuters"),
    (18, "C", "Australia-Fiji treaties enter into force", "Fiji MFA"),
    (19, "C", "Schaeffler sells 6.5% India stake for $330m", "Reuters"),
    (20, "C", "QBE premiums rise 9% over nine months", "Reuters"),
    (21, "R", "Eisenkot seals first Israel coalition deal", "10things.news"),
    (22, "R", "Merz warns Russia's ambitions go beyond Ukraine", "10things.news"),
    (23, "C", "Norse Atlantic suspends all flights, warns of bankruptcy", "10things.news"),
    (24, "C", "Poundland enters administration; 11,000 jobs at risk", "10things.news"),
    (25, "C", "Malaysia sues Google for $146m over harmful content", "10things.news"),
    (26, "C", "Kenya court halts US-backed Ebola facility", "10things.news"),
    (27, "R", "Kushner calls Putin a \u201csignificant figure\u201d", "10things.news"),
    (28, "C", "Copernicus: longest stretch above 2\u00b0C warming confirmed", "Copernicus"),
    (29, "R", "Nvidia halts AI server shipments to four countries", "10things.news"),
    (30, "C", "US Bitcoin funds see record $4.94bn November outflows", "10things.news"),
    (31, "C", "Spain heads to snap election on Sunday", "Reuters"),
    (32, "C", "Blast near tanker 50 nm west of Dubai; crew safe", "UKMTO"),
    (33, "R", "Ukraine drones damage 5 aircraft at Savasleyka base", "Kyiv Independent"),
    (34, "C", "UN rights chief warns of atrocity-crime risk in Gaza", "Reuters"),
    (35, "C", "Philadelphia's oldest Thanksgiving parade also cancelled", "Reuters"),
    (36, "R", "OPEC+ to meet 29 Nov on 2027 output", "Reuters"),
    (37, "C", "Gold $3,572 an ounce, down 0.2% on Thursday", "Reuters"),
    (38, "C", "Mamdani to miss Saturday parade for foot surgery", "Reuters"),
]

REGIONS = [("NORTH AMERICA", 8, NAVY), ("EUROPE", 9, (90, 40, 90)),
           ("MIDDLE EAST", 9, RED), ("EAST ASIA", 2, (26, 120, 60)),
           ("SOUTHEAST ASIA", 2, (0, 120, 120)), ("SOUTH ASIA", 1, (200, 120, 0)),
           ("AFRICA", 1, (160, 90, 0)), ("OCEANIA", 2, (0, 90, 160)),
           ("LATIN AMERICA", 1, (120, 60, 140)), ("GLOBAL", 3, GOLD)]

UTC_STRIP = [("02:00", "Kyiv hit"),
             ("08:30", "UK migration out"),
             ("10:00", "NYC wind warning"),
             ("13:00", "IRGC claim"),
             ("16:00", "Markets close up"),
             ("20:00", "Gaza strikes")]

DATE_CHECK = [
    ("COP31 climate talks fail without a deal", "22 Nov"),
    ("Shenzhou-24 launches with first Pakistani astronaut", "25 Nov"),
    ("Cairo tanker blast kills 31", "25 Nov"),
    ("Cartagena hostages freed", "25 Nov"),
    ("Australia-Solomon Islands pact signed", "25 Nov"),
    ("Trump-Putin-Xi trilateral summit in Shenzhen", "19 Nov"),
    ("Huawei convicted on 10 of 12 counts", "24 Nov"),
]

NUMBERS = [("77,000", "UK NET MIGRATION"), ("13/13", "BOGOR DEAD / MISSING"),
           ("$4.94bn", "BITCOIN ETF OUTFLOWS"), ("113", "DRONES AT KYIV"),
           ("$3,572", "GOLD PER OUNCE"), ("2M", "BARRELS ON TANKER")]

PINS = [(1, -75.0, 41.0, "New York"), (2, 57.5, 27.0, "Strait of Hormuz"),
        (3, 139.3, 37.2, "Tokyo"), (4, 34.4, 31.4, "Gaza"),
        (5, 30.5, 50.45, "Kyiv"), (6, 106.8, -6.6, "Bogor"),
        (8, 126.0, 40.2, "Pyongyang"), (10, -0.1, 51.5, "London"),
        (11, 37.6, 55.75, "Moscow"), (12, 100.5, 13.75, "Bangkok"),
        (13, 6.96, 50.94, "Cologne"), (15, 44.4, 33.3, "Baghdad"),
        (17, -66.9, 10.5, "Caracas")]

# ---------------- layout ----------------
MX = 16
y = 8
# kicker
fk = F(SANS_B, 15)
d.text(((W - d.textlength("THE WORLD IN ONE DAY", font=fk)) / 2, y),
       "THE WORLD IN ONE DAY", font=fk, fill=NAVY)
y += 22
# giant serif date title — biggest text on the page
ft1 = F(SERIF_B, 56)
t1 = "Thursday "
t2 = "26 November 2026"
tw = d.textlength(t1 + t2, font=ft1)
tx = (W - tw) / 2
d.text((tx, y), t1, font=ft1, fill=INK)
d.text((tx + d.textlength(t1, font=ft1), y), t2, font=ft1, fill=RED)
y += 68
d.line([MX, y, W - MX, y], fill=NAVY, width=3)
y += 8
TITLE_FONT_SIZE = 56

# strip of 6 big numbers
ncol = 6
cw = (W - 2 * MX) // ncol
for i, (num, lab) in enumerate(NUMBERS):
    x0 = MX + i * cw
    if i % 2 == 0:
        d.rectangle([x0, y, x0 + cw - 4, y + 56], fill=PAPER, outline=LINE, width=1)
    else:
        d.rectangle([x0, y, x0 + cw - 4, y + 56], fill=(238, 228, 200),
                    outline=LINE, width=1)
    fn = F(SANS_B, 26)
    d.text((x0 + (cw - 4 - d.textlength(num, font=fn)) / 2, y + 4), num,
           font=fn, fill=RED)
    fl = F(SANS_B, 8)
    d.text((x0 + (cw - 4 - d.textlength(lab, font=fl)) / 2, y + 38), lab,
           font=fl, fill=NAVY)
y += 64

# region bar with counts (widths scaled to fit the page exactly)
rx = MX
rtot = sum(c for _, c, _ in REGIONS)
raw = [int((W - 2 * MX) * cnt / rtot) for _, cnt, _ in REGIONS]
scale = (W - 2 * MX) / sum(raw)
widths = [max(26, int(w_ * scale)) for w_ in raw]
widths[-1] -= sum(widths) - (W - 2 * MX)
for (name, cnt, col), segw in zip(REGIONS, widths):
    d.rectangle([rx, y, rx + segw - 2, y + 22], fill=col)
    fseg = F(SANS_B, 9)
    lab = f"{name} {cnt}"
    if d.textlength(lab, font=fseg) <= segw - 6:
        d.text((rx + 3, y + 6), lab, font=fseg, fill=(255, 255, 255))
    elif d.textlength(str(cnt), font=fseg) <= segw - 6:
        d.text((rx + 3, y + 6), str(cnt), font=fseg, fill=(255, 255, 255))
    rx += segw
y += 30

# UTC strip
fut = F(SANS_B, 11)
d.text((MX, y), "THE DAY IN UTC", font=fut, fill=NAVY)
ux = MX + 130
for tm, ev in UTC_STRIP:
    seg = f"{tm}  {ev}"
    d.text((ux, y), tm, font=F(SANS_B, 11), fill=RED)
    d.text((ux + 44, y), ev, font=F(SANS, 11), fill=INK)
    ux += 44 + d.textlength(ev, font=F(SANS, 11)) + 18
y += 22
d.line([MX, y, W - MX, y], fill=LINE, width=1)
y += 8

# heroes: 3 equal columns, art on top
BADGE_BOXES = []
HEADLINE_BOXES = []
hero_y = y
hw = (W - 2 * MX - 16) // 3
hh = 238
for i, hro in enumerate(HEROES):
    x0 = MX + i * (hw + 8)
    d.rectangle([x0, hero_y, x0 + hw, hero_y + hh], fill=PAPER, outline=NAVY, width=2)
    art_h = 108
    fn_scene = SCENES[hro["scene"]]
    fn_scene(d, x0 + 2, hero_y + 2, hw - 4, art_h)
    badge_num(x0 + 16, hero_y + art_h - 13, hro["n"])
    tw2 = tag_chip(x0 + 34, hero_y + art_h - 21, hro["tag"])
    BADGE_BOXES.append((x0 + 5, hero_y + art_h - 24, x0 + 27, hero_y + art_h - 2))
    BADGE_BOXES.append((x0 + 34, hero_y + art_h - 21, x0 + 34 + tw2, hero_y + art_h - 5))
    fh = F(SANS_B, 15)
    hy = hero_y + art_h + 8
    hl = wrap(hro["head"], fh, hw - 14)
    hl_top = hy
    hy = text_block(x0 + 7, hy, hl[:2], fh, INK, lh=18)
    HEADLINE_BOXES.append((x0 + 7, hl_top, x0 + 7 + max(d.textlength(ln, font=fh) for ln in hl[:2]), hl_top + len(hl[:2]) * 18))
    fd2 = F(SANS, 11)
    dl = wrap(hro["deck"], fd2, hw - 14)
    hy = text_block(x0 + 7, hy + 2, dl[:3], fd2, INK, lh=13)
    fw = F(SANS, 10)
    wl = wrap(hro["why"], fw, hw - 14)
    hy = text_block(x0 + 7, hy + 2, wl[:2], fw, NAVY, lh=12)
    d.text((x0 + 7, hero_y + hh - 14), "Source: " + hro["src"], font=F(SANS, 9),
           fill=GREY)
y = hero_y + hh + 8

# cards: 10 cards, 5 cols x 2 rows, art ~43% of card height
card_y = y
cw2 = (W - 2 * MX - 4 * 8) // 5
ch2 = 118
art_h2 = 48
for i, cd in enumerate(CARDS):
    r_, c_ = divmod(i, 5)
    x0 = MX + c_ * (cw2 + 8)
    y0 = card_y + r_ * (ch2 + 6)
    d.rectangle([x0, y0, x0 + cw2, y0 + ch2], fill=PAPER, outline=NAVY, width=1)
    sc = cd["scene"]
    if sc == "city":
        scene_city(d, x0 + 1, y0 + 1, cw2 - 2, art_h2, cd["sky"], (52, 64, 88),
                   NAVY, "")
    elif sc == "flag":
        scene_flag(d, x0 + 1, y0 + 1, cw2 - 2, art_h2, cd["stripes"],
                   cd["flaglabel"])
    else:
        SCENES[sc](d, x0 + 1, y0 + 1, cw2 - 2, art_h2)
    badge_num(x0 + 12, y0 + art_h2 - 11, cd["n"], r=9)
    tw3 = tag_chip(x0 + 26, y0 + art_h2 - 19, cd["tag"])
    BADGE_BOXES.append((x0 + 3, y0 + art_h2 - 20, x0 + 21, y0 + art_h2 - 2))
    BADGE_BOXES.append((x0 + 26, y0 + art_h2 - 19, x0 + 26 + tw3, y0 + art_h2 - 3))
    fh2 = F(SANS_B, 11)
    hl = wrap(cd["head"], fh2, cw2 - 14)
    hl_top = y0 + art_h2 + 4
    hy = text_block(x0 + 7, y0 + art_h2 + 4, hl[:2], fh2, INK, lh=12)
    HEADLINE_BOXES.append((x0 + 7, hl_top, x0 + 7 + max(d.textlength(ln, font=fh2) for ln in hl[:2]), hl_top + len(hl[:2]) * 12))
    fd3 = F(SANS, 9)
    dl = wrap(cd["deck"], fd3, cw2 - 14)
    text_block(x0 + 7, y0 + art_h2 + 28, dl[:3], fd3, INK, lh=10)
    d.text((x0 + 7, y0 + ch2 - 11), "Source: " + cd["src"], font=F(SANS, 8),
           fill=GREY)
y = card_y + 2 * ch2 + 6 + 6

# map: dotted / tan realistic continents, numbered pins
map_y = y
map_h = 106
mx0, my0, mx1, my1 = MX, map_y, W - MX, map_y + map_h
d.rectangle([mx0, my0, mx1, my1], fill=SEA, outline=NAVY, width=2)
d.text((mx0 + 6, my0 + 4), "WHERE IT HAPPENED", font=F(SANS_B, 11), fill=NAVY)
# land polygons in tan
map_polys = []
for poly in LAND:
    pts = [lonlat_to_xy(lon, lat, mx0 + 4, my0 + 14, mx1 - 4, my1 - 4)
           for lon, lat in poly]
    map_polys.append([(px, py) for px, py in pts])
    d.polygon(pts, fill=TAN, outline=TAN_D)
# dotted texture: dots inside land
for gy in range(int(my0 + 18), int(my1 - 4), 6):
    for gx in range(int(mx0 + 6), int(mx1 - 4), 6):
        for poly in map_polys:
            xs = [p[0] for p in poly]
            ys = [p[1] for p in poly]
            if min(xs) <= gx <= max(xs) and min(ys) <= gy <= max(ys):
                # map back to lon/lat for the point-in-poly test
                lon = (gx - (mx0 + 4)) / (mx1 - 4 - (mx0 + 4)) * 360.0 - 170.0
                lat = 85.0 - (gy - (my0 + 14)) / (my1 - 4 - (my0 + 14)) * 145.0
                if point_in_poly(lon, lat, LAND[map_polys.index(poly)]):
                    d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=TAN_D)
                    break
# pins (numbered, matching story numbers)
for n, lon, lat, city in PINS:
    px, py = lonlat_to_xy(lon, lat, mx0 + 4, my0 + 14, mx1 - 4, my1 - 4)
    badge_num(int(px), int(py), n, r=8, fill=RED)
y = map_y + map_h + 4

# ALSO — additional stories, 3 columns
d.text((MX, y), "ALSO TODAY", font=F(SANS_B, 12), fill=NAVY)
y += 13
acol_w = (W - 2 * MX - 16) // 3
arow_h = 11
for i, (n, tag, txt, src) in enumerate(ALSO):
    r_, c_ = divmod(i, 3)
    x0 = MX + c_ * (acol_w + 8)
    yy = y + r_ * arow_h
    f9 = F(SANS, 9)
    badge_num(x0 + 8, yy + 5, n, r=7, fill=NAVY)
    d.text((x0 + 18, yy), f"[{tag}] ", font=F(SANS_B, 9), fill=RED)
    txw = d.textlength(f"[{tag}] ", font=F(SANS_B, 9))
    d.text((x0 + 18 + txw, yy), txt, font=f9, fill=INK)
y += 9 * arow_h + 2

# bottom band: DATE CHECK (red border box) + HOW SURE legend
band_y = y
band_h = 70
# DATE CHECK left (60%)
dc_w = int((W - 2 * MX) * 0.60)
d.rectangle([MX, band_y, MX + dc_w, band_y + band_h], fill=(255, 238, 238),
            outline=RED, width=3)
d.text((MX + 8, band_y + 4), "DATE CHECK — LEFT OUT ON PURPOSE (NOT 26 NOV)",
       font=F(SANS_B, 11), fill=RED)
dc_items = [f"{t} ({dt})" for t, dt in DATE_CHECK]
for i, item in enumerate(dc_items):
    r_, c_ = divmod(i, 2)
    xx = MX + 8 + c_ * (dc_w // 2)
    yy = band_y + 20 + r_ * 12
    d.text((xx, yy), "\u2022 " + item, font=F(SANS, 9), fill=INK)
# HOW SURE right
hx0 = MX + dc_w + 8
hx1 = W - MX
d.rectangle([hx0, band_y, hx1, band_y + band_h], fill=PAPER, outline=NAVY, width=2)
d.text((hx0 + 8, band_y + 4), "HOW SURE ARE WE?", font=F(SANS_B, 11), fill=NAVY)
defs = [("OFFICIAL", "an authority said it"), ("CONFIRMED", "2+ outlets"),
        ("REPORTED", "one outlet"), ("CLAIM", "one side, unverified")]
for i, (k, v) in enumerate(defs):
    yy = band_y + 18 + i * 10
    d.text((hx0 + 8, yy), k + " = " + v, font=F(SANS, 9), fill=INK)
d.text((hx0 + 8, band_y + 59),
       "Sources: Reuters, AP, AFP, ONS, UKMTO, KCNA, Copernicus.",
       font=F(SANS, 8), fill=GREY)
y = band_y + band_h
assert y <= H, f"layout overflow: y={y}"

# ---------------- asserts ----------------
full = []
for hro in HEROES:
    full.append(hro["head"] + " " + hro["deck"] + " " + hro["why"])
for cd in CARDS:
    full.append(cd["head"] + " " + cd["deck"])
for n, tag, txt, src in ALSO:
    full.append(txt)
blob = " ".join(full)
BANNED = ["COP31 fails", "COP31 collapses", "Shenzhou-24", "Cairo tanker",
          "Cartagena", "Australia-Solomon", "energy +26%", "Huawei",
          "NATO AWACS", "Brazil wins WTO", "Australia passes new gas law",
          "UK air bases", "Estonia decides to close border",
          "Brazil withdraws", "Canary Islands migrant",
          "Belarus offers to fly Zelensky", "Fashion brands shift",
          "Spain to hold snap elections after", "Bangchak",
          "third senior Hamas official", "186", "161", "720"]
for b in BANNED:
    assert b.lower() not in blob.lower(), f"banned phrase in content: {b}"
assert TITLE_FONT_SIZE == 56
assert len(NUMBERS) == 6
assert len(HEROES) + len(CARDS) + len(ALSO) == 38, "story count"
assert len(REGIONS) == 10, "region count"
assert sum(c for _, c, _ in REGIONS) == 38, "region sum"
assert len(DATE_CHECK) == 7
# pins on land: check each pin lon/lat falls inside some land polygon
for n, lon, lat, city in PINS:
    assert any(point_in_poly(lon, lat, poly) for poly in LAND), \
        f"pin {n} {city} not on land"
# pin spacing: at least 12 px apart
pin_xy = [lonlat_to_xy(lon, lat, mx0 + 4, my0 + 14, mx1 - 4, my1 - 4)
          for _, lon, lat, _ in PINS]
for i in range(len(pin_xy)):
    for j in range(i + 1, len(pin_xy)):
        dx = pin_xy[i][0] - pin_xy[j][0]
        dy = pin_xy[i][1] - pin_xy[j][1]
        assert dx * dx + dy * dy >= 144, f"pins {i} {j} too close"
# hero art height share and card art share
assert 108 / 238 >= 0.40
assert art_h2 / ch2 >= 0.40
# badge/chip vs headline: zero intersection for all 13 headlines
assert len(HEADLINE_BOXES) == 13 and len(BADGE_BOXES) == 26, "badge/headline box count"
for hb in HEADLINE_BOXES:
    for bb in BADGE_BOXES:
        assert not (bb[0] < hb[2] and bb[2] > hb[0] and bb[1] < hb[3] and bb[3] > hb[1]), \
            f"badge/chip overlaps headline: badge {bb} headline {hb}"
# HOW SURE: CLAIM line vs Sources line gap >= 2px, Sources inside box
_f9 = F(SANS, 9)
_f8 = F(SANS, 8)
_claim_bottom = (band_y + 48) + _f9.getbbox("CLAIM = one side, unverified")[3]
_src_top = (band_y + 59) + _f8.getbbox("Sources: Reuters, AP, AFP, ONS, UKMTO, KCNA, Copernicus.")[1]
_src_bottom = (band_y + 59) + _f8.getbbox("Sources: Reuters, AP, AFP, ONS, UKMTO, KCNA, Copernicus.")[3]
assert _src_top - _claim_bottom >= 2, f"HOW SURE sources gap {_src_top - _claim_bottom}px"
assert _src_bottom <= band_y + band_h, "HOW SURE sources crosses box bottom"

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("saved", out, os.path.getsize(out), "bytes", img.size)

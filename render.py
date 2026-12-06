#!/usr/bin/env python3
"""Build script for news-image-20261205 — renders entry.png locally with Pillow.
The submitted program (main.py) follows the kit starter pattern and copies
entry.png to the output directory; this script is the in-session build tool
that created that image from the story set below. All stories are the real
world news of Saturday 5 December 2026, as reported that day."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2
W = 1024 * S
H = 1024 * S
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

def F(path, size):
    return ImageFont.truetype(path, int(size * S))

NAVY = (20, 36, 62); NAVY2 = (27, 48, 80); INK = (28, 30, 34)
PAPER = (250, 246, 236); CREAM = (247, 241, 227); CARD = (255, 253, 247)
RED = (176, 44, 38); RED_D = (146, 32, 28); GOLD = (216, 164, 65)
GREY = (96, 100, 108); LINE = (206, 198, 178); TEAL = (38, 110, 110)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def xy(box):
    return [box[0]*S, box[1]*S, box[2]*S, box[3]*S]

def rect(box, fill, outline=None, width=1):
    d.rectangle(xy(box), fill=fill, outline=outline, width=int(width*S) if outline else 1)

def rrect(box, r, fill, outline=None, width=1):
    d.rounded_rectangle(xy(box), radius=r*S, fill=fill, outline=outline, width=int(width*S) if outline else 1)

def line(points, fill, width=1):
    d.line([(x*S, y*S) for x, y in points], fill=fill, width=max(1, int(width*S)))

def ellipse(box, fill, outline=None):
    d.ellipse(xy(box), fill=fill, outline=outline)

def poly(points, fill, outline=None):
    d.polygon([(x*S, y*S) for x, y in points], fill=fill, outline=outline)

def text(x, y, s, font, fill=INK, anchor="la", spacing=1):
    d.text((x*S, y*S), s, font=font, fill=fill, anchor=anchor, spacing=spacing*S)

def tw(s, font):
    return d.textlength(s, font=font) / S

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def block(x, y, s, font, maxw, leading, fill=INK, max_lines=None):
    ls = wrap(s, font, maxw)
    if max_lines: ls = ls[:max_lines]
    for i, l in enumerate(ls):
        text(x, y + i*leading, l, font, fill)
    return y + len(ls)*leading

def vgrad(box, top, bot, steps=48):
    x0, y0, x1, y1 = box
    h = y1 - y0
    for i in range(steps):
        t0 = i/steps; t1 = (i+1)/steps
        c = tuple(int(top[k] + (bot[k]-top[k])*(t0+t1)/2) for k in range(3))
        rect((x0, y0+h*t0, x1, y0+h*t1+1), c)

def clip_draw(box):
    """Return (overlay image, draw) for a clipped scene, pasted later."""
    w, h = int((box[2]-box[0])*S), int((box[3]-box[1])*S)
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    return ov, ImageDraw.Draw(ov, "RGBA")

def paste(ov, box):
    img.paste(ov, (int(box[0]*S), int(box[1]*S)), ov)

# ---------------------------------------------------------------- masthead
rect((0, 0, 1024, 96), NAVY)
rect((0, 96, 1024, 99), GOLD)
text(18, 8, "THE WORLD IN ONE DAY  ·  EVERY STORY HAPPENED OR WAS FIRST REPORTED ON SAT 5 DEC 2026  ·  TIMES UTC",
     F(SANS_B, 10.5), (238, 226, 196))
text(16, 24, "Saturday 5 December 2026", F(SERIF_B, 47), (252, 250, 243))
text(18, 78, "Russian strikes kill 12 in Ukraine  ·  Pakistan mine siege ends  ·  Fort Hood gunman executed",
     F(SANS, 12.5), (205, 216, 235))
rrect((848, 14, 1008, 86), 7, NAVY2, outline=GOLD, width=1)
text(928, 21, "34 stories", F(SERIF_B, 21), (255, 255, 255), anchor="ma")
text(928, 48, "6 continents + space", F(SANS_B, 10.5), (238, 226, 196), anchor="ma")
text(928, 63, "12 fields · all dated 5 Dec", F(SANS, 10), (205, 216, 235), anchor="ma")

# ---------------------------------------------------------------- numbers
y = 108
text(14, y, "SATURDAY", F(SANS_B, 10), RED); text(14, y+12, "IN NUMBERS", F(SANS_B, 10), RED)
nums = [("12", "killed by Russian\nstrikes in Ukraine"), ("8", "hostages killed at a\nPakistan mine"),
        ("35", "civilians killed by\ndrones in Sudan"), ("570", "meningitis cases in\nGaza since Oct"),
        ("1961", "last US military\nexecution"), ("123", "Russian drones\nlaunched overnight")]
x = 92
for n, lab in nums:
    text(x, y-3, n, F(SERIF_B, 25), NAVY)
    lx = x + tw(n, F(SERIF_B, 25)) + 7
    for i, ll in enumerate(lab.split("\n")):
        text(lx, y+1+i*11, ll, F(SANS, 9), GREY)
    x = lx + max(tw(l, F(SANS, 9)) for l in lab.split("\n")) + 16
    if n != "123": line([(x-8, y+1), (x-8, y+27)], LINE, 1)

# ---------------------------------------------------------------- timeline
y = 146
rect((0, 140, 1024, 168), (240, 233, 214))
text(14, y, "THE DAY", F(SANS_B, 9.5), RED); text(14, y+11, "IN UTC", F(SANS_B, 9.5), RED)
line([(92, 158), (1006, 158)], (178, 168, 148), 2)
events = [(0.48, "00:29", "Saudis down missile", True), (3.98, "03:59", "Tianwen-2 at asteroid", False),
          (8.0, "08:00", "Gambia polls open", True), (12.5, "12:30", "Chelsea 3–0 Liverpool", False),
          (14.0, "14:00", "Hadjar takes F1 pole", True), (17.0, "17:00", "Gambia polls close", False),
          (19.28, "19:17", "Hasan executed", True)]
for idx_e, (hr, tm, lab, above) in enumerate(events):
    ex = 100 + (hr/24.0) * (1006-100)
    ellipse((ex-3.5, 154.5, ex+3.5, 161.5), RED if above else NAVY)
    anch = "la" if idx_e == 0 else ("ra" if idx_e == len(events)-1 else "ma")
    tx = ex if anch == "ma" else (92 if anch == "la" else 1006)
    if above:
        text(tx, 141, tm + " " + lab, F(SANS_B, 8.5), INK, anchor=anch)
    else:
        text(tx, 163, tm + " " + lab, F(SANS, 8.5), INK, anchor=anch)

# ---------------------------------------------------------------- cards
def chip(x, y, label, color):
    w = tw(label, F(SANS_B, 7.5)) + 10
    rrect((x, y, x+w, y+13), 3, color)
    text(x+w/2, y+2.2, label, F(SANS_B, 7.5), (255, 255, 255), anchor="ma")
    return w

STATUS = {"CONFIRMED": (46, 125, 72), "OFFICIAL": (52, 92, 160), "REPORTED": (196, 122, 32), "CLAIM": (122, 84, 168)}

def card(box, num, banner, scene_fn, kicker, headline, body, why, source, status, lead=False):
    x0, y0, x1, y1 = box
    rrect(box, 5, CARD, outline=LINE, width=1)
    sh = 86 if lead else 62
    scene = (x0+3, y0+3, x1-3, y0+3+sh)
    ov, od = clip_draw(scene); scene_fn(od, scene[2]-scene[0], scene[3]-scene[1])
    paste(ov, scene)
    # number badge + banner
    ellipse((x0+8, y0+8, x0+30, y0+30), RED); text(x0+19, y0+12.5, str(num), F(SANS_B, 12 if lead else 11), (255,255,255), anchor="ma")
    bw = tw(banner, F(SANS_B, 9 if lead else 8)) + 14
    rrect((x1-8-bw, y0+9, x1-8, y0+9+(17 if lead else 15)), 3, RED)
    text(x1-8-bw/2, y0+12, banner, F(SANS_B, 9 if lead else 8), (255,255,255), anchor="ma")
    ty = y0 + 3 + sh + 7
    text(x0+9, ty, kicker.upper(), F(SANS_B, 9 if lead else 8), RED); ty += 13 if lead else 11
    ty = block(x0+9, ty, headline, F(SERIF_B, 19 if lead else 13.5), x1-x0-18, 21 if lead else 15.5)
    ty += 1
    ty = block(x0+9, ty, body, F(SANS, 10.5 if lead else 9), x1-x0-18, 12.5 if lead else 11)
    if why:
        line([(x0+9, ty+1), (x0+9, ty+12)], RED, 2.5)
        ty = block(x0+14, ty, "Why it matters  " + why, F(SANS_I, 9.5 if lead else 8.5), x1-x0-23, 11.5 if lead else 10.5)
    text(x0+9, y1-16, source, F(SANS, 8.5 if lead else 8), GREY)
    col = STATUS[status]; lab = status
    wch = tw(lab, F(SANS_B, 7.5)) + 10
    rrect((x1-9-wch, y1-17, x1-9, y1-4), 3, col); text(x1-9-wch/2, y1-14.8, lab, F(SANS_B, 7.5), (255,255,255), anchor="ma")

# ---------------------------------------------------------------- scenes
class Sc:
    def __init__(self, od, w, h):
        self.o = od; self.w = w; self.h = h
    def r(self, b, f, o=None):
        self.o.rectangle([b[0]*S, b[1]*S, b[2]*S, b[3]*S], fill=f, outline=o)
    def rr(self, b, rad, f):
        self.o.rounded_rectangle([b[0]*S, b[1]*S, b[2]*S, b[3]*S], radius=rad*S, fill=f)
    def e(self, b, f, o=None):
        self.o.ellipse([b[0]*S, b[1]*S, b[2]*S, b[3]*S], fill=f, outline=o)
    def p(self, pts, f):
        self.o.polygon([(x*S, y*S) for x, y in pts], fill=f)
    def l(self, pts, f, wdt=1.5):
        self.o.line([(x*S, y*S) for x, y in pts], fill=f, width=max(1, int(wdt*S)))
    def grad(self, top, bot):
        for i in range(40):
            t = i/40
            c = tuple(int(top[k]+(bot[k]-top[k])*t) for k in range(3)) + (255,)
            self.r((0, self.h*t, self.w, self.h*(t+0.03)+1), c)
    def dots(self, color, step=9, r=1.1, seed=7, region=None):
        rnd = random.Random(seed)
        x0, y0, x1, y1 = region or (0, 0, self.w, self.h)
        yy = y0
        while yy < y1:
            xx = x0 + (rnd.random()*4)
            while xx < x1:
                self.e((xx, yy, xx+r*2, yy+r*2), color)
                xx += step
            yy += step

def sc_ukraine(od, w, h):
    s = Sc(od, w, h); s.grad((24, 34, 66), (86, 74, 74))
    for i, bx in enumerate(range(6, int(w), 34)):  # rooftops
        bh = 18 + (i % 3)*9
        s.r((bx, h-bh-10, bx+26, h-10), (16, 20, 32, 255))
        for wy in range(int(h-bh-4), int(h-14), 9):
            for wx in range(bx+4, bx+22, 8):
                if (wx+wy) % 3: s.r((wx, wy, wx+3.5, wy+4.5), (250, 205, 110, 255))
    s.r((0, h-10, w, h), (30, 30, 36, 255))
    # missile trails + bursts
    for (x0, y0, x1, y1) in [(w*0.62, 2, w*0.44, h*0.52), (w*0.8, 0, w*0.68, h*0.4), (w*0.3, 4, w*0.2, h*0.44)]:
        s.l([(x0, y0), (x1, y1)], (255, 176, 92, 255), 2.2)
        for a in range(8):
            ang = a*math.pi/4
            s.l([(x1, y1), (x1+math.cos(ang)*11, y1+math.sin(ang)*11)], (255, 120, 60, 255), 2)
        s.e((x1-5, y1-5, x1+5, y1+5), (255, 214, 130, 255))
    s.dots((255, 255, 255, 70), 11, 0.7, 3, (0, 0, w, h*0.4))

def sc_mine(od, w, h):
    s = Sc(od, w, h); s.grad((232, 190, 130), (198, 148, 96))
    s.p([(0, h*0.62), (w*0.3, h*0.4), (w*0.55, h*0.62)], (172, 124, 78, 255))
    s.p([(w*0.45, h*0.62), (w*0.75, h*0.34), (w, h*0.62)], (158, 112, 70, 255))
    s.r((0, h*0.62, w, h), (146, 106, 66, 255))
    cx = w*0.5  # headframe
    s.l([(cx-20, h*0.9), (cx, h*0.16), (cx+20, h*0.9)], (52, 44, 36, 255), 3.4)
    s.l([(cx-20, h*0.9), (cx+20, h*0.9)], (52, 44, 36, 255), 3)
    s.l([(cx-13, h*0.55), (cx+13, h*0.55)], (52, 44, 36, 255), 2.4)
    s.e((cx-8, h*0.2, cx+8, h*0.2+16), (52, 44, 36, 255))
    s.l([(cx, h*0.34), (cx, h*0.52)], (52, 44, 36, 255), 2)
    s.r((cx-7, h*0.52, cx+7, h*0.62), (70, 58, 46, 255))
    s.dots((120, 84, 48, 120), 8, 0.9, 5, (0, h*0.64, w, h))

def sc_forthood(od, w, h):
    s = Sc(od, w, h); s.grad((196, 205, 220), (226, 222, 205))
    s.r((0, h*0.66, w, h), (122, 128, 110, 255))
    s.r((w*0.1, h*0.3, w*0.9, h*0.68), (168, 158, 142, 255))  # wall
    s.r((w*0.1, h*0.3, w*0.9, h*0.37), (140, 128, 110, 255))
    for gx in range(int(w*0.14), int(w*0.88), 16):  # fence bars
        s.l([(gx, h*0.12), (gx, h*0.68)], (70, 74, 82, 255), 1.6)
    s.l([(w*0.06, h*0.12), (w*0.94, h*0.12)], (70, 74, 82, 255), 2)
    s.l([(w*0.06, h*0.2), (w*0.94, h*0.2)], (70, 74, 82, 255), 1.4)
    # flag
    s.l([(w*0.82, 2), (w*0.82, h*0.3)], (60, 60, 66, 255), 2.4)
    s.r((w*0.82, 3, w*0.97, h*0.2), (178, 44, 44, 255))
    s.r((w*0.82, 3, w*0.895, h*0.115), (44, 62, 130, 255))
    s.r((w*0.82, h*0.115, w*0.97, h*0.145), (240, 240, 240, 255))

def sc_gaza(od, w, h):
    s = Sc(od, w, h); s.grad((88, 104, 128), (150, 158, 160))
    rnd = random.Random(11)
    for _ in range(90):  # rain
        x = rnd.random()*w; yy = rnd.random()*h*0.7
        s.l([(x, yy), (x-3, yy+8)], (220, 232, 244, 160), 1.1)
    for i, tx in enumerate([w*0.06, w*0.34, w*0.62]):
        s.p([(tx, h*0.78), (tx+w*0.13, h*0.4), (tx+w*0.26, h*0.78)], (226, 220, 204, 255))
        s.p([(tx, h*0.78), (tx+w*0.13, h*0.4), (tx+w*0.13, h*0.78)], (206, 198, 182, 255))
        s.l([(tx+w*0.13, h*0.4), (tx+w*0.13, h*0.78)], (150, 142, 128, 255), 1.2)
    s.r((0, h*0.78, w, h), (84, 108, 122, 255))  # flood water
    for i in range(7):
        yy = h*0.82 + i*3.2
        s.l([(4+i*9, yy), (w*0.4+i*7, yy)], (190, 214, 226, 150), 1.1)

def sc_sudan(od, w, h):
    s = Sc(od, w, h); s.grad((240, 205, 150), (226, 178, 128))
    s.e((w*0.8, 4, w*0.8+20, 24), (252, 226, 150, 255))
    s.r((0, h*0.7, w, h), (188, 148, 100, 255))
    # drone silhouette
    cx, cy = w*0.42, h*0.3
    s.e((cx-7, cy-5, cx+7, cy+5), (44, 42, 46, 255))
    s.l([(cx-26, cy-12), (cx+26, cy+12)], (44, 42, 46, 255), 3.4)
    s.l([(cx-26, cy+12), (cx+26, cy-12)], (44, 42, 46, 255), 3.4)
    for dx in (-26, 26):
        s.e((cx+dx-4, cy-14 if dx < 0 else cy+6, cx+dx+4, cy-6 if dx < 0 else cy+14), (44, 42, 46, 255))
    # village huts
    for hx in (w*0.08, w*0.66, w*0.82):
        s.r((hx, h*0.58, hx+22, h*0.76), (170, 128, 84, 255))
        s.p([(hx-3, h*0.58), (hx+11, h*0.42), (hx+25, h*0.58)], (120, 88, 56, 255))

def sc_saudi(od, w, h):
    s = Sc(od, w, h); s.grad((30, 44, 84), (104, 120, 150))
    s.dots((255, 255, 255, 90), 13, 0.7, 9, (0, 0, w, h*0.6))
    # incoming missile + intercept burst
    s.l([(w*0.08, 4), (w*0.52, h*0.52)], (255, 150, 84, 255), 2.6)
    s.p([(w*0.52, h*0.52), (w*0.47, h*0.42), (w*0.58, h*0.44)], (230, 90, 60, 255))
    s.l([(w*0.94, h*0.86), (w*0.56, h*0.5)], (170, 220, 255, 255), 2.2)
    bx, by = w*0.54, h*0.5
    for a in range(10):
        ang = a*math.pi/5
        s.l([(bx, by), (bx+math.cos(ang)*15, by+math.sin(ang)*15)], (255, 224, 140, 255), 2.2)
    s.e((bx-5, by-5, bx+5, by+5), (255, 240, 190, 255))
    s.r((0, h*0.86, w, h), (36, 42, 58, 255))
    for bx2 in range(8, int(w), 30):
        s.r((bx2, h*0.72, bx2+18, h*0.86), (24, 30, 46, 255))

def sc_iran(od, w, h):
    s = Sc(od, w, h); s.grad((70, 110, 148), (44, 84, 118))
    s.r((0, h*0.55, w, h), (34, 74, 108, 255))
    for i in range(6):
        yy = h*0.62 + i*5
        s.l([(6+i*13, yy), (w*0.45+i*11, yy)], (140, 190, 214, 130), 1.2)
    # tanker
    tx, ty = w*0.2, h*0.52
    s.p([(tx, ty), (tx+w*0.55, ty), (tx+w*0.47, ty+13), (tx+8, ty+13)], (36, 38, 44, 255))
    s.r((tx+10, ty-10, tx+w*0.5, ty), (196, 74, 54, 255))
    s.r((tx+w*0.4, ty-20, tx+w*0.47, ty-10), (220, 220, 220, 255))
    # flames on deck
    for fx in (tx+w*0.16, tx+w*0.24, tx+w*0.31):
        s.p([(fx, ty-10), (fx+5, ty-26), (fx+10, ty-10)], (248, 150, 52, 255))
        s.p([(fx+2.5, ty-10), (fx+5, ty-19), (fx+7.5, ty-10)], (252, 205, 92, 255))
    for gx in range(int(tx+w*0.2), int(tx+w*0.42), 7):
        s.e((gx, ty-44, gx+10, ty-30), (90, 90, 96, 110))

def sc_gambia(od, w, h):
    s = Sc(od, w, h); s.grad((238, 226, 196), (222, 206, 172))
    # marble drums
    cols = [(196, 60, 52), (62, 110, 178), (74, 156, 92), (236, 178, 62), (140, 96, 178), (240, 130, 60), (90, 170, 190)]
    for i, c in enumerate(cols):
        cx = w*0.08 + i*w*0.125
        s.r((cx, h*0.3, cx+w*0.1, h*0.82), (238, 234, 224, 255))
        s.r((cx, h*0.3, cx+w*0.1, h*0.44), c + (255,))
        s.e((cx+w*0.028, h*0.56, cx+w*0.072, h*0.56+w*0.044), c + (255,))
    s.r((0, h*0.82, w, h*0.9), (120, 96, 70, 255))
    for i, c in enumerate(cols[:5]):
        s.e((w*0.16+i*13, h*0.86, w*0.16+i*13+7, h*0.86+7), c + (255,))

def sc_venezuela(od, w, h):
    s = Sc(od, w, h); s.grad((168, 196, 224), (214, 220, 210))
    s.r((0, h*0.68, w, h), (96, 100, 104, 255))
    s.l([(0, h*0.68), (w, h*0.68)], (230, 230, 230, 255), 1.6)
    for cx, col in [(w*0.2, (40, 44, 52)), (w*0.52, (28, 30, 36)), (w*0.8, (52, 56, 64))]:
        s.rr((cx, h*0.44, cx+w*0.17, h*0.62), 4, col + (255,))
        s.r((cx+5, h*0.47, cx+w*0.17-5, h*0.54), (170, 205, 225, 255))
        s.e((cx+8, h*0.6, cx+20, h*0.6+12), (16, 16, 18, 255)); s.e((cx+w*0.17-20, h*0.6, cx+w*0.17-8, h*0.6+12), (16, 16, 18, 255))
    for (sx, sy) in [(w*0.36, h*0.2), (w*0.44, h*0.12), (w*0.6, h*0.18)]:
        s.e((sx, sy, sx+6, sy+6), (90, 84, 78, 255))
        s.l([(sx+3, sy+3), (sx-8, sy+16)], (90, 84, 78, 140), 1.2)

def sc_space(od, w, h):
    s = Sc(od, w, h); s.grad((10, 14, 34), (30, 40, 74))
    s.dots((255, 255, 255, 200), 12, 0.8, 21, (0, 0, w, h))
    # asteroid rock
    cx, cy = w*0.62, h*0.52
    s.p([(cx-30, cy+8), (cx-16, cy-18), (cx+10, cy-24), (cx+30, cy-6), (cx+24, cy+16), (cx-4, cy+22)], (146, 128, 106, 255))
    s.e((cx-14, cy-6, cx-2, cy+4), (118, 100, 82, 255)); s.e((cx+8, cy+2, cx+19, cy+12), (118, 100, 82, 255))
    # probe
    px, py = w*0.26, h*0.3
    s.r((px, py, px+17, py+12), (226, 190, 92, 255))
    s.p([(px-20, py+2), (px, py+6), (px-20, py+10)], (110, 150, 205, 255))
    s.p([(px+17, py+2), (px+37, py+6), (px+17, py+10)], (110, 150, 205, 255))
    s.l([(px+14, py+11), (cx-24, cy-8)], (255, 220, 130, 200), 1.6)
    s.e((cx-27, cy-11, cx-21, cy-5), (255, 230, 150, 255))

def sc_uganda(od, w, h):
    s = Sc(od, w, h); s.grad((206, 224, 196), (188, 200, 168))
    s.p([(0, h), (w*0.42, h*0.34), (w*0.58, h*0.34), (w, h)], (88, 88, 92, 255))
    for t in (0.45, 0.6, 0.78):
        yy = h*t; ww = 2 + t*5
        s.l([(w/2-ww, yy), (w/2+ww, yy)], (240, 220, 130, 255), 2)
    # bus + taxi, angled after collision
    s.rr((w*0.08, h*0.52, w*0.44, h*0.76), 4, (66, 120, 178, 255))
    s.r((w*0.11, h*0.56, w*0.41, h*0.64), (190, 220, 238, 255))
    s.rr((w*0.56, h*0.56, w*0.88, h*0.74), 4, (238, 196, 62, 255))
    s.r((w*0.6, h*0.59, w*0.84, h*0.65), (190, 220, 238, 255))
    s.l([(w*0.44, h*0.56), (w*0.56, h*0.62)], (200, 60, 50, 255), 3)
    s.l([(w*0.44, h*0.68), (w*0.56, h*0.6)], (200, 60, 50, 255), 3)

def sc_football(od, w, h):
    s = Sc(od, w, h)
    s.r((0, 0, w, h), (52, 138, 74, 255))
    for i in range(6):
        if i % 2 == 0: s.r((i*w/6, 0, (i+1)*w/6, h), (60, 148, 82, 255))
    s.l([(w/2, 0), (w/2, h)], (240, 240, 240, 200), 1.6)
    s.e((w/2-13, h/2-13, w/2+13, h/2+13), None, )
    s.o.ellipse([ (w/2-13)*S, (h/2-13)*S, (w/2+13)*S, (h/2+13)*S ], outline=(240, 240, 240, 200), width=S)
    s.e((w*0.6, h*0.4, w*0.6+13, h*0.4+13), (250, 250, 250, 255))
    s.p([(w*0.6+6, h*0.4+2), (w*0.6+11, h*0.4+6), (w*0.6+6, h*0.4+10), (w*0.6+1, h*0.4+6)], (30, 30, 30, 255))
    s.r((w*0.05, h*0.3, w*0.1, h*0.7), None)
    s.o.rectangle([w*0.03*S, h*0.28*S, w*0.12*S, h*0.72*S], outline=(240, 240, 240, 200), width=S)

def sc_f1(od, w, h):
    s = Sc(od, w, h); s.grad((240, 214, 170), (214, 178, 140))
    s.r((0, h*0.62, w, h), (70, 70, 76, 255))
    s.l([(0, h*0.62), (w, h*0.62)], (250, 250, 250, 255), 2)
    for i in range(5):
        s.l([(i*w/5+6, h*0.84), (i*w/5+26, h*0.84)], (250, 250, 250, 200), 2.4)
    # F1 car side view
    cy = h*0.52; cx = w*0.16
    s.p([(cx, cy+12), (cx+w*0.2, cy+8), (cx+w*0.34, cy-2), (cx+w*0.52, cy+2), (cx+w*0.66, cy+10), (cx+w*0.68, cy+15), (cx, cy+15)], (196, 52, 48, 255))
    s.p([(cx+w*0.3, cy-2), (cx+w*0.4, cy-13), (cx+w*0.5, cy-12), (cx+w*0.52, cy+2)], (160, 40, 40, 255))
    s.r((cx-6, cy+6, cx+8, cy+11), (40, 40, 44, 255))
    s.r((cx+w*0.62, cy+4, cx+w*0.72, cy+9), (40, 40, 44, 255))
    s.e((cx+8, cy+11, cx+26, cy+11+18), (18, 18, 20, 255)); s.e((cx+w*0.52, cy+11, cx+w*0.52+18, cy+29), (18, 18, 20, 255))
    s.e((cx+13, cy+16, cx+21, cy+24), (120, 120, 126, 255)); s.e((cx+w*0.52+5, cy+16, cx+w*0.52+13, cy+24), (120, 120, 126, 255))
    # chequered flag
    for r_ in range(3):
        for c_ in range(4):
            col = (20, 20, 20, 255) if (r_+c_) % 2 == 0 else (245, 245, 245, 255)
            s.r((w*0.84+c_*7, 4+r_*7, w*0.84+c_*7+7, 11+r_*7), col)
    s.l([(w*0.84, 4), (w*0.84, h*0.4)], (60, 50, 40, 255), 2)

# ---------------------------------------------------------------- leads
leads = [
    (1, "12 KILLED", sc_ukraine, "Ukraine · War",
     "Russian strikes kill at least 12 across Ukraine",
     "123 drones and 25 cruise missiles overnight; the Kaniv dam on the Dnipro is hit. Deaths in Kyiv, Kaniv, Zaporizhzhia and Rivne.",
     "Kyiv lacks Patriot missiles as winter bites.", "Reuters · Al Jazeera", "CONFIRMED"),
    (2, "8 HOSTAGES DEAD", sc_mine, "Pakistan · Attack",
     "Pakistan mine siege ends: 8 hostages dead",
     "Troops killed all 7 gunmen at the Reko Diq camp in Chagai; the 8 dead hostages include 3 foreigners. One soldier was also killed.",
     "A big foreign mine is shut after the raid.", "BBC · Reuters · AP", "CONFIRMED"),
    (3, "FIRST SINCE 1961", sc_forthood, "United States · Justice",
     "Firing squad executes Fort Hood gunman",
     "Nidal Hasan, who killed 13 people at the Texas base in 2009, was put to death after the courts denied his last stay.",
     "The Army's first execution since 1961.", "Military Times · CBS · AP", "CONFIRMED"),
]
lx = 14
for ld in leads:
    card((lx, 176, lx+325, 434), *ld, lead=True)
    lx += 335

# ---------------------------------------------------------------- panels
panels = [
    (4, "CAMPS FLOODED", sc_gaza, "Gaza · Aid", "Storms flood Gaza tent camps",
     "Rain swamps 12 displacement camps; 1.4 million still live in tents.", "Gaza Media Office · WHO", "REPORTED"),
    (5, "35 KILLED", sc_sudan, "Sudan · War", "Drone strikes kill 35 civilians",
     "Wedding guests among the dead in Kordofan, medics and witnesses say.", "Reuters · AP", "CONFIRMED"),
    (6, "INTERCEPTED", sc_saudi, "Saudi Arabia · Yemen", "Saudis down Houthi missile",
     "It was aimed at Riyadh; a drone was also downed, the coalition says.", "AP · Coalition", "OFFICIAL"),
    (7, "IRAN'S CLAIM", sc_iran, "Iran · Gulf", "Iran says 5 tankers exploded",
     "Tehran says ships caught fire on 'unauthorised routes'; no ship named.", "IRGC · AP", "CLAIM"),
    (8, "MARBLE VOTE", sc_gambia, "The Gambia · Vote", "Gambia votes with marbles",
     "Barrow seeks a third term against six rivals; 1.14m are registered.", "IEC · Al Jazeera", "OFFICIAL"),
    (9, "CONVOY HIT", sc_venezuela, "Venezuela · Politics", "Stones thrown at Machado's convoy",
     "The opposition leader was unhurt on her way to a rally in Portuguesa.", "Reuters · AFP", "CONFIRMED"),
    (10, "FIRST SAMPLES", sc_space, "China · Space", "Tianwen-2 collects asteroid samples",
     "The probe touched Kamo'oalewa at 03:59 UTC and scooped its surface.", "CNSA · Xinhua", "OFFICIAL"),
    (11, "10 KILLED", sc_uganda, "Uganda · Roads", "Bus and taxi collide, killing 10",
     "Six more are badly hurt in the Kassanda district crash, police say.", "Police · Monitor", "CONFIRMED"),
    (12, "CHE 3–0 LIV", sc_football, "England · Football", "Chelsea beat Liverpool 3–0",
     "Liverpool had a man sent off in the rout at Stamford Bridge.", "Sky · Guardian", "CONFIRMED"),
    (13, "P1 · POLE", sc_f1, "Abu Dhabi · F1", "Hadjar takes first F1 pole",
     "Red Bull's Isack Hadjar starts the season finale first, ahead of Antonelli.", "F1 · Reuters", "CONFIRMED"),
]
for i, pn in enumerate(panels):
    row, col = divmod(i, 5)
    x0 = 14 + col*201.2; y0 = 442 + row*158
    num, ban, fn, kick, head, body, src, st = pn
    card((x0, y0, x0+192, y0+150), num, ban, fn, kick, head, body, None, src, st)

# ---------------------------------------------------------------- bottom: map
by0, by1 = 766, 968
rrect((14, by0, 350, by1), 5, (243, 238, 224), outline=LINE, width=1)
text(24, by0+8, "WHERE IT HAPPENED", F(SANS_B, 10), NAVY)
text(180, by0+9, "pins = story numbers · red = lead", F(SANS, 8.5), GREY)
mapbox = (24, by0+30, 340, by1-10)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 49), (-122, 37), (-105, 20), (-97, 16), (-87, 13), (-83, 9), (-77, 7), (-80, 9), (-86, 13), (-97, 16), (-105, 20), (-114, 29), (-125, 40), (-132, 55), (-152, 60), (-168, 66)],
    [(-77, 7), (-70, 11), (-60, 8), (-50, 0), (-44, -3), (-35, -8), (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-68, -52), (-73, -50), (-73, -37), (-70, -20), (-70, -10), (-75, -5), (-77, 2)],
    [(-10, 36), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (43, 12), (51, 12), (44, 11), (40, 15), (38, 20), (35, 28), (32, 31), (22, 33), (12, 34), (0, 35), (-6, 35), (-10, 31), (-17, 20), (-17, 15), (-12, 8), (-8, 5), (2, 6), (6, 4), (9, 4), (9, -1), (13, -12), (12, -18), (14, -22), (17, -32), (20, -35), (27, -34), (32, -28), (35, -22), (36, -15), (40, -8), (41, -2), (48, 11), (51, 12), (44, 11), (40, 15), (35, 28)],
    [(-9, 43), (-2, 44), (0, 46), (-5, 48), (-1, 50), (2, 51), (5, 53), (8, 55), (8, 57), (18, 56), (21, 55), (24, 58), (30, 60), (28, 66), (45, 68), (70, 68), (100, 70), (140, 72), (170, 66), (178, 65), (170, 60), (158, 55), (142, 50), (140, 40), (122, 38), (120, 30), (108, 20), (106, 10), (103, 5), (100, 8), (98, 15), (92, 16), (89, 22), (80, 15), (77, 8), (72, 20), (66, 25), (57, 27), (50, 29), (48, 30), (52, 25), (55, 24), (58, 23), (55, 17), (52, 15), (44, 12), (43, 12), (40, 15), (36, 36), (30, 36), (27, 37), (22, 37), (19, 40), (12, 44), (8, 44), (3, 43), (0, 39), (-9, 37), (-9, 43)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32), (134, -33), (137, -35), (140, -38), (145, -38), (150, -37), (153, -30), (153, -25), (146, -19), (142, -11), (137, -12), (136, -15), (135, -12), (132, -11), (130, -13), (126, -14), (122, -17), (117, -20), (113, -22)],
    # peninsula overlays so the shapes read at this scale
    [(69, 24), (77, 8), (80, 13), (87, 21), (83, 19), (76, 19), (70, 22)],
    [(97, 19), (100, 7), (103, 5), (106, 9), (107, 15), (105, 19), (101, 21)],
    [(43, 12), (49, 14), (55, 17), (59, 23), (56, 25), (50, 29), (48, 29), (42, 24), (39, 19)],
    [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-82, 62), (-78, 62), (-65, 60), (-56, 52), (-65, 50), (-68, 46), (-70, 44), (-74, 40), (-75, 36), (-79, 33), (-80, 31), (-81, 25), (-84, 29), (-89, 29), (-94, 29), (-97, 26), (-97, 20), (-94, 17), (-90, 15), (-86, 13), (-83, 9), (-79, 9), (-85, 11), (-92, 15), (-97, 16), (-102, 18), (-105, 20), (-108, 23), (-112, 28), (-117, 33), (-122, 37), (-124, 42), (-124, 47), (-129, 53), (-135, 57), (-145, 60), (-155, 59), (-162, 61)],
]
def ll2xy(lon, lat):
    x = mapbox[0] + (lon + 180) / 360.0 * (mapbox[2]-mapbox[0])
    y = mapbox[1] + (78 - lat) / 138.0 * (mapbox[3]-mapbox[1])
    return (x, y)
for cont in CONTINENTS:
    poly([ll2xy(*p) for p in cont], (216, 205, 172))
    line([ll2xy(*p) for p in cont] + [ll2xy(*cont[0])], (178, 166, 138), 0.8)
PINS = [(1, 31, 49, RED), (2, 70, 30, RED), (3, -99, 31, RED), (4, 34, 31, NAVY), (5, 30, 15, NAVY),
        (6, 45, 24, NAVY), (7, 53, 29, NAVY), (8, -15, 13, NAVY), (9, -66, 8, NAVY), (10, 112, 33, NAVY),
        (11, 32, 1, NAVY), (12, 0, 53, NAVY), (13, 54, 24, NAVY)]
PIN_OFF = {1: (-3, -3), 2: (5, 2), 4: (-7, -1), 5: (-2, 6), 6: (1, -8), 7: (8, -5), 11: (2, 5), 12: (-4, -4), 13: (9, 4)}
for n, lon, lat, col in PINS:
    px_, py_ = ll2xy(lon, lat)
    ox, oy = PIN_OFF.get(n, (0, 0)); px_ += ox; py_ += oy
    ellipse((px_-6.5, py_-6.5, px_+6.5, py_+6.5), col)
    text(px_, py_-4.6, str(n), F(SANS_B, 8), (255, 255, 255), anchor="ma")

# ---------------------------------------------------------------- bottom: also on
rrect((358, by0, 1010, by1), 5, NAVY)
text(370, by0+8, "ALSO ON SATURDAY 5 DECEMBER", F(SANS_B, 11), (255, 255, 255))
text(1000, by0+9, "ALL DATED 5 DEC", F(SANS_B, 9), GOLD, anchor="ra")
briefs_l = [
    (14, "Bolivia", "Diesel strike in its 6th day", "Al Jazeera"),
    (15, "Ukraine", "Zaporizhzhia strike kills 4", "Reuters"),
    (16, "Saudi", "Missile hits Farasan pier", "Coalition"),
    (17, "Hormuz", "Tanker hit, 3 hurt", "Times of Israel"),
    (18, "Iran", "Says US jet downed own F-16", "Reuters"),
    (19, "Russia", "Claims 92 drones downed", "MoD"),
    (20, "Lebanon", "Hezbollah vows protests", "Reuters"),
    (21, "Qatar", "Guterres: Gaza 'punishment'", "AP"),
    (22, "Israel", "Ties Gaza exit to disarming", "AP"),
    (23, "Belgium", "De Wever calls talks", "Reuters"),
    (24, "Tech", "AI labs find crypto weak spots", "AP"),
]
briefs_r = [
    (25, "India", "SpiceJet grounds flights", "PTI"),
    (26, "Vatican", "Pope's concert for the poor", "CWR"),
    (27, "Crypto", "Bitcoin slides toward $42,000", "CoinDesk"),
    (28, "US", "Court denies Hasan's last stay", "ABC"),
    (29, "US", "Mangione: 'certainly not a hero'", "NPR"),
    (30, "US", "Thousands march for slain chef", "AP"),
    (31, "Myanmar", "Monks rally against ICJ case", "AP"),
    (32, "Nauru", "HIV tests for Fiji travellers", "ABC"),
    (33, "Afghanistan", "Kunar landslide kills 3", "Xinhua"),
    (34, "Fr. Guiana", "Human-zoo dead buried", "AP"),
]
def brief_col(items, x, y):
    for n, place, head, src in items:
        text(x, y, str(n), F(SANS_B, 9.5), GOLD)
        text(x+22, y, place, F(SANS_B, 9.5), (255, 255, 255))
        bx = x + 22 + tw(place, F(SANS_B, 9.5)) + 5
        ls = wrap(head, F(SANS, 9.5), x+300-bx)
        for i, l in enumerate(ls[:1]):
            text(bx, y, l, F(SANS, 9.5), (226, 230, 238))
        text(x+300, y, src, F(SANS, 8), (160, 172, 196), anchor="ra")
        y += 15.6
    return y
brief_col(briefs_l, 370, by0+27)
brief_col(briefs_r, 692, by0+27)

# ---------------------------------------------------------------- footer
rect((0, 976, 1024, 1024), NAVY)
text(14, 982, "DATE CHECK · NOT 5 DEC:", F(SANS_B, 9.5), GOLD)
text(158, 982, "Fujian fire 4 Dec · US F-16 crash 4 Dec · Nigeria Plateau 3–4 Dec · Sydney heat 4 Dec · Greek cyberattack 4 Dec · Mauritania boat 1 Dec",
     F(SANS, 9.5), (226, 230, 238))
lx = 14
for lab, col in STATUS.items():
    wch = tw(lab, F(SANS_B, 8)) + 10
    rrect((lx, 1000, lx+wch, 1014), 3, col); text(lx+wch/2, 1002.5, lab, F(SANS_B, 8), (255,255,255), anchor="ma")
    lx += wch + 6
text(1010, 1002, "A record, not a forecast · compiled 6 Dec from 5 Dec reports", F(SANS_I, 9), (190, 198, 216), anchor="ra")

# paper grain for tonal depth
rnd = random.Random(42)
grain = Image.new("L", (W//4, H//4), 0)
gd = ImageDraw.Draw(grain)
for _ in range(26000):
    v = rnd.randint(0, 26)
    gd.point((rnd.randint(0, W//4-1), rnd.randint(0, H//4-1)), fill=v)
grain = grain.resize((W, H)).filter(ImageFilter.GaussianBlur(0.6))
img = Image.composite(Image.new("RGB", (W, H), (255, 255, 255)), img, grain.point(lambda v: v//3))
img = img.resize((1024, 1024), Image.LANCZOS)
img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT))

"""Printable 'Little Garden' sheet for a 2-year-old (one A4 page).
Usage: python3 garden_print.py LETTER OUT.pdf
"""
import sys, math
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

F = "/home/claude/pr/fonts/Andika-6.200/"
pdfmetrics.registerFont(TTFont("A", F + "Andika-Regular.ttf"))
pdfmetrics.registerFont(TTFont("AB", F + "Andika-Bold.ttf"))
PINK, DPINK, PURP, INK, MUT, LINE, YEL, LEAF = (HexColor(x) for x in
    ("#e85d9a", "#b5326c", "#8e5cc4", "#2b2b2b", "#6b6b6b", "#f1c6da", "#ffd54f", "#66bb6a"))
letter, out = sys.argv[1], sys.argv[2]
W, H = A4; M = 30
c = canvas.Canvas(out, pagesize=A4); c.setTitle(f"Little Garden Set {letter}")

def iso(f):
    def g(*a, **k):
        c.saveState(); f(*a, **k); c.restoreState()
    return g

@iso
def flower(x, y, r=14, col=PINK, fill=True):
    c.setStrokeColor(INK); c.setLineWidth(1.8)
    c.setStrokeColor(LEAF if fill else INK); c.setLineWidth(3); c.line(x, y - r * 1.2, x, y - r * 2.2)
    c.setStrokeColor(INK); c.setLineWidth(1.8)
    for k in range(5):
        a = math.pi / 2 + k * 2 * math.pi / 5
        c.setFillColor(col if fill else white); c.circle(x + r * .95 * math.cos(a), y + r * .95 * math.sin(a), r * .7, fill=1)
    c.setFillColor(YEL if fill else white); c.circle(x, y, r * .6, fill=1)

@iso
def butterfly(x, y, s=1):
    c.translate(x, y); c.scale(s, s); c.setStrokeColor(INK); c.setLineWidth(1.6)
    c.setFillColor(PURP)
    c.ellipse(-26, 0, -2, 24, fill=1); c.ellipse(2, 0, 26, 24, fill=1)
    c.setFillColor(PINK); c.ellipse(-20, -18, -2, 2, fill=1); c.ellipse(2, -18, 20, 2, fill=1)
    c.setFillColor(INK); c.roundRect(-2.5, -18, 5, 38, 2.5, fill=1)
    c.line(-1, 20, -7, 30); c.line(1, 20, 7, 30)

def dotted_path(p):
    c.saveState(); c.setStrokeColor(HexColor("#9a9a9a")); c.setLineWidth(6); c.setLineCap(1); c.setDash(0.1, 13)
    c.drawPath(p, stroke=1, fill=0); c.restoreState()

@iso
def sun(x, y, r):
    c.setStrokeColor(INK); c.setLineWidth(3); c.setLineCap(1)
    for k in range(10):
        a = k * math.pi / 5
        c.line(x + (r + 10) * math.cos(a), y + (r + 10) * math.sin(a), x + (r + 30) * math.cos(a), y + (r + 30) * math.sin(a))
    c.setFillColor(white); c.circle(x, y, r, fill=1)

@iso
def heart(x, y, s):
    c.setStrokeColor(INK); c.setLineWidth(3); c.setFillColor(white)
    p = c.beginPath(); p.moveTo(x, y - s)
    p.curveTo(x - s * 1.6, y - s * .1, x - s * .9, y + s * 1.1, x, y + s * .45)
    p.curveTo(x + s * .9, y + s * 1.1, x + s * 1.6, y - s * .1, x, y - s)
    p.close(); c.drawPath(p, fill=1, stroke=1)

def panel(top, h, x=M, w=None):
    w = w or W - 2 * M
    c.setStrokeColor(LINE); c.setLineWidth(1.6); c.roundRect(x, top - h, w, h, 14)

def title(x, y, t):
    c.setFillColor(DPINK); c.setFont("AB", 17); c.drawString(x, y, t)

# header
c.setFillColor(PINK); c.rect(0, H - 70, W, 70, fill=1, stroke=0)
butterfly(M + 26, H - 36, .8)
c.setFillColor(white); c.setFont("AB", 26); c.drawString(M + 62, H - 42, "Little Garden")
c.setFont("A", 12); c.drawString(M + 64, H - 60, f"Set {letter}  ·  follow, colour, count")
c.setFont("A", 12); c.drawString(W - 210, H - 40, "Name"); c.setStrokeColor(white); c.line(W - 168, H - 42, W - M, H - 42)

# 1. follow the path
top = H - 86; h1 = 228; panel(top, h1); title(M + 16, top - 26, "Help the butterfly fly to the flower")
x1, x2 = M + 80, W - M - 80
for i in range(3):
    y = top - 76 - i * 56
    butterfly(M + 40, y, .75); flower(W - M - 44, y + 6, 12)
    p = c.beginPath(); p.moveTo(x1, y)
    if i == 0:
        p.lineTo(x2, y)
    elif i == 1:
        n = 4; seg = (x2 - x1) / n
        for k in range(n): p.curveTo(x1 + seg * (k + .3), y + 22, x1 + seg * (k + .7), y + 22, x1 + seg * (k + 1), y)
    else:
        n = 6; seg = (x2 - x1) / n
        for k in range(n): p.lineTo(x1 + seg * (k + 1), y + (16 if k % 2 == 0 else -0))
    dotted_path(p)

# 2. colour
top = top - h1 - 12; h2 = 186; half = (W - 2 * M - 12) / 2
panel(top, h2, M, half); title(M + 16, top - 26, "Colour the sun")
sun(M + half / 2, top - 108, 42)
panel(top, h2, M + half + 12, half); title(M + half + 28, top - 26, "Colour the heart")
heart(M + half * 1.5 + 12, top - 104, 54)

# 3. count with me
top = top - h2 - 12; h3 = 148; panel(top, h3); title(M + 16, top - 26, "Count with me")
colw = (W - 2 * M) / 3
for n in (1, 2, 3):
    cx = M + colw * (n - 1) + colw / 2
    c.setFillColor(PURP); c.setFont("AB", 48); c.drawCentredString(cx, top - 134, str(n))
    for j in range(n):
        flower(cx + (j - (n - 1) / 2) * 44, top - 54, 10)

# 4. stickers / dots
top = top - h3 - 12; h4 = top - 50; panel(top, h4); title(M + 16, top - 26, "Put a sticker or a finger dot in each circle")
for k in range(6):
    cx = M + 50 + k * ((W - 2 * M - 100) / 5)
    c.setStrokeColor(INK); c.setLineWidth(2.5); c.setFillColor(white); c.circle(cx, top - h4 / 2 - 12, 22, fill=1)

c.setFillColor(MUT); c.setFont("A", 11)
c.drawString(M, 30, "Grown-up tip: use a chunky crayon, and count the flowers out loud together.")
c.save()

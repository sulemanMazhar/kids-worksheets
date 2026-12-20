"""Printable Football & Cricket worksheet for the 5-year-old (one A4 page).
Usage: python3 football_print.py LETTER OUT.pdf  -> prints content/answers as JSON
"""
import sys, json, math
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

F = "/home/claude/pr/fonts/Andika-6.200/"
pdfmetrics.registerFont(TTFont("A", F + "Andika-Regular.ttf"))
pdfmetrics.registerFont(TTFont("AB", F + "Andika-Bold.ttf"))
GRN, DGRN, INK, MUT, LINE, RED, WOOD = (HexColor(x) for x in
    ("#2e7d32", "#1b5e20", "#222222", "#6b7280", "#c5d6c6", "#c62828", "#e6c07b"))

letter, out = sys.argv[1], sys.argv[2]
SETS = {
 "P": dict(words=["kick", "team", "play", "score"], counts=[("football", 6), ("cball", 4), ("bat", 7)],
           sentence="We kick the ball.", draw="Draw your team scoring a goal."),
 "Q": dict(words=["boot", "cup", "stump", "throw"], counts=[("cup", 5), ("football", 8), ("cball", 3)],
           sentence="I won a cup.", draw="Draw yourself holding a big cup."),
}
S = SETS[letter]
WORDS, COUNTS, SENTENCE, DRAW = S["words"], S["counts"], S["sentence"], S["draw"]

W, H = A4; M = 30
c = canvas.Canvas(out, pagesize=A4); c.setTitle(f"Football and Cricket Set {letter}")

def iso(f):
    def g(*a, **k):
        c.saveState(); f(*a, **k); c.restoreState()
    return g

@iso
def football(x, y, r=16):
    c.setFillColor(white); c.setStrokeColor(INK); c.setLineWidth(1.6); c.circle(x, y, r, fill=1)
    c.setFillColor(INK); p = c.beginPath()
    for k in range(5):
        a = math.pi / 2 + k * 2 * math.pi / 5
        (p.moveTo if k == 0 else p.lineTo)(x + .38 * r * math.cos(a), y + .38 * r * math.sin(a))
    p.close(); c.drawPath(p, fill=1)
    for k in range(5):
        a = math.pi / 2 + k * 2 * math.pi / 5
        c.line(x + .38 * r * math.cos(a), y + .38 * r * math.sin(a), x + r * math.cos(a), y + r * math.sin(a))

@iso
def cball(x, y, r=14):
    c.setFillColor(RED); c.setStrokeColor(INK); c.setLineWidth(1.6); c.circle(x, y, r, fill=1)
    c.setStrokeColor(white); c.setLineWidth(1.2); c.setDash(2, 2)
    c.line(x - r * .25, y - r * .9, x - r * .25, y + r * .9); c.line(x + r * .25, y - r * .9, x + r * .25, y + r * .9)

@iso
def stumps(x, y, s=1):
    c.translate(x, y); c.scale(s, s)
    c.setFillColor(WOOD); c.setStrokeColor(INK); c.setLineWidth(1.3)
    for dx in (-11, -2, 7): c.rect(dx, -18, 4.5, 36, fill=1)
    c.rect(-11, 18, 9, 3, fill=1); c.rect(-1, 18, 12, 3, fill=1)

@iso
def bat(x, y):
    c.translate(x, y); c.rotate(-30); c.setStrokeColor(INK); c.setLineWidth(1.5)
    c.setFillColor(WOOD); c.roundRect(-7, -24, 14, 34, 3, fill=1)
    c.setFillColor(HexColor("#37474f")); c.rect(-2.5, 10, 5, 15, fill=1)

@iso
def goal(x, y):
    c.setStrokeColor(HexColor("#9e9e9e")); c.setLineWidth(.6)
    for k in range(6): c.line(x - 25 + k * 10, y - 16, x - 25 + k * 10, y + 16)
    for k in range(4): c.line(x - 25, y - 16 + k * 10.6, x + 25, y - 16 + k * 10.6)
    c.setStrokeColor(INK); c.setLineWidth(3); c.line(x - 26, y - 17, x - 26, y + 17); c.line(x - 26, y + 17, x + 26, y + 17); c.line(x + 26, y + 17, x + 26, y - 17)

@iso
def person(x, y, col):
    c.setStrokeColor(INK); c.setLineWidth(1.4); c.setFillColor(HexColor("#f2c9a0")); c.circle(x, y + 12, 5.5, fill=1)
    c.setFillColor(col); c.roundRect(x - 6, y - 4, 12, 11, 2, fill=1)
    c.line(x - 3, y - 4, x - 4, y - 14); c.line(x + 3, y - 4, x + 4, y - 14)

@iso
def boot(x, y, s=1):
    c.translate(x, y); c.scale(s, s); c.setStrokeColor(INK); c.setLineWidth(1.5); c.setFillColor(HexColor("#212121"))
    p = c.beginPath(); p.moveTo(-14, 16); p.lineTo(-2, 16); p.lineTo(-2, 2); p.curveTo(8, 2, 20, -2, 20, -8)
    p.lineTo(20, -12); p.lineTo(-14, -12); p.close(); c.drawPath(p, fill=1, stroke=1)
    c.setFillColor(white)
    for k in range(3): c.circle(-8 + k * 9, -15, 2, fill=1)

@iso
def cup(x, y, s=1):
    c.translate(x, y); c.scale(s, s); c.setStrokeColor(INK); c.setLineWidth(1.5); c.setFillColor(HexColor("#ffca28"))
    p = c.beginPath(); p.moveTo(-12, 14); p.lineTo(12, 14); p.curveTo(12, 0, 6, -4, 2, -5); p.lineTo(2, -10)
    p.lineTo(8, -14); p.lineTo(-8, -14); p.lineTo(-2, -10); p.lineTo(-2, -5); p.curveTo(-6, -4, -12, 0, -12, 14); p.close()
    c.drawPath(p, fill=1, stroke=1)
    c.arc(-20, 0, -8, 12, 90, 180); c.arc(8, 0, 20, 12, -90, 180)

def team(x, y):
    for dx, col in ((-16, GRN), (0, HexColor("#1565c0")), (16, GRN)): person(x + dx, y - 2, col)

def boot_kick(x, y):
    football(x + 10, y, 12); person(x - 12, y - 2, GRN)

ICON = {"kick": boot_kick, "team": team, "play": lambda x, y: (bat(x - 6, y), cball(x + 14, y - 8, 8)), "score": goal}
ICON.update({"boot": lambda x, y: boot(x, y), "cup": lambda x, y: cup(x, y), "stump": lambda x, y: stumps(x, y),
             "throw": lambda x, y: (person(x - 10, y - 2, GRN), cball(x + 14, y + 10, 8))})
DRAWERS = {"football": lambda x, y: football(x, y, 13), "cball": lambda x, y: cball(x, y, 12), "bat": lambda x, y: bat(x, y),
           "cup": lambda x, y: cup(x, y, .72)}

# header
c.setFillColor(GRN); c.rect(0, H - 72, W, 72, fill=1, stroke=0)
football(M + 22, H - 36, 18); cball(M + 56, H - 40, 12)
c.setFillColor(white); c.setFont("AB", 22); c.drawString(M + 78, H - 40, "Football & Cricket")
c.setFont("A", 12); c.drawString(M + 78, H - 58, f"Set {letter}  ·  trace, write, count and draw")
for lab, yy in (("Name", H - 32), ("Date", H - 58)):
    c.drawString(W - 200, yy, lab); c.setStrokeColor(white); c.line(W - 160, yy - 2, W - M, yy - 2)

def title(y, t, sub=""):
    c.setFillColor(DGRN); c.setFont("AB", 16); c.drawString(M + 12, y, t)
    if sub: c.setFillColor(MUT); c.setFont("A", 11); c.drawString(M + 18 + pdfmetrics.stringWidth(t, "AB", 16), y + 1, sub)

def panel(top, h):
    c.setStrokeColor(LINE); c.setLineWidth(1.3); c.roundRect(M, top - h, W - 2 * M, h, 10)

def guides(x1, x2, base, size=40):
    xh, asc = .52 * size, .76 * size
    c.saveState()
    c.setStrokeColor(HexColor("#90a4ae")); c.setLineWidth(.9); c.line(x1, base, x2, base)
    c.setStrokeColor(HexColor("#cfd8dc")); c.setLineWidth(.7); c.line(x1, base + asc, x2, base + asc)
    c.setDash(3, 3); c.line(x1, base + xh, x2, base + xh); c.restoreState()

def trace(x, base, txt, size):
    c.saveState()
    c.setStrokeColor(HexColor("#6f6f6f")); c.setLineWidth(1.1); c.setDash(2, 1.6)
    t = c.beginText(x, base); t.setFont("A", size); t.setTextRenderMode(1); t.textOut(txt); c.drawText(t)
    c.restoreState()
    c.setFillColor(GRN); c.circle(x + 2, base + size * .5, 2.8, fill=1, stroke=0)

# 1. trace and write words
top = H - 88; h1 = 262; panel(top, h1); title(top - 22, "Trace, then write", "start at the green dot")
for i, w in enumerate(WORDS):
    base = top - 76 - i * 56
    ICON[w](M + 40, base + 14)
    guides(M + 82, W - M - 14, base)
    trace(M + 90, base, w, 40)
    c.setStrokeColor(LINE); c.setLineWidth(1); c.line(M + 290, base - 6, M + 290, base + 34)

# 2. count
top = top - h1 - 10; h2 = 176; panel(top, h2); title(top - 22, "Count and write the number")
colw = (W - 2 * M) / 3
for k, (kind, n) in enumerate(COUNTS):
    x0 = M + k * colw + 14
    for j in range(n):
        DRAWERS[kind](x0 + 18 + (j % 4) * 34, top - 52 - (j // 4) * 40)
    c.setStrokeColor(INK); c.setLineWidth(1.3); c.roundRect(x0 + colw / 2 - 36, top - 164, 48, 42, 6)

# 3. sentence
top = top - h2 - 10; h3 = 122; panel(top, h3); title(top - 22, "Trace the sentence, then write it")
guides(M + 14, W - M - 14, top - 62, 34); trace(M + 22, top - 62, SENTENCE, 34)
guides(M + 14, W - M - 14, top - 108, 34)

# 4. draw
top = top - h3 - 10; h4 = top - 24; panel(top, h4); title(top - 22, DRAW)
c.save()
print(json.dumps({"words": WORDS, "count_answers": {k: n for k, n in COUNTS}, "sentence": SENTENCE, "draw": DRAW}))

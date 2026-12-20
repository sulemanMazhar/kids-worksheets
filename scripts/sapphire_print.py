"""Printable Diamond Dash Sapphire worksheet (one A4 page).
Usage: python3 sapphire_print.py LETTER SEED OUT.pdf  -> prints answers as JSON
"""
import sys, json, random
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

F = "/home/claude/pr/fonts/Andika-6.200/"
pdfmetrics.registerFont(TTFont("A", F + "Andika-Regular.ttf"))
pdfmetrics.registerFont(TTFont("AB", F + "Andika-Bold.ttf"))
NAVY, SAP, GEM, INK, MUT, LINE, GOLD = (HexColor(x) for x in
    ("#0a2472", "#1543b8", "#3fa9ff", "#14203f", "#5a6688", "#b9c7ea", "#f5b400"))

letter, seed, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
R = random.Random(seed)

# ---------- questions ----------
def adds():
    res, seen = [], set()
    while len(res) < 6:
        a, b = R.randint(36, 89), R.randint(27, 79)
        if (a % 10 + b % 10) < 10 or (a, b) in seen: continue
        if (a + b >= 100) != (len(res) < 4): continue
        seen.add((a, b)); res.append((a, b, a + b))
    R.shuffle(res); return res

def subs():
    res = []
    for a in R.sample([40, 50, 60, 70, 80, 90], 3):
        b = R.randint(12, a - 11)
        while b % 10 == 0: b = R.randint(12, a - 11)
        res.append((a, b, a - b))
    seen = set()
    while len(res) < 6:
        a, b = R.randint(52, 97), R.randint(17, 88)
        if a % 10 == 0 or b >= a - 8 or a % 10 >= b % 10 or (a, b) in seen: continue
        seen.add((a, b)); res.append((a, b, a - b))
    R.shuffle(res); return res

T = [6, 7, 8, 9, 11, 12]
def times():
    pool = [(a, b) for a in T for b in [3, 4, 6, 7, 8, 9, 12] if not (a == 11 and b > 9)]
    res = R.sample(pool, 10)
    return [(a, b, a * b) if R.random() < .5 else (b, a, a * b) for a, b in res]

def shares():
    pool = [(a * b, a, b) for a in [6, 7, 8, 9, 12] for b in [4, 6, 7, 8, 9, 11, 12]]
    return [(n, d, q) for n, d, q in R.sample(pool, 6)]

def missing():
    a1, b1 = R.choice(T[:4]), R.randint(4, 9)
    a2, b2 = R.choice([6, 7, 8, 9]), R.randint(6, 12)
    a3, b3 = R.choice([6, 7, 8, 9, 12]), R.randint(3, 9)
    a4, b4 = R.choice([6, 7, 8, 9]), R.randint(4, 9)
    return [(f"☐ × {b1} = {a1*b1}", a1), (f"{a2} × ☐ = {a2*b2}", b2),
            (f"{a3*b3} ÷ ☐ = {b3}", a3), (f"☐ ÷ {a4} = {b4}", a4 * b4)]

ADD, SUB, TIM, SHR, MIS = adds(), subs(), times(), shares(), missing()
rows = sorted(R.sample([3, 4, 6, 7, 8, 9], 4)); cols = sorted(R.sample([6, 7, 8, 9, 12], 3))

# ---------- drawing ----------
W, H = A4
c = canvas.Canvas(out, pagesize=A4)
c.setTitle(f"Diamond Dash Sapphire Set {letter}")
M = 30

def gem(x, y, s=1):
    c.saveState(); c.translate(x, y); c.scale(s, s)
    c.setStrokeColor(white); c.setLineWidth(1.5); c.setFillColor(GEM)
    p = c.beginPath(); p.moveTo(-16, 12); p.lineTo(16, 12); p.lineTo(26, 2); p.lineTo(0, -24); p.lineTo(-26, 2); p.close()
    c.drawPath(p, fill=1, stroke=1); c.line(-26, 2, 26, 2); c.restoreState()

# header
c.setFillColor(NAVY); c.rect(0, H - 78, W, 78, fill=1, stroke=0)
gem(M + 24, H - 40)
c.setFillColor(white); c.setFont("AB", 22); c.drawString(M + 60, H - 42, "Diamond Dash · Sapphire")
c.setFont("A", 12); c.drawString(M + 60, H - 60, f"Set {letter}  ·  carrying & borrowing focus")
c.setFont("A", 12)
for lab, yy in (("Name", H - 34), ("Date", H - 62)):
    c.drawString(W - 200, yy, lab); c.setStrokeColor(white); c.line(W - 160, yy - 2, W - M, yy - 2)

def title(x, y, t, sub=""):
    c.setFillColor(SAP); c.setFont("AB", 15); c.drawString(x, y, t)
    if sub:
        c.setFillColor(MUT); c.setFont("A", 10.5); c.drawString(x + pdfmetrics.stringWidth(t, "AB", 15) + 8, y + 1, sub)

def panel(x, y, w, h):
    c.setStrokeColor(LINE); c.setLineWidth(1.2); c.roundRect(x, y, w, h, 10, fill=0, stroke=1)

def box(x, y, w=40, h=26):
    c.setStrokeColor(INK); c.setLineWidth(1); c.roundRect(x, y, w, h, 5, fill=0, stroke=1)

def column(x, y, a, b, op):
    """column sum, right edge at x, top at y"""
    c.setFillColor(INK); c.setFont("A", 22)
    c.drawRightString(x, y - 24, str(a))
    c.drawRightString(x, y - 52, str(b)); c.drawString(x - 64, y - 52, op)
    c.setStrokeColor(INK); c.setLineWidth(1.4); c.line(x - 66, y - 60, x + 4, y - 60)
    c.setDash(2, 2); c.setLineWidth(.7); c.setStrokeColor(MUT); c.line(x - 52, y - 88, x + 4, y - 88); c.setDash()

# Add + Take away (column method)
y0 = H - 96; ph = 128
for k, (lab, items, op, sub) in enumerate((("Add", ADD, "+", "carry the 1 into the tens"),
                                           ("Take away", SUB, "−", "borrow a ten when you need to"))):
    top = y0 - k * (ph + 10)
    panel(M, top - ph, W - 2 * M, ph); title(M + 14, top - 22, lab, sub)
    step = (W - 2 * M - 40) / 6
    for i, (a, b, _) in enumerate(items):
        column(M + 20 + step * (i + 1) - 22, top - 30, a, b, op)

# Times (left) + Share (right)
top = y0 - 2 * (ph + 10); h3 = 196; lw = 330
panel(M, top - h3, lw, h3); title(M + 14, top - 22, "Times")
for i, (a, b, _) in enumerate(TIM):
    cx = M + 16 + (i // 5) * 158; cy = top - 54 - (i % 5) * 30
    c.setFillColor(INK); c.setFont("A", 18); c.drawRightString(cx + 80, cy + 6, f"{a} × {b} =")
    box(cx + 88, cy, 50)
rx = M + lw + 10; rw = W - M - rx
panel(rx, top - h3, rw, h3); title(rx + 14, top - 22, "Share")
for i, (n, d, _) in enumerate(SHR):
    cy = top - 52 - i * 24.5
    c.setFillColor(INK); c.setFont("A", 18); c.drawRightString(rx + 112, cy + 5, f"{n} ÷ {d} =")
    box(rx + 120, cy - 1, 44, 23)

# Missing number (left) + Times grid (right)
top = top - h3 - 10; h4 = top - 52
panel(M, top - h4, lw - 60, h4); title(M + 14, top - 22, "Missing number")
for i, (q, _) in enumerate(MIS):
    cy = top - 62 - i * 44
    c.setFillColor(INK); c.setFont("A", 19)
    parts = q.split("☐"); x = M + 22
    c.drawString(x, cy + 6, parts[0]); x += pdfmetrics.stringWidth(parts[0], "A", 19) + 3
    box(x, cy, 44, 28); x += 48; c.drawString(x, cy + 6, parts[1])
gx = M + lw - 50; gw = W - M - gx
panel(gx, top - h4, gw, h4); title(gx + 14, top - 22, "Times grid", "row × column")
cell = 46; tx = gx + (gw - cell * 4) / 2; ty = top - 40
for j in range(4):
    for i in range(5):
        x, yy = tx + j * cell, ty - (i + 1) * 32
        if i == 0 and j == 0:
            c.setFillColor(GOLD); c.rect(x, yy, cell, 32, fill=1, stroke=0)
            c.setFillColor(INK); c.setFont("AB", 18); c.drawCentredString(x + cell / 2, yy + 9, "×")
        elif i == 0:
            c.setFillColor(SAP); c.rect(x, yy, cell, 32, fill=1, stroke=0)
            c.setFillColor(white); c.setFont("AB", 18); c.drawCentredString(x + cell / 2, yy + 9, str(cols[j - 1]))
        elif j == 0:
            c.setFillColor(GOLD); c.rect(x, yy, cell, 32, fill=1, stroke=0)
            c.setFillColor(INK); c.setFont("AB", 18); c.drawCentredString(x + cell / 2, yy + 9, str(rows[i - 1]))
        else:
            c.setStrokeColor(LINE); c.setLineWidth(1); c.rect(x, yy, cell, 32, fill=0, stroke=1)

# footer
c.setFillColor(MUT); c.setFont("A", 12)
c.drawString(M, 30, "Time taken: __________")
c.drawRightString(W - M, 30, "Score:  ______ / 44")
c.save()

ans = {
 "add": [f"{a} + {b} = {s}" for a, b, s in ADD],
 "take_away": [f"{a} − {b} = {s}" for a, b, s in SUB],
 "times": [f"{a} × {b} = {s}" for a, b, s in TIM],
 "share": [f"{n} ÷ {d} = {q}" for n, d, q in SHR],
 "missing_number": [f"{q} → {a}" for q, a in MIS],
 "times_grid": {"rows": rows, "cols": cols, "answers": [[r * k for k in cols] for r in rows]},
}
print(json.dumps(ans, ensure_ascii=False))

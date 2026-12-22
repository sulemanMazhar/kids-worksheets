"""Online Sapphire worksheet with column-method + and − (digit boxes and a carry/borrow row).
Usage: WORKSHEET_PIN=.... python3 scripts/online_column_gen.py AB|AC   (run from the repo root)
Each column sum has two marks: the working row, then the answer.
"""
import json, os, sys
from pathlib import Path

PIN = os.environ["WORKSHEET_PIN"]
LETTER = sys.argv[1]


def fnv(s):
    h = 0x811c9dc5
    for ch in s.encode():
        h = ((h ^ ch) * 0x01000193) & 0xffffffff
    return h


def carries(a, b):
    """carry into each column left of the ones, one decimal digit per column"""
    out, c, place = 0, 0, 1
    for _ in range(max(len(str(a)), len(str(b))) - 1):
        c = (a % 10 + b % 10 + c) // 10
        out += c * place; place *= 10; a //= 10; b //= 10
    return out


def borrows(a, b):
    """top digits after borrowing, two decimal digits per column"""
    top = [int(x) for x in str(a)]; low = [int(x) for x in str(b).zfill(len(top))]
    for k in range(len(top) - 1, 0, -1):
        if top[k] < low[k]: top[k] += 10; top[k - 1] -= 1
    out = 0
    for x in top: out = out * 100 + x
    return out


def column(pairs, op, work, answer):
    return [x for a, b in pairs for x in
            ((f"{a} {op} {b} working", work(a, b)), (f"{a} {op} {b}", answer(a, b)))]


def add(pairs): return ("Add", "cadd", column(pairs, "+", carries, lambda a, b: a + b))
def sub(pairs): return ("Take away", "csub", column(pairs, "−", borrows, lambda a, b: a - b))
def share(pairs): return ("Share", "div", [(f"{a} ÷ {b}", a // b) for a, b in pairs])
def times(pairs, title="Times"): return (title, "mul", [(f"{a} × {b}", a * b) for a, b in pairs])
def grid(rows, cols): return ("Times grid", "grid", [(f"{r} × {c}", r * c) for r in rows for c in cols])


SETS = {
    "AB": dict(level="", rows=[4, 7, 12], cols=[3, 6, 8], sections=[
        add([(427, 316), (582, 254), (276, 158), (489, 46), (195, 607), (367, 285)]),
        sub([(652, 328), (735, 482), (532, 178), (402, 157), (500, 236), (810, 364)]),
        share([(84, 12), (72, 9), (49, 7), (66, 6), (96, 12), (56, 8)]),
        times([(7, 12), (8, 6), (9, 7), (11, 12), (4, 9), (6, 6), (12, 5), (8, 9)]),
        ("Missing number", "mis", [("☐ × 7 = 63", 9), ("12 × ☐ = 60", 5), ("54 ÷ ☐ = 6", 9), ("☐ ÷ 8 = 6", 48)]),
        grid([4, 7, 12], [3, 6, 8]),
    ]),
    # Year 4, easy to medium
    "AC": dict(level="Year 4 · ", rows=[], cols=[], sections=[
        add([(1426, 2357), (3582, 1264), (2648, 1875), (4096, 938)]),
        sub([(3864, 1427), (5728, 2465), (6342, 1587), (4003, 1256)]),
        times([(7, 8), (12, 6), (9, 9), (11, 12), (6, 7), (8, 12), (9, 4), (12, 12)], "Times tables"),
        share([(96, 8), (63, 7), (84, 4), (69, 3), (132, 12), (72, 6)]),
        times([(23, 3), (14, 6), (32, 4), (45, 3), (26, 5), (120, 4)], "Bigger times"),
        ("Rounding", "rnd", [("347 to nearest 10", 350), ("682 to nearest 10", 680), ("738 to nearest 100", 700),
                             ("2461 to nearest 100", 2500), ("5283 to nearest 1000", 5000), ("7614 to nearest 1000", 8000)]),
        ("Fractions", "div", [("½ of 90", 45), ("¼ of 24", 6), ("⅓ of 27", 9), ("⅕ of 35", 7), ("¾ of 20", 15), ("⅔ of 12", 8)]),
        ("Missing number", "mis", [("☐ × 9 = 108", 12), ("8 × ☐ = 56", 7), ("96 ÷ ☐ = 8", 12), ("☐ ÷ 7 = 6", 42)]),
    ]),
}
SET = SETS[LETTER]
data, i = [], 0
for title, kind, items in SET["sections"]:
    qs = []
    for text, ans in items:
        qs.append([text, ans + fnv(f"{PIN}:{i}") % 997]); i += 1
    data.append({"t": title, "k": kind, "q": qs})

html = Path("scripts/online_column_template.html").read_text(encoding="utf-8")
for k, v in {"__DATA__": json.dumps(data, ensure_ascii=False), "__CHECK__": str(fnv(PIN + ":check")),
             "__ROWS__": json.dumps(SET["rows"]), "__COLS__": json.dumps(SET["cols"]), "__SET__": LETTER, "__LEVEL__": SET["level"]}.items():
    html = html.replace(k, v)
out = Path(f"set-{LETTER.lower()}/index.html"); out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding="utf-8")
print(out, i, "marks")

"""Online Sapphire worksheet with column-method + and − (digit boxes and a carry/borrow row).
Usage: WORKSHEET_PIN=.... python3 scripts/online_column_gen.py   (run from the repo root)
Each column sum has two marks: the working row, then the answer.
"""
import json, os
from pathlib import Path

PIN = os.environ["WORKSHEET_PIN"]
LETTER = "AB"
ADD = [(427, 316), (582, 254), (276, 158), (489, 46), (195, 607), (367, 285)]
SUB = [(652, 328), (735, 482), (532, 178), (402, 157), (500, 236), (810, 364)]
TIMES = [(7, 12), (8, 6), (9, 7), (11, 12), (4, 9), (6, 6), (12, 5), (8, 9)]
SHARE = [(84, 12), (72, 9), (49, 7), (66, 6), (96, 12), (56, 8)]
MISSING = [("☐ × 7 = 63", 9), ("12 × ☐ = 60", 5), ("54 ÷ ☐ = 6", 9), ("☐ ÷ 8 = 6", 48)]
ROWS, COLS = [4, 7, 12], [3, 6, 8]


def fnv(s):
    h = 0x811c9dc5
    for ch in s.encode():
        h = ((h ^ ch) * 0x01000193) & 0xffffffff
    return h


def carries(a, b):
    """carry into hundreds * 10 + carry into tens"""
    t = (a % 10 + b % 10) // 10
    return (a // 10 % 10 + b // 10 % 10 + t) // 10 * 10 + t


def borrows(a, b):
    """top digits after borrowing, as HTTOO"""
    h, t, o = a // 100, a // 10 % 10, a % 10
    if o < b % 10: o += 10; t -= 1
    if t < b // 10 % 10: t += 10; h -= 1
    return h * 10000 + t * 100 + o


def column(pairs, op, work, answer):
    return [x for a, b in pairs for x in
            ((f"{a} {op} {b} working", work(a, b)), (f"{a} {op} {b}", answer(a, b)))]


SECTIONS = [
    ("Add", "cadd", column(ADD, "+", carries, lambda a, b: a + b)),
    ("Take away", "csub", column(SUB, "−", borrows, lambda a, b: a - b)),
    ("Share", "div", [(f"{a} ÷ {b}", a // b) for a, b in SHARE]),
    ("Times", "mul", [(f"{a} × {b}", a * b) for a, b in TIMES]),
    ("Missing number", "mis", MISSING),
    ("Times grid", "grid", [(f"{r} × {c}", r * c) for r in ROWS for c in COLS]),
]
data, i = [], 0
for title, kind, items in SECTIONS:
    qs = []
    for text, ans in items:
        qs.append([text, ans + fnv(f"{PIN}:{i}") % 997]); i += 1
    data.append({"t": title, "k": kind, "q": qs})

html = Path("scripts/online_column_template.html").read_text(encoding="utf-8")
for k, v in {"__DATA__": json.dumps(data, ensure_ascii=False), "__CHECK__": str(fnv(PIN + ":check")),
             "__ROWS__": json.dumps(ROWS), "__COLS__": json.dumps(COLS), "__SET__": LETTER}.items():
    html = html.replace(k, v)
out = Path(f"set-{LETTER.lower()}/index.html"); out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding="utf-8")
print(out, i, "marks")

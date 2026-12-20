import random, json, sys
PIN = "2804"

def fnv(s):
    h = 0x811c9dc5
    for ch in s.encode():
        h ^= ch; h = (h * 0x01000193) & 0xffffffff
    return h

def build(letter, secs, rows, cols, out):
    data = []; i = 0; key = []
    for title, kind, items in secs:
        s = {"t": title, "k": kind, "q": []}
        for txt, ans in items:
            s["q"].append([txt, ans + fnv(f"{PIN}:{i}") % 997]); key.append((txt, ans)); i += 1
        data.append(s)
    html = (open("tpl.html").read()
            .replace("__DATA__", json.dumps(data, ensure_ascii=False))
            .replace("__CHECK__", str(fnv(PIN + ":check")))
            .replace("__ROWS__", json.dumps(rows)).replace("__COLS__", json.dumps(cols))
            .replace("__SET__", letter))
    open(out, "w").write(html)
    print(letter, i, "answers"); [print("  ", k) for k in key]

# ---- Set W: same questions as before ----
W = [
 ("Add", "add", [("58 + 47",105),("69 + 45",114),("26 + 43",69),("39 + 17",56),("77 + 44",121),("61 + 56",117)]),
 ("Take away", "sub", [("50 − 39",11),("56 − 26",30),("48 − 27",21),("93 − 62",31),("80 − 35",45),("84 − 68",16)]),
 ("Share", "div", [(f"{a} ÷ {b}", a//b) for a,b in [(56,7),(36,9),(48,6),(72,8),(44,11),(63,9)]]),
 ("Times", "mul", [(f"{a} × {b}", a*b) for a,b in [(6,9),(9,4),(7,8),(8,6),(12,3),(7,7),(4,8),(11,6),(9,7),(6,12)]]),
 ("Missing number", "mis", [("☐ × 7 = 42",6),("8 × ☐ = 64",8),("36 ÷ ☐ = 4",9),("☐ ÷ 6 = 9",54)]),
]
rW, cW = [3,6,8], [4,7,9]
build("W", W + [("Times grid","grid",[(f"{r} × {c}", r*c) for r in rW for c in cW])], rW, cW, sys.argv[1] + "/set-w.html")

# ---- Set X: slightly harder, focus on carrying and exchanging ----
random.seed(20261217)
add = []; seen = set()
while len(add) < 8:
    a, b = random.randint(34, 89), random.randint(27, 78)
    if (a % 10 + b % 10) < 10 or (a, b) in seen: continue
    over = a + b >= 100
    if over != (len(add) < 5): continue          # 5 answers over 100, 3 under
    seen.add((a, b)); add.append((f"{a} + {b}", a + b))
random.shuffle(add)
sub = []; seen = set()
# 4 from round tens (exchange through a zero), 4 other exchanges
for a in random.sample([50, 60, 70, 80, 90], 4):
    b = random.randint(13, a - 11)
    while b % 10 == 0: b = random.randint(13, a - 11)
    sub.append((f"{a} − {b}", a - b))
while len(sub) < 8:
    a = random.randint(52, 97); b = random.randint(18, a - 9)
    if a % 10 == 0 or (a % 10) >= (b % 10) or (a, b) in seen: continue
    seen.add((a, b)); sub.append((f"{a} − {b}", a - b))
random.shuffle(sub)
X = [
 ("Add", "add", add),
 ("Take away", "sub", sub),
 ("Share", "div", [(f"{a} ÷ {b}", a//b) for a,b in [(84,7),(54,9),(96,8),(42,6),(132,11),(108,12)]]),
 ("Times", "mul", [(f"{a} × {b}", a*b) for a,b in [(7,6),(12,7),(8,9),(6,8),(9,12),(7,4),(11,8),(8,8),(12,6),(9,6)]]),
 ("Missing number", "mis", [("☐ × 9 = 63",7),("6 × ☐ = 72",12),("☐ × 8 = 56",7),("81 ÷ ☐ = 9",9),("☐ ÷ 7 = 8",56),("48 ÷ ☐ = 4",12)]),
]
rX, cX = [4,6,7,9], [6,8,12]
build("X", X + [("Times grid","grid",[(f"{r} × {c}", r*c) for r in rX for c in cX])], rX, cX, sys.argv[1] + "/set-x.html")

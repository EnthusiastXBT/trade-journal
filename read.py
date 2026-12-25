"""Reads your trades and shows your expensive habits.

python read.py                the example journal
python read.py journal.csv    your own: buy_date,coin,why,wrong_if,dollars,buy_price,sell_date,sell_price
Leave sell_date empty while you still hold it and put today's price into sell_price.
"""
import csv, sys
from datetime import date
from statistics import mean

sys.stdout.reconfigure(encoding="utf-8")
T = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else "example.csv", encoding="utf-8")))
for t in T:
    t["$"], t["in"], t["out"] = float(t["dollars"]), float(t["buy_price"]), float(t["sell_price"])
    t["gain"] = t["out"] / t["in"] - 1; t["result"] = t["$"] * t["gain"]
    t["days"] = (date.fromisoformat(t["sell_date"]) - date.fromisoformat(t["buy_date"])).days if t["sell_date"] else None
T.sort(key=lambda t: t["buy_date"])
usd = lambda v: ("-" if v < 0 else "+") + "$" + format(abs(round(v)), ",")
win, lose = [t for t in T if t["result"] > 0], [t for t in T if t["result"] <= 0]

print(f"{len(T)} trades, {len(win)} won. Result: {usd(sum(t['result'] for t in T))}\n")
found = []

adds = []                                         # the same coin again, lower, while the last buy is still open
for i, t in enumerate(T):
    p = next((q for q in reversed(T[:i]) if q["coin"] == t["coin"] and (not q["sell_date"] or q["sell_date"] > t["buy_date"])), None)
    if p and t["in"] < p["in"]: adds.append(t)
if adds: found.append((sum(t["result"] for t in adds), f"You bought more while you were losing: {len(adds)} time{'s' * (len(adds) > 1)} ({', '.join(sorted({t['coin'] for t in adds}))})"))

after = [b for a, b in zip(T, T[1:]) if a["result"] <= 0 and a["sell_date"] and a["sell_date"] <= b["buy_date"] and b["$"] > a["$"] * 1.2]
if after: found.append((sum(t["result"] for t in after), f"Bigger bet right after a loss: {len(after)} time" + "s" * (len(after) > 1)))

nowhy = [t for t in T if not t["why"].strip()]
if nowhy: found.append((sum(t["result"] for t in nowhy), f"No reason written: {len(nowhy)} trades"))

nostop = [t for t in T if not t["wrong_if"].strip()]
if nostop: found.append((sum(t["result"] for t in nostop), f"No \"I am wrong if\": {len(nostop)} trades"))

w, l = [t["days"] for t in win if t["days"] is not None], [t["days"] for t in lose if t["days"] is not None]
if w and l and mean(l) > mean(w) * 1.5: found.append((sum(t["result"] for t in lose), f"You keep losers {mean(l):.0f} days and winners {mean(w):.0f} days"))

print("YOUR HABITS, the most expensive first" if found else "No expensive habit found. Write 20 more trades and ask again.")
for i, (money, text) in enumerate(sorted(found), 1): print(f"  {i}. {text}: {usd(money)}")
if found: print("\nPick only number 1. Write one rule against it. Read it before the next trade.")

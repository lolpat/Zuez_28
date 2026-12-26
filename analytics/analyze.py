#!/usr/bin/env python3
"""Read analytics/data/posts.csv and write analytics/REPORT.md: what gets the most views, per channel.
Posts younger than 24 h (at the time their numbers were read) are left out, their views are not settled yet.
Times are Thailand time (UTC+7)."""
import csv, os, statistics as st
from datetime import datetime, timedelta
D = os.path.dirname(__file__)
R = [r for r in csv.DictReader(open(f"{D}/data/posts.csv", encoding="utf-8"))]
def dt(s): return datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None
def num(x):
    try: return float(x)
    except: return None
TRADING = ["#trad", "trading", "trader", "เทรด", "forex", "xauusd", "ลงทุน", "gold", "ทอง", "msnr", "crt", "pips", "stop loss", "พอร์ต", "backtest", "edge"]
def pct(x): return "" if x is None else f"{x*100:.0f}%"
P = []
for r in R:
    s, m = dt(r["sent_at"]), dt(r["metrics_at"])
    v = num(r["views"])
    if not s or not m or v is None or m - s < timedelta(hours=24): continue
    r["v"] = v; r["th"] = s + timedelta(hours=7); r["dur"] = num(r["dur_s"]) or 0
    aw = num(r["avg_watch_s"]); r["ret"] = (aw / r["dur"]) if aw and r["dur"] else None
    r["eng"] = ((num(r["likes"]) or 0) + (num(r["comments"]) or 0) * 2 + (num(r["shares"]) or 0) * 3)
    low = (r["hashtags"] + " " + r["text"]).lower()
    r["kind"] = "trading" if any(k in low for k in TRADING) else "general"
    P.append(r)
def med(xs): xs = [x for x in xs if x is not None]; return st.median(xs) if xs else None
def table(rows, key, label, minn=2, by_key=False):
    g = {}
    for r in rows: g.setdefault(key(r), []).append(r)
    out = [f"| {label} | posts | median views | best | median watched % |", "|---|---|---|---|---|"]
    for k in (sorted(g) if by_key else sorted(g, key=lambda k: -(med([r['v'] for r in g[k]]) or 0))):
        rs = g[k]
        if len(rs) < minn: continue
        rt = med([r["ret"] for r in rs])
        out.append(f"| {k} | {len(rs)} | {med([r['v'] for r in rs]):.0f} | {max(r['v'] for r in rs):.0f} | "
                   f"{'' if rt is None else f'{rt*100:.0f}%'} |")
    return "\n".join(out)
def slot(h): return f"{h//3*3:02d}-{h//3*3+3:02d}"
def dur(d): return "<35 s" if d < 35 else "35-50 s" if d < 50 else "50-65 s" if d < 65 else "65 s+"
CH = ["tt_zuez_28", "tt_mindset_th", "ig_fxzuez_28", "ig_otm_rangsong28"]
L = ["# OTM clip analytics", "",
     f"Built from {len(R)} posts in Buffer ({min(r['sent_at'] for r in R)[:10]} to {max(r['sent_at'] for r in R)[:10]}); "
     f"{len(P)} are at least 24 h old and counted. Times are Thailand time. Refresh: see `analytics/README.md`.", ""]
for c in CH:
    rs = [r for r in P if r["channel"] == c]
    if not rs: continue
    L += [f"## {c} ({len(rs)} posts, median {med([r['v'] for r in rs]):.0f} views)", "",
          "**By posting time (Thai time)**", "", table(rs, lambda r: slot(r["th"].hour), "time"), "",
          "**By weekday**", "", table(rs, lambda r: r["th"].strftime("%a"), "day"), "",
          "**By length**", "", table(rs, lambda r: dur(r["dur"]), "length"), "",
          "**General mindset vs trading**", "", table(rs, lambda r: r["kind"], "topic", 1), "",
          "**Top 5**", "", "| views | watched % | likes | sent (TH) | caption |", "|---|---|---|---|---|"]
    for r in sorted(rs, key=lambda r: -r["v"])[:5]:
        L.append(f"| {r['v']:.0f} | {pct(r['ret'])} | {r['likes']} | "
                 f"{r['th']:%d %b %H:%M} | {r['text'][:70]} |")
    L += ["", "**Bottom 3**", "", "| views | watched % | sent (TH) | caption |", "|---|---|---|---|"]
    for r in sorted(rs, key=lambda r: r["v"])[:3]:
        L.append(f"| {r['v']:.0f} | {pct(r['ret'])} | "
                 f"{r['th']:%d %b %H:%M} | {r['text'][:70]} |")
    L.append("")
L += ["## Week by week (median views; posts per week shows how often we posted)", ""]
for c in CH:
    rs = [r for r in P if r["channel"] == c]
    if rs: L += [f"**{c}**", "", table(rs, lambda r: f"{(r['th'] - timedelta(days=r['th'].weekday())):%Y-%m-%d}", "week from", 1, True), ""]
L += ["## AI label (TikTok)", "", table([r for r in P if r["channel"].startswith("tt_")],
      lambda r: "AI label on" if r["ai_label"] == "1" else "no label", "label", 1), ""]
open(f"{D}/REPORT.md", "w", encoding="utf-8").write("\n".join(L))
print("\n".join(L))

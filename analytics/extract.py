#!/usr/bin/env python3
"""Turn saved Buffer list_posts results (with includeMetrics) into analytics/data/posts.csv.
Usage: python3 analytics/extract.py <buffer_result.json> [more.json ...]
Keeps only post facts and numbers (no author name or email). Merges with the existing CSV by post id."""
import csv, json, os, re, sys
OUT = os.path.join(os.path.dirname(__file__), "data", "posts.csv")
CH = {"6b299c8101be4a856ca3e2b3": "tt_zuez_28", "6b29369901be4a856c9c870b": "ig_fxzuez_28",
      "6b29108701be4a856c9a5946": "ig_otm_rangsong28", "6b290d9901be4a856c9a3d0a": "tt_mindset_th"}
F = ["id", "channel", "lang", "sent_at", "dur_s", "ai_label", "trial", "views", "reach", "likes", "comments",
     "shares", "avg_watch_s", "total_watch_s", "metrics_at", "hashtags", "text"]
rows = {}
if os.path.exists(OUT):
    for r in csv.DictReader(open(OUT, encoding="utf-8")): rows[r["id"]] = r
for p in sys.argv[1:]:
    d = json.load(open(p)); d = json.loads(d[0]["text"]) if isinstance(d, list) else d
    for e in d["edges"]:
        n = e["node"]
        if n["channelId"] not in CH: continue
        m = {x["type"]: x["value"] for x in (n.get("metrics") or [])}
        md = n.get("metadata") or {}
        v = next((a.get("video") for a in n.get("assets") or [] if a.get("type") == "video"), None) or {}
        txt = n.get("text") or ""
        rows[n["id"]] = dict(id=n["id"], channel=CH[n["channelId"]],
            lang="th" if re.search("[\u0e00-\u0e7f]", txt) else "en", sent_at=n.get("sentAt") or "",
            dur_s=round((v.get("durationMs") or 0) / 1000, 1), ai_label=int(bool(md.get("isAiGenerated"))),
            trial=int(bool(md.get("trialReelGraduationStrategy"))), views=m.get("views", ""), reach=m.get("reach", ""),
            likes=m.get("reactions", ""), comments=m.get("comments", ""), shares=m.get("shares", ""),
            avg_watch_s=m.get("averageTimeWatched", ""), total_watch_s=m.get("totalTimeWatched", ""),
            metrics_at=n.get("metricsUpdatedAt") or "", hashtags=" ".join(re.findall(r"#\S+", txt)),
            text=txt.replace("\n", " ")[:160])
os.makedirs(os.path.dirname(OUT), exist_ok=True)
w = csv.DictWriter(open(OUT, "w", newline="", encoding="utf-8"), fieldnames=F)
w.writeheader(); [w.writerow(r) for r in sorted(rows.values(), key=lambda r: r["sent_at"])]
print(len(rows), "posts ->", OUT)

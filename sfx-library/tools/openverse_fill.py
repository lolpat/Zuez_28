"""Daily top-up of the sound library from Openverse (CC0 only).

Openverse lets anonymous clients run 10 searches a day, so this takes the next few
queries from queue.json, downloads up to PER short CC0 sounds for each into
sfx-library/main/<category>/, records them in openverse_credits.json and removes
the query from the queue. Run it once a day until the queue is empty:

    python3 -I sfx-library/tools/openverse_fill.py [max_searches]
"""
import json, os, re, sys, subprocess, time, urllib.request, urllib.parse, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.dirname(HERE)
QUEUE = os.path.join(HERE, "queue.json"); CRED = os.path.join(LIB, "openverse_credits.json")
MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9; PER = 8
UA = {"User-Agent": "sfx-library-builder/1.0"}
AUD = ("mp3", "wav", "ogg", "flac", "aif", "aiff", "m4a")

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read(), r.headers

queue = json.load(open(QUEUE)); credits = json.load(open(CRED)) if os.path.exists(CRED) else []
have = {c["openverse_id"] for c in credits}; done = 0
while queue and done < MAX:
    item = queue[0]; cat, q = item["cat"], item["q"]
    length = "medium,short" if cat == "ambience" else "shortest,short"
    api = "https://api.openverse.org/v1/audio/?" + urllib.parse.urlencode(
        {"q": q, "license": "cc0", "length": length, "page_size": 20, "mature": "false"})
    try:
        body, hdr = get(api)
    except urllib.error.HTTPError as e:
        if e.code == 429: print("daily search limit reached; stopping"); break
        print("search failed", q, e); break
    done += 1
    left = hdr.get("x-ratelimit-available-anon_search")
    os.makedirs(os.path.join(LIB, "main", cat), exist_ok=True); got = 0
    for r in json.loads(body)["results"]:
        if got >= PER: break
        if r["id"] in have or r.get("license") != "cc0": continue
        dur = (r.get("duration") or 0) / 1000
        if dur and (dur > (60 if cat == "ambience" else 12) or dur < 0.1): continue
        url = r.get("url") or ""; ext = (r.get("filetype") or url.rsplit(".", 1)[-1]).lower()
        if ext not in AUD: continue
        name = re.sub(r"[^a-z0-9]+", "-", (r.get("title") or "sound").lower()).strip("-")[:40] or "sound"
        rel = f"main/{cat}/ov-{name}-{r['id'][:6]}.{ext}"; path = os.path.join(LIB, rel)
        try:
            data, _ = get(url)
            if not 2000 < len(data) < 15_000_000: continue
            open(path, "wb").write(data)
            p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                               capture_output=True, text=True)
            d = float(p.stdout.strip() or 0)
            if p.returncode or d <= 0: os.remove(path); continue
        except Exception as e:
            print("download failed", url[:80], e); continue
        got += 1; have.add(r["id"])
        credits.append({"file": rel, "title": r.get("title"), "creator": r.get("creator"), "license": "CC0 1.0",
                        "source": r.get("source"), "page": r.get("foreign_landing_url"), "openverse_id": r["id"], "seconds": round(d, 2)})
    print(f"{cat:13} {q!r}: {got} sounds (searches left today: {left})", flush=True)
    queue.pop(0); time.sleep(3)
json.dump(queue, open(QUEUE, "w"), indent=1); json.dump(credits, open(CRED, "w"), indent=1, ensure_ascii=False)
print(f"searches used {done}; queries left in queue {len(queue)}")

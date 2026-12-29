"""No voice: time each script token at a comfortable reading pace, with pauses at sentence ends and marks.
Writes <root>/work/{script.txt, words.json, marks.json}. Usage: python3 fakealign.py en|th <root> [script name: script|worm]"""
import json, re, sys, os
lang, root = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
name = sys.argv[3] if len(sys.argv) > 3 else "script"
text = open(f"{HERE}/{name}_{lang}.txt").read()
os.makedirs(f"{root}/work", exist_ok=True); open(f"{root}/work/script.txt", "w").write(text)
toks, marks = [], {}
for p in text.split():
    m = re.fullmatch(r"\[([a-z0-9]+)\]", p)
    if m: marks[m.group(1)] = len(toks)
    else: toks.append(p)
starts = set(marks.values())
t, words = 0.4, []
for i, w in enumerate(toks):
    if i in starts and i: t += 0.55 if lang == 'en' else 0.75                           # breath before each beat
    thai = any(0x0E00 <= ord(c) <= 0x0E7F for c in w)
    n = sum(1 for c in w if c.isalnum() and not (0x0E31 == ord(c) or 0x0E34 <= ord(c) <= 0x0E3A or 0x0E47 <= ord(c) <= 0x0E4E))
    d = max(0.32, n / 11.0) if thai else max(0.22, 0.07 + 0.042 * n)
    words.append(dict(text=w, start=round(t, 2), end=round(t + d, 2)))
    t += d + (0.04 if lang == 'en' else 0.06)
    if w[-1:] in ".?!" or w.endswith('."') or w.endswith('?"') or w.endswith(',"'): t += 0.32 if lang == 'en' else 0.45
    elif w[-1:] in ",;" or w.endswith("..."): t += 0.15 if lang == 'en' else 0.25
json.dump(words, open(f"{root}/work/words.json", "w"), ensure_ascii=False)
json.dump(marks, open(f"{root}/work/marks.json", "w"))
print(lang, "tokens", len(toks), "last end", words[-1]["end"])

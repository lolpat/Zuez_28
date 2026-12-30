"""Build 'The market isn't against you' (landscape): python3 build_na.py en|th [nocover] [novoice] -> otm-notagainst[-th]/
Default: AI voice (ElevenLabs Quentin / Patinya, work/voice.mp3, timed by align.py) with a small "AI VOICE" tag top right.
"novoice": same timing (taken from the voice take), but the clip carries music only and no tag: nothing AI-made is in it."""
import os, sys, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, f"{REPO}/otm-no/work")
import scenes_na, gwide, cover_news
from otm import init, G
lang = sys.argv[1]; sfx = "-th" if lang == "th" else ""
ROOT = f"{REPO}/otm-notagainst{sfx}"; SRC = f"{REPO}/otm-no{sfx}"
os.makedirs(f"{ROOT}/work", exist_ok=True); os.makedirs(f"{ROOT}/assets/audio", exist_ok=True); os.makedirs(f"{ROOT}/assets/img", exist_ok=True)
for d in ("kit", "vendor", "fonts"):
    if not os.path.isdir(f"{ROOT}/assets/{d}"): shutil.copytree(f"{SRC}/assets/{d}", f"{ROOT}/assets/{d}")
for f in ("assets/otm_emblem.png", "hyperframes.json", "package.json", "assets/img/paper_w.jpg"):
    shutil.copy(f"{SRC}/{f}", f"{ROOT}/{f}")
mix = "mix_na" + ("_th" if lang == "th" else "")
VOICE = "novoice" not in sys.argv[2:]
shutil.copy(f"{HERE}/na_{lang}.txt", f"{ROOT}/work/script.txt")
if not os.path.exists(f"{ROOT}/work/words.json") or os.path.getmtime(f"{ROOT}/work/words.json") < os.path.getmtime(f"{ROOT}/work/voice.mp3"):
    subprocess.run([sys.executable, f"{REPO}/msnr-deep/work/align.py", lang, ROOT], check=True)
open(f"{ROOT}/.gitignore", "w").write(f"out*.mp4\nwork/base.wav\nassets/audio/{mix}.wav\n")
init(ROOT, lang, os.path.basename(ROOT), mix)
scenes_na.build()
gwide.write_wide()
if "nocover" not in sys.argv[2:]:
    pics = ["n1", "n2", "n3"]
    if lang == "th":
        cover_news.add(ROOT, "ตลาดไม่ได้", "เล่นงานคุณ", "OTM · ข้อคิดเทรด", "@mindset_th", pics)
    else:
        cover_news.add(ROOT, "THE MARKET ISN'T", "AGAINST YOU", "OTM · TRADING MINDSET", "@fxzuez_28", pics)
if VOICE:   # visible "AI voice" tag, top right, whole clip: TikTok's on-video AI disclosure
    p = f"{ROOT}/index.html"; h = open(p).read()
    tag = "เสียง AI" if lang == "th" else "AI VOICE"
    font = "KanitC" if lang == "th" else "Montserrat"
    css = ("#aitag { position: absolute; top: 50px; right: 70px; padding: 6px 18px; border: 2px solid rgba(214,217,222,0.6); "
           f"border-radius: 20px; background: rgba(0,0,0,0.55); color: #d6d9de; font: 700 26px '{font}', sans-serif; "
           "letter-spacing: 0.12em; }")
    h = h.replace("</style>", css + "\n</style>", 1)
    h = h.replace('<div id="cover">', f'<div id="aitag">{tag}</div>\n      <div id="cover">', 1) if 'id="cover"' in h else h.replace("</body>", f'<div id="aitag">{tag}</div>\n</body>', 1)
    open(p, "w").write(h)
open(f"{ROOT}/work/total.txt", "w").write(f"{G['TOTAL']:.3f}")
print(ROOT, "total", G["TOTAL"])

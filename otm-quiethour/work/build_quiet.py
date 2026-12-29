"""Build 'The quiet hour' (landscape): python3 build_quiet.py en|th [nocover] [novoice] [realign] -> otm-quiethour[-th]/
Default: AI voice (ElevenLabs Quentin / Patinya, work/voice.mp3, timed by align.py), AI label ON when posted.
"novoice": text timed at reading pace (fakealign.py), usual OTM dark-gold look, news-style post cover whose three pictures are
frames of this video (our own drawings, no AI images), so the clip can go out with the AI label off."""
import os, sys, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, f"{REPO}/otm-no/work")
import scenes_quiet, gwide, cover_news
from otm import init, G
lang = sys.argv[1]; sfx = "-th" if lang == "th" else ""
ROOT = f"{REPO}/otm-quiethour{sfx}"; SRC = f"{REPO}/otm-no{sfx}"
os.makedirs(f"{ROOT}/work", exist_ok=True); os.makedirs(f"{ROOT}/assets/audio", exist_ok=True); os.makedirs(f"{ROOT}/assets/img", exist_ok=True)
for d in ("kit", "vendor", "fonts"):
    if not os.path.isdir(f"{ROOT}/assets/{d}"): shutil.copytree(f"{SRC}/assets/{d}", f"{ROOT}/assets/{d}")
for f in ("assets/otm_emblem.png", "hyperframes.json", "package.json", "assets/img/paper_w.jpg"):
    shutil.copy(f"{SRC}/{f}", f"{ROOT}/{f}")
mix = "mix_quiet" + ("_th" if lang == "th" else "")
VOICE = "novoice" not in sys.argv[2:]          # default: AI voice (ElevenLabs, work/voice.mp3), timed by align.py
if VOICE:
    shutil.copy(f"{HERE}/quietv_{lang}.txt", f"{ROOT}/work/script.txt")
    if "realign" in sys.argv[2:] or not os.path.exists(f"{ROOT}/work/words.json") or os.path.getmtime(f"{ROOT}/work/words.json") < os.path.getmtime(f"{ROOT}/work/voice.mp3"):
        subprocess.run([sys.executable, f"{REPO}/msnr-deep/work/align.py", lang, ROOT], check=True)
else:
    subprocess.run([sys.executable, f"{HERE}/fakealign.py", lang, ROOT, "quiet"], check=True)
open(f"{ROOT}/.gitignore", "w").write(f"out*.mp4\nwork/base.wav\nassets/audio/{mix}.wav\n")
init(ROOT, lang, os.path.basename(ROOT), mix)
scenes_quiet.build()
gwide.write_wide()
if "nocover" not in sys.argv[2:]:
    pics = ["q1", "q2", "q3"]
    if lang == "th":
        cover_news.add(ROOT, "เธอไม่ได้โชคดี", "เธอแค่เงียบ", "OTM · ข้อคิด", "@mindset_th", pics)
    else:
        cover_news.add(ROOT, "SHE DIDN'T GET LUCKY", "SHE GOT QUIET", "OTM · MINDSET", "@fxzuez_28", pics)
if VOICE:   # visible "AI voice" tag, top right, whole clip (under the frame-0 cover): TikTok's on-video AI disclosure
    p = f"{ROOT}/index.html"; h = open(p).read()
    tag = "เสียง AI" if lang == "th" else "AI VOICE"
    font = "KanitC" if lang == "th" else "Montserrat"
    css = ("#aitag { position: absolute; top: 50px; right: 70px; padding: 6px 18px; border: 2px solid rgba(214,217,222,0.6); "
           f"border-radius: 20px; background: rgba(0,0,0,0.55); color: #d6d9de; font: 700 26px '{font}', sans-serif; "
           "letter-spacing: 0.12em; }")
    h = h.replace("</style>", css + "\n</style>", 1)
    h = h.replace('<div id="cover">', f'<div id="aitag">{tag}</div>\n      <div id="cover">', 1)
    open(p, "w").write(h)
open(f"{ROOT}/work/total.txt", "w").write(f"{G['TOTAL']:.3f}")
print(ROOT, "total", G["TOTAL"])

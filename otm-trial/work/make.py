"""Make one trial reel: python3 otm-trial/work/make.py <id> [prompt|nocover-only]
  prompt        print the voice prompt (spoken text) for ElevenLabs and exit
  otherwise     needs clips/<id>/voice.mp3: align -> build (no cover) -> mix (owner's music2, 4 dB under) -> render ->
                3 frames -> build with news cover -> render -> out-usermusic/<id>.mp4 (git-ignored: it holds the owner's music)"""
import os, sys, shutil, subprocess, json
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.dirname(HERE); REPO = os.path.dirname(TR)
sys.path.insert(0, HERE); sys.path.insert(0, f"{REPO}/otm-no/work")
cid = sys.argv[1]; args = sys.argv[2:]
import engine
meta, beats = engine.parse(f"{TR}/clips/{cid}.txt")
if "prompt" in args:
    print(engine.voice_prompt(beats)); sys.exit()
CD = f"{TR}/clips/{cid}"; ROOT = f"{TR}/build"; SRC = f"{REPO}/otm-no"
MUS = os.environ.get("MUS", f"{REPO}/owner-music/music2-vyzee-slowed_loop.mp3")
run = lambda *a, **k: subprocess.run(*a, check=True, **k)
assert os.path.exists(f"{CD}/voice.mp3"), "no voice.mp3"
open(f"{CD}/script.txt", "w").write(engine.script_txt(beats))
if not os.path.exists(f"{CD}/words.json") or os.path.getmtime(f"{CD}/words.json") < max(os.path.getmtime(f"{CD}/voice.mp3"), os.path.getmtime(f"{TR}/clips/{cid}.txt")):
    os.makedirs(f"{CD}/work", exist_ok=True)
    for f in ("voice.mp3", "script.txt"): shutil.copy(f"{CD}/{f}", f"{CD}/work/{f}")
    run([sys.executable, f"{REPO}/msnr-deep/work/align.py", "en", CD])
    for f in ("words.json", "marks.json"): shutil.move(f"{CD}/work/{f}", f"{CD}/{f}")
    shutil.rmtree(f"{CD}/work")

shutil.rmtree(ROOT, ignore_errors=True)
for d in ("work", "assets/audio", "assets/img"): os.makedirs(f"{ROOT}/{d}", exist_ok=True)
for d in ("kit", "vendor", "fonts"): shutil.copytree(f"{SRC}/assets/{d}", f"{ROOT}/assets/{d}")
for f in ("assets/otm_emblem.png", "hyperframes.json", "package.json", "assets/img/paper_w.jpg"): shutil.copy(f"{SRC}/{f}", f"{ROOT}/{f}")
for f in ("voice.mp3", "words.json", "marks.json", "script.txt"): shutil.copy(f"{CD}/{f}", f"{ROOT}/work/{f}")
trading = meta.get("topic", "trading") == "trading"
tagline = "OTM  ·  TRADER MINDSET" if trading else "OTM  ·  MINDSET"


def build(cover):
    code = (f"import sys; sys.path[:0]=[{HERE!r}, {REPO + '/otm-no/work'!r}]\n"
            f"import engine, gwide, cover_news\nfrom otm import init, G\n"
            f"meta, beats = engine.parse({TR + '/clips/' + cid + '.txt'!r})\n"
            f"init({ROOT!r}, 'en', 'otm-trial', 'mix_t'); engine.build(beats, {tagline!r}); gwide.write_wide()\n"
            + (f"l1, _, l2 = meta['title'].partition('|')\n"
               f"cover_news.add({ROOT!r}, l1.strip(), l2.strip(), {('OTM · TRADER MINDSET' if trading else 'OTM · MINDSET')!r}, '@fxzuez_28', ['w1','w2','w3'])\n" if cover else "")
            + f"open({ROOT + '/work/total.txt'!r}, 'w').write(str(G['TOTAL']))\n")
    run([sys.executable, "-c", code])   # fresh process: the engine keeps its scene list in module state


def render():
    env = dict(os.environ, NODE_PATH=subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip())
    run(["timeout", "900", "npx", "--yes", "hyperframes@0.8.214", "render", "-o", "out.mp4", "--quiet"], cwd=ROOT, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


build(False)
T = open(f"{ROOT}/work/total.txt").read()
D = os.path.relpath(ROOT, REPO)
run(["bash", "msnr-deep/work/mix.sh", D], cwd=REPO)
run([sys.executable, "msnr-deep/work/mix_sfx.py", D, "mix_t_sfx"], cwd=REPO)
run(["bash", ".claude/skills/news-video/scripts/add_music.sh", f"{D}/assets/audio/mix_t_sfx.wav", MUS, f"{D}/assets/audio/mix_t.wav", "4"], cwd=REPO, env=dict(os.environ, DUCK_RATIO="1.5"))
os.remove(f"{ROOT}/assets/audio/mix_t_sfx.wav")
render()
W_ = json.load(open(f"{CD}/words.json")); M_ = json.load(open(f"{CD}/marks.json"))
st = [W_[M_[b["mark"]]]["start"] + 0.3 for b in beats[:-1]] + [W_[M_["order"]]["start"] + 0.3]
mid = [st[i] + 0.75 * (st[i + 1] - st[i]) for i in range(len(st) - 1)]      # late in each beat: its prop is fully drawn
pick = [mid[1], mid[len(mid) // 2], mid[-1]] if len(mid) >= 3 else (mid * 3)[:3]
pts = pick
for n, p in enumerate(pts, 1):
    run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{p:.2f}", "-i", f"{ROOT}/out.mp4", "-frames:v", "1", "-vf", "crop=1600:900:160:130,scale=1200:-1", "-q:v", "3", f"{ROOT}/assets/img/w{n}.jpg"])
build(True)
render()
os.makedirs(f"{TR}/out-usermusic", exist_ok=True)
shutil.copy(f"{ROOT}/out.mp4", f"{TR}/out-usermusic/{cid}.mp4")
lufs = subprocess.run(["ffmpeg", "-i", f"{TR}/out-usermusic/{cid}.mp4", "-af", "loudnorm=print_format=summary", "-f", "null", "-"], capture_output=True, text=True).stderr
li = [l for l in lufs.splitlines() if "Input Integrated" in l]
print(cid, "total", T, li[0].strip() if li else "", f"-> otm-trial/out-usermusic/{cid}.mp4")

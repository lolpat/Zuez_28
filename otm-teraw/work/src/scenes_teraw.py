"""OTM news: Terafab, landscape 16:9 (1920x1080) re-layout of scenes_tera.py (same marks, same voice).
Each scene: a real photo on the left (NASA public domain / Wikimedia Commons, credited in the frame), the vertical cut's
animated drawing re-placed on the right, word-synced subtitles along the bottom. No real faces, no logos."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scenes_tera as V
from scenes_tera import *            # S, tl, K, L, colours, out, eng, REPO ...
sys.path.insert(0, f"{REPO}/otm-grid/work")
from gwide import subs_w, outro_w

# the vertical drawings, minus their own tag and subtitles (the wide frame adds its own)
V.tag_n = lambda s: None
V.eng.subs = lambda *a, **k: None

# vertical content band y 400..1300 (x 0..1080) -> right panel
K_R, TX_R, TY_R = 0.85, 965, 120 - 400 * 0.85
# no photo: centred and a bit larger
K_C, TX_C, TY_C = 0.9, 960 - 540 * 0.9, 110 - 400 * 0.9

PX, PY, PW, PH = 70, 110, 840, 800       # photo panel

PHOTOS = {   # scene -> (file, focus, credit)
    "world": ("wafer.jpg", "50% 50%", "Photo: silicon wafers · Saperaud · CC BY-SA 3.0"),
    "goal": ("racks.jpg", "40% 50%", "Photo: NASA Ames supercomputer · NASA · public domain"),
    "two": ("solar.jpg", "45% 50%", "Photo: space station solar arrays · NASA · public domain"),
    "orbit": ("cubesats.jpg", "45% 55%", "Photo: CubeSats released into orbit · NASA · public domain"),
    "cost": ("dollar.jpg", "50% 50%", "Photo: US one-dollar bill · public domain"),
    "doubt": ("sunrise.jpg", "50% 50%", "Photo: sunrise seen from orbit · NASA · public domain"),
}


def tag_w(s):
    i = s.label(90, 70, L("OTM  ·  NEWS", "OTM  ·  ข่าว"), 26, GOLD, 0, 700, 0.2, "start"); s.fade(i, s.o + 0.1, 0.4)


def photo(s, name):
    f, focus, credit = PHOTOS[name]
    cid = s.uid("cp")
    fx, fy = (float(v.rstrip("%")) / 100 for v in focus.split())
    par = f'x{"Min" if fx < 0.34 else "Max" if fx > 0.66 else "Mid"}Y{"Min" if fy < 0.34 else "Max" if fy > 0.66 else "Mid"} slice'
    g = s.raw(f'<g id="@ID@" style="opacity:0"><defs><clipPath id="{cid}"><rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="22"/></clipPath></defs>'
              f'<g clip-path="url(#{cid})"><image id="{cid}i" href="assets/photos/{f}" x="{PX}" y="{PY}" width="{PW}" height="{PH}" preserveAspectRatio="{par}"/>'
              f'<rect x="{PX}" y="{PY + PH - 70}" width="{PW}" height="70" fill="#000" opacity="0.55"/></g>'
              f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="22" fill="none" stroke="#2a3038" stroke-width="3"/>'
              f'<text x="{PX + 24}" y="{PY + PH - 26}" font-family="Montserrat" font-weight="600" font-size="22" fill="#ffffffc0">{credit}</text></g>', "ph")
    s.fade(g, s.o + 0.05, 0.5)
    # slow push-in on the picture
    tl(f'tl.fromTo("#{cid}i", {{scale: 1}}, {{scale: 1.08, transformOrigin: "{focus}", duration: {s.c - s.o:.3f}, ease: "none", immediateRender: false}}, {s.o:.3f});')


def wide(fn, o, c, name=None):
    """run the vertical scene, then re-place its drawing and add the photo, tag and subtitles"""
    fn(o, c)
    s = S.scenes[-1]
    items, s.items = s.items, []
    if name:
        photo(s, name); k, tx, ty = K_R, TX_R, TY_R
    else:
        k, tx, ty = K_C, TX_C, TY_C
    s.items.append(f'<g transform="translate({tx:.1f} {ty:.1f}) scale({k})">' + "".join(items) + "</g>")
    tag_w(s); subs_w(s, o, c)


def build():
    k = lambda m: K(m) - 0.1
    wide(V.world, 0, k("goal"), "world")
    wide(V.goal, k("goal"), k("two"), "goal")
    wide(V.two, k("two"), k("orbit"), "two")
    wide(V.orbit, k("orbit"), k("cost"), "orbit")
    wide(V.cost, k("cost"), k("doubt"), "cost")
    wide(V.doubt, k("doubt"), k("wrong"), "doubt")
    wide(V.lesson, k("wrong"), k("order"))
    outro_w(k("order"))

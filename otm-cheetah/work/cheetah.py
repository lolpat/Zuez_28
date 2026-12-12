"""OTM short "The cheetah doesn't race dogs" (EN otm-cheetah / TH otm-cheetah-th): a storybook parable.
Ten painted keyframes (Higgsfield gpt_image_2_6), each animated into a 6 s clip (grok_video_v15_lite), re-timed to its
voice beat by work/clips.py and laid full-bleed under phrase captions; ends on the Order the Market outro.
Storytelling technique (painted parable, calm narration, animal -> animal -> person -> lesson) learned from a Thai clip
the trader shared; script, pictures, animation and voice are our own."""
import json, os
from otm import *

# (first mark, mark that ends the beat, clip number)
BEATS = [("hook", "sit", 1), ("sit", "why", 2), ("why", "eagle", 3), ("eagle", "higher", 4), ("higher", "people", 5),
         ("people", "explain", 6), ("explain", "silence", 7), ("silence", "trade", 8), ("trade", "close", 9), ("close", "order", 10)]
XF = 0.4                 # crossfade between clips
CAP_SVG_Y = 1545         # caption baseline in SVG units (TikTok layout maps it to about y 1270 on screen)
GOLDC = "#f2c75c"
# Thai runs with no space that are too wide for one line: where to break them for the captions
CAP_BREAKS = {"และพยายามดึงคุณลงไปในความวุ่นวายของเขา": "และพยายามดึงคุณลงไป|ในความวุ่นวายของเขา"}


def clip_spans():
    spans = []
    for k, (a, b, n) in enumerate(BEATS):
        t0 = 0.0 if k == 0 else K(a) - XF / 2
        t1 = K(b) + XF / 2 if k < len(BEATS) - 1 else K("order") + 0.6
        spans.append(dict(n=n, t0=round(t0, 3), t1=round(t1, 3)))
    return spans


def chunks():
    """phrase captions from the aligned script tokens: a phrase ends at punctuation or a beat start;
    a phrase too wide for one line is split into balanced pieces (no one-word orphans)"""
    ws, mk = G["words"], G["marks"]
    end_i = mk["order"]
    beat_start = set(mk.values())
    phrases, cur = [], []
    for i in range(end_i):
        w = ws[i]["text"].strip()
        if not w:
            continue
        if w == "ๆ" and cur:            # Thai repeat mark belongs to the word before it
            cur[-1] = (cur[-1][0], cur[-1][1] + " ๆ")
            continue
        if i in beat_start and cur:
            phrases.append(cur); cur = []
        cur.append((i, w))
        if w[-1] in ".?!," and len(" ".join(x[1] for x in cur)) > 8:
            phrases.append(cur); cur = []
    if cur:
        phrases.append(cur)

    def width(toks):
        return tw(" ".join(x[1] for x in toks), 54, 0.02)

    def split(toks):
        if len(toks) < 2 or width(toks) <= 950:
            return [toks]
        k = min(range(1, len(toks)), key=lambda k: max(width(toks[:k]), width(toks[k:])))
        return split(toks[:k]) + split(toks[k:])

    out = []
    for ph in phrases:
        for piece in split(ph):
            text = " ".join(x[1] for x in piece)
            if len(piece) == 1 and text in CAP_BREAKS:     # one long Thai run: split it, timing by letter share
                i = piece[0][0]
                a, b = CAP_BREAKS[text].split("|")
                tb = W(i) + (WE(i) - W(i)) * len(a) / len(text)
                out += [(W(i), a, i + 1), (round(tb, 3), b, i + 1)]
            else:
                out.append((W(piece[0][0]), text, piece[-1][0] + 1))
    return out


def build():
    spans = clip_spans()
    json.dump(spans, open(os.path.join(G["ROOT"], "work", "clips.json"), "w"), indent=1)
    for k, sp in enumerate(spans):
        vid = f"v{sp['n']}"
        VIDS.append(f'<video id="{vid}" class="clip bgv" src="assets/clips/c{sp["n"]}.mp4" muted playsinline data-start="{sp["t0"]:.3f}" '
                    f'data-duration="{sp["t1"] - sp["t0"]:.3f}" data-track-index="{4 + k}"></video>')
        if k:
            tl(f'tl.fromTo("#{vid}", {{opacity: 0}}, {{opacity: 1, duration: {XF}, ease: "none", immediateRender: false}}, {sp["t0"]:.3f});')
            tl(f'tl.set("#{vid}", {{opacity: 0}}, 0);')
    last = f"v{spans[-1]['n']}"
    tl(f'tl.to("#{last}", {{opacity: 0, duration: 0.6, ease: "power1.in"}}, {K("order") - 0.1:.3f});')
    tl('tl.set("#dust", {opacity: 0}, 0);')
    tl(f'tl.to("#dust", {{opacity: 1, duration: 0.6}}, {K("order"):.3f});')

    # captions: one long scene, phrase by phrase (white, with a dark outline so they read on any painting)
    s = S(0, K("order") - 0.05, first=True)
    cs = chunks()
    gold_from = K("close") - 0.01
    for k, (t, text, _) in enumerate(cs):
        t_end = cs[k + 1][0] if k + 1 < len(cs) else K("order") - 0.1
        thai = TH() and any(0x0E00 <= ord(ch) <= 0x0E7F for ch in text)
        fam, size, weight, sp = ("Kanit", 60, 700, 0) if thai else ("Montserrat", 54, 800, 0.02)
        col = GOLDC if t >= gold_from else "#ffffff"
        i = s.add(f'<text id="@ID@" x="540" y="{CAP_SVG_Y}" text-anchor="middle" font-family="{fam}" font-weight="{weight}" font-size="{size}" '
                  f'letter-spacing="{sp}em" fill="{col}" stroke="#1a1208" stroke-width="10" stroke-linejoin="round" paint-order="stroke" '
                  f'style="opacity:0;filter:drop-shadow(0 4px 10px rgba(0,0,0,0.55))">{text}</text>', "cp")
        s.fade(i, t - 0.05, 0.25, y=8)
        tl(f'tl.to("#{i}", {{opacity: 0, duration: 0.15}}, {t_end - 0.16:.3f});')

    outro(K("order") - 0.05)

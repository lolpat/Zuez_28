# OTM website promo video: brief for the "ads" room

**Goal:** a short vertical ad that shows off orderthemarket.com: the trading journal and signal rooms for traders under our IB. It is for Instagram Reels and TikTok.

## Deliverables
- **25-second cut:** 1080×1920, 30 fps, H.264 mp4, in Thai and in English (2 files).
- **15-second cut:** the same, Thai and English. Use the hook, journal, leaderboard and CTA beats.
- **No music:** the owner adds music in the app. Never use copyrighted tracks.
  - Optional: soft UI sound effects. Only from a source you are allowed to use, and only after stating the price if it costs credits.
- **Output folder:** `social/ads/out/`.
- **Review first:** extract start, middle and end frames, look at them, and send the files to the owner for review before anything else.
- **Never post anywhere.** The owner posts manually.
  - The 4-channel language rule applies: TH goes to TikTok mindset_th and IG otm_rangsong28; EN goes to IG fxzuez_28 and TikTok zuez_28.

## Style
The style is drawn from a study of 16 trading-brand ads by an agency. Use the principles only. Do not copy their characters, layouts or look.
- **One continuous camera, no hard cuts.** Each scene morphs or glides into the next.
- **Strong opening:** a 1–2 second hook with a question that hits a real pain, then the logo reveal.
- **Real site screens, never drawn mock-ups.** The screens float in 3D (slight tilt, soft shadow, slow push-in or pan). Use a hand or cursor tap where an action happens.
- **Short text:** 2–5 words per beat, kinetic type that reveals word by word, readable with sound off.
- **Brand look:**
  - Background: black `#0b0a0b`.
  - Glow: crimson `#6D0317` / pink-red `#E52150`.
  - Accents: metallic gold `#F8E9B4 → #DCB84A → #A8832C`.
  - Fonts: Kanit for headings, IBM Plex Sans Thai for body (in `website/assets/fonts/`).
  - Logo: `brand/logo/` (use the `_transparent` versions) and `website/assets/img/mark.svg`.
- **Safe zones:** keep text inside 1080×1920 with about 220px clear at the top and bottom, so Instagram's own bars don't cover it.
- **Motion speed:** slow enough to read, never frantic.

## Rules (hard)
- **No profit claims or money-flex imagery:** no cars, watches or "we pay $X". No promises of results.
  - Neutral facts only: "every trade logged", "up and down months shown", "syncs from MT5".
- **No real member names or numbers.** Every screen in `shots/` comes from the demo accounts (Krit, Mali R., Gun, Ice…), so they are safe.
  - Don't invent other numbers.
- **No third-party brands** beyond what is already in the screens (broker logos in the journal header are fine to crop out).
- **Code, not AI video, for the UI.** Rebuilding the UI with AI generation distorts it. Animate the real screenshots with code: HTML/CSS/JS rendered frame by frame (Playwright, then ffmpeg), or any code route you prefer.
  - Any paid generation (Higgsfield, ElevenLabs) needs the price stated and the owner's "go" first.

## Script (25 s)
| s | Beat | TH on screen | EN on screen | Screen |
|---|---|---|---|---|
| 0–2 | Hook | เทรดมาทั้งเดือน… | Traded all month… | black, gold type |
| 2–4 | Hook 2 | รู้ไหมว่าพลาดตรงไหน? | know where it went wrong? | type morphs |
| 4–6 | Logo | ORDER THE MARKET | ORDER THE MARKET | gold mark glows in |
| 6–10 | Journal | ทุกเทรด อยู่ในปฏิทินเดียว | Every trade, one calendar | `*-journal.jpg`: calendar card (green and red days), push in |
| 10–14 | Why you entered | จดว่าเข้าเพราะอะไร | Write why you entered | `*-trade-popup.jpg`: the popup, cursor taps the setup field |
| 14–17 | Signals | ผลห้องสัญญาณ เปิดให้ดูทุกเดือน | Signal rooms, every month shown | `*-landing.jpg`: room table / KPIs (up and down months) |
| 17–21 | Leaderboard | แข่งกันบน Leaderboard | Climb the leaderboard | `*-leaderboard.jpg`: banner podium and rank shields |
| 21–23 | MT5 | ซิงก์จาก MT5 อัตโนมัติ | Auto-sync from MT5 | `*-journal.jpg`: the MT5 auto-sync bar under the KPIs |
| 23–25 | CTA | orderthemarket.com · ใช้ฟรีสำหรับสมาชิก IB ของเรา | orderthemarket.com · free for traders under our IB | logo + URL in gold |

## Files
- `shots/{th,en}-journal.jpg`: full journal page, 2× (calendar, KPIs, MT5 bar, equity curve, recent trades).
- `shots/{th,en}-trade-popup.jpg`: the trade note popup (setup, what happened, feelings, plan stars, tags, lesson).
- `shots/{th,en}-leaderboard.jpg`: banner podium, rank shields, table.
- `shots/{th,en}-landing.jpg`: the public landing page (hero, signal rooms, KPIs).
- `shots/{th,en}-trades.jpg` and `shots/{th,en}-signals.jpg`: extras.

All shots are 2560px wide (1280 CSS px at 2×). Crop the cards you need.

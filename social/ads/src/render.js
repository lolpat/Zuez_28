// Render the OTM promo frame by frame: Playwright screenshots piped into ffmpeg.
// Run from the repo root:
//   node social/ads/src/render.js th 25            -> social/ads/out/otm-promo-25s-th.mp4
//   node social/ads/src/render.js en 15
//   node social/ads/src/render.js th 25 --stills 1,5,8   (PNG stills to social/ads/review/)
const http = require("http");
const fs = require("fs");
const path = require("path");
const { spawn } = require("child_process");
const { chromium } = require("playwright");

const ROOT = path.resolve(__dirname, "../../..");
const lang = process.argv[2] || "th";
const cut = Number(process.argv[3] || 25);
const stillsArg = process.argv.indexOf("--stills");
const stills = stillsArg > 0 ? process.argv[stillsArg + 1].split(",").map(Number) : null;
const FPS = 30;
const STAGE = process.env.STAGE || "promo";            // STAGE=risk renders src/risk.html

const TYPES = { ".html": "text/html", ".js": "text/javascript", ".jpg": "image/jpeg", ".png": "image/png",
  ".svg": "image/svg+xml", ".woff2": "font/woff2", ".webp": "image/webp" };

function serve() {
  return new Promise((res) => {
    const srv = http.createServer((req, resp) => {
      const p = path.join(ROOT, decodeURIComponent(req.url.split("?")[0]));
      if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { resp.writeHead(404); return resp.end(); }
      resp.writeHead(200, { "Content-Type": TYPES[path.extname(p)] || "application/octet-stream" });
      fs.createReadStream(p).pipe(resp);
    }).listen(0, "127.0.0.1", () => res(srv));
  });
}

(async () => {
  const srv = await serve();
  const port = srv.address().port;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on("console", (m) => { if (m.type() === "error") console.error("page:", m.text()); });
  page.on("pageerror", (e) => console.error("pageerror:", e.message));
  await page.goto(`http://127.0.0.1:${port}/social/ads/src/${STAGE}.html`);
  const dur = await page.evaluate(async ([l, c]) => { window.setup(l, c); if (window.__ready) await window.__ready; return window.__dur; }, [lang, cut]);
  const label = `${Math.round(dur)}s`; // the long cut's length follows the voice

  if (stills) {
    const dir = path.join(ROOT, "social/ads/review");
    fs.mkdirSync(dir, { recursive: true });
    for (const t of stills) {
      await page.evaluate((x) => window.render(x), t);
      await page.screenshot({ path: path.join(dir, `${STAGE === "promo" ? "" : STAGE + "-"}${label}-${lang}-t${String(t).padStart(5, "0")}.png`) });
    }
  } else {
    const outDir = path.join(ROOT, "social/ads/out");
    fs.mkdirSync(outDir, { recursive: true });
    const out = path.join(outDir, `otm-${STAGE}-${label}-${lang}.mp4`);
    const ff = spawn("ffmpeg", ["-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-",
      "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high", "-r", String(FPS),
      "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] });
    const total = Math.round(dur * FPS);
    for (let f = 0; f < total; f++) {
      await page.evaluate((x) => window.render(x), f / FPS);
      const buf = await page.screenshot({ type: "jpeg", quality: 95 });
      if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r));
      if (f % 75 === 0) process.stdout.write(`frame ${f}/${total}\n`);
    }
    ff.stdin.end();
    await new Promise((r) => ff.on("close", r));
    console.log("wrote", out);
  }
  await browser.close();
  srv.close();
})();

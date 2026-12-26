/**
 * Reusable offline 9:16 (1080x1920) thumbnail generator using Remotion's bundled Chromium CDP.
 *
 * Update THUMBS below with your extracted hero frame paths and headlines, then run:
 *   node examples/render_thumbnails.js
 */
const fs = require("fs");
const path = require("path");
const { openBrowser } = require("@remotion/renderer");

const BROWSER_EXE = process.env.CHROME_HEADLESS_SHELL || undefined; // Optional explicit path
const FONT_URI = process.env.JOST_FONT_URI || ""; // e.g. file:///path/to/Jost.ttf

const THUMBS = [
  {
    id: "example_reel",
    img: path.resolve("./hero_frame.jpg"),
    out: path.resolve("./thumbnail_9x16.png"),
    badge: "AI TUTORIAL",
    badgeBg: "#0A84FF",
    l1: "Build Faster",
    l2: "With AI + Code",
    accent: "#0A84FF",
    sub: "Step-by-Step Workflow",
    orb1: "rgba(10,132,255,0.22)",
    orb2: "rgba(48,209,88,0.18)",
    cropPos: "50% 45%",
  },
];

function buildHtml(t) {
  const imgUri = "file:///" + t.img.replace(/\\/g, "/");
  const fontFace = FONT_URI
    ? `@font-face { font-family: "JostUI"; src: url("${FONT_URI}") format("truetype"); font-weight: 100 900; }`
    : "";
  return `<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  ${fontFace}
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1080px; height: 1920px; overflow: hidden;
    background: #F5F7FB;
    font-family: "JostUI", "Segoe UI", system-ui, sans-serif;
    position: relative;
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    gap: 38px; padding: 80px 64px;
  }
  .top-bar { position: absolute; top: 0; left: 0; right: 0; height: 14px; background: ${t.badgeBg}; }
  .orb1 { position: absolute; top: -260px; left: -240px; width: 980px; height: 980px; border-radius: 999px; background: radial-gradient(circle, ${t.orb1} 0%, transparent 68%); }
  .orb2 { position: absolute; bottom: -240px; right: -220px; width: 960px; height: 960px; border-radius: 999px; background: radial-gradient(circle, ${t.orb2} 0%, transparent 68%); }
  .badge { position: relative; z-index: 2; background: ${t.badgeBg}; color: #fff; font-size: 28px; font-weight: 800; letter-spacing: 0.1em; padding: 16px 36px; border-radius: 999px; box-shadow: 0 18px 40px -10px rgba(0,0,0,0.22); }
  .headline { position: relative; z-index: 2; text-align: center; line-height: 0.96; letter-spacing: -0.04em; }
  .l1 { font-size: 110px; font-weight: 900; color: #0E1117; }
  .l2 { font-size: 106px; font-weight: 900; color: ${t.accent}; margin-top: 6px; }
  .frame-wrap { position: relative; z-index: 2; width: 820px; height: 820px; border-radius: 46px; background: #fff; padding: 16px; box-shadow: 0 46px 96px -26px rgba(10,20,45,0.26), 0 0 0 2px rgba(14,17,23,0.06); }
  .frame-inner { width: 100%; height: 100%; border-radius: 34px; overflow: hidden; }
  .frame-inner img { width: 100%; height: 100%; object-fit: cover; object-position: ${t.cropPos}; display: block; }
  .sub-pill { position: relative; z-index: 2; background: #0E1117; color: #fff; font-size: 36px; font-weight: 800; padding: 20px 48px; border-radius: 999px; box-shadow: 0 22px 48px -12px rgba(0,0,0,0.28); }
</style>
</head>
<body>
  <div class="top-bar"></div><div class="orb1"></div><div class="orb2"></div>
  <div class="badge">${t.badge}</div>
  <div class="headline"><div class="l1">${t.l1}</div><div class="l2">${t.l2}</div></div>
  <div class="frame-wrap"><div class="frame-inner"><img src="${imgUri}" /></div></div>
  <div class="sub-pill">${t.sub}</div>
</body>
</html>`;
}

(async () => {
  const browser = await openBrowser("chrome-headless-shell", {
    logLevel: "error",
    ...(BROWSER_EXE ? { browserExecutable: BROWSER_EXE } : {}),
  });
  try {
    const page = await browser.newPage({ logLevel: "error", browserInstance: browser });
    await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });
    const client = page._client();
    for (const t of THUMBS) {
      const tmpHtml = path.resolve(`./.tmp_${t.id}.html`);
      fs.writeFileSync(tmpHtml, buildHtml(t), "utf-8");
      await page.goto({ url: "file:///" + tmpHtml.replace(/\\/g, "/"), timeout: 30000 });
      await new Promise((r) => setTimeout(r, 250));
      const res = await client.send("Page.captureScreenshot", {
        format: "png",
        clip: { x: 0, y: 0, width: 1080, height: 1920, scale: 1 },
      });
      const b64 = (res && (res.data || (res.value && res.value.data))) || "";
      fs.writeFileSync(t.out, Buffer.from(b64, "base64"));
      fs.unlinkSync(tmpHtml);
      console.log("Saved:", t.out);
    }
  } finally {
    await browser.close({ silent: true });
  }
})();

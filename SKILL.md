---
name: jeet-tech-ai-tuts
description: >-
  Jeet-Tech-AI-Tuts Skill — create crisp, Apple-keynote-inspired 9:16 vertical tech & AI
  tutorial, comparison, and explainer videos built in Remotion (React + TypeScript) over a
  consistent, airy Light canvas (#F5F7FB with softly drifting blue #C7DCFF & mint #D1FAE5
  ambient blobs, #0A84FF electric blue hero accent, #FFFFFF rounded UI cards, soft shadows,
  variable Jost geometric UI + JetBrains Mono code typography). Syncs animations, UI cursor
  interactions, and sleek Hinglish/English pill captions to a voiceover MP3 via Whisper word
  timestamps + silencedetect, layers subtle procedural SFX (whooshes, clicks, pops, impacts,
  ducked synth bed) normalized via FFmpeg, and encodes cleanly via JPEG sequence + system
  FFmpeg on Windows. Use whenever the user asks for "Jeet-Tech-AI-Tuts", a clean Light-mode
  AI/tech comparison or tutorial Short/Reel, a voiceover-synced SaaS UI explainer video, or
  to replicate the Antigravity vs Claude Light-mode motion reel style.
---

# Jeet-Tech-AI-Tuts (`jeet-tech-ai-tuts`)

Create high-trust, phone-readable **9:16 vertical (`1080×1920`, `30 fps`) tech & AI tutorial / comparison Reels & Shorts** with an ultra-clean, consistent **Apple Light-mode UI canvas** built in **Remotion + React**, synced frame-accurately to a user's voiceover.

---

## 1. Visual Signature (Non-Negotiable Rules)

1. **Consistent Light Canvas (No Dark/Light Flashing)**
   - Keep the background **uniform Light across the entire video**: `#F5F7FB`.
   - Layer two soft, slowly drifting ambient `DriftBlob`s **outside** `<MotionBlur>` so gradients never band:
     - Top-left: `#C7DCFF` (`1150 px`, `opacity: 0.78`, `period: 260 f`)
     - Bottom-right: `#D1FAE5` (`980 px`, `opacity: 0.58`, `period: 310 f`)
   - Top edge progress bar: `7 px` height, `#0A84FF`.
2. **Color Palette**
   - **Primary Accent (Hero / Product):** `#0A84FF` (Electric Blue) & `#4F46E5` (Indigo secondary)
   - **Positive / Free / Verified Pill:** `#30D158` (text `#15803D` on soft green tints)
   - **Warning / Burn / Locked:** `#FF453A` (only inside quota-burn or error bars)
   - **Competitor Badge (Optional Secondary):** `#D97757` on `#FBECE6` (used *strictly* for competitor cards)
   - **Cards:** `#FFFFFF`, `border-radius: 30–44 px`, `border: 1.5px solid rgba(14,17,23,0.08)`, shadow `0 40px 80px -30px rgba(10,20,45,0.18), 0 14px 28px -14px rgba(10,20,45,0.08)`
   - **Ink / Muted:** `#0E1117` (primary headlines), `#6B7280` (subtitles/meta)
3. **Typography (100% Offline, Crisp Local Fonts)**
   - **UI & Headlines:** `Jost` variable TTF (`font-weight: 100 900`, tight tracking `-0.03em` to `-0.04em`).
   - **Code / Terminal / URLs:** `JetBrains Mono` TTF (`font-weight: 100 800`).
   - Load locally via `@font-face` + `staticFile("fonts/...")` so rendering never depends on external CDN access. Always call `useFontsReady()` at the top of compositions that measure text.
4. **Layout & Safe Zones (`1080×1920`)**
   - Keep hero cards `≤ 900 px` wide (`90 px` clean side margins at zoom `1.0`).
   - Always reserve the lower `~220–300 px` (`bottom: 135 px`) for the frosted-white **Caption Pill** (`rgba(255,255,255,0.86)`, `backdrop-filter: blur(16px)`, `36 px` bold Hinglish/English phrases with the key word highlighted in `#0A84FF`).
   - Keep **one clear visual hero per beat** at optical center (`paddingBottom: 220`).
5. **Camera Discipline (Critical Long-Video Gotcha!)**
   - **Do NOT use global `drift.zoomPerSec > 0` inside `CameraRig` on videos longer than ~20 s!** `CameraRig` multiplies zoom by `1 + zoomPerSec * (globalFrame / fps)`, which balloons to `2x+` and crops edges late in a 60–90 s reel.
   - Instead, set `drift={{ zoomPerSec: 0 }}` and supply **scene-local `keys`** (`zoom: 0.96 → 1.04`) with `EASE_PRO.drift` for smooth, subtle continuous push-in that never clips card edges.
    - Wrap `StackLines` in a fixed-height `position: relative` container so it never stacks behind sibling flex cards.
   - Wrap `SwapLine` inside `display: "flex", justifyContent: "center", width: "100%"` so swapped headlines stay dead-center.
   - **Multi-line prompt boxes:** `<TypeLine>` sets `whiteSpace: "nowrap"` and overflows rounded cards on longer sentences. For multi-line prompts, slice the string manually inside a normal wrapping `<div>` with a blinking `|` caret.
   - **Progress bar text contrast:** Whenever centered white text (e.g., `Generating… 33%`) sits inside a filling bar, use a dark slate unfilled track (`#0F172A`) so text remains crisp across both filled and unfilled halves.
6. **Text & Interaction Variety**
   - Vary text techniques across beats (never repeat identically back-to-back): `LiquidIn`, `Decode`, `WordIn`, `StackLines`, `WipeReveal`, `WaveNumber`, `WheelPicker`, `SwapLine`, `TypeLine`, `PixelGather`.
   - Use realistic micro-interactions on key beats: `MacCursor` gliding in on a curved arc (`bend: 0.2`), clicking toggles/buttons (`click: true/false` booleans) with `ClickRing` + `pressScale`.

---

## 2. Standard Scene Structure (~60–100 s Tech/AI Explainer)

| Beat | Visual Pattern |
|---|---|
| **Hook (0–8 s)** | Stacked bold question (`LiquidIn` + `Decode`) + VS split card → smooth reveal of the hero logo + ring draw + `PixelGather` |
| **Feature 01** | `SectionBadge("01", ...)` + morphing card (locked/limited state → expands smoothly to unlocked options + cursor toggle click) |
| **Feature 02** | Problem/waste bar (`HIGH BURN`) → morphs into 2-node flow diagram with animated connector beam + `WaveNumber` stat |
| **Feature 03** | Minimalist starting card → pulls back into a 2-column **Bento Grid** highlighting 4–5 capabilities/surfaces sequentially |
| **Feature 04** | Stacked live-capability cards: parallel progress bars, dashed sandbox terminal, mini browser window (`localhost:3000`) with cursor click → `UI VERIFIED ✓`, `WheelPicker` schedule card |
| **Value / Pricing** | Giant animated `WaveNumber` (`$20 → $0`), popping green-checked pills, side-by-side comparison cards |
| **Outro & CTA** | Orbiting hero mark + `SwapLine` summary statement + side-by-side voting pills + gently pulsing **`Comment Below 👇`** CTA button |

---

## 3. End-to-End Production Workflow

1. **Audio Analysis (Exact Frame Sync)**
   - Measure duration with `ffprobe`.
   - Extract word-level timestamps using `whisper` (`word_timestamps=True`, matching language e.g. `hi` for Hinglish or `en`) cross-checked with `ffmpeg -af silencedetect=n=-32dB:d=0.18`.
   - Build `timing.ts` containing `BEATS` constants (frames @ 30 fps) and short 2–6 word `CAPTIONS` chunks (`from`, `to`, `text`, optional `accent` word).
2. **Remotion Project Setup**
   - Reuse the workspace's existing Remotion project (`motion-pro` kit from `ui-animation` skill).
   - Patch `src/motion-pro/theme.ts` to use local bundled `Jost.ttf` and `JetBrainsMono.ttf` in `public/fonts/` via `staticFile`.
   - Set `defaultProps={{ mb: 1, includeAudio: false }}` when muxing audio via system FFmpeg.
3. **Subtle Voice-First Procedural Audio Mix (`build_audio.py`)**
   - Pure NumPy + `wave` (no `scipy` required!):
     - Decode voiceover to mono 44.1 kHz WAV.
     - Generate soft band-limited **whooshes** (start 3 frames before transitions; clamp `np.maximum(0.0, np.sin(np.pi * t)) ** 1.6` to prevent `NaN`), crisp UI **clicks**, gentle pitch-swept **pops**, and subtle sub **impacts**.
     - Add a very quiet, warm glassy synth chord bed that **ducks automatically** whenever voice RMS is active.
     - Normalize final mix to **`-14 LUFS`, true peak `≤ -1.0 dBTP`** via `ffmpeg -af loudnorm=I=-14:TP=-1.0:LRA=9`.
4. **Verify Layout Before Full Render**
   - Run `npx tsc --noEmit` (must return 0 errors).
   - Bundle once with `npx remotion bundle` and render 6–9 representative stills (`npx remotion still`) across every scene.
   - Visually inspect every still for edge clipping, overlap, centering, contrast, and caption legibility. Fix before rendering full video.
5. **Render & Mux (Windows Sandbox-Safe Pipeline)**
   - If Remotion's bundled `ffmpeg.exe` / `ffprobe.exe` crashes with exit code `3221225477`, bypass it completely:
     1. Render frames as a high-quality JPEG sequence with parallel workers:
        `npx remotion render src/index.ts <CompId> <seqDir> --sequence --image-format=jpeg --jpeg-quality=94 --concurrency=6 --timeout=120000 --log=error`
     2. Encode + mux with **system FFmpeg**:
        `ffmpeg -y -framerate 30 -start_number 0 -i "<seqDir>\element-%04d.jpeg" -i "public\<mix>.wav" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "<out>.mp4"`
   - Save every new revision to a **new MP4 filename** (avoid locked-file overwrites).
6. **Final QA**
   - Verify stream specs (`1080×1920`, `30/1`, `aac 44100 Hz stereo`, duration matches voiceover + ~1.5 s breathing room) via `ffprobe`.
   - Run `ui-animation/scripts/energy.py` to confirm zero blank/solid-color runs (`solid-color runs (>=2f): []`).
   - Confirm audio loudness and zero clipping.
7. **Embedding Live Reference Videos (Synced Tutorials)**
   - Do **not** mount `<Video src={...}>` inside Remotion on Windows when bundled FFmpeg crashes (`3221225477`).
   - Instead, extract 30 fps JPEG sequences (`540×960`, `-q:v 4`) and key scene/chapter thumbnails (`360×640`, `-q:v 3`) with **system FFmpeg** into `public/<ref_name>/`.
   - Play them frame-accurately inside rounded phone mockups using `<Img src={staticFile(...)} />` indexed by clamped local frame (`Math.max(1, Math.min(total, Math.floor(localFrame) + 1))`), paired with animated edge callout pills synced to each spoken phrase and 2×2 / 4×2 real storyboard grids.
8. **Matching 9:16 Cover Thumbnails & PDF Exports (Offline CDP)**
   - Reuse Remotion's already-downloaded `chrome-headless-shell.exe` via `openBrowser("chrome-headless-shell", { browserExecutable })` and `const client = page._client()` (no extra downloads, works inside sandbox).
   - **Thumbnails (`1080×1920`):** Extract 1 clean hero frame per MP4 with FFmpeg, render styled HTML/CSS covers (same `#F5F7FB` canvas + accent radial glows + bold `Jost` hook headline + rounded bezel frame + bottom sub-hook pill centered inside the Reels/Shorts grid crop zone), and capture via `Page.captureScreenshot` (note: read `res.data || res.value?.data`). Keep `object-position` centered so top pill edges don't sliver-clip inside the crop.
   - **PDFs:** Capture styled HTML via `Page.printToPDF` (`scale: 0.80`, `printBackground: true`, `preferCSSPageSize: false`) and read base64 from `res.value.data`.

---

## 4. Delivering to the User
Return clickable `file://` links to:
- Final `.mp4`
- Voiceover / script
- Remotion composition source

Include concise specs (resolution, fps, duration, size, LUFS/peak), a 1-line-per-scene summary, and any honest QA notes.

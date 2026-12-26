# Jeet-Tech-AI-Tuts

A reusable AI agent skill for creating crisp, Apple-keynote-inspired **9:16 vertical (`1080×1920`, `30 fps`) tech & AI tutorial, comparison, and explainer Reels/Shorts** using **Remotion (React + TypeScript)**, **Whisper**, **NumPy**, and **FFmpeg**.

---

## Visual Style Signature

- **Canvas:** Consistent airy Light background (`#F5F7FB`) with softly drifting pastel blue (`#C7DCFF`) and mint (`#D1FAE5`) ambient blobs
- **Cards:** Pure white (`#FFFFFF`) rounded UI cards (`30–44 px` radius) with subtle border and layered soft shadows
- **Accents:** Electric Blue (`#0A84FF`), Indigo (`#4F46E5`), Verified Green (`#30D158` / `#15803D`), Warning Red (`#FF453A`)
- **Typography:** Offline local `Jost` (variable `100–900`) + `JetBrains Mono`
- **Captions:** Frosted-white Hinglish/English pill captions (`bottom: 135 px`) with highlighted keywords
- **Audio:** Voice-first procedural SFX (whooshes, clicks, pops, impacts) + auto-ducked synth bed normalized to `-14 LUFS`, `≤ -1.0 dBTP`

---

## What This Skill Includes

- [`Jeet-Tech-AI-Tuts.md`](./Jeet-Tech-AI-Tuts.md) — Complete skill specification
- [`SKILL.md`](./SKILL.md) — Agent-discoverable copy for direct installation
- [`examples/build_audio.py`](./examples/build_audio.py) — Pure NumPy SFX & ducked synth bed mixer (no SciPy required)
- [`examples/render_thumbnails.js`](./examples/render_thumbnails.js) — Offline Chromium CDP `1080×1920` 9:16 cover thumbnail generator
- [`LICENSE`](./LICENSE) — MIT License
- [`.gitignore`](./.gitignore) — Clean defaults excluding rendered media & `node_modules`

---

## Install as an Antigravity Skill

Copy `SKILL.md` into your global skills directory:

**Windows (PowerShell):**
```powershell
New-Item -ItemType Directory -Path "$env:USERPROFILE\.gemini\config\skills\jeet-tech-ai-tuts" -Force
Copy-Item ".\SKILL.md" "$env:USERPROFILE\.gemini\config\skills\jeet-tech-ai-tuts\SKILL.md" -Force
```

**macOS / Linux:**
```bash
mkdir -p ~/.gemini/config/skills/jeet-tech-ai-tuts
cp ./SKILL.md ~/.gemini/config/skills/jeet-tech-ai-tuts/SKILL.md
```

Then ask your agent: *"Use Jeet-Tech-AI-Tuts with this voiceover."*

---

## Requirements

- **Node.js** 18+ with a Remotion 4.x project (`remotion`, `react`, `react-dom`)
- **Python** 3.9+ with `numpy` and `openai-whisper` (for word timestamps)
- **FFmpeg / FFprobe** installed on your system `PATH`
- Optional local fonts: `Jost.ttf` (variable) and `JetBrainsMono.ttf` placed in `public/fonts/`

---

## Core Workflow Summary

1. Analyze voiceover duration & pauses via `ffprobe` + `ffmpeg silencedetect` + Whisper word timestamps.
2. Build modular Light-mode scenes in Remotion (scene-local `CameraRig` keys, wrapped multi-line prompt boxes, `#0F172A` high-contrast progress tracks).
3. Embed live reference MP4s safely as 30 fps JPEG sequences rendered with `<Img />`.
4. Generate a voice-first procedural SFX mix (`examples/build_audio.py`) normalized to `-14 LUFS`.
5. Type-check (`npx tsc --noEmit`) and visually inspect key stills before full render.
6. Render JPEG sequence (`--sequence`) and encode/mux with system FFmpeg (`libx264 -crf 18 -pix_fmt yuv420p` + `aac 192k`).
7. Generate matching `1080×1920` grid-safe thumbnails (`examples/render_thumbnails.js`).

---

## License

MIT License — see [LICENSE](./LICENSE).

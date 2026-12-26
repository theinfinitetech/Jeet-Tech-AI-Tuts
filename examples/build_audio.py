"""
Reusable pure-NumPy voice-first SFX + ducked synth bed mixer for Jeet-Tech-AI-Tuts.
Requires only Python 3.9+, numpy, and system FFmpeg on PATH (no scipy needed).

Usage:
  python build_audio.py voiceover.mp3 out_mix.wav 45.0
"""
import subprocess
import sys
import wave
from pathlib import Path
import numpy as np

SR = 44100
FPS = 30.0


def fft_bandpass(x: np.ndarray, lo_hz: float, hi_hz: float) -> np.ndarray:
    spec = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(len(x), d=1.0 / SR)
    mask = ((freqs >= lo_hz) & (freqs <= hi_hz)).astype(np.float32)
    return np.fft.irfft(spec * mask, n=len(x)).astype(np.float32)


def add_sig(buf: np.ndarray, start_sec: float, sig: np.ndarray, gain: float = 1.0) -> None:
    i0 = max(0, int(start_sec * SR))
    i1 = min(len(buf), i0 + len(sig))
    if i1 > i0:
        buf[i0:i1] += sig[: i1 - i0] * gain


def make_whoosh(rng: np.random.Generator, dur: float = 0.35, f_lo: float = 190, f_hi: float = 1900) -> np.ndarray:
    m = int(dur * SR)
    t = np.linspace(0, 1, m, dtype=np.float32)
    noise = rng.standard_normal(m).astype(np.float32)
    lo = fft_bandpass(noise, f_lo, f_hi * 0.45)
    hi = fft_bandpass(noise, f_hi * 0.35, f_hi)
    # Clamp sine to >= 0 to prevent floating-point NaN at t=1.0
    sig = (lo * (1 - t) + hi * t) * (np.maximum(0.0, np.sin(np.pi * t)) ** 1.6)
    return sig / (np.max(np.abs(sig)) + 1e-8)


def make_pop(freq: float = 580, dur: float = 0.09) -> np.ndarray:
    m = int(dur * SR)
    t = np.linspace(0, dur, m, dtype=np.float32)
    f = freq * (1.0 + 0.85 * np.exp(-t * 58.0))
    sig = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 44.0) * (1 - np.exp(-t * 900.0))
    return sig / (np.max(np.abs(sig)) + 1e-8)


def make_click(rng: np.random.Generator, dur: float = 0.038) -> np.ndarray:
    m = int(dur * SR)
    t = np.linspace(0, dur, m, dtype=np.float32)
    hi = fft_bandpass(rng.standard_normal(m).astype(np.float32), 1500, 5200)
    sig = hi * np.exp(-t * 165.0) + 0.55 * np.sin(2 * np.pi * 1180 * t) * np.exp(-t * 145.0)
    return sig / (np.max(np.abs(sig)) + 1e-8)


def make_impact(dur: float = 0.40) -> np.ndarray:
    m = int(dur * SR)
    t = np.linspace(0, dur, m, dtype=np.float32)
    f = 46.0 + 115.0 * np.exp(-t * 25.0)
    sig = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9.0)
    return sig / (np.max(np.abs(sig)) + 1e-8)


def build_mix(vo_path: str, out_wav: str, total_sec: float, whoosh_frames=None, pop_events=None, click_frames=None, impact_frames=None) -> None:
    n = int(SR * total_sec)
    tmp_vo = Path(out_wav).with_suffix(".tmp_vo.wav")
    tmp_raw = Path(out_wav).with_suffix(".tmp_raw.wav")

    subprocess.run(
        ["ffmpeg", "-y", "-i", vo_path, "-ac", "1", "-ar", str(SR), "-sample_fmt", "s16", str(tmp_vo)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    with wave.open(str(tmp_vo), "rb") as wf:
        vo_int = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    vo = vo_int.astype(np.float32) / 32768.0
    vo = np.pad(vo, (0, max(0, n - len(vo))))[:n]

    # RMS voice activity envelope for automatic bed ducking
    env_win = int(SR * 0.08)
    vo_rms = np.sqrt(np.convolve(vo ** 2, np.ones(env_win, dtype=np.float32) / env_win, mode="same") + 1e-8)
    vo_active = np.clip((vo_rms - 0.015) / 0.08, 0.0, 1.0)

    rng = np.random.default_rng(42)
    sfx = np.zeros(n, dtype=np.float32)
    bed = np.zeros(n, dtype=np.float32)

    # Warm minimal synth pad bed (Cmaj / Fmaj7 / Cmaj7)
    chord_freqs = [130.81, 196.00, 261.63, 329.63]
    tt = np.linspace(0, total_sec, n, dtype=np.float32)
    pad = sum(0.25 * np.sin(2 * np.pi * fr * tt) for fr in chord_freqs)
    fade = min(int(SR * 1.0), n // 4)
    env = np.ones_like(tt)
    env[:fade] = np.linspace(0, 1, fade)
    env[-fade:] = np.linspace(1, 0, fade)
    bed += pad * env * 0.055 * (1.0 - 0.58 * vo_active)

    # Synced SFX cues (whooshes start 3 frames before transition cut)
    for fr in whoosh_frames or []:
        add_sig(sfx, (fr - 3) / FPS, make_whoosh(rng), gain=0.14)
    for fr, hz in pop_events or []:
        add_sig(sfx, fr / FPS, make_pop(hz), gain=0.09)
    for fr in click_frames or []:
        add_sig(sfx, fr / FPS, make_click(rng), gain=0.15)
    for fr in impact_frames or []:
        add_sig(sfx, fr / FPS, make_impact(), gain=0.17)

    mix = np.clip(vo + sfx * 0.72 + bed * 0.65, -0.99, 0.99)
    with wave.open(str(tmp_raw), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((mix * 32767.0).astype(np.int16).tobytes())

    subprocess.run(
        ["ffmpeg", "-y", "-i", str(tmp_raw), "-af", "loudnorm=I=-14:TP=-1.0:LRA=9", "-ar", str(SR), "-ac", "2", out_wav],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    tmp_vo.unlink(missing_ok=True)
    tmp_raw.unlink(missing_ok=True)
    print(f"Mix ready: {out_wav}")


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python build_audio.py <voiceover.mp3> <out_mix.wav> <duration_sec>")
        sys.exit(1)
    build_mix(
        sys.argv[1],
        sys.argv[2],
        float(sys.argv[3]),
        whoosh_frames=[180, 420, 720],
        pop_events=[(240, 580), (500, 680)],
        click_frames=[600],
        impact_frames=[18],
    )

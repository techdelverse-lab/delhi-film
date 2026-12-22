#!/usr/bin/env python3
"""Mix narration + music bed + synthesized hits/whooshes for EP2.

  python3 mix_audio.py --music <file> --cues cues.json --t1 70 --out out.wav

cues.json: [{"t": 2.45, "k": "boom"}, {"t": 13.4, "k": "whoosh"}, {"t": 7.7, "k": "tick"}, {"t": 15.0, "k": "hit"}]
Music is ducked under speech (from audio/timing.json) and faded at the ends. Everything is synthesized,
nothing sampled, so nothing to license.
"""
import argparse, json, subprocess, numpy as np, pathlib

SR = 48000
HERE = pathlib.Path(__file__).resolve().parent.parent


def load(path, t1):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-t", str(t1), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    out = np.zeros((int(t1 * SR), 2), np.float32)
    out[:min(len(a), len(out))] = a[:len(out)]
    return out


def rng(seed):
    return np.random.default_rng(seed)


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)


def boom(seed):
    n = int(2.6 * SR); t = np.arange(n) / SR
    f = 38 + 50 * np.exp(-t * 9)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .004, .55)
    nz = rng(seed).standard_normal(n); nz = np.convolve(nz, np.ones(60) / 60, 'same') * env(n, .002, .12) * .5
    return np.stack([s + nz, s + nz], 1) * .9


def hit(seed):
    n = int(1.2 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * (70 + 120 * np.exp(-t * 30)) * t) * env(n, .002, .25)
    nz = rng(seed).standard_normal(n) * env(n, .001, .04) * .35
    return np.stack([s + nz, s + nz], 1) * .8


def whoosh(seed, dur=1.1):
    n = int(dur * SR); x = np.linspace(0, 1, n)
    nz = rng(seed).standard_normal((n, 2))
    # moving low-pass: blend of two smoothings, louder in the middle
    k1 = np.convolve(nz[:, 0], np.ones(48) / 48, 'same'); k2 = np.convolve(nz[:, 1], np.ones(48) / 48, 'same')  # dark, soft air
    sh = np.sin(np.pi * x) ** 2.2
    pan = 0.5 + 0.45 * np.sin(np.pi * (x - .5))
    return np.stack([k1 * sh * (1 - pan) * 2, k2 * sh * pan * 2], 1) * .3


def tick(seed):
    n = int(.05 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * 2400 * t) * env(n, .0005, .008)
    return np.stack([s, s], 1) * .25


def riser(seed, dur=2.0):
    n = int(dur * SR); t = np.arange(n) / SR; x = t / dur
    f = 180 + 900 * x ** 2
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * x ** 2 * .3
    nz = rng(seed).standard_normal(n) * x ** 3 * .15
    return np.stack([s + nz, s + nz], 1)


GEN = {"boom": boom, "hit": hit, "whoosh": whoosh, "tick": tick, "riser": riser}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--music"); ap.add_argument("--cues"); ap.add_argument("--t0", type=float, default=0)
    ap.add_argument("--t1", type=float, required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--music-db", type=float, default=-17); ap.add_argument("--duck-db", type=float, default=-9)
    a = ap.parse_args()
    T = a.t1
    voice = load(HERE / "audio/narration.m4a", T)
    mix = voice.copy()
    if a.music:
        mus = load(a.music, T)
        segs = json.load(open(HERE / "audio/timing.json"))["segments"]
        g = np.zeros(len(mus), np.float32)
        for s in segs:
            i0, i1 = int(max(0, s["start"] - .25) * SR), int(min(T, s["end"] + .3) * SR)
            if i0 < len(g): g[i0:i1] = 1
        k = int(.35 * SR); c = np.concatenate([[0], np.cumsum(g, dtype=np.float64)]); idx = np.arange(len(g)); lo = np.clip(idx - k // 2, 0, len(g)); hi = np.clip(idx - k // 2 + k, 0, len(g)); g = ((c[hi] - c[lo]) / k).astype(np.float32)  # smooth ducking (moving average)
        gain = 10 ** ((a.music_db + a.duck_db * g) / 20)
        fade = np.minimum(1, np.arange(len(mus)) / (1.5 * SR)) * np.minimum(1, (len(mus) - np.arange(len(mus))) / (2.5 * SR))
        mix += mus * (gain * fade)[:, None]
    if a.cues:
        for i, c in enumerate(json.load(open(a.cues))):
            if not (a.t0 <= c["t"] < T): continue
            s = GEN[c["k"]](i + 7) * 10 ** (c.get("db", 0) / 20)
            st = int(c["t"] * SR); en = min(len(mix), st + len(s))
            mix[st:en] += s[:en - st]
    peak = np.abs(mix).max()
    if peak > .98: mix *= .98 / peak
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af",
                    "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), a.out], input=mix.astype(np.float32).tobytes(), check=True)
    print("wrote", a.out)


if __name__ == "__main__":
    main()

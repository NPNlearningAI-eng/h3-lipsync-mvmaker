"""Map an audio clip for H3 lip sync prompts.

Usage:
  python audio_map.py <audio> [--start S] [--end E] [--bpm BPM] [--phase P]

Prints: duration, the H3 frame count (17k+5 grid at 24 fps), a loudness
envelope every 0.1 s (find breaths / sung words), low-band onsets (kick-like
hits), an estimated BPM and beat grid, and beat marks relative to --start so
they can be pasted into a prompt as 00:0S.mmm.

Reads any format PyAV can open. Always resamples to mono float, because
decoding s32 / multichannel WAV frames directly gives a wrong timeline.
Needs: av, numpy, scipy.
"""
import argparse
import math

import av
import numpy as np
from scipy.signal import butter, find_peaks, sosfilt

SR = 22050


def load(path):
    out = []
    with av.open(path) as c:
        rs = av.AudioResampler(format="flt", layout="mono", rate=SR)
        for frame in c.decode(audio=0):
            for f in rs.resample(frame):
                out.append(f.to_ndarray().reshape(-1))
        for f in rs.resample(None) or []:
            out.append(f.to_ndarray().reshape(-1))
    return np.concatenate(out).astype(np.float32)


def h3_frames(seconds):
    n = max(5, round(seconds * 24))
    k = math.ceil((n - 5) / 17)
    return 17 * k + 5


def env(x, hop):
    n = len(x) // hop
    return np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(axis=1) + 1e-12)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float, default=None)
    ap.add_argument("--bpm", type=float, default=None, help="known BPM (skips estimation)")
    ap.add_argument("--phase", type=float, default=None, help="time of one beat in the full song")
    a = ap.parse_args()

    y = load(a.audio)
    total = len(y) / SR
    end = a.end if a.end else total
    seg = y[int(a.start * SR): int(end * SR)]
    dur = len(seg) / SR
    fr = h3_frames(dur)
    print(f"file {total:.3f}s | segment {a.start:.2f}-{end:.2f} = {dur:.3f}s")
    print(f"H3 frames: {fr} ({fr / 24:.3f}s, last frame at {(fr - 1) / 24:.3f}s)")

    hop = int(0.02 * SR)
    full = env(seg, hop)
    low = env(sosfilt(butter(4, 150, "low", fs=SR, output="sos"), seg), hop)
    onset = np.maximum(0, np.diff(low))
    peaks, _ = find_peaks(onset, height=onset.max() * 0.25, distance=int(0.2 / 0.02))
    times = (peaks + 1) * 0.02

    print("\nloudness every 0.1s (dB, relative to segment peak):")
    pk = full.max()
    for i in range(0, len(full), 5):
        db = 20 * np.log10(max(full[i] / pk, 1e-4))
        print(f"{i * 0.02:6.2f} {db:6.1f} {'#' * int(max(0, db + 40) / 2)}")

    print("\nlow-band onsets in clip time (s, strength):")
    for p, t in zip(peaks, times):
        print(f"  {t:6.2f}  {onset[p] / onset.max():.2f}")

    bpm = a.bpm
    if bpm is None and len(times) > 3:
        ac = np.correlate(onset - onset.mean(), onset - onset.mean(), "full")[len(onset) - 1:]
        lags = np.arange(len(ac)) * 0.02
        ok = (lags > 60 / 180) & (lags < 60 / 60)
        if ok.any():
            lag = lags[ok][np.argmax(ac[ok])]
            bpm = 60 / lag
    if bpm:
        beat = 60 / bpm
        if a.phase is not None:
            first = (a.phase - a.start) % beat
        else:
            # pick the grid phase that collects the most low-band onset energy
            best, first = -1.0, 0.0
            for ph in np.arange(0, beat, 0.01):
                idx = (np.arange(ph, dur, beat) / 0.02).astype(int) - 1
                idx = idx[(idx >= 0) & (idx < len(onset))]
                score = sum(onset[max(0, i - 2): i + 3].max() for i in idx) if len(idx) else 0
                if score > best:
                    best, first = score, ph
        grid = np.arange(first, dur, beat)
        src = "given" if a.bpm else "ESTIMATED from a short clip, often off by a ratio; measure the full mix once and pass --bpm/--phase"
        print(f"\nBPM {bpm:.2f} [{src}] (beat {beat:.3f}s, bar {4 * beat:.3f}s)")
        print("beat marks in clip time:", ", ".join(f"00:{t:06.3f}" for t in grid))


if __name__ == "__main__":
    main()

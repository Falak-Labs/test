#!/usr/bin/env python3
"""The hard word said slowly, part by part, made from the take of the whole word said normally.

The English voice says the word once, the right way ("Sugar."). This cuts that take at its syllable breaks (the
quietest moments between its loud ones), slows each part down without changing its pitch and puts a pause between
them: "Shu ... gar". Every sound is the voice's own, so a part can never be read wrong, as a spelled-out part
("Shoog... er.") sometimes was.

  slow_parts(y, n)                    -> (audio, [[start, end] of each part in the audio, seconds], [cut times in y])
  python3 slow.py <take.mp3> <parts> <out.wav> [cut=0.33,...]     prints where it cut and writes the slow version
"cut=" gives the break times by hand (seconds from the start of the take) when the quietest moments are not the
syllable breaks (a word with no stop between its syllables)."""
import subprocess, sys
import numpy as np

SR = 48000
HOP = SR // 200           # 5 ms


def envelope(y):
    n = len(y) // HOP
    e = np.sqrt((y[:n * HOP].reshape(n, HOP) ** 2).mean(1) + 1e-12)
    k = np.hanning(9); k /= k.sum()
    return np.convolve(e, k, "same")


def breaks(y, n):
    """The n-1 deepest valleys of loudness inside the word, at least 90 ms apart and away from its edges."""
    es = envelope(y)
    on = np.flatnonzero(es > 0.06 * es.max())
    i0, i1 = on[0], on[-1]
    L = i1 - i0
    cand = []
    for i in range(i0 + max(8, int(0.12 * L)), i1 - max(8, int(0.12 * L))):
        if es[i] <= es[i - 1] and es[i] <= es[i + 1]:
            prom = min(es[i0:i].max(), es[i:i1 + 1].max()) - es[i]
            cand.append((prom, i))
    cuts = []
    for prom, i in sorted(cand, reverse=True):
        if all(abs(i - c) >= 18 for c in cuts):
            cuts.append(i)
        if len(cuts) == n - 1:
            break
    return sorted(cuts), i0, i1, es


def stretch(seg, tempo):
    for af in (f"rubberband=tempo={tempo}:transients=smooth:formant=preserved", f"atempo={tempo}"):
        r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af, "-f", "f32le", "-"],
                           input=seg.astype(np.float32).tobytes(), capture_output=True)
        if r.returncode == 0 and len(r.stdout) > 1000:
            return np.frombuffer(r.stdout, dtype=np.float32).copy()
    return seg.copy()


def slow_parts(y, n, tempo=0.74, gap=0.36, cut_times=None):
    cuts, i0, i1, es = breaks(y, n)
    if cut_times:
        cuts = [int(round(t * SR / HOP)) for t in cut_times]
    if len(cuts) != n - 1:
        raise ValueError(f"found {len(cuts)} breaks, want {n - 1}")
    a, b = max(0, i0 * HOP - int(0.02 * SR)), min(len(y), (i1 + 1) * HOP + int(0.05 * SR))
    edges = [a] + [c * HOP for c in cuts] + [b]
    out, parts, t = [], [], 0.0
    for k in range(n):
        seg = stretch(y[edges[k]:edges[k + 1]].copy(), tempo)
        f = min(len(seg) // 4, int(0.012 * SR))
        seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        out.append(seg); parts.append([round(t, 3), round(t + len(seg) / SR, 3)])
        t += len(seg) / SR
        if k < n - 1:
            out.append(np.zeros(int(gap * SR), dtype=np.float32)); t += gap
    return np.concatenate(out), parts, [round(c * HOP / SR, 3) for c in cuts]


if __name__ == "__main__":
    src, n, dst = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    ct = next(([float(x) for x in a[4:].split(",")] for a in sys.argv[4:] if a.startswith("cut=")), None)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    y = np.frombuffer(raw, dtype=np.float32).copy()
    audio, parts, cuts = slow_parts(y, n, cut_times=ct)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", dst], input=audio.tobytes(), check=True)
    print(src, "cut at", cuts, "s | parts", parts)

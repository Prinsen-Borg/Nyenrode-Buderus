"""Soundtrack for the after-movie, synthesised here (no samples, no rights to clear). 100 bpm, A minor.
Run: python3 music.py out.wav seconds"""
import sys, wave
import numpy as np
SR, B = 44100, 0.6
dur = float(sys.argv[2]); n = int(dur * SR); t = np.arange(n) / SR
L = np.zeros(n); R = np.zeros(n)
rng = np.random.default_rng(3)
f = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(buf, at, sig, g=1.0):
    i = int(at * SR); j = min(n, i + len(sig))
    if i < n: buf[i:j] += sig[: j - i] * g
def env(length, a=0.01, r=0.3):
    x = np.arange(int(length * SR)) / SR
    return np.minimum(x / a, 1) * np.minimum((length - x) / r, 1).clip(0, 1)
def pad(freqs, length):
    x = np.arange(int(length * SR)) / SR; y = 0
    for fr in freqs:
        for det in (-0.004, 0, 0.004):
            y = y + np.sin(2 * np.pi * fr * (1 + det) * x) + 0.35 * np.sin(2 * np.pi * 2 * fr * (1 + det) * x) + 0.15 * np.sin(2 * np.pi * 3 * fr * x)
    return y / (len(freqs) * 3) * env(length, 0.5, 0.8)
def kick():
    x = np.arange(int(0.32 * SR)) / SR
    return np.sin(2 * np.pi * (45 * x + (110 / 28) * (1 - np.exp(-28 * x)))) * np.exp(-9 * x)
def hat(open_=False):
    x = np.arange(int((0.18 if open_ else 0.05) * SR)) / SR; z = rng.standard_normal(len(x))
    z = np.diff(z, prepend=0)  # crude high-pass
    return z * np.exp(-(18 if open_ else 70) * x) * 0.5
def clap():
    x = np.arange(int(0.16 * SR)) / SR; z = rng.standard_normal(len(x))
    return np.convolve(z, np.ones(6) / 6, "same") * np.exp(-26 * x)
def pluck(fr, length=0.5):
    x = np.arange(int(length * SR)) / SR
    return (np.sin(2 * np.pi * fr * x) + 0.5 * np.sin(2 * np.pi * 2 * fr * x) * np.exp(-8 * x) + 0.25 * np.sin(2 * np.pi * 3 * fr * x) * np.exp(-14 * x)) * np.exp(-5 * x) * np.minimum(x / 0.004, 1)
def bass(fr, length):
    x = np.arange(int(length * SR)) / SR
    return (np.sin(2 * np.pi * fr * x) + 0.3 * np.sin(2 * np.pi * 2 * fr * x)) * env(length, 0.01, 0.08)
def riser(length):
    x = np.arange(int(length * SR)) / SR; z = rng.standard_normal(len(x)); z = np.diff(z, prepend=0)
    return z * (x / length) ** 2.5 * 0.5
def boom():
    x = np.arange(int(1.6 * SR)) / SR
    return np.sin(2 * np.pi * (38 * x + (70 / 6) * (1 - np.exp(-6 * x)))) * np.exp(-2.6 * x)

CH = [(57, 60, 64, 69), (53, 57, 60, 65), (48, 52, 55, 60), (55, 59, 62, 67)]  # Am F C G
bars = int(np.ceil(dur / (4 * B)))
for b in range(bars):
    c = CH[b % 4]; at = b * 4 * B
    p = pad([f(m) for m in c], 4 * B + 0.6)
    g = 0.30 if at < 19 * B else 0.22
    add(L, at, p, g); add(R, at + 0.012, p, g)
    beat0 = b * 4
    for k in range(4):
        bt = beat0 + k; ta = bt * B
        if ta >= dur - 4.9 * B: continue
        if bt >= 6:                                   # kick from the GROUP 3 title
            if bt >= 19 or k % 2 == 0:
                kk = kick(); add(L, ta, kk, 0.85); add(R, ta, kk, 0.85)
        if bt >= 12:                                  # bass from the question
            bs = bass(f(c[0] - 24), B * 0.9); add(L, ta, bs, 0.42); add(R, ta, bs, 0.42)
        if bt >= 19 and bt < 52:                      # hats, clap and arpeggio in the montage and the numbers
            for h in range(2):
                hh = hat(h == 1 and k == 3); add(L, ta + h * B / 2, hh, 0.16); add(R, ta + h * B / 2, hh, 0.2)
            if k % 2 == 1:
                cl = clap(); add(L, ta, cl, 0.22); add(R, ta, cl, 0.22)
            for h in range(4):
                pl = pluck(f(c[(k + h) % 4] + 12)); (add(L, ta + h * B / 4, pl, 0.13), add(R, ta + h * B / 4, pl, 0.07)) if h % 2 == 0 else (add(L, ta + h * B / 4, pl, 0.07), add(R, ta + h * B / 4, pl, 0.13))
        elif bt >= 12 and k in (0, 2):
            pl = pluck(f(c[2] + 12), 0.8); add(L, ta, pl, 0.12); add(R, ta + B / 2, pl, 0.1)
for at_beat in (6, 19, 33, 44, 52):                   # risers into the section changes, booms on them
    rs = riser(2 * B); add(L, (at_beat - 2) * B, rs, 0.14); add(R, (at_beat - 2) * B, rs, 0.14)
    bm = boom(); add(L, at_beat * B, bm, 0.6); add(R, at_beat * B, bm, 0.6)
end = pad([f(m) for m in (57, 64, 69, 72)], 5 * B)   # last chord under the wrap
add(L, dur - 5 * B, end, 0.4); add(R, dur - 5 * B, end, 0.4)
st = np.stack([L, R], 1)
fade = np.ones(n); k = int(1.2 * SR); fade[-k:] = np.linspace(1, 0, k) ** 1.5; fade[: int(0.05 * SR)] = np.linspace(0, 1, int(0.05 * SR))
st = np.tanh(st * 1.5) * fade[:, None]
st = st / np.abs(st).max() * 0.89
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 32767).astype("<i2").tobytes()); w.close()

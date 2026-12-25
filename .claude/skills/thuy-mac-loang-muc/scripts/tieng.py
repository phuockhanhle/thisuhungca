#!/usr/bin/env python3
"""Tao tieng nen (giot nuoc, tieng but, dan gay ngu cung) khop canh.json, va tron voi giong doc neu co.

    python3 tieng.py <du-an>                          chi tieng nen
    python3 tieng.py <du-an> --giong giong.mp3 --luc 3.0   them giong doc, bat dau o giay 3.0

Chay sau dung_tranh.py. Ghi <du-an>/assets/tieng.wav; chay lai dung_tranh.py mot lan de trang nhan file tieng.
"""
import argparse, json, os, subprocess
import numpy as np

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("du_an")
p.add_argument("--giong", help="file giong doc (mp3, wav, m4a)")
p.add_argument("--luc", type=float, default=0., help="giay bat dau dat giong vao video")
a = p.parse_args()
K = json.load(open(os.path.join(a.du_an, "canh.json"), encoding="utf-8"))
D = json.loads(open(os.path.join(a.du_an, "lib", "data.js")).read().split("export default ", 1)[1])
R = 48000
DAI = float(K["thoi_luong"])
n = int(DAI * R)
r = np.random.default_rng(int(K.get("hat_giong", 1096)) + 3)
L, Q = np.zeros(n + R * 5), np.zeros(n + R * 5)
db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)


def dat(x, t, g, lech=0.):
    i = int(t * R)
    if i >= n:
        return
    x = x[:len(L) - i]
    L[i:i + len(x)] += x * g * np.cos((lech + 1) * np.pi / 4) * 1.3
    Q[i:i + len(x)] += x * g * np.sin((lech + 1) * np.pi / 4) * 1.3


def day(f, d=3.6):                           # day gay (Karplus-Strong)
    N = int(R / f)
    b = r.uniform(-1, 1, N)
    b = np.convolve(np.r_[b, b], np.ones(7) / 7, "same")[:N]
    o = np.empty(int(d * R))
    for k in range(0, len(o), N):
        e = min(N, len(o) - k)
        o[k:k + e] = b[:e]
        b = .996 * .5 * (b + np.roll(b, 1))
    return o * np.minimum(1, np.arange(len(o)) / 60) * np.linspace(1, 0, len(o)) ** .6


t = np.arange(int(.5 * R)) / R               # giot muc cham giay
dat(np.sin(2 * np.pi * np.cumsum(520 + 900 * np.exp(-t * 30) + 260 * t) / R) * np.exp(-t * 13), D["roi"], .42)
t = np.arange(int(2.2 * R)) / R
dat(np.sin(2 * np.pi * np.cumsum(46 + 40 * np.exp(-t * 14)) / R) * np.exp(-t * 2.2), D["roi"] + .02, .55)
NGU = [0, 3, 5, 7, 10, 12, 15, 17, 19]       # ngu cung thu
not_ = lambda k: 146.83 * 2 ** (k / 12)
x, i = D["t0"] + .25, 0
while x < DAI - 2.5:                         # giai dieu di tung buoc, nghi sau moi 4 not
    dat(day(not_(NGU[i])), x, r.uniform(.28, .42), r.uniform(-.35, .35))
    i = int(np.clip(i + r.choice([-2, -1, 1, 2]), 0, len(NGU) - 1))
    x += r.choice([.8, .9, 1.7], p=[.4, .35, .25])
hoa = K.get("hoa") or {}
for luc, nots in ((hoa.get("giay"), (12, 19, 24)), ((K.get("trien") or {}).get("giay"), (0, 12))):
    if luc is not None:
        for j, k in enumerate(nots):
            dat(day(not_(k)), luc + j * .12, .38, (-1) ** j * .2)
w = r.normal(size=n)                         # tieng but tren giay, to nho theo toc do ngoi but
f = np.fft.rfftfreq(n, 1 / R)
w = np.fft.irfft(np.fft.rfft(w) * np.exp(-((np.log(np.maximum(f, 1) / 2600)) ** 2) / .5), n)
w /= np.abs(w).max()
tt = np.arange(n) / R
tip = np.array(D["tip"])
v = np.hypot(*np.gradient(tip, 1 / 15, axis=0).T)
v = np.convolve(v / max(v.max(), 1), np.ones(5) / 5, "same")
dat(w * np.interp(tt, np.arange(len(v)) / 15, v) * (.55 + .45 * np.interp(tt, np.arange(0, DAI, .18), r.random(len(np.arange(0, DAI, .18))))), 0, .12)


def vang(x, seed):
    m = int(2.6 * R)
    q = np.random.default_rng(seed).normal(size=m) * np.exp(-np.arange(m) / R * 2.5)
    q = np.convolve(q, np.ones(9) / 9, "same")
    N = len(x) + m
    return np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(q, N), N)[:len(x)] / 18


o = np.stack([L + .55 * vang(L, 1), Q + .55 * vang(Q, 2)], 1)[:n]
o *= np.interp(tt, [0, DAI - 1, DAI], [1, 1, 0])[:, None]
o *= 10 ** (-20 / 20) / (np.sqrt((o ** 2).mean()) * 1.0)
muc = -16                                    # LUFS khi chua co giong
if a.giong:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.giong, "-af", "highpass=f=70", "-f", "f32le", "-ac", "1", "-ar", str(R), "-"], check=True, capture_output=True).stdout
    g = np.frombuffer(raw, np.float32).astype(float)
    i = int(a.luc * R)
    if i + len(g) > n:
        print(f"CHU Y: giong dai {len(g) / R:.1f}s, vuot qua cuoi video {(i + len(g) - n) / R:.1f}s va se bi cat")
    G = np.zeros(n)
    G[i:i + len(g)] = g[:n - i]
    e = np.sqrt(np.convolve(G ** 2, np.ones(4800) / 4800, "same"))
    noi = e > e.max() * .08
    G *= 10 ** (-17 / 20) / np.sqrt((G[noi] ** 2).mean())
    ker = np.hanning(int(.5 * R))
    nho = np.fft.irfft(np.fft.rfft(noi.astype(float), n + len(ker)) * np.fft.rfft(ker / ker.sum(), n + len(ker)), n + len(ker))[len(ker) // 2:][:n]
    o *= (1 - .45 * np.clip(nho * 1.6, 0, 1))[:, None]
    o *= 10 ** ((db(G[noi]) - 10 - db(o[noi].mean(1))) / 20)      # giong luon lon hon nen 10 dB
    o = o + G[:, None]
    muc = -14
ra = os.path.join(a.du_an, "assets", "tieng.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", "-af", f"loudnorm=I={muc}:TP=-1.5", "-ar", str(R), ra],
               input=(o / max(1, np.abs(o).max())).astype(np.float32).tobytes(), check=True)
print("da ghi", ra)

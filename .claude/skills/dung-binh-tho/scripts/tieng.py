"""Bộ trộn tiếng. am.py của mỗi tập: `from tieng import *`, đặt nhạc và tiếng động, rồi gọi xuat(...)."""
import numpy as np, subprocess
from pathlib import Path
from scipy.signal import butter, sosfilt, fftconvolve
from tl import *

SR = 48000; N = int(DUR * SR); rng = np.random.default_rng(7)
TS = Path(__file__).resolve().parents[1] / "tai-san"
t = np.arange(N) / SR
bed = np.zeros((N, 2)); fx = np.zeros((N, 2))   # nền (tự hạ khi có giọng) và tiếng động
hp = butter(2, 75, "high", fs=SR, output="sos")


def load(f, ch=1):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    assert r.stdout, f"Không đọc được {f}"
    return np.frombuffer(r.stdout, np.float32).astype(np.float64).reshape(-1, ch)


def put(buf, x, tt, g=1., pan=0.):
    """đặt âm x vào giây tt; pan từ -1 (trái) tới 1 (phải)"""
    i = int(tt * SR)
    if x.ndim == 1: x = np.stack([x * np.sqrt((1 - pan) / 2) * 1.414, x * np.sqrt((1 + pan) / 2) * 1.414], 1)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i)
    if n > 0: buf[i:i + n] += x[:n] * g


def seg(f, segs, db=0.):
    """cắt file giọng theo các đoạn trong tl.py và đặt lên trục phim; db: tăng giảm âm lượng"""
    src = load(f); out = np.zeros((N, 2))
    for a, b, p in segs:
        x = src[int(a * SR):int(b * SR), 0].copy(); k = int(.02 * SR); r = np.linspace(0, 1, k); x[:k] *= r; x[-k:] *= r[::-1]
        put(out, x, p, 10 ** (db / 20))
    return out


def giong(tho, binh):
    """gộp giọng: thơ có vang nhẹ, lời bình khô"""
    v = sosfilt(hp, tho, axis=0); L = int(1.9 * SR)
    ir = rng.standard_normal((L, 2)) * np.exp(-np.arange(L) / SR / .42)[:, None]
    ir = sosfilt(butter(2, [250, 4200], "band", fs=SR, output="sos"), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0))
    rev = np.stack([fftconvolve(v[:, c], ir[:, c])[:N] for c in (0, 1)], 1)
    v = v + rev * .20 + sosfilt(hp, binh, axis=0)
    return np.tanh(v * 1.15) / 1.15


_nh = {}
def mus(a, b, f, g, fi=.01, fo=1., file=TS / "nhac.mp3"):
    """lấy nhạc từ giây a tới b, đặt vào giây f của phim, âm lượng g, vào dần fi, ra dần fo giây"""
    if file not in _nh: _nh[file] = load(file, 2)
    x = _nh[file][int(a * SR):int(b * SR)].copy(); n = int(fi * SR); x[:n] *= np.linspace(0, 1, n)[:, None]
    n = int(fo * SR); x[-n:] *= (np.linspace(1, 0, n) ** 1.5)[:, None]; put(bed, x, f, g)


def drone(ts, gs):
    """tiếng nền trầm; đường âm lượng qua các mốc giây"""
    dr = sum(np.sin(2 * np.pi * f * t + p) * a for f, a, p in [(73.42, .5, 0), (73.9, .4, 1), (110, .25, 2), (146.8, .12, .3), (220.3, .05, 1)])
    put(bed, dr * (.75 + .25 * np.sin(2 * np.pi * t / 9)) * np.interp(t, ts, gs), 0, .05)


def ks(f, d=3.2, b=.5):
    """một tiếng gảy đàn tranh (Karplus-Strong)"""
    p = int(SR / f); x = np.zeros(int(d * SR)); x[:p] = rng.uniform(-1, 1, p); x[:p] = np.convolve(x[:p], np.ones(5) / 5, "same")
    n = len(x) // p + 1; cur = x[:p].copy(); out = [cur]
    for _ in range(n - 1): cur = .9965 * (b * cur + (1 - b) * np.roll(cur, 1)); out.append(cur)
    y = np.concatenate(out)[:len(x)]; return y * np.exp(-np.arange(len(y)) / SR / 1.3)


NOT = dict(D=293.66, F=349.23, G=392, A=440, C=523.25, d=587.33, a=220, f=698.5)   # Rê thứ ngũ cung
def dan(phr, g=.30):
    """phr: [(giây, nốt)]"""
    for tt, n in phr: put(bed, ks(NOT[n]), tt + rng.uniform(-.015, .015), g, rng.uniform(-.35, .35))


def vuot(t0, buoc=.05):
    """vuốt dây đàn tranh đi lên"""
    for k, f in enumerate([293.7, 349.2, 392, 440, 523.3, 587.3, 698.5, 784, 880]): put(bed, ks(f, 2.6), t0 + k * buoc, .16, -.4 + .1 * k)


def drum(f=62, d=1.4, n=.3):
    m = int(d * SR); tt = np.arange(m) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + 1.1 * np.exp(-tt / .035))) / SR
    x = np.sin(ph) * np.exp(-tt / (d * .28)); z = sosfilt(butter(2, [300, 2200], "band", fs=SR, output="sos"), rng.standard_normal(m)) * np.exp(-tt / .03) * n
    return np.tanh((x + z) * 1.6)


def trong(ds):
    """ds: [(giây, tần số, âm lượng)]; 42–46 là trống lớn cho chữ chốt, 50–60 là nhịp chuyển cảnh"""
    for tt, f, g in ds: put(fx, drum(f), tt, g)


def whoosh(d=.7, lo=400, hi=3500):
    m = int(d * SR); a = sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), rng.standard_normal(m)); return a * np.sin(np.pi * np.linspace(0, 1, m) ** 1.6) ** 2


def gio(ds):
    """ds: [(giây, dài, âm lượng)]; đặt trước chỗ chuyển cảnh khoảng 0,1–0,2 giây"""
    for tt, d, g in ds: put(fx, whoosh(d), tt, g)


def chip():
    m = int(.12 * SR); return sosfilt(butter(2, [1800, 7000], "band", fs=SR, output="sos"), rng.standard_normal(m)) * np.exp(-np.arange(m) / SR / .018)


def duc_da(t0, n=8, buoc=.07, g=.4):
    """tiếng đục đá khi chữ khắc hiện ra"""
    for k in range(n): put(fx, chip(), t0 + k * buoc, g, rng.uniform(-.3, .3))


def _db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)


def xuat(v, doan, ha=None, nen=.85, dong=.6, dong_ha=.3):
    """trộn ra audio/mix.wav, -14 LUFS.
    doan: {'tên': (từ giây, tới giây)} để in chênh lệch giọng và nền. ha: (mốc giây, mức hạ nhạc 0..1) khi có giọng.
    nen, dong: âm lượng nhạc và tiếng động; dong_ha: hạ tiếng động khi có giọng."""
    e = np.abs(v).max(1); k = int(.03 * SR); e = np.convolve(e, np.ones(k) / k, "same"); g = np.clip(e / .12, 0, 1)
    a1 = np.exp(-1 / (.25 * SR / 480)); s = 0; ge = []
    for x in g[::480]: s = max(x, s * a1); ge.append(s)
    g = np.interp(np.arange(N), np.arange(len(ge)) * 480, ge); dep = np.interp(t, *(ha or ([0], [.62])))
    b2 = bed * (1 - dep * g)[:, None] * nen + fx * dong * (1 - dong_ha * g)[:, None]
    for n, (a, b) in doan.items():
        q = slice(int(a * SR), int(b * SR)); act = g[q] > .5; x, y = _db(v[q][act]), _db(b2[q][act])
        print(f"{n}: giọng {x:.1f} dB, nền {y:.1f} dB, chênh {x - y:.1f}" + ("  <- nền to, nên chênh từ 5 dB" if x - y < 5 else ""))
    m = v + b2; f = int(1.2 * SR); m[-f:] *= np.linspace(1, 0, f)[:, None]
    m.astype(np.float32).tofile("audio/raw.f32")
    subprocess.run(f"ffmpeg -y -v error -f f32le -ar {SR} -ac 2 -i audio/raw.f32 -af alimiter=limit=0.85:level=0,loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 audio/mix.wav".split(), check=True)
    Path("audio/raw.f32").unlink()

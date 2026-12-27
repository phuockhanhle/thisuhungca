"""Nhạc cụ và tiếng động tổng hợp bằng numpy, dùng chung cho mọi loại video.
Khớp mốc tuyệt đối, không tốn credit. Hàm trả về mảng một kênh (trừ load), chưa đặt vào giây nào."""
import subprocess
import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

SR = 48000; rng = np.random.default_rng(7)   # cố định hạt giống: trộn lại ra đúng tiếng cũ


def load(f, ch=1):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    assert r.stdout, f"Không đọc được {f}"
    return np.frombuffer(r.stdout, np.float32).astype(np.float64).reshape(-1, ch)


def ks(f, d=3.2, b=.5):
    """một tiếng gảy đàn tranh (Karplus-Strong)"""
    p = int(SR / f); x = np.zeros(int(d * SR)); x[:p] = rng.uniform(-1, 1, p); x[:p] = np.convolve(x[:p], np.ones(5) / 5, "same")
    n = len(x) // p + 1; cur = x[:p].copy(); out = [cur]
    for _ in range(n - 1): cur = .9965 * (b * cur + (1 - b) * np.roll(cur, 1)); out.append(cur)
    y = np.concatenate(out)[:len(x)]; return y * np.exp(-np.arange(len(y)) / SR / 1.3)


NOT = dict(D=293.66, F=349.23, G=392, A=440, C=523.25, d=587.33, a=220, f=698.5)      # Rê thứ ngũ cung


def drum(f=62, d=1.4, n=.3):
    m = int(d * SR); tt = np.arange(m) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + 1.1 * np.exp(-tt / .035))) / SR
    x = np.sin(ph) * np.exp(-tt / (d * .28)); z = sosfilt(butter(2, [300, 2200], "band", fs=SR, output="sos"), rng.standard_normal(m)) * np.exp(-tt / .03) * n
    return np.tanh((x + z) * 1.6)


def whoosh(d=.7, lo=400, hi=3500):
    m = int(d * SR); a = sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), rng.standard_normal(m)); return a * np.sin(np.pi * np.linspace(0, 1, m) ** 1.6) ** 2


def chip():
    m = int(.12 * SR); return sosfilt(butter(2, [1800, 7000], "band", fs=SR, output="sos"), rng.standard_normal(m)) * np.exp(-np.arange(m) / SR / .018)


def gong(d=5.):
    """chiêng đồng, ngân dài"""
    t = np.arange(int(d * SR)) / SR; s = 0
    for f, a, q in ((98, 1, .6), (147.3, .7, .7), (211, .6, .9), (263.7, .4, 1.1), (392, .3, 1.6), (531, .22, 2.2), (688, .12, 3)):
        s = s + a * np.sin(2 * np.pi * f * t + .8 * np.sin(2 * np.pi * .7 * t)) * np.exp(-t * q)
    return s * (1 - np.exp(-t * 60)) * .4


def keng(f=1500):
    """một nhát đục vào đá"""
    t = np.arange(int(.5 * SR)) / SR; s = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * q) for r, a, q in ((1, 1, 24), (2.76, .6, 34), (5.4, .35, 50)))
    loc = lambda a, b: sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), rng.standard_normal(len(t)))
    return s * .35 + loc(1500, 9000) * np.exp(-t * 70) * .8 + loc(700, 4000) * np.exp(-((t - .12) / .07) ** 2) * .25


def lap_lanh(d=3., seed=3):
    """chùm chuông nhỏ, cho hạt vàng tan hoặc chữ hiện"""
    r = np.random.default_rng(seed); x = np.zeros(int(d * SR)); not_ = [1046.5, 1174.7, 1396.9, 1568, 1760, 2093, 2349, 2793.8]; t = np.arange(int(.6 * SR)) / SR
    for _ in range(int(d * 16)):
        i = int(r.uniform(0, d - .6) * SR); x[i:i + len(t)] += np.sin(2 * np.pi * not_[r.integers(8)] * (1 + r.integers(2)) * t) * np.exp(-t * 9) * r.uniform(.2, 1)
    return x * .12


def giot_nuoc():
    t = np.arange(int(.5 * SR)) / SR; return np.sin(2 * np.pi * np.cumsum(520 + 900 * np.exp(-t * 30) + 260 * t) / SR) * np.exp(-t * 13)


def song_bien(n):
    """nền sóng vỗ, n mẫu"""
    t = np.arange(n) / SR; x = rng.standard_normal(n); a = sosfilt(butter(2, [180, 2600], "band", fs=SR, output="sos"), x); b = sosfilt(butter(2, 320, fs=SR, output="sos"), x)
    return (a * .028 + b * .022) * (.45 + .55 * np.sin(2 * np.pi * t / 5.3) ** 2)


def vang(x, giay=1.9, tat=.42, lo=250, hi=4200, muc=.3):
    """thêm tiếng vang cho mảng hai kênh"""
    n = int(giay * SR); ir = np.random.default_rng(5).standard_normal((n, 2)) * np.exp(-np.arange(n) / SR / tat)[:, None]
    ir = sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0))
    return x + muc * np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)


def dat(kenh, x, giay, g=1., lech=0.):
    """đặt âm x vào mảng hai kênh ở giây đã cho; lech từ -1 (trái) tới 1 (phải)"""
    i = int(giay * SR)
    if x.ndim == 1: x = np.stack([x * np.sqrt((1 - lech) / 2) * 1.414, x * np.sqrt((1 + lech) / 2) * 1.414], 1)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(kenh) - i)
    if n > 0: kenh[i:i + n] += x[:n] * g


def _db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)


def tron(nen, giong, ra, hon=10., ha=.45, muc=-14):
    """Trộn nền với giọng cho video chỉ đọc thơ, ghi file wav.
    hon: giọng to hơn nền bấy nhiêu dB lúc đang đọc; ha: phần nền tự hạ khi có giọng. giong=None thì chỉ có nền."""
    n = len(nen); nen = nen * 10 ** (-20 / 20) / (np.sqrt((nen ** 2).mean()) + 1e-9); o = nen
    if giong is not None:
        e = np.sqrt(np.convolve(giong ** 2, np.ones(4800) / 4800, "same")); noi = e > e.max() * .08
        G = giong * 10 ** (-17 / 20) / np.sqrt((giong[noi] ** 2).mean()); w = np.hanning(int(.5 * SR)); nho = fftconvolve(noi.astype(float), w / w.sum(), "same")[:n]
        o = nen * (1 - ha * np.clip(nho * 1.6, 0, 1))[:, None]; o = o * 10 ** ((_db(G[noi]) - hon - _db(o[noi].mean(1))) / 20)
        print(f"giọng {_db(G[noi]):.1f} dB, nền lúc đọc {_db(o[noi].mean(1)):.1f} dB"); o = o + vang(np.repeat(G[:, None], 2, 1), muc=.16)
    else: muc = min(muc, -16)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", f"alimiter=limit=0.85:level=0,loudnorm=I={muc}:TP=-1.5", "-ar", str(SR), str(ra)], input=(o / max(1, np.abs(o).max())).astype(np.float32).tobytes(), check=True); print("đã ghi", ra)


def dat_giong(f, n, luc=0., doan=None):
    """đọc file giọng, đặt lên trục phim dài n mẫu. doan: [(giây đầu, giây cuối trong file, giây phim)], bỏ trống thì đặt cả file ở giây `luc`"""
    g = sosfilt(butter(2, 70, "high", fs=SR, output="sos"), load(f)[:, 0]); o = np.zeros(n)
    for a, b, p in doan or [(0, len(g) / SR, luc)]:
        x = g[int(a * SR):int(b * SR)].copy(); k = min(int(.015 * SR), len(x) // 2); r = np.linspace(0, 1, k); x[:k] *= r; x[-k:] *= r[::-1]; i = int(p * SR)
        if i + len(x) > n: print(f"CHÚ Ý: giọng vượt cuối video {(i + len(x) - n) / SR:.1f} giây, sẽ bị cắt")
        x = x[:max(0, n - i)]; o[i:i + len(x)] += x
    return o

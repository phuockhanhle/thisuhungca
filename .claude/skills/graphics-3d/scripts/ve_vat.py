#!/usr/bin/env python3
"""Vẽ kho vật dựng bằng nét mực: cây, cờ, giáo, lều, nhà. Dùng làm "tranh" trong `vat` và `rai` của cảnh dia-hinh khi chưa có ảnh riêng.

  ve_vat.py THU_MUC_RA

Ghi vat-thong.png, vat-tre.png, vat-cau.png, vat-cay.png, vat-cay-kho.png, vat-giao.png, vat-co.png, vat-leu.png, vat-nha.png (nền trong suốt) và kho-vat.jpg để nhìn.
Ảnh riêng từ ChatGPT đẹp hơn: đây là đồ độn cho cảnh xa và để thử bố cục. Cần: numpy, opencv-python-headless, cairocffi
"""
import math, sys
from pathlib import Path
import cairocffi as C, cv2, numpy as np

MUC, NAU, DO, RA = (.10, .085, .07), (.42, .33, .23), (.66, .16, .11), (.80, .68, .46)


class To:
    """tờ giấy trong suốt, toạ độ 0..w, 0..h, gốc ở giữa đáy, y hướng lên"""
    def __init__(s, w, h, hat): s.w, s.h = w, h; s.m = C.ImageSurface(C.FORMAT_ARGB32, w, h); s.c = C.Context(s.m); s.c.translate(w / 2, h - 6); s.c.scale(1, -1); s.c.set_line_cap(C.LINE_CAP_ROUND); s.r = np.random.default_rng(hat)
    def mau(s, m, a=1.): k = s.r.uniform(.8, 1.2); s.c.set_source_rgba(*(min(1, x * k) for x in m), a)
    def net(s, P, w0, w1, m=MUC, a=1.):
        """nét thon dần từ w0 tới w1 qua các điểm P"""
        P = np.array(P, float); t = np.linspace(0, 1, max(12, len(P) * 8)); u = np.linspace(0, 1, len(P)); x, y = np.interp(t, u, P[:, 0]), np.interp(t, u, P[:, 1])
        if len(P) > 2: k = np.ones(5) / 5; x, y = (np.convolve(np.pad(q, 2, mode="edge"), k, "valid") for q in (x, y))
        dx, dy = np.gradient(x), np.gradient(y); l = np.maximum(np.hypot(dx, dy), 1e-6); w = np.interp(t, [0, 1], [w0, w1]) / 2 * (1 + .12 * s.r.standard_normal(len(t))); nx, ny = -dy / l * w, dx / l * w
        s.mau(m, a); s.c.move_to(x[0] + nx[0], y[0] + ny[0]); [s.c.line_to(p, q) for p, q in zip(x + nx, y + ny)]; [s.c.line_to(p, q) for p, q in zip((x - nx)[::-1], (y - ny)[::-1])]; s.c.close_path(); s.c.fill(); return list(zip(x, y))
    def cham(s, x, y, r, dep, goc, m, a): s.mau(m, a); s.c.save(); s.c.translate(x, y); s.c.rotate(goc); s.c.scale(r, r * dep); s.c.arc(0, 0, 1, 0, 6.2832); s.c.restore(); s.c.fill()
    def da_giac(s, P, m, a=1.): s.mau(m, a); s.c.move_to(*P[0]); [s.c.line_to(*p) for p in P[1:]]; s.c.close_path(); s.c.fill()
    def anh(s):
        s.m.flush(); a = np.frombuffer(s.m.get_data(), np.uint8).reshape(s.h, s.m.get_stride() // 4, 4)[:, :s.w].astype(np.float32); al = a[..., 3:] / 255; a[..., :3] = np.where(al > 0, a[..., :3] / np.maximum(al, 1e-3), 0)
        lan = cv2.blur(a[..., :3] * al, (25, 25)) / np.maximum(cv2.blur(al, (25, 25))[..., None], 1e-3); a[..., :3] = np.where(al > .02, a[..., :3], lan)          # loang màu ra vùng trong suốt để mép không viền đen
        a = a.clip(0, 255).astype(np.uint8); ys, xs = np.where(a[..., 3] > 8); return a[max(0, ys.min() - 4):, max(0, xs.min() - 4):xs.max() + 5]


def canh(t, x, y, goc, dai, w, cap, la, cong=.35):
    P = [(x, y)]; g = goc
    for _ in range(5): g += t.r.uniform(-cong, cong) * .5; P.append((P[-1][0] + math.cos(g) * dai / 5, P[-1][1] + math.sin(g) * dai / 5))
    Q = t.net(P, w, w * .5)
    if cap == 0: la(*Q[-1], g); return
    for _ in range(int(t.r.integers(2, 4))): k = int(len(Q) * t.r.uniform(.45, 1)) - 1; canh(t, *Q[k], g + t.r.choice([-1, 1]) * t.r.uniform(.3, .95), dai * t.r.uniform(.55, .8), w * .55, cap - 1, la, cong)
    canh(t, *Q[-1], g + t.r.uniform(-.3, .3), dai * .72, w * .5, cap - 1, la, cong)


def cay():
    t = To(1500, 1200, 3); L = []; canh(t, 0, 0, 1.55, 300, 44, 4, lambda x, y, g: L.append((x, y)))
    for x, y in L:
        for _ in range(26): t.cham(x + t.r.normal(0, 38), y + t.r.normal(0, 28), t.r.uniform(6, 15), t.r.uniform(.4, .75), t.r.uniform(-1, 1), (.20, .22, .12) if t.r.random() < .6 else (.34, .35, .19), t.r.uniform(.45, .9))
    return t.anh()


def kho(): t = To(1500, 1200, 8); canh(t, 0, 0, 1.6, 270, 46, 5, lambda *_: None, .6); return t.anh()


def thong():
    t = To(700, 1200, 5); P = [(0, 0), (22, 260), (-14, 560), (18, 860), (0, 1130)]; Q = t.net(P, 40, 8)
    for i in range(13):
        k = .28 + .70 * i / 12; x, y = Q[int(k * (len(Q) - 1))]; d = -1 if i % 2 else 1; dai = (1.05 - k) * 380 * t.r.uniform(.75, 1.15) + 50; R = t.net([(x, y), (x + d * dai * .5, y + t.r.uniform(-6, 34)), (x + d * dai, y + t.r.uniform(-34, 26))], 11 * (1.2 - k) + 2, 2)
        for x1, y1 in R[2::2]:
            for _ in range(20): g = t.r.uniform(.15, 2.99); l = t.r.uniform(16, 42); t.net([(x1 + t.r.normal(0, 9), y1 + t.r.normal(0, 6)), (x1 + math.cos(g) * l, y1 + math.sin(g) * l * .75)], 3, .8, (.15, .18, .11), .75)
    return t.anh()


def tre():
    t = To(760, 1300, 4)
    for i in range(17):
        x = t.r.normal(0, 60); ng = (x / 60 + t.r.normal(0, .5)) * 95; h = t.r.uniform(760, 1200); w = t.r.uniform(8, 15); m = (.36, .37, .20) if i % 3 else (.22, .24, .13); Q = t.net([(x, 0), (x + ng * .25, h * .5), (x + ng, h * .85), (x + ng * 1.9, h)], w, 2, m)
        for k in range(1, 13): a, b = Q[min(len(Q) - 1, int(k / 13 * len(Q)))]; t.net([(a - w * .6, b), (a + w * .6, b)], 3, 3, MUC, .7)
        for a, b in Q[len(Q) // 3:]:
            for _ in range(5): g = t.r.uniform(-1.2, .4) if t.r.random() < .5 else t.r.uniform(2.7, 4.3); l = t.r.uniform(26, 60); p = (a + t.r.normal(0, 26), b + t.r.normal(0, 18)); t.net([p, (p[0] + math.cos(g) * l * .5, p[1] + math.sin(g) * l * .5), (p[0] + math.cos(g) * l, p[1] + math.sin(g) * l)], 7, .6, (.24, .27, .13), .75)
    return t.anh()


def cau():
    t = To(620, 1300, 6); Q = t.net([(0, 0), (12, 400), (-6, 800), (8, 1060)], 26, 15, NAU)
    for a, b in Q[::2]: t.net([(a - 12, b), (a + 12, b + 2)], 2.5, 2, MUC, .55)
    x, y = Q[-1]
    for i in range(12):
        g = math.pi * (i + .5) / 12 + t.r.uniform(-.08, .08); l = t.r.uniform(190, 260); R = t.net([(x, y), (x + math.cos(g) * l * .5, y + math.sin(g) * l * .62), (x + math.cos(g) * l, y + math.sin(g) * l * .55 - 60)], 6, 1.5)
        for k, (a, b) in enumerate(R[2:]):
            for d in (-1, 1): q = g + d * 1.0; z = 62 * (1 - k / len(R)) + 16; t.net([(a, b), (a + math.cos(q) * z, b + math.sin(q) * z * .6 - z * .55)], 5, .8, (.20, .22, .12), .85)
    return t.anh()


def giao():
    t = To(800, 900, 9)
    for i in range(22): x = t.r.uniform(-330, 330); ng = t.r.normal(0, 28); h = t.r.uniform(560, 830); Q = t.net([(x, 0), (x + ng, h)], 7, 5, NAU); a, b = Q[-1]; t.da_giac([(a - 9, b), (a + 9, b), (a + ng * .06, b + 58)], MUC); t.cham(a, b - 6, 13, .7, 0, DO, .9) if i % 3 == 0 else None
    return t.anh()


def co():
    t = To(700, 1200, 2); t.net([(-250, 0), (-246, 1160)], 14, 9, NAU); T = np.linspace(0, 1, 60); w = 440
    x = -246 + T * w; s = 26 * np.sin(T * 7.5) * T; hi = 1130 + s - 40 * T; lo = 830 + 130 * T + s + 26 * np.sin(T * 9 + 1) * T + 60 * T; t.da_giac(list(zip(x, hi)) + list(zip(x[::-1] - 34 * np.abs(np.sin(np.arange(60) * .9)), lo[::-1])), DO)
    for k in range(9): u = t.r.uniform(.05, .8); i = int(u * 59); t.net([(x[i], hi[i] - 8), (x[i] + 26, (hi[i] + lo[i]) / 2), (x[i] + 6, lo[i] + 10)], 9, 2, (.34, .07, .05), .45)
    return t.anh()


def leu():
    t = To(1000, 640, 7); t.da_giac([(-430, 0), (-40, 560), (40, 560), (430, 0)], RA); t.da_giac([(60, 0), (30, 560), (430, 0)], (.52, .42, .28)); t.da_giac([(-70, 0), (0, 380), (70, 0)], MUC)
    for x0, x1 in ((-430, -40), (-250, -18), (-70, 0), (70, 6), (250, 24), (430, 40)): t.net([(x0, 0), ((x0 + x1) / 2 + t.r.normal(0, 6), 285), (x1, 560)], 7, 3, MUC, .8)
    t.net([(0, 540), (3, 625)], 8, 5, NAU); return t.anh()


def nha():
    t = To(1100, 720, 1); t.da_giac([(-360, 0), (-360, 270), (360, 270), (360, 0)], (.55, .44, .30)); t.da_giac([(-70, 0), (-70, 210), (70, 210), (70, 0)], MUC)
    for x in range(-360, 361, 60): t.net([(x, 0), (x + t.r.normal(0, 3), 270)], 6, 5, MUC, .65)
    t.da_giac([(-520, 215), (-250, 640), (250, 640), (520, 215)], (.62, .52, .34))
    for _ in range(420): x = t.r.uniform(-500, 500); k = t.r.uniform(0, 1); a = x * (1 - .52 * k); b = 215 + 425 * k; l = t.r.uniform(40, 110); t.net([(a, b), (a + x * .06, max(196, b - l))], 4, 1, MUC if t.r.random() < .5 else (.74, .64, .44), t.r.uniform(.3, .7))
    t.net([(-262, 640), (262, 640)], 18, 16, (.30, .23, .15)); return t.anh()


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    ra = Path(sys.argv[1]); ra.mkdir(parents=True, exist_ok=True); o = []
    for ten, f in dict(thong=thong, tre=tre, cau=cau, cay=cay, giao=giao, co=co, leu=leu, nha=nha, **{"cay-kho": kho}).items():
        im = f(); cv2.imwrite(str(ra / f"vat-{ten}.png"), im); k = 380 / max(im.shape[:2]); q = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA).astype(np.float32); al = q[..., 3:] / 255; b = np.full((420, 400, 3), (194, 221, 235), np.float32)
        y, x = 390 - q.shape[0], (400 - q.shape[1]) // 2; b[y:y + q.shape[0], x:x + q.shape[1]] = q[..., :3] * al + b[y:y + q.shape[0], x:x + q.shape[1]] * (1 - al); b = b.astype(np.uint8).copy(); cv2.putText(b, f"vat-{ten}", (10, 414), 0, .6, (30, 30, 160), 1, cv2.LINE_AA); o.append(b); print("đã vẽ", f"vat-{ten}.png")
    cv2.imwrite(str(ra / "kho-vat.jpg"), np.hstack(o))

#!/usr/bin/env python3
"""Ve nui da voi kieu Ha Long, Ninh Binh bang net muc: suon dung, dinh tron, cay bui bam tren dinh va cac bac da.

    python3 nui_da_voi.py <thu-muc-ra> [--so 8] [--hat 1]

Ghi dv1.png, dv2.png... (PNG nen trong suot, chan nui tan dan) va kho-da-voi.jpg de chon bang mat.
Dung trong canh.json: "tranh": "dv3" khi thu muc ra la <du-an>/paintings. Dung duoc ca trong graphics-3d lam tam tranh dung.
Can: numpy, opencv-python-headless, cairocffi
"""
import argparse, math, os
import cairocffi as C, cv2, numpy as np

K = 2                                        # ve gap doi roi thu nho cho net min
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))


def nhieu(n, buoc, r):
    return np.interp(np.arange(n), np.arange(0, n + 2 * buoc, buoc), r.uniform(-1, 1, len(np.arange(0, n + 2 * buoc, buoc))))


def mem(x, s):
    k = np.exp(-np.linspace(-2.5, 2.5, 2 * s + 1) ** 2)
    return np.convolve(np.pad(x, s, mode="edge"), k / k.sum(), "valid")


class Lop:
    """mot lop muc: do dam 0..1"""
    def __init__(s, w, h):
        s.m = C.ImageSurface(C.FORMAT_A8, w, h); s.c = C.Context(s.m); s.w, s.h = w, h
        s.c.set_line_cap(C.LINE_CAP_ROUND)

    def net(s, x, y, w, dam):
        """net but qua cac diem, be rong w tung diem"""
        c = s.c; dx, dy = np.gradient(x), np.gradient(y); l = np.maximum(np.hypot(dx, dy), 1e-6); nx, ny = -dy / l * w / 2, dx / l * w / 2
        c.set_source_rgba(0, 0, 0, float(np.clip(dam, 0, 1))); c.move_to(x[0] + nx[0], y[0] + ny[0])
        for a, b in zip(x + nx, y + ny): c.line_to(a, b)
        for a, b in zip((x - nx)[::-1], (y - ny)[::-1]): c.line_to(a, b)
        c.close_path(); c.fill()

    def cham(s, x, y, r, dep, goc, dam):
        c = s.c; c.save(); c.translate(x, y); c.rotate(goc); c.scale(r, r * dep); c.arc(0, 0, 1, 0, 6.2832); c.restore(); c.set_source_rgba(0, 0, 0, float(np.clip(dam, 0, 1))); c.fill()

    def lay(s):
        s.m.flush(); return np.frombuffer(s.m.get_data(), np.uint8).reshape(s.h, s.m.get_stride())[:, :s.w].astype(np.float32) / 255


def thap(W, H, cx, dinh, chan, rong, r, tron):
    """mot ngon thap da voi. Tra ve (che, muc): vung che nui phia sau va do dam muc"""
    n = chan - dinh; y = np.arange(n); u = y / n; yy = y + dinh * 1.
    nghieng = r.uniform(-.16, .16) * rong * np.cumsum(mem(nhieu(n, n // 4, r) + 1, n // 12)) / n                # truc nui hoi xieu
    def mep():                                                          # dinh vom tron lech, suon gan dung, vai bac da
        vom = np.clip(1 - (1 - np.clip(u / (tron * r.uniform(.6, 1.35)), 0, 1)) ** r.uniform(1.8, 3.2), 0, 1) ** r.uniform(.5, .85)
        bac = np.zeros(n)
        for _ in range(r.integers(2, 6)): bac += r.uniform(.05, .20) * sm(-.006, .012, u - r.uniform(.10, .85))
        g = mem(nhieu(n, max(8, n // 8), r), max(3, n // 40)) * .10 + mem(nhieu(n, max(4, n // 30), r), 4) * .045 + mem(nhieu(n, 9 * K, r), 3) * .022
        return rong / 2 * vom * (.62 + bac + .10 * u + g * (.35 + sm(0, .2, u)) - .10 * sm(.90, 1., u))
    L, R = cx + nghieng - mep(), cx + nghieng + mep()
    che = Lop(W, H); che.c.set_source_rgba(0, 0, 0, 1); che.c.move_to(L[0], yy[0])
    for a, b in zip(R[::3], yy[::3]): che.c.line_to(a, b)
    for a, b in zip(L[::-3], yy[::-3]): che.c.line_to(a, b)
    che.c.close_path(); che.c.fill(); M = che.lay(); at = lambda q, i: L[i] + (R[i] - L[i]) * q
    rs = np.random.default_rng(int(r.integers(1e6))); f_ = lambda s1, s2: cv2.resize(rs.random((max(3, int(H / s1)), max(3, int(W / s2))), np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    def van(sx, sy):
        z = cv2.GaussianBlur(rs.standard_normal((H, W)).astype(np.float32), (0, 0), sigmaX=sx * K, sigmaY=sy * K); return z / z.std()
    kho = np.clip(.5 + .16 * (van(.8, 11) * .75 + van(5, .9) * .35 + van(1.1, 1.1) * .55), 0, 1)                    # van long but
    X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); up = (Y - dinh) / n
    Li, Ri = (np.interp(np.arange(H), yy, q)[:, None] for q in (L, R)); v = (X - Li) / np.maximum(Ri - Li, 4)
    muc = np.float32((.07 + .24 * (1 - sm(.05, .75, v + .12 * van(16, 30))) + .10 * sm(.82, 1., v)) * np.clip(.9 + .16 * van(5, 22), .4, 1.5)); chong = lambda a, b: 1 - (1 - a) * (1 - b)
    # 1. mang muc to: net but ban rong, keo doc theo vach da, chong len nhau
    cot = np.sort(np.clip((np.arange(8) + .5) / 8 + r.uniform(-.06, .06, 8), .02, .98)); toi = r.permutation([.9, .15, .7, .3, 1., .1, .55, .25]) * .55 + np.array([1, .9, .55, .3, .2, .25, .4, .6]) * .45
    for lan in range(3):
        N = Lop(W, H)
        for q, d in zip(cot, toi):
            for _ in range(int(r.integers(2, 5))):
                a = int(n * r.uniform(.0, .8)); e = min(n - 2, a + int(n * r.uniform(.10, .42))); j = np.arange(a, e, 5)
                if len(j) < 6: continue
                w = (R[j] - L[j]).mean() * r.uniform(.05, .15); x = at(np.clip(q + r.uniform(-.05, .05), .03, .97), j) + mem(nhieu(len(j), 14, r), 5) * 3 * K
                N.net(x, yy[j], w * np.clip(np.sin(np.linspace(.35, 2.9, len(j))) ** .5, .1, 1), d * r.uniform(.16, .44))
        muc = chong(muc, N.lay() * sm(.36 + .06 * lan, .60 + .05 * lan, kho))
    # 2. net thuan: vach nut doc, thang va dut khuc, thinh thoang gay goc
    P = Lop(W, H)
    for q in np.r_[cot, r.uniform(.05, .95, 9)]:
        a = int(n * r.uniform(.03, .45))
        while a < n * .93:
            d = int(n * r.uniform(.07, .24)); j = np.arange(a, min(a + d, n - 2), 4)
            if len(j) < 6: break
            x = at(np.clip(q, .02, .98), j) + mem(nhieu(len(j), 12, r), 4) * 3.2 * K + np.linspace(0, r.uniform(-7, 7) * K, len(j)); t = np.linspace(0, 1, len(j))
            P.net(x, yy[j], (np.clip(1 - t, 0, 1) ** .6 * np.minimum(1, t * 9)) * r.uniform(1.8, 5.6) * K + .5, r.uniform(.55, .95))
            for _ in range(int(r.integers(2, 6))):                     # tua ngan ben suon vach
                k = int(r.uniform(0, max(1, len(j) - 6))); z = j[k:k + int(r.uniform(6, 20))]; t = np.linspace(0, 1, len(z)); h = r.choice([-1, 1])
                P.net(x[k:k + len(z)] + h * (3 * K + t * r.uniform(3, 15) * K), yy[z] + t * 8 * K, (1 - t) * r.uniform(1., 3.2) * K + .4, r.uniform(.3, .75))
            a += d + int(n * r.uniform(.0, .07)); q += r.uniform(-.03, .03)
    for _ in range(int(r.integers(8, 14))):                            # khe ngang duoi bac da
        i = int(n * r.uniform(.12, .92)); q = r.uniform(.02, .8); w = r.uniform(.05, .20); t = np.linspace(0, 1, 16)
        P.net(at(q, i) + t * w * (R[i] - L[i]), yy[i] + mem(nhieu(16, 5, r), 2) * 3 * K + t * r.uniform(-7, 9) * K, np.sin(t * 2.9 + .15) * r.uniform(1.6, 4.6) * K + .4, r.uniform(.5, .9))
    muc = chong(muc, P.lay() * sm(.26, .50, kho + .08))
    V = Lop(W, H)                                                      # vien nui dam nhat, dut quang
    for q, he in ((L, 1.2), (R, .85)):
        i = np.arange(0, n, 3); V.net(q[i], yy[i], np.clip(.55 + .7 * mem(nhieu(len(i), 18, r), 5) + .3 * nhieu(len(i), 6, r), .08, 1.6) * he * 3.4 * K, .95)
    muc = np.maximum(muc, V.lay() * sm(.14, .38, kho + .12))
    # 3. cay bui: mat do day o dinh, ru xuong theo khe va dong tren bac da
    ph = f_(26 * K, 20 * K) * .6 + f_(9 * K, 8 * K) * .4; bay = sm(.0, .30, (tron * .55 + .10) - up + (ph - .5) * .95) * (.55 + .7 * ph) + sm(.60, .78, ph) * sm(.92, .5, up) * .75
    Mv = np.maximum(M, cv2.dilate(M, np.ones((3, 3), np.uint8), iterations=int(4 * K))); bay = np.clip(bay, 0, 1) * Mv * (up > -.02)
    B = Lop(W, H); nhat = Lop(W, H); so = int(rong * n / (K * K) / 26); px, py = r.uniform(cx - rong * .75, cx + rong * .75, so * 3), dinh + n * r.random(so * 3) ** 1.25 * .95
    for x, yv in sorted(zip(px, py), key=lambda z: z[1]):
        xi, yi = int(x), int(yv)
        if not (0 <= xi < W and 0 <= yi < H) or r.random() > bay[yi, xi] ** 1.5: continue
        z = r.uniform(1.6, 4.6) * K * (rong / (230 * K)) ** .3
        nhat.cham(x, yv + z * .4, z * 1.9, .62, r.uniform(-.5, .5), .16)
        for _ in range(int(r.integers(1, 4))): B.cham(x + r.uniform(-1, 1) * z, yv + r.uniform(-.8, .6) * z, z * r.uniform(.45, .85), r.uniform(.38, .75), r.uniform(-.8, .8), r.choice([.38, .62, .88, .96]))
    b = B.lay(); c = nhat.lay(); muc = np.maximum(chong(muc, c * .85), b)
    return np.maximum(M, sm(.12, .5, np.maximum(b, c * 1.2))), np.clip(muc, 0, 1)


def nui(seed, W=760, H=640):
    """mot cum nui: 2-5 thap, xa ve truoc, nhat hon"""
    r = np.random.default_rng(seed); w, h = W * K, H * K; kieu = seed % 4
    A, I = np.zeros((h, w), np.float32), np.zeros((h, w), np.float32)
    if kieu == 0: ds = [(.50, .04, .46, .30), (.27, .34, .34, .34), (.74, .28, .34, .32)]                    # mot thap lon, hai thap kem
    elif kieu == 1: ds = [(.30, .14, .32, .26), (.60, .05, .36, .24), (.80, .36, .28, .34), (.44, .46, .30, .4)]
    elif kieu == 2: ds = [(.50, .06, .30, .20), (.66, .50, .26, .38)]                                         # cot da cao, manh
    else: ds = [(.24, .40, .34, .45), (.52, .30, .44, .42), (.79, .44, .36, .5), (.63, .60, .28, .5)]          # day dao thap
    for k, (cx, d, rg, tr) in enumerate(ds):
        cx, d, rg = cx + r.uniform(-.03, .03), d + r.uniform(-.03, .04), rg * r.uniform(.88, 1.12)
        m, i = thap(w, h, cx * w, int(max(.035, d) * h), int(h * .985), rg * w, r, tr)
        nhat = .62 if k == 0 and len(ds) > 3 else .92 if k == 0 else 1.; i = i * nhat; A, I = A * (1 - m) + m, I * (1 - m) + i * m
    y = np.arange(h, dtype=np.float32)[:, None] / h; x = np.arange(w, dtype=np.float32)[None] / w
    f = cv2.resize(r.random((9, 12)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); tan = 1 - sm(.70, .97, y + (f - .5) * .22)
    I = I * (1 - .75 * sm(.55, .95, y + (f - .5) * .25)); A = A * tan
    I = np.clip(I * (.93 + .14 * r.random((h, w), np.float32)), 0, .97)
    mau = np.float32([.110, .095, .088]); giay = np.float32([.955, .965, .97])                                # BGR: muc hoi am, giay
    o = giay * (1 - I[..., None]) + mau * I[..., None]
    o, A = cv2.resize(o, (W, H), interpolation=cv2.INTER_AREA), cv2.resize(A, (W, H), interpolation=cv2.INTER_AREA)
    ys, xs = np.where(A > .02); s = (slice(max(0, ys.min() - 4), ys.max() + 4), slice(max(0, xs.min() - 4), xs.max() + 4))
    return (np.dstack([o, A])[s].clip(0, 1) * 255 + .5).astype(np.uint8)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("ra"); p.add_argument("--so", type=int, default=8); p.add_argument("--hat", type=int, default=0); a = p.parse_args()
    os.makedirs(a.ra, exist_ok=True); o = []
    for k in range(a.so):
        im = nui(a.hat * 100 + k); f = os.path.join(a.ra, f"dv{k + 1}.png"); cv2.imwrite(f, im); al = im[..., 3:] / 255.; q = (im[..., :3] * al + np.float32([210, 226, 232]) * (1 - al)).astype(np.uint8)
        t = np.full((660, 780, 3), (210, 226, 232), np.uint8); t[:q.shape[0], 10:10 + q.shape[1]] = q; cv2.putText(t, f"dv{k + 1} {im.shape[1]}x{im.shape[0]}", (14, 650), 0, .8, (30, 30, 190), 2, cv2.LINE_AA); o.append(t); print("da ve", f)
    while len(o) % 4: o.append(np.full_like(o[0], 255))
    cv2.imwrite(os.path.join(a.ra, "kho-da-voi.jpg"), cv2.resize(np.vstack([np.hstack(o[i:i + 4]) for i in range(0, len(o), 4)]), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA))

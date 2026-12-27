#!/usr/bin/env python3
"""Dung tranh cuon thuy mac va ban do thoi gian loang muc tu <du-an>/canh.json.

    python3 dung_tranh.py <du-an>

Ghi ra <du-an>/assets/*, lib/data.js, index.html va cuon.jpg (anh xem truoc ca buc cuon).
Moi so ngau nhien deu co dinh theo "hat_giong", nen chay lai ra dung buc tranh cu.
"""
import html, json, math, os, subprocess, sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KHO = os.environ.get("THUY_MAC_KHO", os.path.expanduser("~/.cache/thuy-mac"))
TRANH = os.path.join(KHO, "openshanshui")
if len(sys.argv) != 2:
    sys.exit(__doc__)
DU_AN = os.path.abspath(sys.argv[1])
A = os.path.join(DU_AN, "assets")
K = json.load(open(os.path.join(DU_AN, "canh.json"), encoding="utf-8"))


def loi(s):
    sys.exit("canh.json: " + s)


# ---------------------------------------------------------------- doc va kiem tra
DAI = float(K["thoi_luong"])
AT = (120, 300, 880, 1240)                   # vung an toan x0, y0, x1, y1: xem shared/khung-hinh.md
DY = float(K.get("dich_y", 0))               # day ca buc tranh xuong (chu khong doi) de chua cho phan tren cho tho
if DY:
    for _q in K["duong"]:
        _q[1] += DY
    for _k, _t in (("nui", "chan"), ("nui_xa", "chan"), ("thuyen", "y"), ("chim", "y")):
        for _q in K.get(_k, []):
            _q[_t] = _q.get(_t, 1190) + DY
    if K.get("nuoc"):
        K["nuoc"]["y"] = K["nuoc"].get("y", 1212) + DY
DUONG = K["duong"]
if len(DUONG) < 3 or len(DUONG[0]) != 3 or len(DUONG[-1]) != 3:
    loi("'duong' can it nhat 3 diem; diem dau va diem cuoi phai co giay: [x, y, giay]")
P = np.float32([p[:2] for p in DUONG])
MOC = [(i, float(p[2])) for i, p in enumerate(DUONG) if len(p) == 3]
if any(b[1] <= a[1] for a, b in zip(MOC, MOC[1:])):
    loi("cac moc giay tren 'duong' phai tang dan")
T0, T1 = MOC[0][1], MOC[-1][1]
ROI = float(K.get("roi", T0 - .33))
if ROI < .3:
    loi("giot muc can roi it nhat 0.3 giay: cho diem dau cua 'duong' giay >= 0.65")
if T1 > DAI - 1.5:
    loi("net but nen xong truoc khi video het it nhat 1.5 giay")
H = 1920
W = int(math.ceil((float(P[:, 0].max()) + 370) / 8) * 8)
if W > 8192:
    loi(f"buc cuon rong {W}px, qua gioi han 8192 cua do hoa; rut ngan 'duong'")
CANH, HOA, DOI = K.get("canh", []), K.get("hoa"), K.get("doi", [])
NUOC = K.get("nuoc") or None
MAT_NUOC = int((NUOC or {}).get("y", 1212))
SEED = int(K.get("hat_giong", 1096))
rg = np.random.default_rng(SEED)
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))


def noise(w, h, s, seed):
    r = np.random.default_rng(seed)
    return cv2.resize(r.random((max(2, int(h / s) + 2), max(2, int(w / s) + 2)), np.float32), (w, h), interpolation=cv2.INTER_CUBIC)


def fbm(w, h, s, seed):
    return sum(noise(w, h, s / 2 ** k, seed + k) * .5 ** k for k in range(4)) / 1.875


def spline(P, step=1.):
    """duong cong muot di qua moi diem; tra ve (toa do, quang duong, quang duong tai tung diem goc)"""
    P = np.float32(P)
    out, moc, dem = [], [], 0
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        n = int(np.hypot(*(c - b)) / step * 1.1) + 2
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        moc.append(dem)
        dem += n
        out.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    q = np.vstack(out + [P[-1:]])
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    u = np.arange(0, s[-1], step)
    return np.c_[np.interp(u, s, q[:, 0]), np.interp(u, s, q[:, 1])], u, s[moc + [len(q) - 1]]


# ---------------------------------------------------------------- net but long
I = np.zeros((H, W), np.float32)            # do dam muc
TL = np.full((H, W), 1e9, np.float32)       # giay muc cham toi
MAU = np.zeros((H, W, 3), np.float32)       # mau rieng (nu hoa)


def net(C, T, w, kho, dam=1., seed=0):
    """mot net: w = nua be rong tung diem, kho = do kho (cao thi xo, lo vet long but)"""
    n = len(C)
    d = np.gradient(C, axis=0)
    d /= np.maximum(np.hypot(*d.T)[:, None], 1e-6)
    nr = np.c_[-d[:, 1], d[:, 0]]
    wm = float(np.max(w))
    m = int(wm * 2.2) + 4
    v = np.linspace(-1.12, 1.12, m)
    r = np.random.default_rng(seed)
    soi = lambda dai, ngang, kieu: cv2.resize(r.random((max(2, n // dai + 2), ngang), np.float32), (m, n), interpolation=kieu)
    lb = soi(170, max(6, int(wm * .9)), cv2.INTER_CUBIC) * .62 + soi(40, max(6, int(wm * .5)), cv2.INTER_CUBIC) * .38
    ria = 1 + (soi(9, 2, cv2.INTER_LINEAR) - .5) * .22
    kh = np.broadcast_to(np.asarray(kho, np.float32), (n,))[:, None]
    av = np.abs(v)[None]
    a = (1 - sm(.86, 1.06, av * ria)) * sm(kh - .10, kh + .12, lb + .18 * (1 - av) + .02) * (.74 + .26 * av ** 1.5) * (.86 + .14 * lb) * dam
    X = (C[:, 0:1] + nr[:, 0:1] * v[None] * w[:, None]).ravel()
    Y = (C[:, 1:2] + nr[:, 1:2] * v[None] * w[:, None]).ravel()
    a, tt = a.ravel(), np.repeat(T, m)
    ok = (X > 1) & (X < W - 2) & (Y > 1) & (Y < H - 2)
    X, Y, a, tt = X[ok], Y[ok], a[ok], tt[ok]
    for ox in (0, .5):
        for oy in (0, .5):
            xi, yi = (X + ox).astype(int), (Y + oy).astype(int)
            np.maximum.at(I, (yi, xi), a)
            np.minimum.at(TL, (yi, xi), tt)


def net_nho(pts, t, w0, kho=.15, dam=.95, seed=5):
    c, s, _ = spline(pts)
    net(c, t + s / 500., w0 * np.interp(s / s[-1], [0, .2, .75, 1], [.35, 1, .9, .25]), kho, dam, seed)


C, S, tai_diem = spline(P)
L = S[-1]
Tline = np.interp(S, [tai_diem[i] for i, _ in MOC], [t for _, t in MOC])
_k = min(200, len(S) // 4)
Tline = np.convolve(np.pad(Tline, _k, mode="reflect", reflect_type="odd"), np.ones(2 * _k + 1) / (2 * _k + 1), "valid")
u = S / L
BUT = K.get("but", {})
rong = np.array(BUT.get("rong", [[0, 1.5], [.03, 25], [.12, 15], [.35, 12], [.5, 22], [.7, 11], [.88, 18], [1, 5]]), float)
khob = np.array(BUT.get("kho", [[0, .04], [.05, .14], [.14, .58], [.4, .36], [.6, .60], [.85, .32], [1, .4]]), float)
_g = np.arange(0, L + 520, 260)
w = np.interp(u, *rong.T) * (.78 + .5 * np.interp(S, _g, rg.random(len(_g))))
net(C, Tline, w, np.interp(u, *khob.T), 1., 1)

tai_x = lambda x: int(np.argmin(np.abs(C[:, 0] - x)))
giay_x = lambda x: float(Tline[tai_x(x)])

# ---------------------------------------------------------------- canh cay moc ra tu net chinh
rc_, NGON = np.random.default_rng(SEED + 7), []


def cay(p, t, goc, dai, w0, cap):
    k = max(3, int(dai / 58))
    q, a = [p], goc
    for _ in range(k):
        a += rc_.uniform(-.42, .42)
        q.append((q[-1][0] + math.cos(a) * dai / k, q[-1][1] + math.sin(a) * dai / k))
    c, s, _ = spline(q)
    T = t + s / 420.
    ww = np.interp(s / s[-1], [0, .5, 1], [w0, w0 * .66, w0 * .30]) * (.85 + .3 * np.interp(s, np.linspace(0, s[-1], k * 2), rc_.random(k * 2)))
    net(c, T, ww, .24, .96, int(rc_.integers(1e6)))
    if cap < 2:
        for f in ([.42, .74] if cap == 0 else [.55]):
            i = int(f * len(c))
            cay(tuple(c[i]), float(T[i]), a + rc_.choice([-1, 1]) * rc_.uniform(.55, .95), dai * rc_.uniform(.42, .6), w0 * .52, cap + 1)
    NGON.append((tuple(c[-1]), float(T[-1])))


for vt, goc, dai, w0 in CANH:
    i = min(len(C) - 1, int(vt * len(C)))
    cay(tuple(C[i]), float(Tline[i]) + .05, goc, dai, w0, 0)

# ---------------------------------------------------------------- thuyen, chim, gon nuoc, net thuan
THUYEN = K.get("thuyen", [])
for q in THUYEN:
    x, y = q["x"], q["y"]
    t = float(q.get("giay", giay_x(x) + .2))
    net_nho([(x - 92, y - 12), (x - 50, y + 8), (x + 10, y + 12), (x + 70, y + 2), (x + 104, y - 18)], t, 8)
    net_nho([(x - 60, y + 3), (x + 10, y + 9), (x + 66, y - 2)], t + .05, 7, .2)
    net_nho([(x - 34, y - 6), (x - 26, y - 34), (x + 4, y - 40), (x + 30, y - 30), (x + 34, y - 6)], t + .1, 5, .2)
    net_nho([(x + 62, y - 4), (x + 60, y - 30), (x + 66, y - 48)], t + .2, 7)
    net_nho([(x + 52, y - 55), (x + 66, y - 66), (x + 82, y - 53)], t + .25, 5)
    net_nho([(x + 40, y - 44), (x + 84, y - 10), (x + 128, y + 34)], t + .3, 2.4)
for q in K.get("chim", []):
    for k in range(int(q.get("so", 9))):
        x = q["x"] + k * 36 + rg.uniform(-14, 14)
        y = q["y"] - abs(k - 3) * 20 + rg.uniform(-10, 10)
        z = rg.uniform(.7, 1.1)
        net_nho([(x - 20 * z, y - 8 * z), (x - 8 * z, y - 11 * z), (x, y), (x + 9 * z, y - 12 * z), (x + 22 * z, y - 7 * z)],
                float(q.get("giay", giay_x(q["x"]))) + k * .09, 2.6, .05, .8, k + 900)
if NUOC:
    for k in range(int(NUOC.get("gon", (NUOC["den"] - NUOC["tu"]) / 22))):
        x, y = rg.uniform(NUOC["tu"], NUOC["den"]), MAT_NUOC + 24 + rg.random() ** 1.6 * 230
        ln = rg.uniform(40, 190) * (1 + (y - MAT_NUOC - 24) / 260)
        if any(a < x < b for a, b in DOI) or any(abs(x + ln / 2 - q["x"]) < 190 and abs(y - q["y"]) < 46 for q in THUYEN):
            continue
        net_nho([(x, y), (x + ln * .3, y - rg.uniform(1, 4)), (x + ln * .7, y + rg.uniform(0, 4)), (x + ln, y)],
                giay_x(x) + .25 + (y - MAT_NUOC - 24) / 420, rg.uniform(1.4, 3.6), .34, rg.uniform(.16, .42), k + 50)
for a, b in DOI:                             # suon doi: net but kho theo doc nui, ngay duoi net chinh
    vung = np.where((C[:, 0] > a) & (C[:, 0] < b))[0]
    if len(vung) < 50:
        loi(f"'doi' [{a}, {b}] khong nam tren 'duong'")
    dinh = C[vung[np.argmin(C[vung, 1])], 0]
    for k in range(int((b - a) / 13)):
        x = rg.uniform(a + 60, b - 140)
        i = int(vung[np.argmin(np.abs(C[vung, 0] - x))])
        y, h = C[i, 1] + rg.uniform(14, 40), 1 if x > dinh else -1
        ln = rg.uniform(40, 190) * np.clip((MAT_NUOC - 12 - y) / 230, .15, 1)
        net_nho([(x, y), (x + h * ln * .22, y + ln * .34), (x + h * ln * .40, y + ln * .72), (x + h * ln * .62, y + ln)],
                float(Tline[i]) + .15 + rg.uniform(0, .3), rg.uniform(2.5, 8), rg.uniform(.36, .56), rg.uniform(.35, .8), k + 3000)


# ---------------------------------------------------------------- nui
def nap(ten):
    for f in (os.path.join(DU_AN, "paintings", ten + ".png"), os.path.join(KHO, "da-voi", ten + ".png"), os.path.join(TRANH, "peaks", ten + "_ink_L1.png")):
        if os.path.exists(f):
            im = cv2.imread(f, -1)
            if im is None or im.ndim != 3 or im.shape[2] != 4:
                loi(f"{f} phai la PNG co nen trong suot")
            return im.astype(np.float32) / (65535 if im.dtype == np.uint16 else 255)
    loi(f"khong thay tranh nui '{ten}' (tim trong {DU_AN}/paintings, {KHO}/da-voi va {TRANH}/peaks)")


def dat(rgb, al, q, dam, mo=0):
    im, k = nap(q["tranh"]), float(q.get("co", 1))
    im = im[:, ::-1] if q.get("lat") else im
    a, c = im[..., 3], im[..., :3] * im[..., 3:]
    f = cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA
    a, c = (np.clip(cv2.resize(z, None, fx=k, fy=k, interpolation=f), 0, 1) for z in (a, c))
    if k > 1:
        c = np.clip(c + (c - cv2.GaussianBlur(c, (0, 0), 1.6)) * .7, 0, 1)
    if mo:
        a, c = cv2.GaussianBlur(a, (0, 0), mo), cv2.GaussianBlur(c, (0, 0), mo)
    h, w = a.shape
    tan = (1 - sm(.80, 1., np.arange(h)[:, None] / h)) * dam          # chan nui tan vao suong
    a, c = a * tan, c * tan[..., None]
    x0, y0 = int(q["x"] - w / 2), int(q.get("chan", 1190) - h)
    X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + w, rgb.shape[1]), min(y0 + h, H)
    if X1 <= X0 or Y1 <= Y0:
        return
    s, d = (slice(Y0 - y0, Y1 - y0), slice(X0 - x0, X1 - x0)), (slice(Y0, Y1), slice(X0, X1))
    rgb[d] = rgb[d] * (1 - a[s][..., None]) + c[s]
    al[d] = al[d] * (1 - a[s]) + a[s]


xam = lambda c, sac: c * sac + c.mean(2, keepdims=True) * (1 - sac)
MC, MA = np.zeros((H, W, 3), np.float32), np.zeros((H, W), np.float32)
for q in K.get("nui", []):
    dat(MC, MA, q, float(q.get("dam", .95)))
xs, yy = np.arange(W), np.arange(H, dtype=np.float32)[:, None]
for a, b in DOI:                             # muc loang nhat dan duoi suon doi, che nui phia sau
    vung = np.where((C[:, 0] > a - 5) & (C[:, 0] < b + 5))[0]
    o = vung[np.argsort(C[vung, 0])]
    yc = np.interp(xs, C[o, 0], C[o, 1])[None]
    f1 = fbm(W, H, 220, SEED + 40)
    be = min(160, (b - a) / 4)
    che = ((yy > yc - 2) & (xs[None] > a) & (xs[None] < b)) * np.exp(-np.clip(yy - yc, 0, None) / (70 + 120 * f1)) \
        * (sm(a, a + be, xs) * (1 - sm(b - be, b, xs)))[None] * (1 - sm(MAT_NUOC - 52, MAT_NUOC + 28, yy))
    d = np.clip(che * (.02 + .95 * f1 ** 1.6) * .62, 0, 1).astype(np.float32)
    MC, MA = MC * (1 - che[..., None] * .97) + d[..., None] * .10, MA * (1 - che * .97) + d
MC, MA = xam(MC, .35).astype(np.float32), MA.astype(np.float32)
if NUOC:                                     # bong nui duoi nuoc
    hh = min(300, H - MAT_NUOC, MAT_NUOC // 2)
    rf, rm = (cv2.blur(cv2.resize(z[MAT_NUOC - 2 * hh:MAT_NUOC][::-1], (W, hh)), (9, 23)) for z in (MA, MC))
    loang = cv2.resize(rg.random((max(2, hh // 6), max(2, W // 120))).astype(np.float32), (W, hh))
    a = np.clip((1 - (rm / np.maximum(rf, 1e-3)[..., None]).mean(2)) * rf * (np.linspace(1, 0, hh) ** 1.4)[:, None] * (.34 + .3 * loang) * 1.1, 0, 1)
    a = a * (sm(NUOC["tu"] - 300, NUOC["tu"], xs) * (1 - sm(NUOC["den"] + 70, NUOC["den"] + 240, xs)))[None]
    d = slice(MAT_NUOC, MAT_NUOC + hh)
    MA[d], MC[d] = 1 - (1 - MA[d]) * (1 - a), MC[d] + a[..., None] * .16

# ---------------------------------------------------------------- hoa: mau dam o ria canh nhu mau nuoc kho
SON = np.float32([.15, .13, .66])            # BGR, do son
hb = (0, 0, 360)
HR, KIN, TH = np.ones((360, 360, 3), np.float32), np.zeros((360, 360), np.float32), np.full((360, 360), 60, np.float32)


def lap(T):
    """keo gia tri ra ngoai ria net, de noi suy khong bi vien"""
    bad = (T > 1e8).astype(np.uint8)
    _, lb = cv2.distanceTransformWithLabels(bad, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    m = np.zeros(lb.max() + 1, np.float32)
    m[lb[bad == 0]] = T[bad == 0]
    return m[lb]


MUC = np.float32([.085, .075, .070])
if HOA:
    i = min(len(C) - 1, int(HOA.get("vi_tri", .92) * len(C)))
    hx, hy, rr, th = int(C[i, 0]) + 6, int(C[i, 1]) - 8, float(HOA.get("co", 96)), float(HOA.get("giay", T1 + .6))
    if rr > 98:
        loi("'hoa.co' toi da 98")
    if not (180 <= hx < W - 180 and 180 <= hy < H - 180):
        loi("hoa nam qua sat mep buc cuon")
    giu = I, TL
    I, TL = np.zeros((H, W), np.float32), np.full((H, W), 1e9, np.float32)
    n = int(rr * 1.8)
    m = 2 * n + 1
    Y0, X0 = np.mgrid[-n:n + 1, -n:n + 1].astype(np.float32) / rr
    X, Y = X0 * math.cos(.5) + Y0 * math.sin(.5), (-X0 * math.sin(.5) + Y0 * math.cos(.5)) / .84
    r5, ng = np.random.default_rng(SEED + 2700), -.3
    f, hat, Pc = fbm(m, m, rr * .9, SEED + 31) - .5, fbm(m, m, 9, SEED + 33) - .5, np.zeros((m, m), np.float32)
    for k in r5.permutation(5):              # tung canh rieng, mep chong len nhau
        a0 = ng + k * 1.2566 + r5.uniform(-.13, .13)
        R0, wd = r5.uniform(.46, .56), r5.uniform(.40, .50)
        cx, cy = math.cos(a0) * R0, math.sin(a0) * R0
        p, q = (X - cx) * math.cos(a0) + (Y - cy) * math.sin(a0), -(X - cx) * math.sin(a0) + (Y - cy) * math.cos(a0)
        e = np.hypot(p / .47, q / (wd * (1 + .22 * np.clip(p / .47, -1, 1)))) * (1 + f * .42) + .10 * np.exp(-(np.arctan2(q, p) / .16) ** 2) * r5.uniform(.3, 1.2)
        z = (1 - sm(.95, 1.03, e)) * (.36 + .34 * r5.random() * np.clip(.5 + p, 0, 1) + .50 * np.exp(-((e - .93) / .06) ** 2) * r5.uniform(.5, 1)
                                     + f * .55 + hat * .22 + .22 * np.exp(-np.clip(p + .47, 0, 9) / .16))
        Pc = np.where(e < 1., np.clip(z, 0, 1) + Pc * .45, Pc)
    Pc = np.clip(Pc, 0, .96)
    d = (slice(hy - n, hy + n + 1), slice(hx - n, hx + n + 1))
    HM = np.zeros((H, W, 3), np.float32)
    HM[d] = Pc[..., None] * (1 - SON)
    TL[d] = np.where(Pc > .01, th + np.hypot(X, Y) * .85 + f * .5, TL[d])
    for j in range(17):                      # nhi hoa
        b, l = ng + j / 17 * 6.283 + rg.uniform(-.1, .1), rr * rg.uniform(.26, .46)
        net_nho([(hx + math.cos(b) * rr * .05, hy + math.sin(b) * rr * .05), (hx + math.cos(b + .05) * l * .6, hy + math.sin(b + .05) * l * .6),
                 (hx + math.cos(b) * l, hy + math.sin(b) * l)], th + .9, rr * .013 + .7, .0, .75, j)
        o = (int(hx + math.cos(b) * l), int(hy + math.sin(b) * l))
        cv2.circle(I, o, max(2, int(rr * .032)), .95, -1, cv2.LINE_AA)
        cv2.circle(TL, o, max(3, int(rr * .05)), th + 1.1, -1)
    hb = (hx - 180, hy - 180, 360)
    o = (slice(hb[1], hb[1] + 360), slice(hb[0], hb[0] + 360))
    HR = (1 - HM[o]) * (1 - I[o][..., None] * (1 - MUC))
    KIN = cv2.GaussianBlur(np.maximum((HM[o].max(2) > .03).astype(np.float32), I[o]), (0, 0), 1.)
    TH = lap(TL)[o]
    I, TL = giu
if K.get("nu", bool(HOA)):
    for (px, py), t in NGON[::2]:
        if (HOA and math.hypot(px - hx, py - hy) < 150) or not (40 < py < H - 40 and 40 < px < W - 40):
            continue
        rr = rg.uniform(9, 15)
        n = int(rr * 2)
        Y, X = np.mgrid[-n:n + 1, -n:n + 1].astype(np.float32) / rr
        p = (1 - sm(.85, 1.05, np.hypot(X, Y * 1.12))) * (.55 + .4 * np.hypot(X, Y))
        d = (slice(int(py) - n, int(py) + n + 1), slice(int(px) - n, int(px) + n + 1))
        MAU[d] = MAU[d] * (1 - p[..., None]) + p[..., None] * (1 - SON)
        TL[d] = np.where(p > .01, t + 1. + np.hypot(X, Y) * .25, TL[d])

# ---------------------------------------------------------------- nui xa, may quay, ban do thoi gian
KF, NHIP = .5, 60
tt = np.arange(0, int((DAI + 1) * NHIP)) / NHIP
tip, tipy = np.interp(tt, Tline, C[:, 0]), np.interp(tt, Tline, C[:, 1])
ker = np.hanning(97)
cam = np.convolve(np.pad(np.clip(tip - 650, 0, W - 1140), 48, mode="edge"), ker / ker.sum(), "valid")
WF = int(math.ceil((cam.max() * KF + 1080 + 500) / 8) * 8)
FC, FA = np.zeros((H, WF, 3), np.float32), np.zeros((H, WF), np.float32)
for q in K.get("nui_xa", []):
    dat(FC, FA, q, float(q.get("dam", .27)), 1.6)
FC = xam(FC, .25).astype(np.float32)

w2, h2 = W // 2, H // 2
nho = lambda z: cv2.resize(z, (w2, h2), interpolation=cv2.INTER_AREA)
G = np.full((h2, w2), 1e9, np.float32)
n = int((min(c[0] for c in CANH) if CANH else 1.) * len(C))
xi, yi = np.clip((C[:n] / 2).astype(int), 0, [w2 - 1, h2 - 1]).T
G[yi, xi] = Tline[:n] + .10
soi = fbm(w2, h2, 90, SEED + 70) * .5 + fbm(w2, h2, 18, SEED + 80) * .5
dam = nho(1 - (MC / np.maximum(MA, 1e-3)[..., None]).mean(2)) * nho(MA)
V = (105 + 190 * soi ** 1.5 + 230 * dam) * np.clip((soi - .18) * 2.4, .35, 1.5) * float(K.get("toc_do_loang", 1))
may = os.path.join(KHO, "loan")
nguon = os.path.join(HERE, "loan.c")
os.makedirs(KHO, exist_ok=True)
if not os.path.exists(may) or os.path.getmtime(may) < os.path.getmtime(nguon):
    subprocess.run(["gcc", "-O3", "-o", may, nguon, "-lm"], check=True)
g_, t_ = os.path.join(DU_AN, ".g.bin"), os.path.join(DU_AN, ".t.bin")
np.concatenate([G.ravel(), V.astype(np.float32).ravel()]).tofile(g_)
subprocess.run([may, str(w2), str(h2), g_, t_], check=True)
TM = np.fromfile(t_, np.float32).reshape(h2, w2)
os.remove(g_)
os.remove(t_)
tf = np.zeros(WF, np.float32)
for x in range(WF):                          # nui xa hien ra khi ngoi but di ngang qua no tren man hinh
    d = cam * KF + (tip - cam) - x
    i = int(np.argmax(d > 0)) if (d > 0).any() else int(np.argmax(d))
    tf[x] = tt[i] + max(0., -float(d.max())) / 420.
TF = cv2.resize(np.maximum(tf, T0 + .15)[None], (WF // 2, 1)) + np.clip(1130 - np.arange(h2)[:, None] * 2, -60, 900) / 620. + (fbm(WF // 2, h2, 120, SEED + 90) - .5) * 1.5 + .2

# ---------------------------------------------------------------- ghi file
os.makedirs(A, exist_ok=True)
anh = lambda ten, z, q=94: cv2.imwrite(os.path.join(A, ten), np.clip(z * 255, 0, 255).astype(np.uint8), [1, q])
for ten, T in (("TL", nho(lap(TL))), ("TM", TM), ("TF", TF), ("TH", TH)):
    np.clip(T, 0, 120).astype(np.float16).tofile(os.path.join(A, ten + ".bin"))
TR = (1 - I[..., None] * (1 - MUC)) * (1 - MAU)
anh("net.jpg", TR, 95)
anh("nui.jpg", 1 - MA[..., None] + MC)
anh("nuiA.jpg", MA, 92)
anh("xa.jpg", 1 - FA[..., None] + FC)
anh("hoa.jpg", HR, 95)
anh("hoaA.jpg", KIN, 95)
for f, ten, cao in (("drop.png", "giot", 420), ("splash.png", "toe", 900)):
    im = cv2.imread(os.path.join(TRANH, f), -1)
    if im is None:
        sys.exit(f"khong thay {TRANH}/{f}: chay moi.sh truoc")
    if ten == "giot":                        # phan duoi cua giot muc mo dan len tren
        im[..., 3] = (im[..., 3] * sm(0, .22, np.arange(im.shape[0]) / im.shape[0])[:, None]).astype(np.uint8)
    k = cao / im.shape[0]
    cv2.imwrite(os.path.join(A, ten + ".png"), cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA))
r1 = lambda z: [round(float(v), 1) for v in z]
D = dict(dy=DY, hb=hb, W=W, H=H, WF=WF, KF=KF, t0=T0, t1=T1, roi=ROI, giot=r1(C[0]), suong=float((NUOC or {}).get("den", W)) - 30,
         cam=r1(cam[::4]), tip=[r1(z) for z in np.c_[tip, tipy][::4]])
open(os.path.join(DU_AN, "lib", "data.js"), "w").write("export default " + json.dumps(D))

# ---------------------------------------------------------------- chu
khoi, ra = [], []
for i, q in enumerate(K.get("chu", []), 1):
    tu = [z for dong in q["dong"] for z in dong.split()]
    vao = q.get("vao") or [round(float(z), 2) for z in np.linspace(q["tu"], q["den"], len(tu))]
    if len(vao) != len(tu):
        loi(f"doan chu {i} co {len(tu)} chu nhung {len(vao)} moc 'vao'")
    het = float(q.get("ra", DAI))
    if q.get("y", AT[1]) < AT[1] or q.get("y", AT[1]) + 1.16 * q.get("co", 90) * len(q["dong"]) > AT[3]:
        print(f"CHU Y: doan chu {i} ra ngoai vung an toan y {AT[1]}-{AT[3]}, giao dien TikTok hoac logo goc se de len")
    if het < vao[-1] + 1.3 and het < DAI:
        print(f"CHU Y: doan chu {i} chi dung yen {het - vao[-1] - .85:.1f} giay truoc khi mo di")
    dong = "<br>".join(" ".join(f'<span class="w">{html.escape(z)}</span>' for z in d.split()) for d in q["dong"])
    khoi.append(f'  <div id="l{i}" class="line clip" style="left:{q.get("x", AT[0])}px;top:{q.get("y", AT[1])}px;font-size:{q.get("co", 90)}px" '
                f'data-start="{vao[0] - .2:.2f}" data-duration="{het - vao[0] + .2:.2f}" data-track-index="1" data-w="{",".join(map(str, vao))}">{dong}</div>')
    if het < DAI:
        ra.append([f"#l{i}", round(het - .72, 2)])
tb, tr = K.get("ten_bai"), K.get("trien")
x0 = float(cam[-1])                          # khung hinh cuoi nhin tu x0 den x0 + 1080
_c = (K.get("chu") or [{"dong": []}])[-1]    # mac dinh: ten bai nam ngay duoi doan tho cuoi, dau trien di lien sau ten bai
YT = int(_c.get("y", AT[1]) + 1.16 * _c.get("co", 90) * len(_c["dong"]) + 24)
for ten, q, cao, mac in (("ten_bai", tb, 50, YT), ("trien", tr, 92, YT - 22)):
    if not q:
        continue
    y, x = q.get("y", mac), q.get("x", AT[0])
    if y < AT[1] or y + cao > AT[3]:
        print(f"CHU Y: '{ten}' (y={y}) ra ngoai vung an toan y {AT[1]}-{AT[3]}")
    if any(y - 60 < z["y"] < y + cao + 60 and x0 + x < z["x"] + 130 and z["x"] - 100 < x0 + x + 700 for z in THUYEN):
        print(f"CHU Y: '{ten}' (y={y}) de len thuyen o khung hinh cuoi; doi 'y' hoac doi cho thuyen")
    elif NUOC and NUOC["den"] > x0 + 150 and y < MAT_NUOC + 250 and y + cao > MAT_NUOC:
        print(f"CHU Y: '{ten}' (y={y}) nam tren gon nuoc o khung hinh cuoi; nen dung 'nuoc.den' truoc x={x0 + 100:.0f}")
if tb:
    khoi.append(f'  <div id="ten" class="clip" style="left:{tb.get("x", AT[0])}px;top:{tb.get("y", YT)}px" data-start="{tb["giay"]}" data-duration="{DAI - tb["giay"]:.2f}" data-track-index="2">{html.escape(tb["chu"])}</div>')
if tr:
    khoi.append(f'  <div id="seal" class="clip" style="left:{tr.get("x", AT[0])}px;top:{tr.get("y", YT - 22)}px" data-theo="{int(bool(tb) and "x" not in tr)}" data-start="{tr["giay"]}" data-duration="{DAI - tr["giay"]:.2f}" data-track-index="3">'
                + "".join(f"<i>{html.escape(z)}</i>" for z in tr.get("chu", ["Thi", "Sử", "Hùng", "Ca"])) + "</div>")
if os.path.exists(os.path.join(A, "tieng.wav")):
    khoi.append(f'  <audio id="a" src="assets/tieng.wav" data-start="0" data-duration="{DAI}" data-track-index="4" data-volume="1"></audio>')
mau = open(os.path.join(HERE, "..", "template", "index.html"), encoding="utf-8").read()
for a, b in (("{{DAI}}", f"{DAI:g}"), ("{{KHOI}}", "\n".join(khoi)), ("{{RA}}", json.dumps(ra)),
             ("{{TEN}}", str(tb["giay"]) if tb else "null"), ("{{TRIEN}}", str(tr["giay"]) if tr else "null")):
    mau = mau.replace(a, b)
open(os.path.join(DU_AN, "index.html"), "w", encoding="utf-8").write(mau)

# ---------------------------------------------------------------- anh xem truoc, co vach toa do
pv = TR * (1 - MA[..., None] + MC)
if HOA:
    o = (slice(hb[1], hb[1] + 360), slice(hb[0], hb[0] + 360))
    pv[o] = pv[o] * (1 - KIN[..., None]) + HR * KIN[..., None]
k = 1900 / W
pv = cv2.resize(np.clip(pv * 255, 0, 255).astype(np.uint8), None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
for x in range(0, W, 250):
    cv2.line(pv, (int(x * k), 0), (int(x * k), 8 if x % 500 else 16), (150, 90, 30), 1)
    if x % 500 == 0:
        cv2.putText(pv, str(x), (int(x * k) + 3, 26), 0, .38, (150, 90, 30), 1, cv2.LINE_AA)
for y in range(250, H, 250):
    cv2.line(pv, (0, int(y * k)), (8, int(y * k)), (150, 90, 30), 1)
    cv2.putText(pv, str(y), (10, int(y * k) + 4), 0, .34, (150, 90, 30), 1, cv2.LINE_AA)
for i, (x, y) in enumerate(P):
    cv2.circle(pv, (int(x * k), int(y * k)), 3, (40, 40, 220), -1, cv2.LINE_AA)
    cv2.putText(pv, f"{Tline[min(len(Tline) - 1, int(tai_diem[i]))]:.1f}s", (int(x * k) - 8, int(y * k) + 18), 0, .34, (40, 40, 220), 1, cv2.LINE_AA)
cv2.imwrite(os.path.join(DU_AN, "cuon.jpg"), pv)
toc = np.gradient(tip, 1 / NHIP)
print(f"buc cuon {W}x{H}, net but {L:.0f}px tu {T0:g}s den {T1:g}s, ngoi but nhanh nhat {np.hypot(toc, np.gradient(tipy, 1 / NHIP)).max():.0f}px/s")
print(f"da ghi {DU_AN}/index.html va cuon.jpg")

#!/usr/bin/env python3
"""Tách một ảnh phẳng thành nhiều lớp gần xa, vá phần bị che, để máy quay đi thật trong không gian 3D.

  tach_lop.py images/nuisong.jpg assets/nuisong [--lop 3]

Ghi assets/nuisong_0.jpg (lớp xa nhất, kín), _1.png, _2.png... (nền trong suốt), nuisong_sau.png (độ sâu từng lớp)
và nuisong_lop.jpg để nhìn. Độ sâu lấy từ images/nuisong.sau.png nếu có, không thì tự tính.
Cần: numpy, opencv-contrib-python-headless (để vẽ tiếp phần bị che cho đẹp) hoặc opencv-python-headless, onnxruntime (khi phải tính độ sâu)
"""
import argparse, sys
from pathlib import Path
import cv2, numpy as np

sys.path.append(str(Path(__file__).resolve().parents[2] / "shared" / "scripts"))
W, H = 1152, 2048


def loc(I, p, r, e):
    """lọc dẫn hướng: kéo mép độ sâu khớp mép ảnh"""
    b = lambda z: cv2.blur(z, (2 * r + 1,) * 2); mI, mp = b(I), b(p); a = (b(I * p) - mI * mp) / (b(I * I) - mI * mI + e); return b(a) * I + b(mp - a * mI)


def va(im, co):
    """vá phần co == 0 bằng màu quanh đó, từ thô tới mịn (kéo - đẩy)"""
    im = im.astype(np.float32); w = co.astype(np.float32); thap = [(im * w[..., None], w)]
    while min(thap[-1][1].shape) > 3:
        a, b = thap[-1]; s = (max(1, b.shape[1] // 2), max(1, b.shape[0] // 2)); a, b = cv2.resize(a, s, interpolation=cv2.INTER_AREA), cv2.resize(b, s, interpolation=cv2.INTER_AREA); thap.append((a, b))
    o = thap[-1][0] / np.maximum(thap[-1][1], 1e-6)[..., None]
    for a, b in thap[-2::-1]:
        o = cv2.resize(o, (b.shape[1], b.shape[0]), interpolation=cv2.INTER_LINEAR); k = np.clip(b * 1.0, 0, 1)[..., None]; o = np.where(b[..., None] > 1e-4, a / np.maximum(b, 1e-6)[..., None], 0) * k + o * (1 - k)
    return o


def ve_tiep(im, v, cua, truoc, che):
    """vẽ tiếp phần bị che bằng cách chép mảng có thật trong ảnh (sóng nước, đất, mây), không bệt như làm mờ. Chỉ làm dải sát mép, là phần máy quay có thể để lộ.
    Cần opencv-contrib-python-headless; không có thì kéo dài nét vẽ ở sát mép."""
    DAI_ = 150; s = (W // 3, H // 3); xa = cv2.distanceTransform(1 - cua, cv2.DIST_L2, 5); thieu = truoc & (che > .02) & (xa < DAI_)
    if not thieu.any(): return v
    nho = cv2.resize(np.where((~truoc)[..., None], im, v).clip(0, 255).astype(np.uint8), s, interpolation=cv2.INTER_AREA); m = (cv2.resize(thieu.astype(np.uint8) * 255, s, interpolation=cv2.INTER_AREA) > 8).astype(np.uint8); o = None
    if hasattr(cv2, "xphoto"):
        # phần sâu hơn dải này cũng chưa biết: che luôn bằng gương của chính lớp, để không chép nhầm mảng mờ
        lab = cv2.cvtColor(nho, cv2.COLOR_BGR2LAB); biet = (1 - m) * 255; o = np.zeros_like(lab); cv2.xphoto.inpaint(lab, biet, o, cv2.xphoto.INPAINT_SHIFTMAP); hong = ((o.max(2) == 0) & (m > 0)).astype(np.uint8); o = cv2.cvtColor(o, cv2.COLOR_LAB2BGR)
        if hong.any(): o = cv2.inpaint(o, cv2.dilate(hong, np.ones((3, 3), np.uint8)), 4, cv2.INPAINT_TELEA) if hong.mean() < .5 * m.mean() else None
    if o is None: o = cv2.inpaint(nho, m, 4, cv2.INPAINT_TELEA)
    o = cv2.resize(o, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32); k = np.clip(2 * (1 - xa / DAI_), 0, 1)[..., None] * thieu[..., None]; v = v * (1 - k) + o * k
    # vài điểm sát mép: giữ đúng màu của điểm thật gần nhất, để đường nối giữa hai lớp không hiện thành sợi chỉ sáng
    _, lb = cv2.distanceTransformWithLabels(1 - cua, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); m = cv2.blur(im, (3, 3)); c = np.zeros((lb.max() + 1, 3), np.float32); c[lb[cua > 0]] = m[cua > 0]
    k = (np.clip((26 - xa) / 14, 0, 1) * truoc)[..., None]; return v * (1 - k) + cv2.GaussianBlur(c[lb], (0, 0), 1.5) * k


def nguong(d, n):
    """chọn chỗ cắt: mức độ sâu đi theo mép vật nhiều nhất và cắt ngang thân vật ít nhất"""
    q = cv2.resize(d, (288, 512), interpolation=cv2.INTER_AREA); k9, k3 = np.ones((9, 9), np.uint8), np.ones((3, 3), np.uint8); thap, cao = cv2.erode(q, k9), cv2.dilate(q, k9); e3, d3 = cv2.erode(q, k3), cv2.dilate(q, k3); mep = cao - thap > .09
    T = np.arange(.05, .93, .01); con = mep.copy(); o = []
    vien = [(e3 < t) & (d3 >= t) for t in T]; sach = np.array([(v & mep & (thap + .02 < t) & (cao - .02 > t)).sum() / max(v.sum(), 1) for v, t in zip(vien, T)])   # phần đường cắt nằm đúng trên mép vật
    for _ in range(n - 1):
        diem = np.array([(v & con & (thap + .02 < t) & (cao - .02 > t)).sum() for v, t in zip(vien, T)], float) * np.clip((sach - .30) / .5, 0, 1); diem[[any(abs(t - x) < .06 for x in o) for t in T]] = 0
        if diem.max() < 60: break
        ok = np.where(diem > .93 * diem.max())[0]; t = float(T[ok[len(ok) // 2]]); o.append(t); con &= ~((thap + .02 < t) & (cao - .02 > t))
    return sorted(round(x, 2) for x in o) or [round(float(np.median(q)), 2)]


def got_mep(im, d):
    """độ sâu AI bị nhoè ở mép vật. Mỗi điểm trong dải nhoè được trả về hẳn phía gần hoặc phía xa, tuỳ màu nó giống bên nào"""
    q = cv2.resize(d, (W // 2, H // 2), interpolation=cv2.INTER_AREA); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))
    lo, hi = (cv2.resize(cv2.GaussianBlur(f(q, e), (0, 0), 2), (W, H)) for f in (cv2.erode, cv2.dilate)); r = hi - lo; u = (d - lo) / np.maximum(r, 1e-4); mep = r > .07
    c = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2LAB), (0, 0), 1.1).astype(np.float32)
    def tb(m):
        m = m.astype(np.float32); w = cv2.blur(m, (45, 45)); return cv2.blur(c * m[..., None], (45, 45)) / np.maximum(w, 1e-4)[..., None], w
    (a, wa), (b, wb) = tb(u > .80), tb(u < .20); da, db = ((c - a) ** 2).sum(2), ((c - b) ** 2).sum(2)
    p = db / np.maximum(da + db, 1e-3) * .62 + np.clip(u, 0, 1) * .38; p = cv2.GaussianBlur(p, (0, 0), 1.6); dai = mep & (u > .12) & (u < .90) & (wa > .01) & (wb > .01)
    return np.where(dai, np.where(p > .5, np.maximum(d, lo + .92 * r), np.minimum(d, lo + .08 * r)), d).astype(np.float32)


def tach(vao, ra, n=3):
    im = cv2.imread(str(vao)); assert im is not None, f"không đọc được {vao}"
    k = max(W / im.shape[1], H / im.shape[0]); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); y, x = (im.shape[0] - H) // 2, (im.shape[1] - W) // 2; im = im[y:y + H, x:x + W]
    f = Path(vao).with_suffix(".sau.png")
    if f.exists(): d = cv2.imread(str(f), cv2.IMREAD_UNCHANGED).astype(np.float32); d /= 65535 if d.max() > 255 else 255
    else:
        from cong_cu import do_sau
        d = do_sau(im[:, :, ::-1])
    d = cv2.resize(d, (W, H), interpolation=cv2.INTER_CUBIC); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    d = np.clip(loc(g, d, 10, 1e-3), 0, 1); lo, hi = np.percentile(d, [.5, 99.5]); d = got_mep(im, np.clip((d - lo) / (hi - lo), 0, 1).astype(np.float32))
    ng = [0.] + nguong(d, n); n = len(ng); Path(ra).parent.mkdir(parents=True, exist_ok=True); sau, xem = [], []; r = np.random.default_rng(1)
    hat = im.astype(np.float32) - cv2.GaussianBlur(im, (0, 0), 3); hat = hat[r.permutation(H)]            # vân giấy mượn từ chính ảnh, để chỗ vá không bệt
    lop = cv2.medianBlur(np.digitize(d, ng[1:]).astype(np.uint8), 7)
    for i in range(1, n):                                                                                    # mảnh vụn: trả về lớp sau; lớp trước ôm thêm vài điểm viền, để viền màu của vật không dính lại nền
        m = (lop >= i).astype(np.uint8); k, lb, st, _ = cv2.connectedComponentsWithStats(m); nho = np.isin(lb, [c for c in range(1, k) if st[c, 4] < 900]); lop[nho] = i - 1
        lop = np.maximum(lop, i * cv2.dilate((lop >= i).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))))
    for i, t in enumerate(ng):
        tr = ng[i + 1] if i + 1 < n else 2.; cua = (lop == i).astype(np.uint8); truoc = lop > i
        if i == 0: che = np.ones((H, W), np.float32)
        else:                                                                                                # sau lưng lớp trước: kéo dài lớp này ở chỗ mà nền lộ ra gần nhất đúng là nó
            nen_ = np.zeros((H, W), bool)
            if truoc.any(): _, lb = cv2.distanceTransformWithLabels(truoc.astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); g_ = np.zeros(lb.max() + 1, np.float32); g_[lb[~truoc]] = cua[~truoc]; nen_ = cv2.GaussianBlur(g_[lb], (0, 0), 9) > .5
            che = cv2.GaussianBlur(((cua > 0) | (truoc & nen_)).astype(np.float32), (0, 0), 1.2)
        v = va(np.where(cua[..., None] > 0, im, 0), cua); v = ve_tiep(im, v, cua, truoc, che); v += (1 - cua[..., None]) * hat * .55; o = np.where(cua[..., None] > 0, im, np.clip(v, 0, 255))
        ds = va(np.dstack([np.clip(d, t, min(tr, 1.))] * 3), cua)[..., 0]; sau.append(cv2.GaussianBlur(cv2.resize(ds, (288, 512), interpolation=cv2.INTER_AREA), (0, 0), 1.2))
        if i == 0: cv2.imwrite(f"{ra}_0.jpg", o.astype(np.uint8), [1, 93])
        else: cv2.imwrite(f"{ra}_{i}.png", np.dstack([o, che * 255]).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 3])
        a = che[..., None]; xem.append(cv2.resize((o * a + np.float32([200, 90, 160]) * (1 - a)).astype(np.uint8), (270, 480), interpolation=cv2.INTER_AREA))
    cv2.imwrite(f"{ra}_sau.png", (np.hstack(sau).clip(0, 1) * 255).astype(np.uint8)); cv2.imwrite(f"{ra}_lop.jpg", np.hstack(xem))
    print(f"{Path(vao).name}: {n} lớp, cắt ở độ sâu {', '.join(f'{q:.2f}' for q in ng[1:])}; nhìn {ra}_lop.jpg"); return n


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("vao"); p.add_argument("ra"); p.add_argument("--lop", type=int, default=3); a = p.parse_args(); tach(a.vao, a.ra, a.lop)

#!/usr/bin/env python3
"""Tách một ảnh phẳng thành nhiều lớp gần xa, vá phần bị che, để máy quay đi thật trong không gian 3D.

  tach_lop.py anh/nuisong.jpg assets/nuisong [--lop 3]

Ghi assets/nuisong_0.jpg (lớp xa nhất, kín), _1.png, _2.png... (nền trong suốt), nuisong_sau.png (độ sâu từng lớp)
và nuisong_lop.jpg để nhìn. Độ sâu lấy từ anh/nuisong.sau.png nếu có, không thì tự tính.
Cần: numpy, opencv-contrib-python-headless (để vẽ tiếp phần bị che cho đẹp) hoặc opencv-python-headless, onnxruntime (khi phải tính độ sâu)
"""
import argparse, sys
from pathlib import Path
import cv2, numpy as np

sys.path.append(str(Path(__file__).resolve().parents[2] / "chung" / "scripts"))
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


def ve_tiep(im, v, cua, biet, che):
    """vẽ tiếp phần bị che bằng cách chép mảng có thật trong ảnh (sóng nước, đất, mây), không bệt như làm mờ.
    Cần opencv-contrib-python-headless; không có thì kéo dài nét vẽ ở sát mép."""
    s = (W // 3, H // 3); thieu = ((che > .02) & ~biet).astype(np.uint8)
    if not thieu.any(): return v
    nho = cv2.resize(np.where(cua[..., None] > 0, im, np.where(biet[..., None], im, v)).clip(0, 255).astype(np.uint8), s, interpolation=cv2.INTER_AREA); m = (cv2.resize(thieu * 255, s, interpolation=cv2.INTER_AREA) > 8).astype(np.uint8)
    if hasattr(cv2, "xphoto"):
        lab = cv2.cvtColor(nho, cv2.COLOR_BGR2LAB); o = np.zeros_like(lab); cv2.xphoto.inpaint(lab, (1 - m) * 255, o, cv2.xphoto.INPAINT_SHIFTMAP); hong = (o.max(2) == 0) & (m > 0); o = cv2.cvtColor(o, cv2.COLOR_LAB2BGR)
        if hong.mean() > .25 * m.mean(): o = cv2.inpaint(nho, m, 4, cv2.INPAINT_TELEA)
        elif hong.any(): o[hong] = cv2.resize(v, s, interpolation=cv2.INTER_AREA)[hong].clip(0, 255)
    else: o = cv2.inpaint(nho, m, 4, cv2.INPAINT_TELEA)
    o = cv2.resize(o, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32); xa = cv2.distanceTransform(1 - cua, cv2.DIST_L2, 5); k = np.clip(2.6 - xa / 130, 0, 1)[..., None] * (thieu[..., None] > 0); return v * (1 - k) + o * k


def nguong(d, n):
    """chọn chỗ cắt: mức độ sâu cắt đứt được nhiều mép vật nhất, để không vật nào bị kéo giãn dính vào nền sau nó"""
    q = cv2.resize(d, (288, 512), interpolation=cv2.INTER_AREA); k = np.ones((9, 9), np.uint8); thap, cao = cv2.erode(q, k), cv2.dilate(q, k); mep = cao - thap > .09
    a, b = thap[mep], cao[mep]; T = np.arange(.05, .96, .01); o = []
    for _ in range(n - 1):
        if not len(a): break
        diem = np.array([((a + .02 < t) & (b - .02 > t)).sum() for t in T], float); diem[[any(abs(t - x) < .06 for x in o) for t in T]] = 0
        if diem.max() < mep.size * .0012: break
        ok = np.where(diem > .93 * diem.max())[0]; t = float(T[ok[len(ok) // 2]]); o.append(t); giu = ~((a + .02 < t) & (b - .02 > t)); a, b = a[giu], b[giu]
    return sorted(round(x, 2) for x in o)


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
    for i, t in enumerate(ng):
        tr = ng[i + 1] if i + 1 < n else 2.; ria = 3 if i + 1 < n else 0
        thuoc = (d >= t) & (d < tr); bo = np.zeros((H, W), bool)
        if i and i + 1 < n:                                                                                  # viền chuyển tiếp mỏng bám quanh lớp trước không phải vật thật: bỏ
            m_ = thuoc.astype(np.uint8); e_ = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)); mong = m_ & (1 - cv2.morphologyEx(m_, cv2.MORPH_OPEN, e_)); bo = (mong > 0) & (cv2.dilate((d >= tr).astype(np.uint8), e_) > 0); thuoc &= ~bo
        cua = (thuoc | ((d >= t - .012) & (d < t))).astype(np.uint8)                                         # phần thật của lớp
        if ria:                                                                                              # bỏ viền dính màu của lớp đứng trước
            gan = cv2.dilate((d >= tr - .03).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ria + 3,) * 2)); c2 = cua * (1 - gan); cua = c2 if c2.mean() > .01 else cua
        if i == 0: che = np.ones((H, W), np.float32)
        else:                                                                                                # sau lưng lớp trước: chỉ kéo dài lớp này nếu chỗ lộ ra gần nhất đúng là nó
            an = (d >= tr) | bo; _, lb = cv2.distanceTransformWithLabels(an.astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); g_ = np.zeros(lb.max() + 1, np.float32); g_[lb[~an]] = thuoc[~an]
            nen_ = cv2.GaussianBlur(g_[lb], (0, 0), 9) > .5; che = cv2.GaussianBlur((thuoc | (an & nen_)).astype(np.float32), (0, 0), 1.4)
        mau = np.where(cua[..., None] > 0, im, 0); v = va(mau, cua); v = ve_tiep(im, v, cua, (cua > 0) | (d < t), che)
        v += (1 - cua[..., None]) * hat * .55; o = np.where(cua[..., None] > 0, im, np.clip(v, 0, 255))
        ds = va(np.dstack([np.clip(d, t, min(tr, 1.))] * 3), cua)[..., 0]; sau.append(cv2.GaussianBlur(cv2.resize(ds, (288, 512), interpolation=cv2.INTER_AREA), (0, 0), 1.2))
        if i == 0: cv2.imwrite(f"{ra}_0.jpg", o.astype(np.uint8), [1, 93])
        else: cv2.imwrite(f"{ra}_{i}.png", np.dstack([o, che * 255]).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 3])
        a = che[..., None]; xem.append(cv2.resize((o * a + np.float32([200, 90, 160]) * (1 - a)).astype(np.uint8), (270, 480), interpolation=cv2.INTER_AREA))
    cv2.imwrite(f"{ra}_sau.png", (np.hstack(sau).clip(0, 1) * 255).astype(np.uint8)); cv2.imwrite(f"{ra}_lop.jpg", np.hstack(xem))
    print(f"{Path(vao).name}: {n} lớp, cắt ở độ sâu {', '.join(f'{q:.2f}' for q in ng[1:])}; nhìn {ra}_lop.jpg"); return n


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("vao"); p.add_argument("ra"); p.add_argument("--lop", type=int, default=3); a = p.parse_args(); tach(a.vao, a.ra, a.lop)

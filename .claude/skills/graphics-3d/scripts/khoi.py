#!/usr/bin/env python3
"""Rút khối từ ảnh phẳng, cho đèn chiếu theo khối và hình nổi bằng tàn lửa.

  khoi.py anh images/hoi-the.jpg assets/hoi-the_khoi.png    R, G: hướng mặt (pháp tuyến); B: độ sâu
  khoi.py noi images/ngua-hat.png assets/ngua-hat_noi.png   R: độ phồng; G: mặt nạ của hình
"""
import sys
from pathlib import Path
import cv2, numpy as np
sys.path.append(str(Path(__file__).resolve().parents[2] / "shared" / "scripts"))
W, H = 576, 1024


def sau(f, im):
    s = Path(f).with_suffix(".sau.png")
    if s.exists(): d = cv2.imread(str(s), cv2.IMREAD_UNCHANGED).astype(np.float32); return d / (65535 if d.max() > 255 else 255)
    from cong_cu import do_sau
    return do_sau(im[:, :, ::-1])


def anh(vao, ra):
    im = cv2.imread(str(vao)); h, w = im.shape[:2]; d = cv2.resize(sau(vao, im), (w, h), interpolation=cv2.INTER_CUBIC); k = max(W / w, H / h)
    im, d = (cv2.resize(x, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) for x in (im, d)); y, x = (im.shape[0] - H) // 2, (im.shape[1] - W) // 2; im, d = im[y:y + H, x:x + W], d[y:y + H, x:x + W]
    lo, hi = np.percentile(d, [.5, 99.5]); d = np.clip((d - lo) / (hi - lo), 0, 1).astype(np.float32); m = cv2.bilateralFilter(d, 9, .05, 6)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255; net = cv2.GaussianBlur(g, (0, 0), 1.2) - cv2.GaussianBlur(g, (0, 0), 7)                 # nét cọ thành gờ nổi nhẹ
    c = cv2.GaussianBlur(m, (0, 0), 2.2) * .5 * 1.5 + net * .020; gx, gy = (cv2.Sobel(c, cv2.CV_32F, *a, ksize=3) / 8 * H for a in ((1, 0), (0, 1))); do = np.hypot(gx, gy); s = 1 / (1 + .45 * do); gx, gy = gx * s, gy * s
    n = np.sqrt(gx ** 2 + gy ** 2 + 1); o = np.dstack([m, -gy / n * .5 + .5, -gx / n * .5 + .5]); cv2.imwrite(str(ra), (o.clip(0, 1) * 255).round().astype(np.uint8))


def noi(vao, ra):
    im = cv2.imread(str(vao), -1); im = im[:, :, :3] * (im[:, :, 3:] / 255.) if im.ndim == 3 and im.shape[2] == 4 else im; g = im.astype(np.float32).max(2) if im.ndim == 3 else im.astype(np.float32); k = 1000 / max(g.shape); g = cv2.resize(g, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) / 255
    b = (cv2.GaussianBlur(g, (0, 0), 1.5) > .10).astype(np.uint8); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)); b = cv2.morphologyEx(cv2.copyMakeBorder(b, 40, 40, 40, 40, 0), cv2.MORPH_CLOSE, e)
    n, lb, st, _ = cv2.connectedComponentsWithStats(b); b = np.isin(lb, [i for i in range(1, n) if st[i, 4] > .01 * b.sum()]).astype(np.uint8)
    f = b.copy(); cv2.floodFill(f, None, (0, 0), 2); lo = (f == 0).astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(lo); b |= np.isin(lb, [i for i in range(1, n)]).astype(np.uint8)
    b = b[40:-40, 40:-40]; dt = cv2.distanceTransform(b, cv2.DIST_L2, 5); q = np.sqrt(dt / max(dt.max(), 1)); q = cv2.GaussianBlur(q, (0, 0), 6) * b
    o = np.dstack([np.zeros_like(q), b.astype(np.float32), q]); cv2.imwrite(str(ra), (o.clip(0, 1) * 255).astype(np.uint8))


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("anh", "noi"): sys.exit(__doc__)
    globals()[sys.argv[1]](*sys.argv[2:])

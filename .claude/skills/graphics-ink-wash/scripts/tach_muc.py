#!/usr/bin/env python3
"""Boc net muc khoi nen giay: bien tranh muc (ChatGPT ve, hoac anh chup tranh) thanh PNG nen trong suot de loang muc.

    python3 tach_muc.py tranh.jpg <du-an>/paintings/ten.png [--vung 0,0.5,1,1] [--rong 1000] [--nguong 0.10]

--vung  chi lay mot phan anh: trai,tren,phai,duoi theo ti le 0-1
--nguong  tang len neu nen giay con dinh lai, giam xuong neu mat net muc nhat
Can: numpy, opencv-python-headless
"""
import argparse, os
import cv2, numpy as np

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("vao"); p.add_argument("ra"); p.add_argument("--vung"); p.add_argument("--rong", type=int, default=1000); p.add_argument("--nguong", type=float, default=.10)
a = p.parse_args()
im = cv2.imread(a.vao)
if im is None: raise SystemExit(f"khong doc duoc {a.vao}")
h, w = im.shape[:2]
nho = cv2.resize(im, (max(8, w // 16), max(8, h // 16)), interpolation=cv2.INTER_AREA)          # mau giay: vung sang nhat quanh moi diem
d = max(nho.shape) // 5 | 1
giay = cv2.GaussianBlur(cv2.morphologyEx(nho, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (d, d))), (0, 0), d / 3)
giay = np.maximum(giay.astype(np.float32), np.percentile(nho.reshape(-1, 3), 90, axis=0) * .8); giay = cv2.resize(giay, (w, h), interpolation=cv2.INTER_CUBIC)
if a.vung:
    x0, y0, x1, y1 = (float(z) for z in a.vung.split(",")); s = (slice(int(y0 * h), int(y1 * h)), slice(int(x0 * w), int(x1 * w))); im, giay = im[s], giay[s]
k = a.rong / im.shape[1]; f = cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC; im, giay = (cv2.resize(z, None, fx=k, fy=k, interpolation=f).astype(np.float32) for z in (im, giay))
T = np.clip(im / giay, 0, 1); muc = 1 - T.min(2); T = np.clip((T - .0) / (1 - a.nguong * .5), 0, 1)
r = max(3, a.rong // 90); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1,) * 2)
m = cv2.morphologyEx((cv2.GaussianBlur(muc, (0, 0), 2) > a.nguong).astype(np.uint8), cv2.MORPH_CLOSE, e)            # vung che: net muc va phan sang nam giua cac net
n, lb, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(lb, [i for i in range(1, n) if st[i, 4] > m.size * .0006]).astype(np.float32)
A = np.clip(cv2.GaussianBlur(m, (0, 0), r * .7) * 1.15, 0, 1) * np.clip(cv2.GaussianBlur(muc, (0, 0), r) / (a.nguong * 1.6), .0, 1)
A = np.maximum(A, np.clip((muc - a.nguong) * 3, 0, 1)); H, W = A.shape
r_ = np.random.default_rng(3); gon = lambda n: cv2.GaussianBlur(np.interp(np.arange(n), np.arange(0, n + 60, 30), r_.uniform(0, 1, len(np.arange(0, n + 60, 30)))).astype(np.float32)[None], (0, 0), 6)[0]
van = cv2.resize(r_.random((H // 34 + 2, W // 34 + 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)      # mep tan dan khong deu, nhu muc tham het giay
X, Y = np.arange(W)[None], np.arange(H)[:, None]; mep = np.minimum(np.minimum(X, W - 1 - X) / W, .7 * Y / W)
t = np.clip((mep - .035 - .10 * gon(H)[:, None] * van) / .07, 0, 1); A *= t * t * (3 - 2 * t)
os.makedirs(os.path.dirname(os.path.abspath(a.ra)), exist_ok=True)
cv2.imwrite(a.ra, (np.dstack([T, A]) * 255 + .5).astype(np.uint8)); print(f"da ghi {a.ra} {W}x{H}, phan co muc {100 * (A > .3).mean():.0f}%")

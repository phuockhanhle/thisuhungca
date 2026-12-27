#!/usr/bin/env python3
"""Tiếng cho video đọc thơ trên cảnh 3D: nhạc nền, trống, chiêng, đục đá, gió, chuông, khớp canh.json, trộn với giọng đọc.

  tieng.py DU_AN                                 tự đặt tiếng động theo cảnh và vfx
  tieng.py DU_AN --giong tho.mp3 --luc 1.2       thêm giọng đọc, bắt đầu ở giây 1.2

Muốn chỉnh tay, thêm khoá "tieng" vào canh.json:
  "tieng": {"nhac": [[từ, tới, đặt ở giây, mức], ...], "file_nhac": "nhac.mp3", "trong": [[giây, mức], ...], "chieng": [[giây, mức]], "song": 0.5,
            "doan_giong": [[giây đầu, giây cuối trong file, giây phim], ...]}
Ghi DU_AN/assets/tieng.wav; chạy lại dung.py xay một lần để trang nhận file tiếng.
"""
import argparse, json, sys
from pathlib import Path
CHUNG = Path(__file__).resolve().parents[2] / "shared"; sys.path.append(str(CHUNG / "scripts"))
from nhac_cu import *

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("du_an", type=Path); p.add_argument("--giong"); p.add_argument("--luc", type=float, default=0.); a = p.parse_args()
K = json.loads((a.du_an / "canh.json").read_text(encoding="utf-8")); T = K.get("tieng", {}); X = K.get("vfx", {}); DAI = float(K["thoi_luong"]); n = int(DAI * SR); t = np.arange(n) / SR; nen = np.zeros((n, 2))
C = []; tu = 0.
for c in K["canh"]: C.append((tu, float(c.get("den", DAI)), c)); tu = C[-1][1]

# nhạc: mặc định lấy bài của kênh (46 giây). Phim dài hơn thì nối đoạn giữa
f = a.du_an / T["file_nhac"] if T.get("file_nhac") else CHUNG / "assets/nhac.mp3"; M = load(f, 2); dm = len(M) / SR; ds = T.get("nhac")
if ds is None:
    ds = [[0, min(DAI, dm), 0, .8]] if DAI <= dm else [[0, 29, 0, .8]]
    while ds[-1][2] + ds[-1][1] - ds[-1][0] < DAI - .5:
        b = ds[-1][2] + ds[-1][1] - ds[-1][0] - 1.5; con = DAI - b; ds.append([19.9, 39, b, .8] if con > 17 else [max(0, dm - con), dm, b, .8])
for b, e, o, g in ds:
    x = M[int(b * SR):int(e * SR)].copy(); k = min(int(1.5 * SR), len(x) // 3); w = np.sin(np.linspace(0, np.pi / 2, k))[:, None]
    if o > .1: x[:k] *= w
    x[-k:] *= w[::-1]; dat(nen, x, o, g)
# trống và chiêng: ở cú rung, cú loé và đầu cảnh
rung = X.get("rung", [])
moc = T.get("trong", [[q[0], .8 * min(1, (q[1:] or [1])[0])] for q in rung] + [[b, .4] for b, _, _ in C[1:] if all(abs(b - q[0]) > .6 for q in rung)])
for x, g in moc: dat(nen, drum(48 if g > .6 else 60, 1.6), x, g)
for x, g in T.get("chieng", [[q[0], .30] for q in X.get("loe", [])]): dat(nen, gong(5), x, g)
for b, e, c in C:
    if c["kieu"] == "khac":
        for i, q in enumerate(c["chu"]):                                       # chữ dài: nhiều nhát đục rải theo thời gian khắc
            lau = q.get("dai", .34); m = 1 if len(q["c"]) < 2 else max(2, int(lau / .11))
            for j in range(m): dat(nen, keng(1500 + 90 * ((i * 5 + j * 3) % 7)), q["luc"] + j * lau / m, .34, (-1) ** (i + j) * .25)
    if c["kieu"] == "bay" and c.get("mat", "nuoc") == "nuoc":
        s = song_bien(int((e - b) * SR)); s *= np.interp(np.arange(len(s)) / SR, [0, .8, e - b - .6, e - b], [0, 1, 1, 0]); dat(nen, s, b, 5 * T.get("song", .5))
    v = c.get("vao") or {}
    if v.get("kieu", "cat") not in ("mo", "cat"): dat(nen, whoosh(v.get("dai", .8) * 1.3, 300, 2600), b - v.get("dai", .8) * .7, .16)
for h in K.get("hat", []):
    for x in h.get("moc", []): dat(nen, whoosh(h.get("doi", 1.8), 500, 4500), x, .14); dat(nen, lap_lanh(h.get("doi", 1.8) + .8, 3), x + .2, .5)
    if h.get("vo"): dat(nen, lap_lanh(4, 4), h["vo"], .7)
# cảnh dia-hinh: gió trên cỏ, lửa nổ lách tách; sét thì có sấm tới sau nửa giây
for b, e, c in C:
    m = int((e - b) * SR); w = np.interp(np.arange(m) / SR, [0, .5, e - b - .5, e - b], [0, 1, 1, 0])
    if c.get("co") or c["kieu"] == "dia-hinh": dat(nen, sosfilt(butter(2, [180, 1500 if c.get("co") else 700], "band", fs=SR, output="sos"), rng.standard_normal(m)) * w * (.55 + .45 * np.sin(np.arange(m) / SR * 1.1)), b, .045 if c.get("co") else .022)
    if c.get("lua"):
        s = sosfilt(butter(2, 260, fs=SR, output="sos"), rng.standard_normal(m)) * .35
        for i in rng.integers(0, max(1, m - 2400), int((e - b) * 14)): s[i:i + 2400] += rng.standard_normal(2400) * np.exp(-np.arange(2400) / rng.uniform(60, 420)) * rng.uniform(.1, .7)
        dat(nen, s * w, b, .07)
for q in X.get("set", []): m = int(3.2 * SR); z = np.arange(m) / SR; dat(nen, sosfilt(butter(2, 190, fs=SR, output="sos"), rng.standard_normal(m)) * (1 - np.exp(-z * 14)) * np.exp(-z * 1.5) * (.7 + .3 * np.sin(z * 9)), q[0] + .5, 1.1 * (q[1:] or [1])[0])
mua = X.get("mua", 0)
if mua: nen += (sosfilt(butter(2, [900, 9000], "band", fs=SR, output="sos"), rng.standard_normal(n)) * .035 * (np.interp(t, *zip(*mua)) if isinstance(mua, list) else mua))[:, None]
nen = vang(nen, 2.2, .5, 150, 6000, .22) * np.interp(t, [0, .02, DAI - 1.2, DAI], [0, 1, 1, 0])[:, None]
tron(nen, dat_giong(a.giong, n, a.luc, T.get("doan_giong")) if a.giong else None, a.du_an / "assets/tieng.wav")

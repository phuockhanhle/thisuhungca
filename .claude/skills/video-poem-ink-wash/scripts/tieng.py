#!/usr/bin/env python3
"""Tiếng cho video đọc thơ trên tranh thuỷ mặc: giọt nước, tiếng bút, đàn gảy ngũ cung, khớp canh.json, trộn với giọng đọc.

  tieng.py DU_AN                                 chỉ tiếng nền
  tieng.py DU_AN --giong tho.mp3 --luc 3.0       thêm giọng đọc, bắt đầu ở giây 3.0

Chạy sau dung_tranh.py. Ghi DU_AN/assets/tieng.wav; chạy lại dung_tranh.py một lần để trang nhận file tiếng.
"""
import argparse, json, sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[2] / "shared" / "scripts"))
from nhac_cu import *

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("du_an", type=Path); p.add_argument("--giong"); p.add_argument("--luc", type=float, default=0.); a = p.parse_args()
K = json.loads((a.du_an / "canh.json").read_text(encoding="utf-8")); D = json.loads((a.du_an / "lib/data.js").read_text().split("export default ", 1)[1])
DAI = float(K["thoi_luong"]); n = int(DAI * SR); t = np.arange(n) / SR; r = np.random.default_rng(int(K.get("hat_giong", 1096)) + 3); nen = np.zeros((n, 2))
NGU = [146.83 * 2 ** (k / 12) for k in (0, 3, 5, 7, 10, 12, 15, 17, 19)]        # ngũ cung thứ, từ Rê

dat(nen, giot_nuoc(), D["roi"], .42); dat(nen, drum(46, 2.2, .1), D["roi"] + .02, .45)   # giọt mực chạm giấy
x, i = D["t0"] + .25, 0
while x < DAI - 2.5:                                                           # giai điệu đi từng bước, thỉnh thoảng nghỉ
    dat(nen, ks(NGU[i], 3.6), x, r.uniform(.28, .42), r.uniform(-.35, .35)); i = int(np.clip(i + r.choice([-2, -1, 1, 2]), 0, 8)); x += r.choice([.8, .9, 1.7], p=[.4, .35, .25])
for luc, nots in (((K.get("hoa") or {}).get("giay"), (12, 19, 24)), ((K.get("trien") or {}).get("giay"), (0, 12))):
    if luc is not None: [dat(nen, ks(146.83 * 2 ** (k / 12), 3.6), luc + j * .12, .38, (-1) ** j * .2) for j, k in enumerate(nots)]
b = sosfilt(butter(2, [1200, 5200], "band", fs=SR, output="sos"), r.normal(size=n)); b /= np.abs(b).max()        # tiếng bút trên giấy, to nhỏ theo tốc độ ngòi bút
v = np.hypot(*np.gradient(np.array(D["tip"]), 1 / 15, axis=0).T); v = np.convolve(v / max(v.max(), 1), np.ones(5) / 5, "same"); g = np.arange(0, DAI, .18)
dat(nen, b * np.interp(t, np.arange(len(v)) / 15, v) * (.55 + .45 * np.interp(t, g, r.random(len(g)))), 0, .12)
nen = vang(nen, 2.6, .5, 150, 5000, .5) * np.interp(t, [0, DAI - 1, DAI], [1, 1, 0])[:, None]
tron(nen, dat_giong(a.giong, n, a.luc) if a.giong else None, a.du_an / "assets/tieng.wav")

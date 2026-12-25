#!/usr/bin/env python3
"""Soát file video đã xuất: soat_phim.py phim.mp4 [bang.jpg] [--moc 1.2,5,9.6]

In ra độ dài, độ lớn tiếng và các khung nhảy đột ngột (nhấp nháy hoặc lỗi dựng),
rồi ghép các khung thành một tấm để xem bằng mắt.
"""
import argparse, subprocess
import cv2, numpy as np

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("phim"); p.add_argument("bang", nargs="?", default="soat.jpg"); p.add_argument("--moc")
a = p.parse_args()
c = cv2.VideoCapture(a.phim)
fps = c.get(cv2.CAP_PROP_FPS); n = int(c.get(cv2.CAP_PROP_FRAME_COUNT)); dai = n / fps
moc = [float(x) for x in a.moc.split(",")] if a.moc else list(np.linspace(.3, dai - .4, 24))
can = {min(n - 1, int(m * fps)) for m in moc}
o, nhay, truoc, i = [], [0.0], None, 0
while True:
    ok, f = c.read()
    if not ok:
        break
    g = cv2.resize(f, (135, 240), interpolation=cv2.INTER_AREA).astype(np.float32)
    if truoc is not None:
        nhay.append(float(np.abs(g - truoc).mean()))
    truoc = g
    if i in can:
        k = cv2.resize(f, (216, round(216 * f.shape[0] / f.shape[1])), interpolation=cv2.INTER_AREA)
        cv2.putText(k, f"{i / fps:.1f}", (6, 20), 0, .55, (0, 0, 0), 4); cv2.putText(k, f"{i / fps:.1f}", (6, 20), 0, .55, (255, 255, 255), 1)
        o.append(k)
    i += 1
print(f"{i} khung, {i / fps:.2f} giây, {fps:g} khung/giây")
d = np.array(nhay)
loi = [(round(k / fps, 2), round(float(d[k]), 1)) for k in range(2, len(d) - 1) if d[k] > 9 and d[k] > 2.5 * max(d[k - 1], d[k + 1])]
print("khung nhảy đột ngột (giây, mức):", loi or "không có", "- chỉ được trùng với cú loé cố ý")
r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.phim, "-vn", "-af", "ebur128=framelog=quiet:peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
print("tiếng:", " ".join(x.strip() for x in r.splitlines() if " I:" in x or "Peak:" in x) or "không có")
while len(o) % 8:
    o.append(np.zeros_like(o[0]))
cv2.imwrite(a.bang, np.vstack([np.hstack(o[k:k + 8]) for k in range(0, len(o), 8)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
print("đã ghi", a.bang)

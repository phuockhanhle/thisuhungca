#!/usr/bin/env python3
"""Bám màu theo ảnh reference.

  bang_mau.py rut REF.jpg [REF2.jpg] --ra bang-mau.json     rút bảng màu, in đoạn chép vào prompt, vẽ bang-mau.jpg
  bang_mau.py do  THU_MUC_ANH --theo bang-mau.json          đo từng ảnh lệch bảng màu bao nhiêu, lệch về phía nào
  bang_mau.py can THU_MUC_ANH --theo bang-mau.json --ra DIR [--muc 0.8]   kéo màu ảnh về bảng màu bằng code

`do` so MÀU, không so sáng tối: cảnh đêm và cảnh ngày cùng một bảng màu vẫn đạt.
Cần: numpy, opencv-python-headless, scipy
"""
import argparse, json, sys
from pathlib import Path
import cv2, numpy as np
from scipy.spatial import cKDTree

DAT, LECH = 12, 25      # % điểm ảnh lạc bảng màu: tới 12 là đạt, trên 25 là vẽ lại (chỉnh theo bộ ảnh tập 1 và tập phụ)
XA = 7.                 # cách điểm gần nhất của reference bao nhiêu (đơn vị Lab) thì coi là lạc màu
DUOI = (".png", ".jpg", ".jpeg", ".webp")


def lab(f, canh=360):
    im = cv2.imread(str(f)); assert im is not None, f"không đọc được {f}"
    k = canh / max(im.shape[:2]); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    return cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2LAB).reshape(-1, 3)


def hexa(c):
    b = cv2.cvtColor(np.float32([[c]]), cv2.COLOR_LAB2BGR)[0, 0]; r = np.clip(b[::-1] * 255 + .5, 0, 255).astype(int); return "#%02X%02X%02X" % tuple(r)


def ten(c):
    """tên màu tiếng Anh, vì model vẽ hiểu tên màu chắc hơn mã hex"""
    L, a, b = c; C = np.hypot(a, b); h = np.degrees(np.arctan2(b, a)) % 360
    sang = "near-black" if L < 16 else "very dark" if L < 30 else "dark" if L < 45 else "mid-tone" if L < 62 else "light" if L < 80 else "pale"
    if C < 5: return f"{sang} neutral grey" if L >= 16 else "near-black ink"
    if C < 11: return f"{sang} warm grey" if 20 < h < 110 else f"{sang} cool grey"
    mau = ("crimson" if h < 25 or h >= 345 else "brick red" if h < 48 else "rust orange" if h < 60 else ("brown" if L < 50 else "tan") if h < 78 else ("olive brown" if L < 50 else "parchment beige") if h < 95
           else "olive" if h < 125 else "green" if h < 170 else "teal" if h < 215 else "blue" if h < 285 else "purple")
    return f"{sang} {mau}"


def rut(fs, ra):
    X = np.vstack([lab(f) for f in fs]).astype(np.float32); r = np.random.default_rng(1)
    C = np.hypot(X[:, 1], X[:, 2]); goc = np.arctan2(np.average(X[:, 2], weights=C), np.average(X[:, 1], weights=C))
    lech = np.abs(np.angle(np.exp(1j * (np.arctan2(X[:, 2], X[:, 1]) - goc))))
    nh = (C > max(18, np.percentile(C, 50))) & (lech > np.radians(15)) & (X[:, 0] > 12)          # màu nhấn: đậm và khác hẳn sắc chung
    cum = lambda P, k: cv2.kmeans(P, k, None, (3, 40, .2), 4, cv2.KMEANS_PP_CENTERS)
    cv2.setRNGSeed(3); P = X[~nh]; _, lb, ct = cum(P[r.permutation(len(P))[:20000]], 5); n = np.bincount(lb.ravel(), minlength=5) / len(lb) * (1 - nh.mean())
    mau = [dict(hex=hexa(c), ten=ten(c), phan=round(float(q) * 100)) for c, q in sorted(zip(ct, n), key=lambda z: -z[0][0])]
    nhan = []
    if nh.mean() > .004:
        k = 2 if nh.mean() > .05 else 1; _, lb, ct = cum(X[nh], k); m = np.bincount(lb.ravel(), minlength=k) / len(lb) * nh.mean()
        nhan = [dict(hex=hexa(c), ten=ten(c), phan=max(1, round(float(q) * 100))) for c, q in sorted(zip(ct, m), key=lambda z: -z[1])]
    pt = np.percentile(X[:, 0], [2, 50, 98]).round().astype(int).tolist()
    d = dict(tu=[Path(f).name for f in fs], mau=mau, nhan=nhan, sang=pt, diem=X[r.permutation(len(X))[:6000]].round(0).astype(int).tolist())
    Path(ra).write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    # tấm màu để nhìn và để đính kèm vào ChatGPT
    t = np.full((300, 1200, 3), 255, np.uint8); x = 0; ds = mau + nhan
    for q in ds:
        w = 1200 // len(ds); c = q["hex"]; t[:220, x:x + w] = [int(c[i:i + 2], 16) for i in (5, 3, 1)]
        cv2.putText(t, c, (x + 10, 250), 0, .62, (20, 20, 20), 1, cv2.LINE_AA); cv2.putText(t, f"{q['phan']}%" + (" accent" if q in nhan else ""), (x + 10, 280), 0, .55, (90, 90, 90), 1, cv2.LINE_AA); x += w
    cv2.imwrite(str(Path(ra).with_suffix(".jpg")), t)
    print("Chép đoạn này vào mục BẢNG MÀU của prompt:\n")
    print("Colour palette, sampled from the attached reference image. Use only these colours and blends between them:")
    for q in mau: print(f"- {q['ten']} {q['hex']}, about {q['phan']}% of the reference")
    for q in nhan: print(f"- ACCENT: {q['ten']} {q['hex']}, small areas only, at most {max(6, round(q['phan'] * 1.5))}% of the picture")
    if not nhan: print("- no accent colour")
    print(f"Darkest areas are {hexa(np.percentile(X[X[:, 0] <= pt[0] + 3], 50, axis=0))}, never pure black. Lightest areas are {hexa(np.percentile(X[X[:, 0] >= pt[2] - 3], 50, axis=0))}, never pure white. No other hue anywhere.")
    print("\nĐã ghi", ra, "và", Path(ra).with_suffix(".jpg"))


def so(X, cay, R):
    d, i = cay.query(X, k=6); gan = d[:, -1]; lac = gan > XA; v = (X - R[i[:, 0]])[lac]
    return 100 * lac.mean(), v.mean(0) if lac.any() else np.zeros(3), lac


def huong(v, X, lac):
    """đổi hướng lệch thành lời, dùng thẳng trong prompt sửa"""
    o = []; C = np.hypot(X[lac][:, 1], X[lac][:, 2]).mean() if lac.any() else 0; C0 = np.hypot(*(X[lac][:, 1:] - v[1:]).mean(0)) if lac.any() else 0
    if v[2] < -2: o.append("ngả xanh lạnh")
    if v[2] > 2: o.append("ngả vàng")
    if v[1] > 2: o.append("ngả đỏ hồng")
    if v[1] < -2: o.append("ngả xanh lá")
    if C - C0 > 3: o.append("màu rực quá")
    if C0 - C > 3: o.append("màu xám nhạt quá")
    return ", ".join(o) or "lệch lẫn lộn nhiều phía"


def anh(tm): return [tm] if tm.is_file() else [p for p in sorted(tm.iterdir()) if p.suffix.lower() in DUOI and not p.name.endswith(".sau.png") and p.stem not in ("soat-anh", "bang-mau")]


def do(tm, theo):
    R = np.float32(json.loads(Path(theo).read_text(encoding="utf-8"))["diem"]); cay = cKDTree(R); hong = 0
    for p in anh(Path(tm)):
        X = lab(p, 240); pc, v, lac = so(X, cay, R); kq = "ĐẠT" if pc <= DAT else "CÂN" if pc <= LECH else "LỆCH"; hong += kq == "LỆCH"
        print(f"{kq:5} {p.name}: {pc:.0f}% điểm ảnh lạc bảng màu" + ("" if kq == "ĐẠT" else f" ({huong(v, X, lac)})"))
    print("ĐẠT: dùng luôn. CÂN: chạy `can` để kéo màu về. LỆCH: gửi prompt sửa màu cho ChatGPT, hoặc `can` rồi nhìn lại.")
    return hong


def duong(X, moc=np.linspace(0, 100, 21), rong=9.):
    """màu trung bình và độ tản của a, b theo từng mức sáng"""
    w = np.exp(-((X[:, :1] - moc[None]) / rong) ** 2) + 1e-9; n = w.sum(0); m = np.stack([(w * X[:, c:c + 1]).sum(0) / n for c in (1, 2)]); s = np.sqrt(np.stack([(w * (X[:, c:c + 1] - m[c - 1][None]) ** 2).sum(0) / n for c in (1, 2)]))
    return moc, m, s, n


def can(tm, theo, ra, muc):
    R = np.float32(json.loads(Path(theo).read_text(encoding="utf-8"))["diem"]); cay = cKDTree(R); Path(ra).mkdir(parents=True, exist_ok=True); moc, mr, sr, nr = duong(R)
    for p in anh(Path(tm)):
        im = cv2.imread(str(p)); Z = cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2LAB); X = lab(p, 240); _, mi, si, ni = duong(X); L = Z[..., 0]
        for c in (0, 1):
            f = lambda v: np.interp(L, moc, v).astype(np.float32); k = np.clip(sr[c] / np.maximum(si[c], .5), .6, 1.25)
            Z[..., c + 1] = Z[..., c + 1] * (1 - muc) + ((Z[..., c + 1] - f(mi[c])) * f(k) + f(mr[c])) * muc
        o = np.clip(cv2.cvtColor(Z, cv2.COLOR_LAB2BGR) * 255 + .5, 0, 255).astype(np.uint8); g = Path(ra) / (p.stem + (".png" if p.suffix.lower() == ".png" else ".jpg")); cv2.imwrite(str(g), o, [1, 94])
        a, b = so(X, cay, R)[0], so(lab(g, 240), cay, R)[0]; print(f"{p.name}: {a:.0f}% -> {b:.0f}% lạc màu")
    print("Đã ghi vào", ra, "- mở từng ảnh ra nhìn: màu nhấn (cờ, vải đỏ) có còn đúng không.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("lenh", choices=("rut", "do", "can")); p.add_argument("vao", nargs="+")
    p.add_argument("--theo", default="bang-mau.json"); p.add_argument("--ra"); p.add_argument("--muc", type=float, default=.8); o = p.parse_args()
    if o.lenh == "rut": rut(o.vao, o.ra or "bang-mau.json")
    elif o.lenh == "do": sys.exit(1 if sum(do(v, o.theo) for v in o.vao) else 0)
    else: can(o.vao[0], o.theo, o.ra or "da-can", o.muc)

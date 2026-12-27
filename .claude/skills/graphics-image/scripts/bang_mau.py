#!/usr/bin/env python3
"""Bám màu theo ảnh reference.

  bang_mau.py rut REF.jpg [REF2.jpg] --ra bang-mau.json     rút bảng màu, in đoạn chép vào prompt, vẽ bang-mau.jpg
  bang_mau.py do  THU_MUC_ANH --theo bang-mau.json          đo từng ảnh lệch bảng màu bao nhiêu, lệch về phía nào
  bang_mau.py can THU_MUC_ANH --theo bang-mau.json --ra DIR [--muc 0.8]   kéo màu ảnh về bảng màu bằng code

`do` so sắc màu ở cùng mức sáng, nên cảnh đêm không bị chê vì tối. Cảnh ngày thì so thêm độ sáng của giấy,
và độ đậm của phần tranh (60% phía dưới, bỏ trời): đúng màu mà thiếu mực đậm thì đặt cạnh ảnh khác vẫn lạc.
Đưa hai reference (một sáng, một tối) thì mỗi ảnh được so với reference có độ sáng gần nó hơn.
Cần: numpy, opencv-python-headless, scipy
"""
import argparse, json, sys
from pathlib import Path
import cv2, numpy as np
from scipy.spatial import cKDTree

DAT, LECH = 12, 25      # % điểm ảnh lạc bảng màu: tới 12 là đạt, trên 25 là vẽ lại (chỉnh theo bộ ảnh tập 1 và tập phụ)
SAC = (3.5, 9.)         # sắc lệch trung bình: tới 3,5 là đạt, trên 9 là lệch
XA = 7.                 # cách điểm gần nhất của reference bao nhiêu (đơn vị Lab) thì coi là lạc màu
NHAT = 23               # phần tranh sáng hơn reference quá bấy nhiêu bậc là NHẠT. Trong 22 ảnh của kênh, 21 ảnh hơn tối đa 20; ảnh thẻ tre bản đầu của tập 4 hơn 27, lên phim lạc hẳn
DUOI = (".png", ".jpg", ".jpeg", ".webp")


def lab(f, canh=360):
    im = cv2.imread(str(f)); assert im is not None, f"không đọc được {f}"
    k = canh / max(im.shape[:2]); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    return cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2LAB).reshape(-1, 3)


def dam(f):
    """độ đậm của phần tranh: [độ sáng giữa, % mực đậm], tính trên 60% phía dưới để trời và giấy trống không che mất"""
    im = f if isinstance(f, np.ndarray) else cv2.imread(str(f)); h = im.shape[0]; L = cv2.cvtColor(cv2.resize(im[int(h * .4):], (240, 256), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, cv2.COLOR_BGR2LAB)[..., 0]
    return [round(float(np.median(L))), round(100 * float((L < 25).mean()))]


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


def rut_mot(f):
    """bảng màu của một ảnh: màu giấy lấy riêng từ phần sáng nhất, không để màu tối kéo trung bình xuống"""
    X = lab(f).astype(np.float32); r = np.random.default_rng(1); C = np.hypot(X[:, 1], X[:, 2]); goc = np.arctan2(np.average(X[:, 2], weights=C), np.average(X[:, 1], weights=C))
    lech = np.abs(np.angle(np.exp(1j * (np.arctan2(X[:, 2], X[:, 1]) - goc))))
    nh = (C > max(18, np.percentile(C, 50))) & (lech > np.radians(15)) & (X[:, 0] > 12)          # màu nhấn: đậm và khác hẳn sắc chung
    pt = np.percentile(X[:, 0], [2, 50, 98]); san = (X[:, 0] >= np.percentile(X[~nh, 0], 90)) & ~nh; giay = np.median(X[san], axis=0); la = (X[:, 0] > giay[0] - 5) & ~nh
    cum = lambda P, k: cv2.kmeans(P, k, None, (3, 40, .2), 4, cv2.KMEANS_PP_CENTERS)
    cv2.setRNGSeed(3); P = X[~nh & ~la]; _, lb, ct = cum(P[r.permutation(len(P))[:20000]], 4); n = np.bincount(lb.ravel(), minlength=4) / len(lb) * (1 - nh.mean() - la.mean())
    mau = [dict(hex=hexa(giay), ten=ten(giay), phan=max(1, round(100 * float(la.mean()))))] + [dict(hex=hexa(c), ten=ten(c), phan=round(float(q) * 100)) for c, q in sorted(zip(ct, n), key=lambda z: -z[0][0])]
    nhan = []
    if nh.mean() > .004:
        k = 2 if nh.mean() > .05 else 1; _, lb, ct = cum(X[nh], k); m = np.bincount(lb.ravel(), minlength=k) / len(lb) * nh.mean()
        nhan = [dict(hex=hexa(c), ten=ten(c), phan=max(1, round(float(q) * 100))) for c, q in sorted(zip(ct, m), key=lambda z: -z[1])]
    return dict(anh=Path(f).name, mau=mau, nhan=nhan, sang=pt.round().astype(int).tolist(), dam=dam(f), den=hexa(np.median(X[X[:, 0] <= pt[0] + 3], axis=0)), diem=X[r.permutation(len(X))[:5000]].round(0).astype(int).tolist())


def rut(fs, ra):
    ds = sorted((rut_mot(f) for f in fs), key=lambda q: -q["sang"][1])                             # sáng trước, tối sau
    Path(ra).write_text(json.dumps(dict(mau=ds[0]["mau"], nhan=ds[0]["nhan"], ref=ds), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    t = np.full((300 * len(ds), 1200, 3), 255, np.uint8)                                            # tấm màu để nhìn và để đính kèm vào ChatGPT
    for i, d in enumerate(ds):
        o = d["mau"] + d["nhan"]; w = 1200 // len(o); y = 300 * i
        for k, q in enumerate(o):
            c = q["hex"]; x = k * w; t[y:y + 220, x:x + w] = [int(c[a:a + 2], 16) for a in (5, 3, 1)]
            cv2.putText(t, c, (x + 10, y + 250), 0, .62, (20, 20, 20), 1, cv2.LINE_AA); cv2.putText(t, "paper" if k == 0 else "accent" if q in d["nhan"] else f"{q['phan']}%", (x + 10, y + 280), 0, .55, (90, 90, 90), 1, cv2.LINE_AA)
    cv2.imwrite(str(Path(ra).with_suffix(".jpg")), t)
    print("Chép đoạn này vào mục BẢNG MÀU của prompt:\n")
    for i, d in enumerate(ds):
        if len(ds) > 1: print(("" if i == 0 else "\n") + (f"Palette for DAYLIGHT and pale scenes, sampled from {d['anh']}:" if i == 0 else f"Palette for NIGHT and dark scenes, sampled from {d['anh']}:"))
        else: print(f"Colour palette, sampled from the attached {d['anh']}:")
        g = d["mau"][0]; print(f"- {'BARE PAPER, the lightest areas' if d['sang'][1] > 25 else 'LIGHTEST areas, only near the light source'}: {g['ten']} {g['hex']}")
        for q in d["mau"][1:]: print(f"- {q['ten']} {q['hex']}, about {q['phan']}%")
        for q in d["nhan"]: print(f"- ACCENT: {q['ten']} {q['hex']}, small areas only")
        print(f"- darkest ink {d['den']}, never pure black")
        print(f"- TONE BALANCE below the sky: about {d['dam'][1]}% of the painted area is near-black pooled ink. Large objects are mid-tone or dark; the lightest colour stays in sky, mist and thin highlights")
    g = ds[0]["mau"][0]["hex"]
    print(f"\nUse only these colours and blends between them. In daylight scenes the bare paper must stay as pale as {g}: do not let it drift darker, more orange or more yellow. Mist and mid-tones are greyer than the paper, not browner.")
    print("\nĐã ghi", ra, "và", Path(ra).with_suffix(".jpg"))


def nap(f): return [dict(q, X=np.float32(q["diem"])) for q in json.loads(Path(f).read_text(encoding="utf-8"))["ref"]]


def gan_nhat(X, ref): return min(ref, key=lambda q: abs(np.median(X[:, 0]) - q["sang"][1]))      # cảnh sáng so với reference sáng, cảnh tối so với reference tối


def so(X, ref):
    """ba số: % điểm ảnh lạc hẳn bảng màu; sắc lệch trung bình ở cùng mức sáng (Lab); giấy tối hơn reference bao nhiêu"""
    R = np.vstack([q["X"] for q in ref]); d, i = cKDTree(R).query(X, k=6); lac = d[:, -1] > XA
    q = gan_nhat(X, ref); moc, m1, _, n1 = duong(X); _, m0, _, n0 = duong(q["X"]); w = (n1 / n1.sum()) * (n0 / n0.sum() > .004) * (moc > 12); v = ((m1 - m0) * w).sum(1) / w.sum()
    return 100 * lac.mean(), float((np.hypot(*(m1 - m0)) * w).sum() / w.sum()), v, float(q["sang"][2] - np.percentile(X[:, 0], 98)), q


def huong(v, toi):
    """đổi hướng lệch thành lời, dùng thẳng trong prompt sửa"""
    a, b = v; o = []
    if a > 1.5 and b > 1.5: o.append("ngả cam")
    elif b > 2: o.append("ngả vàng")
    elif a > 2: o.append("ngả đỏ hồng")
    if a < -1.5 and b < -1.5: o.append("xám nhạt hơn")
    elif b < -2: o.append("ngả xanh lạnh")
    elif a < -2: o.append("ngả xanh lá")
    if toi > 4: o.append(f"giấy tối hơn {toi:.0f} bậc sáng")
    return ", ".join(o)


def anh(tm): return [tm] if tm.is_file() else [p for p in sorted(tm.iterdir()) if p.suffix.lower() in DUOI and not p.name.endswith(".sau.png") and p.stem not in ("soat-anh", "bang-mau")]


def do(tm, theo):
    ref = nap(theo); hong = 0
    for p in anh(Path(tm)):
        X = lab(p, 240); pc, sac, v, toi, q = so(X, ref); ngay = q["sang"][1] > 25; toi = toi if ngay else 0
        kq = "LỆCH" if pc > LECH or sac > SAC[1] else "CÂN" if pc > DAT or sac > SAC[0] or toi > 4 else "ĐẠT"; hong += kq == "LỆCH"
        nhat = dam(p)[0] - q["dam"][0] if ngay and q.get("dam") else 0; hong += nhat > NHAT and kq != "LỆCH"; kq = "NHẠT" if nhat > NHAT and kq != "LỆCH" else kq
        print(f"{kq:5} {p.name} (so với {q['anh']}): sắc lệch {sac:.1f}, lạc bảng màu {pc:.0f}%" + (f" - {huong(v, toi)}" if kq != "ĐẠT" and huong(v, toi) else "") + (f" - phần tranh sáng hơn reference {nhat} bậc, thiếu mực đậm" if nhat > NHAT else ""))
    print("ĐẠT: dùng luôn. CÂN: chạy `can` để kéo màu về. LỆCH: thử `can` rồi nhìn lại, không được thì gửi prompt sửa màu cho ChatGPT. NHẠT: `can` không cứu được, gửi prompt sửa độ đậm hoặc vẽ lại.")
    return hong


def duong(X, moc=np.linspace(0, 100, 21), rong=9.):
    """màu trung bình và độ tản của a, b theo từng mức sáng"""
    w = np.exp(-((X[:, :1] - moc[None]) / rong) ** 2) + 1e-9; n = w.sum(0); m = np.stack([(w * X[:, c:c + 1]).sum(0) / n for c in (1, 2)]); s = np.sqrt(np.stack([(w * (X[:, c:c + 1] - m[c - 1][None]) ** 2).sum(0) / n for c in (1, 2)]))
    return moc, m, s, n


def can(tm, theo, ra, muc):
    ref = nap(theo); Path(ra).mkdir(parents=True, exist_ok=True)
    for p in anh(Path(tm)):
        im = cv2.imread(str(p)); Z = cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2LAB); X = lab(p, 240); _, s0, _, toi, q = so(X, ref); L = Z[..., 0].copy(); moc, mi, _, _ = duong(X); _, mr, _, nr = duong(q["X"])
        co = nr / nr.sum() > .004; mr = np.stack([np.interp(moc, moc[co], m[co]) for m in mr])                   # mức sáng reference không có thì mượn mức gần nhất
        dl = np.clip(toi, 0, 10) * muc if q["sang"][1] > 25 else 0; hi = np.percentile(X[:, 0], 98); L2 = L + dl * np.clip((L - 25) / max(hi - 25, 1), 0, 1.1) ** 1.6      # kéo giấy sáng lên, giữ nguyên mực
        C = np.hypot(Z[..., 1], Z[..., 2]); goc = np.degrees(np.arctan2(Z[..., 2], Z[..., 1])); nhan = np.clip((56 - goc) / 9, 0, 1) * np.clip((C - 19) / 8, 0, 1)          # vải đỏ, lửa: gần như không đụng tới
        nhan = cv2.GaussianBlur(nhan, (0, 0), 1.5)
        for c in (0, 1): Z[..., c + 1] += (np.interp(L2, moc, mr[c]) - np.interp(L, moc, mi[c])).astype(np.float32) * muc * (1 - .85 * nhan)
        Z[..., 0] = np.clip(L2, 0, 97); o = np.clip(cv2.cvtColor(Z, cv2.COLOR_LAB2BGR) * 255 + .5, 0, 255).astype(np.uint8); g = Path(ra) / (p.stem + (".png" if p.suffix.lower() == ".png" else ".jpg")); cv2.imwrite(str(g), o, [1, 94] if g.suffix == ".jpg" else [])
        print(f"{p.name} (theo {q['anh']}): sắc lệch {s0:.1f} -> {so(lab(g, 240), ref)[1]:.1f}" + (f", giấy sáng thêm {dl:.0f}" if dl > 1 else ""))
    print("Đã ghi vào", ra, "- mở từng ảnh ra nhìn, đặt cạnh ảnh reference.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("lenh", choices=("rut", "do", "can")); p.add_argument("vao", nargs="+")
    p.add_argument("--theo", default="bang-mau.json"); p.add_argument("--ra"); p.add_argument("--muc", type=float, default=.8); o = p.parse_args()
    if o.lenh == "rut": rut(o.vao, o.ra or "bang-mau.json")
    elif o.lenh == "do": sys.exit(1 if sum(do(v, o.theo) for v in o.vao) else 0)
    else: can(o.vao[0], o.theo, o.ra or "corrected", o.muc)

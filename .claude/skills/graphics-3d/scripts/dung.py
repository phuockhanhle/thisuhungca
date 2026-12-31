#!/usr/bin/env python3
"""Dựng cảnh 3D (three.js) từ một file canh.json và ảnh phẳng.

  dung.py tao  DU_AN [MAU.json]      tạo dự án mới (mặc định lấy examples/kiem-hoa-but.json)
  dung.py xay  DU_AN                 đọc canh.json, tách lớp ảnh, sinh index.html. Chạy lại mỗi khi sửa canh.json
  dung.py xem  DU_AN 0.5,2,4         chụp thử các giây này -> DU_AN/xem.jpg
  dung.py so   DU_AN                 xếp mọi cảnh thành một hàng cạnh ảnh chuẩn, đo màu và độ đậm -> DU_AN/so.jpg. Có cảnh lệch thì `xuat` không chạy
  dung.py nhap DU_AN [RA.mp4]        phim nháp 540×960, 12 hình/giây, để duyệt nhịp và chuyển cảnh trước khi xuất thật
  dung.py xuat DU_AN [RA.mp4]        xuất và nén phim, rồi tự kiểm

Dự án: canh.json, images/ (ảnh nguồn 9:16; ảnh .png nền trong suốt cho cảnh bay), assets/ và lib/ là file sinh ra.
Cần: Node.js 22.19+, ffmpeg, numpy, opencv-python-headless, onnxruntime (khi ảnh chưa có độ sâu)
"""
import glob, hashlib, html, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
import cv2, numpy as np

DAY = Path(__file__).resolve().parent; SK = DAY.parent; CHUNG = SK.parent / "shared"; REPO = SK.parents[2]; sys.path += [str(DAY), str(CHUNG / "scripts"), str(SK.parent / "graphics-image/scripts")]
import cong_cu, khoi as rut_khoi, tach_lop
KHO = cong_cu.KHO; DV = Path(os.environ.get("THUY_MAC_KHO", Path.home() / ".cache" / "thuy-mac")) / "da-voi"; VAT = KHO / "vat-dung-2"; HF = "hyperframes@0.10.71"
AT = (300, 1240)
PHIM = (20, 7.5)          # `so`: % điểm ảnh lạc bảng màu và sắc lệch tối đa của một khung phim
MAU = dict(giay="#EBDDC2", suong="#E3D0AE", troi="#CDB48E", nuoc="#A58C6B", muc="#1B1510", sang="#FFC777")


def loi(s): sys.exit("canh.json: " + s)


def tao(da, mau=None):
    da = Path(da); assert not (da / "canh.json").exists(), f"{da} đã có canh.json, không ghi đè"; [(da / x).mkdir(parents=True, exist_ok=True) for x in ("images", "assets", "lib")]
    shutil.copy(mau or SK / "examples" / "kiem-hoa-but.json", da / "canh.json"); print(f"Đã tạo {da}. Để ảnh vào {da}/images, sửa canh.json, rồi: dung.py xay {da}")


def thu_vien(da):
    N = KHO / "js" / "node_modules"
    if not (N / "three/build/three.core.js").exists(): (KHO / "js").mkdir(parents=True, exist_ok=True); subprocess.run(["npm", "install", "--silent", "--no-audit", "--no-fund", "--prefix", KHO / "js", "three@0.188.0", "gsap@3.15.1"], check=True)
    for f in (N / "three/build/three.module.js", N / "three/build/three.core.js", N / "gsap/dist/gsap.min.js", SK / "template/lib/may3d.js", SK / "template/lib/dia-hinh.js", SK / "template/lib/hieu-ung.js", SK / "template/lib/khoi.js"): shutil.copy(f, da / "lib")
    (da / "assets/fonts").mkdir(parents=True, exist_ok=True); [shutil.copy(CHUNG / "assets/fonts" / f"{x}.ttf", da / "assets/fonts") for x in ("BonaNovaSC-Bold", "BeVietnamPro-SemiBold", "MaShanZheng-Regular")]


def tim(da, K, ten, duoi):
    ds = [da / "images"] + [REPO / x for x in ([K["kho_anh"]] if isinstance(K.get("kho_anh"), str) else K.get("kho_anh", []))] + [CHUNG / "assets/images", SK / "examples/shapes", DV, VAT]
    for d in ds:
        for e in duoi:
            if (d / (ten + e)).exists(): return d / (ten + e)
    if re.fullmatch(r"dv\d", ten): print("Vẽ kho núi đá vôi (chỉ lần đầu)"); subprocess.run([sys.executable, SK.parent / "graphics-ink-wash/scripts/nui_da_voi.py", DV], check=True, stdout=subprocess.DEVNULL); return DV / (ten + ".png")
    if ten.startswith("vat-"): print("Vẽ kho vật dựng (chỉ lần đầu)"); subprocess.run([sys.executable, DAY / "ve_vat.py", VAT], check=True, stdout=subprocess.DEVNULL); return VAT / (ten + ".png") if (VAT / (ten + ".png")).exists() else loi(f"không có vật '{ten}', xem references/canh-json.md")
    loi(f"không thấy ảnh '{ten}' ({' hoặc '.join(duoi)}) trong {', '.join(map(str, ds))}")


def kiem_may(i, c):
    """cảnh lop: máy quay lệch quá thì lộ mép ảnh (phần ngoài mép là ảnh soi gương)"""
    g, x_, T = c.get("gan", 3), c.get("xa", 13), np.tan(np.radians(c.get("goc", 52)) / 2); zc = 1 / (1 / x_ * (1 - c.get("tieu", .6)) + 1 / g * c.get("tieu", .6)); mp = np.array([list(q) + [0] * (6 - len(q)) for q in c["may"]], float); te = []
    for u in np.linspace(mp[0, 0], mp[-1, 0], 25):
        x, y, z, ng, le = (np.interp(u, mp[:, 0], mp[:, k]) for k in range(1, 6))
        for w, a, f in ((x, -np.arctan2(x, zc - z) * c.get("bam", 1) + np.radians(ng), T * 9 / 16), (y, -np.arctan2(y, zc - z) * c.get("bam", 1) + np.radians(le), T)):
            for Z in (g, x_): te += [(abs((w + (Z - z) * np.tan(a + h * np.arctan(f))) / (2 * f * Z)) - .5, u) for h in (-1, 1)]
    m, u = max(te)
    if m > .025: print(f"CHÚ Ý: cảnh {i + 1} lộ mép ảnh {100 * m:.0f}% ở giây {c['tu'] + u:.1f}; tăng độ tiến (số thứ tư của 'may') hoặc giảm x, y")


cu = lambda ra, vao: not ra.exists() or ra.stat().st_mtime < vao.stat().st_mtime


def doc_chuyen(v, da, i):
    """chuyển cảnh lấy từ gl-transitions: đọc mã, lấy giá trị mặc định ghi trong chú thích `// = ...`, thay bằng số trong canh.json"""
    ten = v["kieu"]; f = next((d / f"{ten}.glsl" for d in (da / "transitions", SK / "template/transitions") if (d / f"{ten}.glsl").exists()), None)
    if f is None: loi(f"cảnh {i + 1}: không có kiểu chuyển '{ten}'. Có sẵn: mo, muc, vang, cat, {', '.join(sorted(x.stem for x in (SK / 'template/transitions').glob('*.glsl')))}. Kiểu khác thì chép file .glsl từ gl-transitions vào {da.name}/transitions/")
    ma = f.read_text(encoding="utf-8"); so = {}
    for kieu, k, x in re.findall(r"^uniform\s+(\w+)\s+(\w+)\s*;\s*//\s*=\s*(.+)$", ma, re.M):
        n = [float(z) if z not in ("true", "false") else float(z == "true") for z in re.findall(r"-?\d*\.?\d+(?:e-?\d+)?|true|false", re.sub(r"^\s*[ib]?vec\d", "", x.split("//")[0]))]; d = int(kieu[-1]) if "vec" in kieu else 1; so[k] = (n * d)[:d] if d > 1 else n[0]
    for k, x in v.items():
        if k in ("kieu", "dai"): continue
        if k not in so: loi(f"cảnh {i + 1}: '{ten}' không có tham số '{k}'. Có: {', '.join(so)}")
        if isinstance(x, str): x = [int(x[a:a + 2], 16) / 255 for a in (1, 3, 5)] + ([1.] if isinstance(so[k], list) and len(so[k]) == 4 else [])
        so[k] = x
    return dict(ma=ma, so=so)


def xay(da):
    da = Path(da).resolve(); K = json.loads((da / "canh.json").read_text(encoding="utf-8")); A = da / "assets"; A.mkdir(exist_ok=True); (da / "lib").mkdir(exist_ok=True); thu_vien(da); DAI = float(K["thoi_luong"])
    m = dict(MAU)
    if K.get("bang_mau"):                                                  # lấy màu từ bảng màu của ảnh reference (skill graphics-image)
        b = json.loads((da / K["bang_mau"]).read_text(encoding="utf-8")); q = [x["hex"] for x in b["mau"]]; m.update(giay=q[0], suong=q[0], troi=q[1], nuoc=q[2], muc=q[-1], thang=[b["ref"][0]["den"]] + q[::-1], nhan=(b["nhan"] or [dict(hex="#9F5B41")])[0]["hex"])
    m.update(K.get("mau", {})); vfx = K.get("vfx", {}); t0 = 0.; canh = []; chuyen = {}
    for i, c in enumerate(K["canh"]):
        c = dict(c, tu=t0, den=float(c.get("den", DAI))); ten = c.get("anh")
        if c["den"] <= c["tu"]: loi(f"cảnh {i + 1}: 'den' phải lớn hơn {c['tu']}")
        t0 = c["den"]; v = c.get("vao") or {}; c["vao"] = dict(kieu=v.get("kieu", "mo"), dai=float(v.get("dai", .8))) if i and v and v.get("kieu") != "cat" else None
        if c["vao"] and c["vao"]["kieu"] not in ("mo", "muc", "vang"): c["ma_chuyen"] = f"{c['vao']['kieu']}#{i}"; chuyen[c["ma_chuyen"]] = doc_chuyen(v, da, i)
        if c["kieu"] == "lop":
            f = tim(da, K, ten, (".jpg", ".png")); n = int(c.get("lop", 3)); ds = lambda: sorted(A.glob(f"{ten}_[0-9].*"))
            if cu(A / f"{ten}_0.jpg", f) or len(ds()) > n: [x.unlink() for x in ds()]; tach_lop.tach(f, A / ten, n)
            if (c.get("den_khoi") or c.get("duoc") or "nen_toi" in c) and cu(A / f"{ten}_khoi.png", f): rut_khoi.anh(f, A / f"{ten}_khoi.png")
            if len(c.get("den_khoi", [])) > 3: loi(f"cảnh {i + 1}: den_khoi tối đa 3 đèn")
            c["so_lop"] = len(ds()); c.setdefault("may", [[0, 0, 0, 0], [c["den"] - c["tu"], .12, .03, .5]]); kiem_may(i, c)
        elif c["kieu"] == "khac":
            f = tim(da, K, ten, (".jpg", ".png"))
            if cu(A / f"{ten}.jpg", f):
                im = cv2.imread(str(f)); cv2.imwrite(str(A / f"{ten}.jpg"), cv2.resize(im, (1152, 2048), interpolation=cv2.INTER_AREA if im.shape[1] > 1152 else cv2.INTER_CUBIC), [1, 94]); s = f.with_suffix(".sau.png")
                d = cv2.imread(str(s), cv2.IMREAD_UNCHANGED).astype(np.float32) / 65535 if s.exists() else cong_cu.do_sau(im[:, :, ::-1]); cv2.imwrite(str(A / f"{ten}_phang.png"), (cv2.resize(d, (288, 512)) * 255).clip(0, 255).astype(np.uint8))
            c.setdefault("may", [[0, 1.0, .5, .5], [c["den"] - c["tu"], 1.12, .5, .47]])
            if len(c["chu"]) > 48: loi("cảnh khac: tối đa 48 chữ")
            for q in c["chu"]:
                if not c["tu"] <= q["luc"] <= c["den"]: loi(f"chữ khắc '{q['c']}': giây {q['luc']} nằm ngoài cảnh ({c['tu']}-{c['den']})")
                q.setdefault("co", 150)
        elif c["kieu"] == "dia-hinh":
            if c.get("dat", {}).get("dang", "doi") not in ("nui", "doi", "ruong", "cat", "dong-bang", "thung-lung"): loi(f"cảnh {i + 1}: dat.dang là nui, doi, ruong, cat, dong-bang hoặc thung-lung")
            for ten in {q["tranh"] for q in c.get("vat", [])} | {x for r in c.get("rai", []) for x in r["tranh"]}:
                f = tim(da, K, ten, (".png",)); im = cv2.imread(str(f), -1)
                if im.ndim != 3 or im.shape[2] != 4: loi(f"{f} phải là PNG nền trong suốt (tách bằng tach_anh.py)")
                shutil.copy(f, A / f"{ten}.png")
            if c.get("dat", {}).get("anh"): f = tim(da, K, c["dat"]["anh"], (".png", ".jpg")); shutil.copy(f, A / f.name); c["dat"]["anh"] = f.name
            c.setdefault("may", [[0, 0, 14, 0, 0, -2], [c["den"] - c["tu"], 0, 16, -40, 0, -1]])
        elif c["kieu"] == "bay":
            for ten in {q["tranh"] for q in c.get("tam", [])} | {x for r in c.get("rai", []) for x in r["tranh"]}:
                f = tim(da, K, ten, (".png",)); im = cv2.imread(str(f), -1)
                if im.ndim != 3 or im.shape[2] != 4: loi(f"{f} phải là PNG nền trong suốt (tách bằng tach_anh.py)")
                shutil.copy(f, A / f"{ten}.png")
            if c.get("troi"): f = tim(da, K, c["troi"], (".jpg", ".png")); shutil.copy(f, A / f.name); c["troi"] = f.name
            if "may" not in c: loi("cảnh bay cần 'may': [[giây trong cảnh, x, cao, z, xoay ngang, ngẩng], ...]")
        else: loi(f"cảnh {i + 1}: kieu là lop, dia-hinh, bay hoặc khac")
        canh.append(c)
    if abs(t0 - DAI) > .01: loi(f"cảnh cuối kết thúc ở {t0} giây nhưng thoi_luong là {DAI}")
    for h in K.get("hat", []):
        if len(h.get("moc", [])) < len(h["hinh"]) - 1: loi("hat: cần một mốc giây cho mỗi lần đổi hình ('moc')")
        for q in h["hinh"]:
            if q.get("anh"): shutil.copy(tim(da, K, q["anh"], (".png",)), A / f"{q['anh']}.png")
    for h in K.get("hat_khoi", []):
        f = tim(da, K, h["anh"], (".png",)); shutil.copy(f, A / f"{h['anh']}.png")
        if cu(A / f"{h['anh']}_noi.png", f): rut_khoi.noi(f, A / f"{h['anh']}_noi.png")
    lech = [i for i, c in enumerate(canh, 1) if c["kieu"] in ("dia-hinh", "bay") and not c.get("chap_nhan")]
    if lech and co_tranh(K): print(f"CHÚ Ý: phim có tranh mà cảnh {', '.join(map(str, lech))} dựng bằng code, sẽ lạc chất liệu. Xin ảnh cho cảnh đó rồi dùng 'lop'; mưa, sét, lửa, khói, lá phủ lên được")
    # chữ
    khoi, nen = [], []; track = [0., 0.]
    for i, q in enumerate(K.get("chu", []), 1):
        tu = [z for d in q["dong"] for z in d.split()]; vao = q.get("vao") or [round(float(z), 2) for z in np.linspace(q["tu"], q["den"], len(tu))]; ra = float(q.get("ra", DAI)); y, co = q.get("y", AT[0] + 20), q.get("co", 92)
        if len(vao) != len(tu): loi(f"đoạn chữ {i} có {len(tu)} chữ nhưng {len(vao)} mốc 'vao'")
        cao = 1.2 * co * len(q["dong"]) + (62 if q.get("phu") else 0)
        if y < AT[0] or y + cao > AT[1]: print(f"CHÚ Ý: đoạn chữ {i} (y {y}-{y + cao:.0f}) ra ngoài vùng an toàn {AT[0]}-{AT[1]}")
        if ra < vao[-1] + .9: print(f"CHÚ Ý: đoạn chữ {i} tắt chỉ {ra - vao[-1]:.1f} giây sau chữ cuối, người xem chưa kịp đọc")
        sang = q.get("mau", "sang"); k = 0
        if q.get("nen"): nen.append([vao[0], ra, m["muc"] if sang == "sang" else m["giay"]])
        a = max(0., vao[0] - .32); lp = 0 if a >= track[0] else 1; track[lp] = max(track[lp], ra)
        dong = "".join('<span class="d">' + " ".join(f'<span class="w">{html.escape(z)}</span>' for z in d.split()) + "</span>" for d in q["dong"]); phu = f'<span class="pa">{html.escape(q["phu"])}</span>' if q.get("phu") else ""
        khoi.append(f'  <div class="chu {sang} clip" id="l{i}" style="top:{y}px;font-size:{co}px" data-start="{a:.2f}" data-duration="{ra - a:.2f}" data-track-index="{1 + lp}" data-w="{",".join(map(str, vao))}" data-ra="{ra if ra < DAI else 0}"><div>{dong}{phu}</div></div>')
    if (A / "tieng.wav").exists(): khoi.append(f'  <audio id="a" src="assets/tieng.wav" data-start="0" data-duration="{DAI:g}" data-track-index="9" data-volume="1"></audio>')
    D = dict(thoi_luong=DAI, hat_giong=K.get("hat_giong", 7), mau=m, canh=canh, hat=K.get("hat", []), hat_khoi=K.get("hat_khoi", []), vfx=vfx, nen_chu=nen, chuyen=chuyen); (da / "lib/data.js").write_text("export default " + json.dumps(D, ensure_ascii=False), encoding="utf-8")
    s = (SK / "template/index.html").read_text(encoding="utf-8")
    for a, b in (("{{DAI}}", f"{DAI:g}"), ("{{FPS}}", str(K.get("fps", 24))), ("{{KHOI}}", "\n".join(khoi))): s = s.replace(a, b)
    (da / "index.html").write_text(s, encoding="utf-8"); print(f"Đã dựng {da}/index.html: {len(canh)} cảnh, {DAI:g} giây")


def xem(da, giay):
    da = Path(da).resolve(); t = Path(tempfile.mkdtemp())
    r = subprocess.run(["npx", "--yes", HF, "snapshot", str(da), "--at", giay, "--no-end", "--no-browser-gpu", "-o", str(t)], capture_output=True, text=True, cwd=da)
    fs = sorted(glob.glob(str(t / "frame*.png")))
    if not fs: sys.exit((r.stdout + r.stderr)[-2500:])
    a = []
    for f in fs:
        im = cv2.resize(cv2.imread(f), (360, 640), interpolation=cv2.INTER_AREA); s = re.search(r"at-(.+?)s\.png", f)[1] + "s"; cv2.putText(im, s, (8, 630), 0, .6, (0, 0, 0), 4, cv2.LINE_AA); cv2.putText(im, s, (8, 630), 0, .6, (0, 230, 255), 2, cv2.LINE_AA); a.append(im)
    n = min(5, len(a))
    while len(a) % n: a.append(np.zeros_like(a[0]))
    cv2.imwrite(str(da / "xem.jpg"), np.vstack([np.hstack(a[i:i + n]) for i in range(0, len(a), n)]), [1, 90]); shutil.rmtree(t); print("Nhìn:", da / "xem.jpg")


def co_tranh(K): return any(c["kieu"] == "lop" for c in K["canh"])


def dau_van(da): K = json.loads((da / "canh.json").read_text(encoding="utf-8")); return hashlib.sha1(json.dumps([K.get(k) for k in ("canh", "mau", "bang_mau", "vfx", "hat", *(["hat_khoi"] if K.get("hat_khoi") else []))], sort_keys=True).encode()).hexdigest()      # sửa chữ, tiếng thì không phải so lại


def so(da):
    """xếp mọi cảnh cạnh nhau rồi đo với bảng màu của kênh (không có bang_mau thì với chính ảnh sáng nhất và tối nhất của phim)"""
    import bang_mau as bm
    da = Path(da).resolve(); K = json.loads((da / "canh.json").read_text(encoding="utf-8")); C = K["canh"]; a = [0.] + [float(c.get("den", K["thoi_luong"])) for c in C]; giay = [round(a[i] + .55 * (a[i + 1] - a[i]), 2) for i in range(len(C))]
    set_ = [float(q[0]) for q in K.get("vfx", {}).get("set", []) + K.get("vfx", {}).get("loe", [])]; giay = [round(t + .9, 2) if any(0 <= t - s < .8 for s in set_) and t + .9 < a[i + 1] else t for i, t in enumerate(giay)]      # tránh lúc chớp
    nguon = {c["anh"]: tim(da, K, c["anh"], (".jpg", ".png")) for c in C if c["kieu"] == "lop"}
    if K.get("bang_mau"): ref = bm.nap(da / K["bang_mau"])
    elif nguon: x = sorted((bm.rut_mot(f) for f in nguon.values()), key=lambda q: -q["sang"][1]); ref = [dict(q, X=np.float32(q["diem"])) for q in (x[:1] + x[-1:] if len(x) > 1 else x)]
    else: ref = None
    t = Path(tempfile.mkdtemp()); r = subprocess.run(["npx", "--yes", HF, "snapshot", str(da), "--at", ",".join(map(str, giay)), "--no-end", "--no-browser-gpu", "-o", str(t)], capture_output=True, text=True, cwd=da); fs = sorted(glob.glob(str(t / "frame*.png")))
    if len(fs) != len(C): sys.exit((r.stdout + r.stderr)[-2500:])
    o, hong = [], []
    for i, (c, f) in enumerate(zip(C, fs), 1):
        im = cv2.imread(f); kq, ly = "ĐẠT", []
        if ref:
            X = bm.lab(f, 240); pc, sac, v, toi, q = bm.so(X, ref); L, muc = bm.dam(im); d = L - (q.get("dam") or [L])[0]
            if pc > PHIM[0] or sac > PHIM[1]: kq = "LỆCH"; ly.append("sai màu: " + (bm.huong(v, 0) or f"{pc:.0f}% điểm ảnh lạc bảng màu"))
            if q["sang"][1] > 25 and d > bm.NHAT: kq = "LỆCH"; ly.append(f"nhạt hơn {d} bậc, thiếu mực đậm")
            so_ = f"sắc lệch {sac:4.1f}  lạc màu {pc:3.0f}%  sáng {L:2d}  mực {muc:2d}%"
        else: so_ = "phim không có tranh, chỉ xếp hàng để nhìn"
        if c["kieu"] in ("dia-hinh", "bay") and co_tranh(K): kq = "LỆCH"; ly.append("dựng bằng code giữa phim có tranh")
        if kq == "LỆCH" and c.get("chap_nhan"): kq = "CHẤP NHẬN"
        if kq == "LỆCH": hong.append(i)
        print(f"{kq:9} cảnh {i:2d} ({giay[i - 1]:g}s, {c['kieu']}{' ' + c['anh'] if c.get('anh') else ''}): {so_}" + (" - " + "; ".join(ly) if ly else ""))
        im = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA); mau = (40, 40, 220) if kq == "LỆCH" else (90, 150, 70); cv2.rectangle(im, (0, 0), (269, 479), mau, 5); cv2.putText(im, f"{i}  {giay[i - 1]:g}s", (12, 466), 0, .6, (0, 0, 0), 4, cv2.LINE_AA); cv2.putText(im, f"{i}  {giay[i - 1]:g}s", (12, 466), 0, .6, (255, 255, 255), 1, cv2.LINE_AA); o.append(im)
    while len(o) % 6: o.append(np.full_like(o[0], 255))
    cv2.imwrite(str(da / "so.jpg"), np.vstack([np.hstack(o[k:k + 6]) for k in range(0, len(o), 6)]), [1, 90]); shutil.rmtree(t); (da / "so.json").write_text(json.dumps(dict(dau_van=dau_van(da), hong=hong)))
    print("Nhìn:", da / "so.jpg", "- số đo không thay được mắt: cảnh nào kéo mắt mình lại vì khác nét, khác chất giấy thì cũng là lệch.")
    if hong: print(f"Chưa xuất được: sửa cảnh {', '.join(map(str, hong))}. Người dùng đã xem và chịu cảnh nào thì thêm \"chap_nhan\": true vào cảnh đó.")


def ve_thang(da, ra, ds, fps, co=1):
    """vẽ các khung số `ds` thành RA/00000.jpg, lấy thẳng từ canvas (ve_khung.mjs). Trả về False nếu máy này không chạy được, để nơi gọi dùng HyperFrames"""
    if not ds: return True
    c = os.environ.get("HYPERFRAMES_BROWSER_PATH") or subprocess.run(["npx", "--yes", HF, "browser", "path"], capture_output=True, text=True).stdout.strip().splitlines()[-1:]; c = c if isinstance(c, str) else (c or [""])[0]
    if not Path(c).exists(): subprocess.run(["npx", "--yes", HF, "browser", "ensure"], capture_output=True); c = (subprocess.run(["npx", "--yes", HF, "browser", "path"], capture_output=True, text=True).stdout.strip().splitlines() or [""])[-1]
    if not Path(c).exists(): print("không tìm thấy trình duyệt để vẽ thẳng"); return False
    lenh = " ".join(f'"{x}"' for x in ["node", DAY / "ve_khung.mjs", Path(da).resolve(), Path(ra).resolve(), c, fps, co, "1" if os.environ.get("CO_GPU") else "0"])
    return subprocess.run(["npx", "--yes", "-p", HF, "-c", lenh], input=" ".join(map(str, ds)), text=True).returncode == 0


def nhap(da, ra=None):
    da = Path(da).resolve(); f = da / "lib/data.js"; cu_ = f.read_text(encoding="utf-8"); gpu = [] if os.environ.get("CO_GPU") else ["--no-browser-gpu"]
    try:
        f.write_text(cu_.replace("export default {", 'export default {"co": 0.5, ', 1), encoding="utf-8")
        subprocess.run(["npx", "--yes", HF, "render", ".", "--fps", "12", "--crf", "18", "-o", "nhap-goc.mp4", *gpu], check=True, cwd=da)
    finally: f.write_text(cu_, encoding="utf-8")
    ra = str(ra or da / "nhap.mp4"); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(da / "nhap-goc.mp4"), "-vf", "scale=540:960:flags=area", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", ra], check=True); (da / "nhap-goc.mp4").unlink(); print("Phim nháp:", ra)


def xuat(da, ra=None):
    da = Path(da).resolve(); q = json.loads((da / "so.json").read_text()) if (da / "so.json").exists() else {}
    if q.get("dau_van") != dau_van(da): sys.exit(f"Chưa so cả phim, hoặc cảnh đã đổi từ lần so trước. Chạy: dung.py so {da}")
    if q["hong"]: sys.exit(f"Cảnh {', '.join(map(str, q['hong']))} còn lệch so với cả phim, xem {da}/so.jpg. Sửa rồi chạy lại: dung.py so {da}")
    fps = json.loads((da / "canh.json").read_text(encoding="utf-8")).get("fps", 24); gpu = [] if os.environ.get("CO_GPU") else ["--no-browser-gpu"]
    subprocess.run(["npx", "--yes", HF, "render", ".", "--fps", str(fps), "--crf", "15", "-o", "goc.mp4", *gpu], check=True, cwd=da); cong_cu.nen(str(da / "goc.mp4"), str(ra or da / "phim.mp4"))


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("tao", "xay", "xem", "so", "nhap", "xuat"): sys.exit(__doc__)
    globals()[a[0]](*a[1:])

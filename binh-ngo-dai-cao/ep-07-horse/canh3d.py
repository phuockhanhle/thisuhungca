"""Sinh cảnh 3D cho cả phim, mốc lấy từ giọng (tl.py). Ghi out/3d/canh.json. Xem dung-phim.md."""
import json, os, shutil
from pathlib import Path
import cv2, numpy as np
from tl import cue, T0, B0, KET, FPS, NHAP

R = Path("out/3d"); I = R / "images"; I.mkdir(parents=True, exist_ok=True); shutil.copy("bang-mau.json", R); KHO = Path("../images")
# ảnh chưa về thì soát tạm bằng ảnh kho; danh sách này phải rỗng mới được vẽ bản thật
THAY = {"ngua-ben-lua": "hoi-the", "bi-vay": "nuisong", "linh-son": "loi-rung", "dat-ngua": "dung-co", "noi-voi-quan": "nguoi-linh", "dao-mang": "ruong-nut", "voi-trong-suong": "cong-do", "yen-trong": "tui-mat", "dau-chan": "thao-thuc", "nam-co": "sao-va-la"}
THIEU = [n for n in [*THAY, "ngua-hat"] if not any((KHO / f"{n}{e}").exists() for e in (".jpg", ".png"))]
nguon = lambda n: KHO / f"{THAY[n] if n in THIEU else n}.jpg"
SANG = {"lan-vang": 1.75, "sao-va-la": 1.6, "bi-vay": 1.55, "noi-voi-quan": 1.45, "dao-mang": 1.3, "yen-trong": 1.3, "dau-chan": 1.3, "nam-co": 1.45, "ngua-ben-lua": 1.25}      # ảnh đêm nâng trung độ cho dễ nhìn trên điện thoại


def dat(ten, f, g=1.):
    cv2.imwrite(str(I / f"{ten}.jpg"), cv2.LUT(cv2.imread(str(f)), np.array([255 * (1 - (1 - x / 255) ** g) for x in range(256)], np.uint8)), [1, 95]); s = f.with_suffix(".sau.png"); (I / f"{ten}.sau.png").unlink(missing_ok=True)
    if s.exists(): shutil.copy(s, I / f"{ten}.sau.png")


for n in THAY: dat(n, nguon(n), 1. if n in THIEU else SANG.get(n, 1.))
for n in ("nguoi-linh", "lan-vang", "sao-va-la", "loi-rung"): dat(n, KHO / f"{n}.jpg", SANG.get(n, 1.))
# nền tối cho con ngựa bằng tàn lửa: phần rừng phía trên của ảnh mở đầu
o = cv2.imread(str(I / "ngua-ben-lua.jpg")); h, w = o.shape[:2]; o = o[int(h * .02):int(h * .33), int(w * .22):int(w * .22) + int(h * .31 * 9 / 16)]; o = cv2.GaussianBlur(cv2.resize(o, (1152, 2048), interpolation=cv2.INTER_CUBIC), (0, 0), 7); cv2.imwrite(str(I / "rung-toi.jpg"), o, [1, 95])
NG = KHO / "ngua-hat.png"; NG = NG if NG.exists() else Path(os.environ.get("NGUA_THU", "khong-co"))      # NGUA_THU: khuôn hạt tạm để soát hình
if NG.exists(): cv2.imwrite(str(I / "ngua-hat.png"), cv2.imread(str(NG)))

H2 = cue("Con ngựa ông"); H1 = cue("Lê Lợi còn một")
B_VAY = cue("Bị vây bốn mặt"); B_KEP = cue("đánh kẹp"); B_NOI = cue("ông bảo quân sĩ"); B_CHET = cue("Đây là đất chết"); B_MAT = cue("ông rơi nước mắt", cuoi=True)
B_LUI = cue("Họ đánh lui"); B_VE = cue("rút về núi"); B_AN = cue("Hơn hai tháng", B_VE); B_VOI = cue("Ông cho giết"); B_NGUA = cue("Rồi tới con ngựa"); B_MINH = cue("con ngựa của mình", B_NGUA, True); B_CHIA = cue("Chia cho quân sĩ")
B_TRON = cue("Vẫn có người"); B_HOA = cue("Rồi ông giả"); CH = cue("Những ngày đói"); CH7 = cue("Khi Linh Sơn", CH); MOC = cue("Bốn năm sau"); M2 = cue("nằm im trong đêm")

C = []


def lop(a, anh, may0, may1, vao=None, **k): C.append((a, dict(kieu="lop", anh=anh, lop=k.pop("lop", 3), _may=(may0, may1), **({"vao": vao} if vao else {}), **k)))


muc = lambda d=1.: dict(kieu="InkBleed", dai=d)
mo = lambda d=.6: dict(kieu="mo", dai=d)
co = lambda d=1.1, g=12: dict(kieu="BrushWipe", dai=d, angle=g)
g = lambda *x: [[round(q[0], 2), *q[1:]] for q in x]
LUA = dict(x=.53, y=.755)                                                     # đống lửa của ngua-ben-lua
VAY = (.50, .55)                                                              # trại giữa thung lũng của bi-vay
vong = lambda a, b, n=9, rx=.25, ry=.082: [[round(VAY[0] + rx * np.cos(np.radians(v)), 3), round(VAY[1] + .012 - ry * np.sin(np.radians(v)), 3)] for v in np.linspace(a, b, n)]      # cung quanh trại, góc độ

# --- hook
lop(0, "ngua-ben-lua", [.0, .06, .10], [.03, .0, .55], suong=.08, nen_toi=.72, den_khoi=[dict(x=LUA["x"], y=LUA["y"] - .02, sau=.80, muc=1.15, tam=.24, nhay=.30)], lua=[dict(x=LUA["x"], y=LUA["y"] + .01, co=.055, sau=.62)])
lop(H2 - .25, "rung-toi", [0, .05, .10], [0, -.02, .40], mo(.9), suong=.10, nen_toi=.8, den_khoi=[dict(x=.5, y=.95, sau=1.0, muc=.8, tam=.45, nhay=.3)])
# --- xướng: mỗi câu một nơi
lop(T0[0] - .35, "bi-vay", [0, .12, .16], [.02, .0, .46], muc(1.1), suong=.22, nen_toi=1.25, duoc=[dict(so=34, duong=[[-.03, .80], [.10, .755], [.15, .70]], tu=round(T0[0] - 3, 2), den=round(T0[0] - 1, 2), trai=.9, co=.030, rong=.02), dict(so=34, duong=[[1.03, .33], [.94, .38], [.86, .42]], tu=round(T0[0] - 3, 2), den=round(T0[0] - 1, 2), trai=.9, co=.026, rong=.02, hat=8)])
lop(T0[1], "nguoi-linh", [-.08, .06, .30], [.06, .0, .55], co(1.0, 80), suong=.26, vai=1.7)
lop(T0[2], "linh-son", [.04, .04, .05], [-.03, .04, 1.02], dict(kieu="WatercolorDissolve", dai=1.3), suong=.42)
lop(T0[3], "lan-vang", [-.08, .05, .42], [.09, .0, .62], mo(.8), suong=.18, nen_toi=.75, den_khoi=[dict(x=.35, y=.60, sau=.62, muc=.9, tam=.26, nhay=.25)])
lop(T0[4], "sao-va-la", [.0, -.12, .50], [.04, .12, .30], muc(1.0), suong=.22)
lop(T0[5], "dat-ngua", [.02, -.02, .30], [.07, .03, .12], co(1.1, 25), suong=.34, vai=1.5)
# --- bình
lop(B0, "bi-vay", [0, .12, .12], [0, .0, .46], muc(1.1), suong=.16, nen_toi=1.0, duoc=[
    dict(so=120, duong=[[-.04, .81], [.10, .755], [.15, .70], [.17, .66], *vong(200, 372)], tu=round(B_KEP - 3.0, 2), den=round(B_VAY + .4, 2), trai=.62, co=.032, rong=.026),
    dict(so=120, duong=[[1.03, .33], [.94, .38], [.86, .42], [.77, .445], *vong(35, 205)], tu=round(B_KEP - 3.0, 2), den=round(B_VAY + .4, 2), trai=.62, co=.029, rong=.026, hat=9)],
    den_khoi=[dict(x=VAY[0], y=VAY[1] - .02, sau=.6, muc=.7, tam=.12, nhay=.3)])
lop(B_NOI - .15, "noi-voi-quan", [-.07, .0, .22], [.05, .0, .62], mo(.7), suong=.08, nen_toi=.62, den_khoi=[dict(x=.10, y=.72, sau=1.05, mau="#D3AA7E", muc=1.5, tam=.50, nhay=.34)], mo=2.2, net=[[0, .95], [round(B_CHET - B_NOI + .15, 2), .95], [round(B_CHET - B_NOI + 1.1, 2), .55]])
lop(B_MAT + 1.15, "linh-son", [.0, .10, .86], [.0, .02, .24], dict(kieu="GiotNuoc", dai=2.6, center=[.515, .365], top=.585, size=.012), suong=.46)
lop(B_AN - .15, "dao-mang", [-.06, .06, .22], [.07, .0, .60], mo(.9), suong=.12, nen_toi=.46, den_khoi=[dict(x=.1, y=.2, mau="#C9B48E", nhay=0, di=g((B_AN - .4, -.15, .42, .85, 1.5, .55), (B_AN + 1.8, .45, .05, 1.1, 1.4, .60), (B_VOI, 1.15, .42, .85, 1.5, .55)))])
lop(B_VOI - .15, "voi-trong-suong", [-.05, .03, .10], [.04, .0, .46], dict(kieu="WatercolorDissolve", dai=1.2), suong=.55)
lop(B_NGUA - .2, "rung-toi", [0, -.02, .40], [0, .04, .12], mo(.9), suong=.12, nen_toi=.7, den_khoi=[dict(x=.5, y=.95, sau=1.0, muc=.7, tam=.45, nhay=.3)])
lop(B_MINH + .95, "yen-trong", [.0, .05, .16], [.0, .0, .50], mo(1.4), suong=.12, nen_toi=.66, den_khoi=[dict(x=.46, y=.80, sau=.80, mau="#D6A673", muc=.8, tam=.34, nhay=.35)], vai=.5)
lop(B_TRON - .15, "dau-chan", [.0, -.10, .50], [.0, .12, .34], muc(1.0), suong=.20, nen_toi=.62, den_khoi=[dict(x=.75, y=.20, sau=1.0, mau="#C9B48E", muc=1.0, tam=.6, nhay=0)])
lop(B_HOA - .15, "loi-rung", [.0, .02, .74], [.02, -.02, .20], mo(.8), suong=.60)
# --- chốt và móc
lop(CH - .2, "yen-trong", [.05, .03, .62], [-.04, .0, .30], muc(1.1), suong=.14, nen_toi=.50, den_khoi=[dict(x=.50, y=.86, sau=.85, nhay=.35, di=g((CH - .5, .46, .80, .80, .9, .34), (MOC - .5, .46, .80, .80, .45, .26)))], vai=.5)
lop(MOC - .15, "nam-co", [-.05, .10, .20], [.03, .0, .62], mo(1.0), suong=.26, nen_toi=.85)

ds = []
for i, (a, c) in enumerate(C):
    b = C[i + 1][0] if i + 1 < len(C) else KET + .3; p, q = c.pop("_may"); d = round(b - a, 3); c["may"] = [[0, *p], [d, *q]]; c["den"] = round(b, 3); ds.append(c)
XONG = T0[0] - .2
P = dict(thoi_luong=round(KET + .3, 3), fps=FPS, kho_anh="binh-ngo-dai-cao/images", bang_mau="bang-mau.json", canh=ds,
    hat_khoi=[dict(tu=round(H2 - .15, 2), den=round(XONG, 2), anh="ngua-hat", co=960, x=540, y=960, nguon=[540, 1960], tu_lai=1.25, quay=g((H2, -30), (XONG, 26)), nen=.45, so=95000, mau="#E88A3E", mau_toi="#8A3A1C"),
              dict(tu=round(B_NGUA - .1, 2), den=round(B_MINH + 3.2, 2), anh="ngua-hat", co=960, x=540, y=930, nguon=[540, 1960], tu_lai=.95, quay=g((B_NGUA, 22), (B_MINH + 1., -8)), vo=round(B_MINH + .35, 2), nen=.45, hat=6, so=95000, mau="#E88A3E", mau_toi="#8A3A1C")],
    vfx=dict(bui=g((0, .35), (T0[0], .1), (T0[4], .1), (B0, .1), (B_NOI, .3), (B_VOI, .1), (B_CHIA, .35), (KET, .3)),
        tan_lua=g((0, .55), (T0[0] - .3, .6), (T0[0] + .1, 0), (B_NOI - .2, 0), (B_NOI + .4, .4), (B_MAT, .3), (B_MAT + .8, 0), (B_NGUA - .3, 0), (B_NGUA + .3, .7), (B_TRON - .3, .25), (B_TRON, 0), (CH, .12), (MOC - .3, .12), (MOC, 0)),
        roi=[dict(kieu="la", muc=g((0, 0), (T0[4] - .2, 0), (T0[4] + .5, .7), (T0[5] - .4, .7), (T0[5], 0), (KET, 0)), mau="#5D4A3B", co=.85, gio=.9)],
        rung=g((B_CHET, .9), (B_MINH + .35, .7)), tong=dict(tuong_phan=1.04), toi_goc=.36, van_giay=.05))
if not NG.exists(): P.pop("hat_khoi")
(R / "canh.json").write_text(json.dumps(P, ensure_ascii=False, indent=1)); (R / "tam.json").write_text(json.dumps(dict(thieu=THIEU, nhap=NHAP)))
print(f"{len(ds)} cảnh, {P['thoi_luong']} giây" + (f"\nẢNH CHƯA CÓ, đang thay tạm: {', '.join(THIEU)}" if THIEU else "")); [print(f"{i + 1:2d} {a:7.2f}-{c['den']:7.2f} {c['anh']}") for i, ((a, _), c) in enumerate(zip(C, ds))]

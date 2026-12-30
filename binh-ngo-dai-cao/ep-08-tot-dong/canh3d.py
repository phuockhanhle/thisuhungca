"""Sinh cảnh 3D cho cả phim, mốc lấy từ giọng (tl.py). Ghi out/3d/canh.json. Xem dung-phim.md."""
import json, shutil
from pathlib import Path
import cv2, numpy as np
from tl import *

R = Path("out/3d"); I = R / "images"; I.mkdir(parents=True, exist_ok=True); shutil.copy("bang-mau.json", R); KHO = Path("../images")
SANG = {"nam-co": 1.45, "phao-lenh": 1.55, "vay-thanh": 1.5, "bi-vay": 1.55, "dung-day": 1.4}      # ảnh đêm nâng trung độ cho dễ nhìn trên điện thoại


def ghi(f, a, *k):
    b = cv2.imencode(f.suffix, a, *k)[1].tobytes()
    if not f.exists() or f.read_bytes() != b: f.write_bytes(b)


def dat(ten, nguon, g=1., khung=None, net=0., dem=None):
    """chép ảnh kho vào dự án; g nâng (>1) hoặc hạ (<1) trung độ; khung=(x0, y0, rộng) cắt 9:16 trên khổ 1152x2048"""
    a = cv2.imread(str(KHO / f"{nguon}.jpg")); d = cv2.imread(str(KHO / f"{nguon}.sau.png"), cv2.IMREAD_UNCHANGED); assert a is not None, nguon
    if khung:
        x, y, w = khung; h = round(w * 16 / 9); assert x + w <= 1152 and y + h <= 2048, (ten, x + w, y + h); a = cv2.resize(a[y:y + h, x:x + w], (1152, 2048), interpolation=cv2.INTER_LANCZOS4); a = cv2.addWeighted(a, 1 + net, cv2.GaussianBlur(a, (0, 0), 2.6), -net, 0)
        k = d.shape[1] / 1152; d = cv2.resize(d[round(y * k):round((y + h) * k), round(x * k):round((x + w) * k)], (288, 512), interpolation=cv2.INTER_CUBIC).astype(np.float32); d = ((d - d.min()) / (np.ptp(d) + 1) * 65535).astype(np.uint16)
    v = np.arange(256) / 255; v = 1 - (1 - v) ** g if g >= 1 else v ** (1 / g)
    a = cv2.LUT(a, (v * 255).astype(np.uint8)).astype(np.float32); a[..., 2] = np.maximum(a[..., 2], np.maximum(a[..., 1] * 1.07, a[..., 0] * 1.16))      # bỏ ánh xanh lá ở mảng tối của ảnh cũ
    if dem: L = (a.mean(2, keepdims=True) / 255) ** dem[1]; a = (dem[2] * a / (a.mean(2, keepdims=True) + 1) + (1 - dem[2]) * np.array([.80, .98, 1.22])) * L * 255 * dem[0]      # ngày thành đêm: (độ sáng, độ gắt, phần màu gốc giữ lại)
    a = a.clip(0, 255).astype(np.uint8); ghi(I / f"{ten}.jpg", a, [1, 95]); ghi(I / f"{ten}.sau.png", d); return a


for n in ("nam-co", "phao-lenh", "muoi-van", "ba-duong", "xuat-quan", "voi-xong", "khien-chong", "vuong-thong", "bun-lay", "dung-day", "haokiet", "rong", "bo-dang", "tra-lan", "dung-co", "rang-dong", "ninh-kieu", "tot-dong", "bi-vay", "vay-thanh", "ngua-khong-chu"): dat(n, n, SANG.get(n, 1.))
d = cv2.imread(str(I / "dung-day.sau.png"), cv2.IMREAD_UNCHANGED).astype(np.float32) / 65535; d = np.minimum(d, .58) / .58; h, w = d.shape; cv2.fillPoly(d, [(np.array([[.50, .70], [.74, .668], [.995, .650], [.995, .684], [.80, .712], [.50, .755]]) * [w, h]).astype(np.int32)], 1.); ghi(I / "dung-day.sau.png", (cv2.GaussianBlur(d, (0, 0), 1.2) * 65535).astype(np.uint16))      # gộp người, tay và cây giáo vào một lớp, nếu không mũi giáo bị sứt
dat("ruong-lay", "voi-xong", 1., (0, 1180, 488), .5)                              # kỵ binh Minh sa lầy, góc dưới trái
dat("voi-suong", "voi-xong", 1., (560, 820, 560), .4)                             # con voi thứ hai, xa
dat("dem-hanh-quan", "voi-trong-suong", dem=(.56, 1.3, .3)); dat("loi-dem", "loi-rung", dem=(.60, 1.2, .3)); dat("voi-toi", "voi-xong", dem=(.62, 1.25, .75)); dat("bun-toi", "bun-lay", dem=(.66, 1.2, .8)); dat("quan-toi", "muoi-van", dem=(.74, 1.15, .8))
dat("chong", "khien-chong", 1., (330, 905, 642), .4)
dat("dinh-le", "phao-lenh", 1.7, (0, 700, 640), .5)
dat("can-gian", "vuong-thong", 1., (0, 560, 760), .45); dat("mat-vt", "vuong-thong", 1., (180, 560, 560), .5)
dat("bun-gan", "bun-lay", 1., (470, 1130, 516), .3, dem=(.68, 1.2, .8))
dat("mat-via", "tran-hiep", 1., (0, 1000, 589), .45); dat("mat-via-2", "tran-hiep", 1., (150, 1270, 437), .15)
dat("thanh-dong", "ngo-mat-nuoc", dem=(.66, 1.2, .5))
# thành trước khi lửa trại sáng: hạ các đốm lửa
a = cv2.imread(str(I / "vay-thanh.jpg")).astype(np.float32); m = np.clip((a[..., 2] - cv2.GaussianBlur(a[..., 2], (0, 0), 40) - 14) / 40, 0, 1); m[:900] = 0; m = cv2.GaussianBlur(cv2.dilate(m, np.ones((9, 9))), (0, 0), 4)[..., None]; m[1440:, 850:] = 0
t = cv2.GaussianBlur(cv2.medianBlur(a.astype(np.uint8), 31), (0, 0), 3).astype(np.float32) * .55; ghi(I / "vay-toi.jpg", (np.clip(a * (1 - m) + t * m, 0, 255) * .82).astype(np.uint8), [1, 95]); ghi(I / "vay-toi.sau.png", cv2.imread(str(I / "vay-thanh.sau.png"), cv2.IMREAD_UNCHANGED))

C = []; GIAY = "#CDB190"      # giấy của kênh; màu sẵn của gl-transitions là trắng lạnh, lạc tông


def lop(a, anh, may0, may1, vao=None, **k):
    """một cảnh tranh: máy quay từ may0 tới may1; giua=[(phần thời gian, ngang, dọc, tiến)] để đi qua điểm giữa"""
    C.append((a, dict(kieu="lop", anh=anh, lop=k.pop("lop", 3), _may=(may0, k.pop("giua", []), may1), **({"vao": vao} if vao else {}), **k)))


muc = lambda d=1.: dict(kieu="InkBleed", dai=d)
mo = lambda d=.6: dict(kieu="mo", dai=d)
co = lambda d=1.1, g=12: dict(kieu="BrushWipe", dai=d, angle=g)
g = lambda *x: [[round(q[0], 2), *q[1:]] for q in x]
r2 = lambda x: round(x, 2)
# đường trên bản đồ ba-duong, 0–1 từ góc trên trái
CONG = [.845, .445]; CAU = [.148, .787]; GO = [.09, .86]
D1_ = [CONG, [.56, .478], [.36, .515], [.20, .59], [.135, .66], [.165, .73], CAU]; D2_ = [CONG, [.70, .50], [.55, .545], [.44, .595], [.33, .655], [.22, .715], CAU]; D3_ = [[.73, .53], [.715, .585], [.66, .64], [.50, .70], [.33, .728], [.20, .75], CAU]
TOI = .58      # bản đồ lúc chạng vạng, để đuốc nổi

# ---------- hook
lop(0, "nam-co", [-.05, .10, .30], [.03, .02, .62], suong=.22, nen_toi=.85)
lop(H2 - .2, "phao-lenh", [.06, .02, .12], [-.02, .0, .40], muc(1.0), suong=.10, nen_toi=.62, den_khoi=[dict(x=.44, y=.585, sau=.95, muc=1.0, tam=.17, nhay=.35)])
# ---------- hồi 1: mười vạn
lop(V1 - .3, "muoi-van", [.02, -.16, .86], [.0, .08, .04], muc(1.1), suong=.24)
lop(V_3 - .2, "ba-duong", [.05, .10, .10], [-.02, -.02, .34], dict(kieu="WatercolorDissolve", dai=1.1, paper=GIAY), suong=.14, nen_toi=TOI, duoc=[
    dict(so=150, duong=D1_, tu=r2(V_3 - .6), den=r2(V_LT + .6), trai=.98, co=.020, rong=.012), dict(so=150, duong=D2_, tu=r2(V_3 - .2), den=r2(V_LT + .8), trai=.98, co=.020, rong=.012, hat=5), dict(so=120, duong=D3_, tu=r2(V_3 + .2), den=r2(V_LT + 1.), trai=.98, co=.021, rong=.012, hat=9)])
lop(V_LT - .15, "xuat-quan", [-.08, .10, .14], [.03, .02, .56], mo(.8), suong=.26, vai=1.7)
# ---------- hồi 2: voi và chông
lop(E1 - .2, "voi-suong", [.08, .02, .10], [-.03, .0, .30], co(1.0, 12), suong=1.0)
lop(E_SA - .12, "ruong-lay", [.07, .0, .20], [-.05, .0, .50], suong=.26)
lop(E_XO - .1, "voi-xong", [.02, .04, .04], [-.03, .0, .60], giua=[(.16, .0, .02, .36)], suong=.20, vai=1.9)
lop(E2 - .2, "khien-chong", [.07, .02, .10], [-.05, .02, .34], dict(kieu="PaperTear", dai=1.1, paper=GIAY), suong=.18, mo=2.8, net=.12)
lop(E_DU - .1, "voi-suong", [.0, .02, .52], [-.02, .0, .96], suong=.22)
lop(E_CH - .45, "chong", [.03, .08, .04], [-.02, -.05, .56], mo(.35), suong=.08)
lop(E_LUI - .2, "ba-duong", [-.04, .02, .20], [-.10, -.08, .62], muc(1.0), suong=.16, nen_toi=TOI - .06, duoc=[dict(so=42, duong=[[.36, .70], [.24, .745], CAU, [.12, .83], GO], tu=r2(E_LUI - .8), den=r2(E_LUI + 2.6), trai=.25, co=.026, rong=.014)])
# ---------- hồi 3: tên do thám
lop(D1 - .15, "loi-dem", [.04, .04, .06], [-.02, .0, .50], mo(.8), suong=.30, nen_toi=.74, duoc=[dict(so=26, duong=[[.78, .83], [.62, .80], [.48, .79], [.34, .80]], tu=r2(D1 - 2), den=r2(D_3 + 2), trai=.9, co=.040, rong=.016)])
lop(D_3 - .1, "dem-hanh-quan", [-.07, .04, .10], [.05, .0, .46], mo(.6), suong=.34, nen_toi=.72, duoc=[dict(so=30, duong=[[.92, .455], [.76, .47], [.60, .50], [.50, .56], [.44, .66]], tu=r2(D_3 - 2.4), den=r2(D_DT + .4), trai=.95, co=.034, rong=.016)])
lop(D_DT - .15, "ba-duong", [.0, .04, .10], [-.05, -.05, .40], muc(1.0), suong=.14, nen_toi=TOI - .10, duoc=[
    dict(so=120, duong=[CONG, [.92, .55], [.93, .68], [.88, .80], [.70, .86], [.50, .90], [.34, .925], [.22, .92]], tu=r2(D_KH - .8), den=r2(D_PH + 1.4), trai=.97, co=.024, rong=.012),
    dict(so=110, duong=D2_[:-1], tu=r2(D_KH - .2), den=r2(D_PH + 1.4), trai=.9, co=.022, rong=.014, hat=4), dict(so=26, duong=[[.13, .80], [.10, .835], [.075, .86], [.13, .87]], tu=r2(D_DT - 2), den=r2(D_DT - .5), trai=.95, co=.018, rong=.02, hat=6)])
lop(D_KR - .2, "dinh-le", [-.05, .03, .10], [.04, .0, .46], mo(.7), suong=.08, nen_toi=.66, den_khoi=[dict(x=.80, y=.40, sau=1.0, muc=1.1, tam=.30, nhay=.35)])
lop(D_NG - .25, "nam-co", [.05, .06, .46], [-.02, .02, .74], mo(.9), suong=.24, nen_toi=.78)
# ---------- hồi 4: tiếng pháo
lop(P1 - .3, "phao-lenh", [-.06, .04, .08], [.02, .02, .46], mo(.9), suong=.10, nen_toi=g((P1 - 1, .58), (NO - .02, .58), (NO + .04, 1.7), (NO + .5, .95), (NO + 1.6, .6)),
    den_khoi=[dict(x=.44, y=.585, sau=.95, nhay=.3, di=g((P1 - 1, .44, .585, .95, 1.0, .17), (NO - .03, .44, .585, .95, 1.3, .19), (NO + .03, .76, .50, 1.0, 1.9, .75), (NO + .55, .76, .48, 1.0, 1.1, .50), (NO + 1.8, .76, .46, 1.0, .25, .35)))],
    lua=[dict(x=.775, y=.545, co=.15, rong=.10, sau=.78, tu=r2(NO), het=r2(NO + .5))], khoi=[dict(x=.80, y=.53, co=.42, rong=.20, sau=.80, tu=r2(NO + .05), het=r2(NO + 6))])
lop(NO + 2.0, "nam-co", [-.04, .04, .34], [.0, .02, .50], suong=.22, nen_toi=.74)
lop(G1 - .3, "vuong-thong", [.06, .05, .08], [-.02, .0, .40], co(1.0, 14), suong=.22)
lop(G_QS - .1, "quan-toi", [-.05, .06, .20], [.04, -.04, .60], mo(.6), suong=.30)
lop(G_TH - .15, "can-gian", [.07, .0, .10], [-.06, .0, .36], mo(.6), suong=.14)
lop(G_KN - .15, "mat-vt", [-.05, .03, .12], [.03, .0, .44], suong=.10)
lop(G_M - .25, "bun-toi", [.0, .12, .06], [.0, .0, .44], muc(1.0), suong=.34)
lop(G_NG - .1, "bun-gan", [-.07, .02, .10], [.05, .0, .46], mo(.5), suong=.18)
lop(G_CO - .45, "nam-co", [.02, .06, .50], [.05, .04, .86], mo(.8), suong=.30, nen_toi=.70)
lop(X_T - .06, "dung-day", [-.02, .04, .02], [.02, .0, .55], giua=[(.35, .0, .02, .36)], suong=.14, vai=1.8, lop=2)
lop(X_C - .05, "voi-toi", [.03, .02, .16], [-.02, .0, .78], giua=[(.30, .01, .01, .52)], suong=.18, vai=1.8)
bon = [[[.98, .56], [.86, .60], [.70, .625]], [[.02, .66], [.14, .64], [.30, .635]], [[.80, .92], [.68, .80], [.56, .70]], [[.40, .43], [.44, .50], [.47, .56]]]
lop(X_B - .05, "ba-duong", [.0, .02, .16], [.0, -.02, .44], suong=.12, nen_toi=TOI - .06, duoc=[*[dict(so=60, duong=d, tu=r2(X_B - .7), den=r2(X_B + .75), trai=.8, co=.030, rong=.022, hat=i + 2) for i, d in enumerate(bon[:3])]])
lop(X_D - .06, "dung-day", [.03, .02, .50], [-.03, .0, 1.02], suong=.10, vai=1.8, lop=2)
# ---------- xướng
lop(T0[0] - .3, "haokiet", [-.05, .06, .06], [.04, .02, .50], dict(kieu="BurnThrough", dai=1.3, burnColor="#B4602C"), suong=.24, vai=1.7)
lop(T0[1], "rong", [.03, .10, .30], [-.02, -.04, .10], muc(1.0), suong=.22)
lop(T0[2], "bo-dang", [.0, -.02, .06], [.03, .06, .62], suong=.30, vai=1.6)
lop(T0[3], "tra-lan", [-.07, .02, .52], [.06, .0, .12], co(1.0, 60), suong=.34)
lop(T0[4], "xuat-quan", [.04, .02, .60], [-.04, .08, .08], mo(.6), suong=.24, vai=1.9)
lop(T0[5], "mat-via", [-.07, .04, .08], [.05, .0, .42], muc(.9), suong=.18)
lop(T0[6], "mat-via-2", [.05, .02, .10], [-.03, .0, .48], mo(.5), suong=.12)
lop(T0[7], "dung-co", [.02, -.06, .54], [.0, .08, .10], co(1.1, 75), suong=.34, vai=1.9)
lop(T0[8], "rang-dong", [-.05, .0, .10], [.05, .02, .54], dict(kieu="WatercolorDissolve", dai=1.2, paper=GIAY), suong=.36, vai=1.8)
lop(T0[9], "ninh-kieu", [.05, .06, .08], [-.02, -.05, .56], muc(1.1), suong=.28, vai=1.6)
lop(T0[10], "tot-dong", [-.03, -.06, .46], [.03, .08, .06], dict(kieu="PaperTear", dai=1.1, paper=GIAY), suong=.30, vai=1.7)
# ---------- bình, chốt, móc
lop(B0 - .1, "ninh-kieu", [-.04, -.12, .74], [.05, -.06, .36], muc(1.1), suong=.18, vai=1.2)
lop(S_M - .2, "tot-dong", [.06, -.10, .66], [-.05, -.02, .30], mo(.8), suong=.26, vai=1.4)
lop(S_VT - .2, "thanh-dong", [.05, .04, .06], [-.02, .0, .48], co(1.0, 12), suong=.26, vai=1.2)
lop(S_HT - .15, "muoi-van", [.03, .08, .08], [.0, .02, .34], mo(.7), suong=.24)
lop(S_HS - .2, "vay-toi", [.0, .04, .30], [.0, .02, .46], mo(1.0), suong=.12)
VAY = (.50, .55); vong = lambda a, b, n=9, rx=.25, ry=.082: [[round(VAY[0] + rx * np.cos(np.radians(v)), 3), round(VAY[1] + .012 - ry * np.sin(np.radians(v)), 3)] for v in np.linspace(a, b, n)]
lop(C1 - .2, "bi-vay", [.0, .10, .10], [.0, .0, .44], muc(1.1), suong=.16, nen_toi=1.0, duoc=[dict(so=120, duong=[[-.04, .81], [.10, .755], [.15, .70], [.17, .66], *vong(200, 372)], tu=r2(C1 - 5), den=r2(C1 + 1), trai=.62, co=.032, rong=.026), dict(so=120, duong=[[1.03, .33], [.94, .38], [.86, .42], [.77, .445], *vong(35, 205)], tu=r2(C1 - 5), den=r2(C1 + 1), trai=.62, co=.029, rong=.026, hat=9)], den_khoi=[dict(x=VAY[0], y=VAY[1] - .02, sau=.6, muc=.7, tam=.12, nhay=.3)])
DC = (M1 - .3) - (C2 - .2); QC = (C_KE - .1 - (C2 - .2)) / DC; ca, cb = np.array([.0, .06, .10]), np.array([.0, .0, .62]); cg = [round(float(v), 3) for v in ca + (cb - ca) * QC]
lop(C2 - .2, "vay-toi", [*ca], cg, muc(1.0), suong=.12)
lop(C_KE - .1, "vay-thanh", cg, [*cb], mo(1.7), suong=.12, vai=1.8)
lop(M1 - .3, "ngua-khong-chu", [-.05, .06, .08], [.04, .0, .52], muc(1.1), suong=.30, vai=1.7)

ds = []
for i, (a, c) in enumerate(C):
    b = C[i + 1][0] if i + 1 < len(C) else KET + .3; p, gi, q = c.pop("_may"); d = round(b - a, 3); c["may"] = [[0, *map(float, p)], *[[round(x[0] * d, 3), *x[1:]] for x in gi], [d, *map(float, q)]]; c["den"] = round(b, 3); ds.append(c)
P_ = dict(thoi_luong=round(KET + .3, 3), fps=FPS, kho_anh="binh-ngo-dai-cao/images", bang_mau="bang-mau.json", canh=ds,
    vfx=dict(bui=g((0, .15), (V1, .3), (X_T, .1), (T0[0], .5), (B0, .3), (KET, .35)),
        mua=g((0, 0), (G_QS - .3, 0), (G_QS + .3, .8), (G_TH, .7), (G_M - .2, .8), (G_M + .3, 1.9), (G_CO - .3, 1.8), (G_CO + .3, .9), (X_T, 1.6), (T0[0] - .7, 1.4), (T0[0] - .1, 0), (T0[2] - .1, 0), (T0[2] + .1, .55), (T0[3] - .3, .5), (T0[3] + .2, 0), (KET, 0)),
        tan_lua=g((0, 0), (NO, 0), (NO + .05, .9), (NO + 1.6, .2), (NO + 2., 0), (T0[0] - .6, 0), (T0[0] - .2, .8), (T0[1] - .2, .6), (T0[1], .25), (T0[3], .5), (T0[4], .2), (T0[9], .35), (T0[10] - .1, .3), (T0[10], .6), (B0, .3), (S_M, .4), (S_VT - .3, .3), (S_VT, 0), (C_KE, 0), (C_KE + 1.5, .35), (M1 - .3, .3), (M1, 0)),
        roi=[dict(kieu="tro", muc=g((0, 0), (T0[3] - .2, 0), (T0[3] + .4, .8), (T0[4] - .1, .7), (T0[4], 0), (T0[9] - .1, 0), (T0[9] + .4, .6), (S_VT - .3, .5), (S_VT, 0), (M1 - .2, 0), (M1 + .5, .5), (KET, .5)), mau="#3A302A", co=.8, gio=.8)],
        set=[[r2(G_M + .05), .75, .30, .40], [r2(G_NG + 1.2), .5, .75, .35], [r2(X_T - .03), 1.0, .62, .45], [r2(X_D + .1), .7, .28, .40], [r2(T0[2] + 1.05), .8, .60, .45], [r2(T0[2] + 1.75), .9, .36, .5]],
        rung=g((E_XO + .05, 1.0), (E_VO, .6), (E_CS, .8), (NO, 1.3), (X_T, 1.0), (X_C, .8), (X_D, 1.0), (T0[2] + 1.05, .5), (C_G, .7)),
        loe=g((NO, 1.0), (X_T, .35)), tong=dict(tuong_phan=1.05), toi_goc=.34, van_giay=.05))
(R / "canh.json").write_text(json.dumps(P_, ensure_ascii=False, indent=1)); print(f"{len(ds)} cảnh, {P_['thoi_luong']} giây"); [print(f"{i + 1:2d} {a:7.2f}-{c['den']:7.2f} {c['den'] - a:5.2f} {c['anh']}") for i, ((a, _), c) in enumerate(zip(C, ds))]

"""Sinh cảnh 3D (three.js, skill graphics-3d) cho cả phim, mốc lấy từ giọng đọc trong tl.py.

  python3 canh3d.py            viết out/3d/canh.json và chuẩn bị ảnh
Rồi: dung.py xay / xem / so (skill graphics-3d) và `ve3d.sh` để vẽ ra out/3d/khung. Chữ do canh.py phủ lên sau.
Chạy với PYTHONPATH có shared/scripts và video-poem-commentary/scripts (xem dung-phim.md)."""
import json, shutil
from pathlib import Path
import cv2, numpy as np
from tl import cue, T0, B0, KET, FPS, Tw

R = Path("out/3d"); (R / "images").mkdir(parents=True, exist_ok=True); shutil.copy("bang-mau.json", R)
KHO = Path("../images")
# ảnh đêm nâng trung độ cho dễ nhìn trên điện thoại (cùng đường cong với bản dựng 1)
LUT = lambda g: np.array([255 * (1 - (1 - x / 255) ** g) for x in range(256)], dtype=np.uint8)
for n, g in {"tui-mat": 1.5, "lan-vang": 1.75, "nem-mat": 1.38, "com-nguoi": 1.25, "thao-thuc": 1.22, "hoi-the": 1.35, "ngua-ben-lua": 1.45}.items():
    if (KHO / f"{n}.jpg").exists():
        cv2.imwrite(str(R / "images" / f"{n}.jpg"), cv2.LUT(cv2.imread(str(KHO / f"{n}.jpg")), LUT(g)), [1, 95])
        if (KHO / f"{n}.sau.png").exists(): shutil.copy(KHO / f"{n}.sau.png", R / "images")

# nuisong là ảnh cũ, xám hơn bộ này: cân sắc theo cùng bảng màu
import subprocess, sys
can = R / "can"; can.mkdir(exist_ok=True); shutil.copy(KHO / "nuisong.jpg", can)
subprocess.run([sys.executable, "../../.claude/skills/graphics-image/scripts/bang_mau.py", "can", str(can), "--theo", "bang-mau.json", "--ra", str(can / "ra")], check=True, stdout=subprocess.DEVNULL)
cv2.imwrite(str(R / "images/nuisong.jpg"), cv2.imread(str(next((can / "ra").glob("nuisong.*")))), [1, 95]); shutil.copy(KHO / "nuisong.sau.png", R / "images")
# cận cảnh túi mật: cắt từ chính ảnh tui-mat, để máy quay không phải lao vào tới mức rách lớp
o = cv2.imread(str(R / "images/tui-mat.jpg"))[300:1300, 280:842]; o = cv2.resize(o, (1152, 2048), interpolation=cv2.INTER_LANCZOS4); cv2.imwrite(str(R / "images/tui-mat-gan.jpg"), cv2.addWeighted(o, 1.45, cv2.GaussianBlur(o, (0, 0), 3), -.45, 0), [1, 95])

# cận cảnh người và ngựa nhìn nhau, cho câu hỏi cuối: cũng cắt từ chính ảnh
o = cv2.imread(str(R / "images/ngua-ben-lua.jpg"))[250:1637, 230:1010]; o = cv2.resize(o, (1152, 2048), interpolation=cv2.INTER_LANCZOS4); cv2.imwrite(str(R / "images/ngua-gan.jpg"), cv2.addWeighted(o, 1.45, cv2.GaussianBlur(o, (0, 0), 3), -.45, 0), [1, 95])

H_Q = cue("Nhưng người nếm mật"); B_C = cue("Thua vua Ngô"); B_S = cue("Sử ký chép"); B_N = cue("Mỗi bữa ăn"); B_Q = cue("Ngươi đã quên", B_N)
B_V = cue("Vua tự cày ruộng"); B_W = cue("vợ tự dệt vải"); B_Y = cue("Hai mươi mốt năm"); B_NT = cue("Nguyễn Trãi mượn", B_Y); B_L = cue("để kể những năm", B_NT); B_T = cue("tìm đường cứu nước", B_L)
CH = cue("Nước Việt ấy"); CH_L = cue("Nhưng để ý mà xem", CH); CH_V = cue("Vua Việt nếm mật", CH_L); CH_N = cue("để diệt nước Ngô", CH_V); CH_NGO = CH_N + .94
CH_B = cue("Còn bài cáo này", CH_N); CH_T = cue("Bình Ngô đại cáo", CH_B); M = cue("Vua Việt nếm mật", CH_T); M_L = cue("Còn Lê Lợi", M); M_Q = cue("Ông đã làm gì", M_L)
W = lambda i: Tw[i][1]

C = []   # (giây bắt đầu, cảnh)
def lop(a, anh, may0, may1, vao=None, **k):
    C.append((a, dict(kieu="lop", anh=anh, lop=k.pop("lop", 3), _may=(may0, may1), **({"vao": vao} if vao else {}), **k)))
muc = lambda d=.9: dict(kieu="InkBleed", dai=d)
mo = lambda d=.5: dict(kieu="mo", dai=d)
co = lambda d=1.0, g=12: dict(kieu="BrushWipe", dai=d, angle=g)

# --- hook
lop(0, "tui-mat", [0, .10, .30], [0, .0, .72], suong=.12, den_sang=[[.47, .37, .16, .5]])
lop(H_Q - .12, "nem-mat", [-.08, .10, .95], [.02, .12, .62], suong=.08, den_sang=[[.90, .56, .26, .35]])
# --- xướng: mỗi câu một nơi
lop(T0[0] - .35, "dung-co", [.05, -.08, .62], [-.03, .10, .26], co(1.0, 80), suong=.38, vai=1.6)
lop(T0[1], "loi-rung", [0, .02, .30], [.03, -.02, .86], mo(.6), suong=.30)
lop(T0[2], "duoi-troi", [-.06, .10, .36], [.05, -.02, .60], mo(.5), suong=.12, khoi=[dict(x=.775, y=.735, co=.30, sau=.35, rong=.6, dam=.5), dict(x=.20, y=.66, co=.24, sau=.3, rong=.6, dam=.45)], lua=[dict(x=.775, y=.765, co=.035, sau=.4), dict(x=.17, y=.69, co=.026, sau=.35)])
lop(T0[3], "hoi-the", [0, .07, .34], [0, -.02, .80], muc(1.0), suong=.12, lua=[dict(x=.497, y=.640, co=.070, sau=.55, rong=1.0)], den_sang=[[.50, .62, .26, .32]])
lop(T0[4], "ruong-nut", [-.11, .0, .46], [.12, .02, .52], muc(1.0), suong=.28, net=[[0, .08], [1.0, .08], [1.9, .75]], mo=2.6)
lop(T0[5], "tui-mat", [.10, .06, .40], [-.03, .02, .98], mo(.7), suong=.16, den_sang=[[.47, .37, .16, .6]])
lop(T0[6], "com-nguoi", [-.11, .03, .46], [.12, .04, .78], muc(.9), suong=.06, den_sang=[[.88, .53, .30, .5]])
lop(T0[7], "cong-do", [.05, .10, .22], [0, .10, 1.06], muc(1.1), suong=.32)
lop(T0[8], "thao-thuc", [.07, .14, .34], [-.05, -.03, .60], mo(.8), suong=.20)
lop(T0[9], "rang-dong", [-.10, -.05, .66], [.05, .06, .30], co(1.1, 100), suong=.30, vai=1.8)
# --- bình
lop(B0, "cau-tien", [.10, .0, .30], [-.08, .02, .56], muc(1.0), suong=.28)
lop(B_C - .12, "coi-ke", [-.09, .05, .30], [.08, -.02, .62], mo(.5), suong=.34)
lop(B_S - .15, "nem-mat", [.10, .02, .30], [-.05, .04, .52], muc(.9), suong=.08, den_sang=[[.90, .56, .26, .4]])
lop(B_N - .12, "nem-mat", [-.02, .12, .62], [.03, .10, .92], mo(.6), suong=.06, den_sang=[[.90, .56, .26, .4]])
lop(B_Q - .12, "tui-mat-gan", [.02, .04, .20], [-.02, -.02, .74], mo(.6), suong=.14, den_sang=[[.46, .52, .24, .5]])
lop(B_V - .1, "vua-cay-ruong", [-.10, .0, .32], [.04, .0, .52], muc(.8), suong=.26)
lop(B_W - .08, "vuong-hau-det-vai", [.07, .0, .34], [-.05, .0, .48], mo(.4), suong=.16)
lop(B_Y - .12, "cau-tien", [-.06, .14, .86], [.05, .02, .40], muc(.9), suong=.34)
lop(B_NT - .12, "trai", [-.08, .0, .30], [.07, -.02, .58], mo(.7), suong=.10, den_sang=[[.88, .63, .22, .9]])
lop(B_L - .1, "lan-vang", [.0, .10, .28], [.0, -.03, .82], mo(.6), suong=.24, den_sang=[[.35, .62, .22, .9]])
lop(B_T - .12, "haokiet", [.10, -.06, .50], [-.06, .05, .30], co(1.0, 20), suong=.30, vai=1.5)
# --- chốt
lop(CH - .16, "nuisong", [0, .18, 1.10], [.04, -.04, .18], muc(1.0), suong=.36)
lop(CH_L - .12, "ngo-mat-nuoc", [-.04, .10, .70], [.07, -.03, .30], muc(.9), suong=.30, vai=1.4)
C.append((CH_B - .12, dict(kieu="khac", anh="bia", vao=dict(kieu="PaperTear", dai=1.0), _may=((1.42, .512, .40), (1.10, .512, .44)), toi=.12,
    chu=[dict(c="Bình", x=.512, y=.205, co=182, luc=round(CH_T, 2), dai=.65), dict(c="Ngô", x=.512, y=.315, co=216, luc=round(CH_T + .94, 2), dai=.55),
         dict(c="đại cáo", x=.512, y=.42, co=118, luc=round(CH_T + 1.36, 2), dai=.7)])))
# --- móc: từ vua Việt sang Lê Lợi và con ngựa của tập 7
lop(M - .09, "nem-mat", [.06, .06, .40], [-.03, .10, .62], mo(.7), suong=.08, den_sang=[[.90, .56, .26, .4]])
LUA = dict(x=.53, y=.755, co=.050, sau=.62)
lop(M_L - .12, "ngua-ben-lua", [-.06, .06, .10], [.04, .02, .46], muc(1.0), suong=.14, den_sang=[[.53, .72, .34, .6]], lua=[LUA])
lop(M_Q - .12, "ngua-gan", [-.02, .04, .16], [.04, .0, .46], mo(.5), lop=2, suong=.10, den_sang=[[.49, .90, .34, .5]], lua=[dict(x=.487, y=.934, co=.060, sau=.62)])

ds = []
for i, (a, c) in enumerate(C):
    b = C[i + 1][0] if i + 1 < len(C) else KET + .3
    p, q = c.pop("_may"); d = round(b - a, 3)
    if c["kieu"] == "khac": c["may"] = [[0, *p], [round(d * .55, 2), q[0] + .02, *q[1:]], [d, *q]]
    else:
        c["may"] = [[0, *p], [d, *q]]
    c["den"] = round(b, 3); ds.append(c)

g = lambda *x: [[round(t, 2), v] for t, v in x]
SET = round(W(17), 2)                                   # "trời"
P = dict(thoi_luong=round(KET + .3, 3), fps=FPS, kho_anh="binh-ngo-dai-cao/images", bang_mau="bang-mau.json", canh=ds,
 hat=[dict(tu=round(CH_NGO - .75, 2), den=round(CH_B + .1, 2), hinh=[dict(chu="Ngô", co=290, x=525, y=690)], moc=[], doi=.8, vo=round(CH_NGO + .32, 2), nen=.5)],
 vfx=dict(bui=g((0, .5), (T0[0], .5), (T0[0] + .5, .15), (T0[5], .15), (T0[5] + .5, .7), (T0[7], .4), (T0[8], .5), (B0, .15), (B_S, .5), (B_V, .15), (B_NT, .5), (CH, .15), (CH_B, .5), (M, .456), (KET, .4)),
  tan_lua=g((0, 0), (T0[3] - .2, 0), (T0[3] + .5, .8), (T0[4] - .5, .8), (T0[4], 0), (CH_NGO - .2, 0), (CH_NGO + .3, .9), (CH_B - .2, .5), (CH_B + .2, 0), (M_L - .3, 0), (M_L + .6, .35), (KET, .35)),
  mua=g((0, 0), (SET - .35, 0), (SET + .3, .55), (T0[3] - .3, .55), (T0[3] + .1, 0)),
  set=[[SET, .95, .60, .52], [round(SET + 1.0, 2), .55, .30, .40]],
  roi=[dict(kieu="la", muc=g((0, 0), (T0[1] - .2, 0), (T0[1] + .4, .5), (T0[2] - .2, .5), (T0[2], 0), (T0[7] - .1, 0), (T0[7] + .6, .7), (T0[8] - .5, .7), (T0[8], 0), (KET, 0)), mau="#5D4A3B", co=.8),
       dict(kieu="tro", muc=g((0, 0), (T0[4] - .2, 0), (T0[4] + .5, .7), (T0[5] - .6, .7), (T0[5], 0), (KET, 0)), co=.8)],
  rung=[[SET, 1.0], [round(CH_NGO + .32, 2), 1.2], [round(CH_T + .94, 2), .9]], loe=[[round(CH_NGO + .32, 2), .25]],
  tong=dict(tuong_phan=1.04), toi_goc=.35, van_giay=.05))
(R / "canh.json").write_text(json.dumps(P, ensure_ascii=False, indent=1))
print(f"{len(ds)} cảnh, {P['thoi_luong']} giây"); [print(f"{i + 1:2d} {a:7.2f}-{c['den']:7.2f} {c['anh']}") for i, ((a, _), c) in enumerate(zip(C, ds))]

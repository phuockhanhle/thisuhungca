"""Hình của tập. Mỗi cảnh là một hàm nhận giây phim t, trả về khung 1080x1920.
Đây là mẫu chạy được ngay với ảnh trong kho ../anh; thay ảnh, chữ và thời gian cho tập của mình."""
from may import *

THO = ST[0][2] - .25; BINH = SB2[0][2] - .3

# ---------- hook: một chữ to ngay khung đầu tiên, máy quay đã chuyển động
def hook(t):
    o, d = cam('bonvua', t, 1.05 + .02 * t, (.5, .3), .05 * t, flut=5)
    o = fog(o, d, t, .5, v=40); o = band(o, 900, 300, .7); o = dust(o, t, 70, sp=60)
    text(o, 'chữ lạ', CX, 800, SC, 190, DO, **D)
    return cap(shift(o, shake(t, .5, 14)))

# ---------- thơ: (từ, tới) là chỉ số chữ trong Tw; một cảnh một hoặc hai dòng
CAU = [('nuisong', [(0, 5), (5, 7)], 330, MUC), ('haokiet', [(7, 10), (10, 14)], 975, KEM), ('bac', [(14, 20), (20, 23)], 975, KEM), ('bia', [(23, 27), (27, 30)], 480, KEM)]
def tho(k):
    anh, dong, y, mau = CAU[k]; t0 = Tw[dong[0][0]][1] - .2; t1 = Tw[CAU[k + 1][1][0][0]][1] + .1 if k + 1 < len(CAU) else BINH + .1
    def c(t):
        u = t - t0; o, d = cam(anh, t, 1.05 + .025 * u, (.5, .5), .05 * u, (10 * u, 0), flut=5); o = fog(o, d, t, .55, v=60)
        toi = mau == KEM; o = band(o, y + 110, 210, .68 if toi else .3, *([] if toi else [(236, 220, 190)]))
        lines(o, t, [tw(*x) for x in dong], y, 112, mau, t0 + .05, t1, **(D if toi else L)); return o
    return t0, c
TH = [tho(k) for k in range(len(CAU))]

# ---------- bình: nền đá, chữ chốt đập xuống đúng lúc đọc
def binh(t):
    o = nen_da(t, t - BINH, 1.4, .55); hien(o, 'lời giải', 420, 170, DO, t, BINH + .8, 1.3)
    return cap(shift(o, shake(t, BINH + .82, 16)))

SH_ = [(0, hook), *TH, (BINH, binh), (KET, lambda t: chu_ky(t, KET)), (DUR, None)]
LOANG = {TH[0][0]: .3, BINH: .25, KET: .32}        # giây loang mực ở chỗ chuyển cảnh; không ghi thì cắt thẳng
PHU = [(0, THO), (BINH, KET - .1)]                 # lúc nào có phụ đề
LOGO_HET = KET
# phu_de("Dòng một,|dòng hai.|...")               # bật lên khi lời đã chốt, để ngắt phụ đề theo ý

if __name__ == "__main__": chay(globals())

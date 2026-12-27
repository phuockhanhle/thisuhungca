"""Hình của tập. Mỗi cảnh là một hàm nhận giây phim t, trả về khung 1080x1920.
Mẫu này chạy ngay với mọi bài: ảnh nào chưa có thì vẽ thử trên giấy trống. Thay ảnh, chữ và thời gian cho tập của mình."""
from may import *

MO = ST[0][2] - .25; BINH = SB2[0][2] - .3           # giây bắt đầu phần thơ và phần bình

# ---------- hook: một chữ to ngay khung đầu tiên, máy quay đã chuyển động
def hook(t):
    o, d = cam('hook', t, 1.05 + .02 * t, (.5, .3), .05 * t, flut=5)
    o = fog(o, d, t, .5, v=40); o = band(o, 900, 300, .7); o = dust(o, t, 70, sp=60)
    text(o, 'chữ lạ', CX, 800, SC, 190, DO, **D)
    return cap(shift(o, shake(t, .5, 14)))

# ---------- thơ: mỗi dòng của THO trong tl.py một cảnh. (ảnh, y của chữ, màu chữ); thiếu thì dùng lại từ đầu
ANH = [('tho1', 330, MUC), ('tho2', 975, KEM)]
NHAN = {}                                          # cụm tô đỏ ở mỗi dòng, vd {0: 'dân đen', 2: 'cá mập'}
def tho(k):
    anh, y, mau = ANH[k % len(ANH)]; dong = DONG[k]; t0 = Tw[dong[0][0]][1] - .2; t1 = Tw[DONG[k + 1][0][0]][1] + .1 if k + 1 < len(DONG) else BINH + .1
    def c(t):
        u = t - t0; o, d = cam(anh, t, 1.05 + .025 * u, (.5, .5), .05 * u, (10 * u, 0), flut=5); o = fog(o, d, t, .55, v=60)
        toi = mau == KEM; o = band(o, y + 110, 210, .68 if toi else .3, *([] if toi else [(236, 220, 190)]))
        if k == 0: head(o, t, t0 + .1, t1)
        rows = [tw(*x) for x in dong]; rows = to_mau(rows, NHAN[k], DO if toi else SON) if k in NHAN else rows
        lines(o, t, rows, y, 112, mau, t0 + .05, t1, dim=.38, **(D if toi else L)); return o
    return t0, c
TH = [tho(k) for k in range(len(DONG))]

# ---------- bình: nền đá, chữ chốt đập xuống đúng lúc đọc
def binh(t):
    o = nen_da(t, t - BINH, 1.4, .55); hien(o, 'lời giải', 420, 170, DO, t, BINH + .8, 1.3)
    return cap(shift(o, shake(t, BINH + .82, 16)))

SH_ = [(0, hook), *TH, (BINH, binh), (KET, lambda t: chu_ky(t, KET)), (DUR, None)]
LOANG = {TH[0][0]: .3, BINH: .25, KET: .32}        # giây loang mực ở chỗ chuyển cảnh; không ghi thì cắt thẳng
PHU = [(0, MO), (BINH, KET - .1)]                  # lúc nào có phụ đề
LOGO_HET = KET
# phu_de("Dòng một,|dòng hai.|...")               # bật lên khi lời đã chốt, để ngắt phụ đề theo ý

if __name__ == "__main__": chay(globals())

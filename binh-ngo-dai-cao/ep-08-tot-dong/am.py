"""Trộn tiếng tập 8. Nhạc trận và tiếng động làm bằng ElevenLabs (mã ở dung-phim.md); trống, đàn, gió của kênh."""
from tieng import *

v = giong(seg("audio/tho.wav", ST, 1.8), seg("audio/binh.wav", SB, 5.2))
A = lambda n: Path("audio") / f"{n}.mp3"
_td = {}


def td(n, giay, g, a=0., b=None, lech=0., fi=.01, fo=.3):
    """đặt một tiếng động từ file; a, b: đoạn lấy của file"""
    if n not in _td: _td[n] = load(A(n), 2)
    x = _td[n][int(a * SR):None if b is None else int(b * SR)].copy(); k = int(fi * SR); x[:k] *= np.linspace(0, 1, k)[:, None]; k = int(fo * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]; put(fx, x, giay, g, lech)


def nen_mua(ds):
    """mưa: file 22 giây nối vòng, âm lượng theo mốc"""
    x = load(A("mua"), 2); x = x[int(.3 * SR):int(21.3 * SR)]; k = SR; x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]; y = np.zeros((N, 2)); i = int((ds[0][0]) * SR)
    while i < min(N, int(ds[-1][0] * SR)): m = min(len(x), N - i); y[i:i + m] += x[:m]; i += len(x) - k
    fx[:] += y * np.interp(t, [d[0] for d in ds], [d[1] for d in ds])[:, None]


def chan(a, b, g, tang=True):
    """bước chân cả đạo quân"""
    n = int((b - a) * 2.6)
    for i in range(n):
        for _ in range(3): put(fx, drum(rng.uniform(60, 95), .18, .9), a + i / 2.6 + rng.uniform(-.05, .05), g * ((.3 + .7 * i / n) if tang else 1), rng.uniform(-.7, .7))


def tim(ds, g):
    for a in ds: put(fx, drum(40, .35, .1), a, g); put(fx, drum(38, .35, .1), a + .28, g * .7)


# ---------- nhạc
KE, THANG = A("nhac-ke"), A("nhac-thang")
mus(0, 24, V1 - .35, .34, .05, 1.2, KE)                                       # hồi một
mus(24.0, 47.5, E1 - .1, .36, .05, 1.6, KE)                                   # hồi hai
mus(6, 24.0, D1 - .2, .30, .3, 2.2, KE)                                       # hồi ba, dứt trước tiếng pháo
mus(24, 43.5, G1 - .2, .34, .8, 1.2, KE)                                      # hồi bốn, dứt ở "cỏ động"
# phục binh tràn ra → hết phần xướng: một bài khải hoàn La trưởng, vào đúng lúc cắt cảnh, cú kết (giây 46,7 của file) rơi vào chữ "năm" cuối
mus(.5, 51.0, X_T, .40, .02, 2.0, THANG)
mus(19.9, 28.9, B0 - .2, .26, .6, 1.8); mus(28.92, 38.9, S_VT - .2, .28, .6, 2.0)
mus(38, 42.8, C1 - .2, .32, .6, 1.4); mus(44.0, 51.0, C_G + .7 - 2.7, .36, 1.2, 2.0, THANG); mus(0, 8.0, M_M - .2, .26, .5, 2.0)
# nền trầm của kênh là nốt Rê: tắt hẳn khi có nhạc La trưởng, không thì chỏi và nghe u ám
drone([0, H2, V1, E1, D1, P1, NO - .05, NO + .05, NO + 2.2, G1, G_CO, X_T - .4, X_T, TA + 1.0, TA + 2.0, S_HS, C1, C2 - .6, C2, C_G + 3.0, M1, M_M, KET, DUR], [.65, .75, .45, .40, .50, .60, .75, .05, .10, .45, .55, .45, 0, 0, .45, .40, .50, .40, .0, .0, .60, .75, .65, 0])
# ---------- tiếng động
tim([.9, 2.1, 3.3, 4.5], .16); tim([P1 + .5, P1 + 1.6, P1 + 2.6], .22); tim([NO + 2.6, NO + 3.8, NO + 5.0], .14); tim([G_CO + 1.4, G_CO + 2.4], .2)
chan(V1, V_LT, .10, False); chan(D1, D_DT, .08, False); chan(G_QS - .4, G_TH + .5, .13)
td("voi", E_XO - .35, .70, .35, 2.6); td("quan-reo", E_XO + .1, .55, 0, 3.0, fo=1.0); td("voi", E_DU, .28, .6, 2.4, .5)
put(fx, keng(1300), E_CS, .20); put(fx, keng(900), E_CS + .06, .16)
td("phao", NO, 1.25, 0, 6, fo=2.); put(fx, drum(34, 2.6, .8), NO, 1.1); put(fx, drum(52, 1.0, .9), NO, .7)      # tiếng pháo
nen_mua([(G_QS - .6, 0), (G_QS + .6, 1.6), (G_TH, 1.6), (G_M, 3.2), (G_CO - .3, 3.0), (G_CO + .4, 1.5), (X_T, 1.4), (T0[0] - .6, 1.0), (T0[0] + .6, 0)])
for a, s in ((G_M + .05, .5), (G_NG + 1.2, .35), (X_T - .03, .55), (T0[2] + 1.05, .55), (T0[2] + 1.75, .65)): put(fx, drum(36, 2.4, 1.), a, s); put(fx, whoosh(1.6, 80, 900), a + .02, s * .8)      # sấm
td("quan-reo", X_T + .02, .50, 0, 7, fo=2.6); td("voi", X_C - .3, .22, .35, 2.6, .3)      # một tiếng reo, một lần: chồng nhiều lần cùng một file nghe như bị lặp
# ---------- đàn, trống, gió
dan([(H2, 'D'), (H2 + .4, 'A'), (V_LT, 'D'), (E_CS + .5, 'F'), (D_NG, 'A'), (D_NG + .5, 'D'), (S_TT, 'D'), (S_HS, 'A'), (C1, 'D'), (C2, 'F'), (C_G + .1, 'D'), (C_G + .3, 'A'), (C_G + .5, 'd'), (M1, 'D'), (KET + .1, 'D'), (KET + .36, 'A'), (KET + .58, 'd')], g=.26)
trong([(0, 48, .45), (H2, 46, .40), (V1 - .1, 44, .55), (V_10, 42, .60), (V_3, 48, .34), (V_3 + .4, 48, .34), (V_3 + .8, 47, .38), (E1, 48, .36), (E_XO, 41, .85), (E_VO, 40, .85), (E2, 47, .36), (E_CS, 42, .70), (D1, 47, .34), (D_PH, 45, .45), (D_KR, 46, .40), (G1, 46, .40), (G_KN, 44, .50), (X_T, 38, 1.0), (X_D, 40, .7),
    (S_M, 46, .36), (S_VT, 46, .34), (C1, 46, .34), (C_G + .7, 38, .80), (M_M, 42, .58), (KET + .12, 44, .60)])
gio([(V1 - .6, .9, .14), (V_3 - .5, .8, .10), (E1 - .5, .7, .10), (E_XO - .45, .5, .16), (E2 - .6, .9, .12), (E_LUI - .5, .8, .09), (D_DT - .5, .8, .09), (G1 - .7, .8, .10), (G_CO - .2, 3.0, .16), (T0[0] - 1.0, 1.1, .18), (T0[7] - .5, .9, .12), (T0[9] - .5, 1.2, .12), (T0[10] - .5, 1.0, .12), (B0 - .6, .9, .10), (S_VT - .6, .9, .10), (C1 - .6, .9, .09), (C_KE - .4, 1.4, .12), (M1 - .7, 1.0, .10), (KET - .2, .7, .06)])
if __name__ == "__main__":
    # hạ tiếng động ở câu kể ngay sau tiếng pháo và trong tiếng quân reo để lời luôn rõ
    xuat(v, dict(hook=(0, H2 + 3), ke=(V1, P1), tran=(G1, X_T - .2), hich=(X_T, X_TR + 1.0), tho=(T0[0], TA), binh=(B0, C1), chot=(C1, KET - .2)), ha=([0, X_T - .1, X_T, 100.2, 100.4, TA, B0, KET, DUR], [.52, .52, .80, .80, .56, .56, .55, .55, .50]), nen=1.4, dong=.60, dong_ha=.62)

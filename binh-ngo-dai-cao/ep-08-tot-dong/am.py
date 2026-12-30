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


def dem(a, b, g):
    n = int((b - a) * SR); u = np.arange(n) / SR
    for f, k, p in ((4300, 17, -.6), (4750, 13, .5), (3900, 21, .1)): put(bed, np.sin(2 * np.pi * f * u) * (np.sin(2 * np.pi * k * u) > .2) * (np.sin(2 * np.pi * .43 * u + p * 3) > 0) * np.sin(np.pi * np.linspace(0, 1, n)) ** .5, a, g, p)


def chan(a, b, g, tang=True):
    """bước chân cả đạo quân"""
    n = int((b - a) * 2.6)
    for i in range(n):
        for _ in range(3): put(fx, drum(rng.uniform(60, 95), .18, .9), a + i / 2.6 + rng.uniform(-.05, .05), g * ((.3 + .7 * i / n) if tang else 1), rng.uniform(-.7, .7))


def tim(ds, g):
    for a in ds: put(fx, drum(40, .35, .1), a, g); put(fx, drum(38, .35, .1), a + .28, g * .7)


# ---------- nhạc
KE, XU = A("nhac-ke"), A("nhac-xuong")
mus(0, 24, V1 - .35, .34, .05, 1.2, KE)                                       # hồi một
mus(24.0, 47.5, E1 - .1, .36, .05, 1.6, KE)                                   # hồi hai
mus(6, 24.0, D1 - .2, .30, .3, 2.2, KE)                                       # hồi ba, dứt trước tiếng pháo
mus(24, 43.5, G1 - .2, .34, .8, 1.2, KE)                                      # hồi bốn, dứt ở "cỏ động"
mus(.45, 45.2, T0[0] - .5, .44, .02, 2.6, XU)                                 # xướng
mus(0, 8.0, X_T, .30, .02, 1.5)
mus(19.9, 28.9, B0 - .2, .26, .6, 1.8); mus(28.92, 38.9, S_VT - .2, .28, .6, 2.0)
mus(38, 46, C1 - .2, .32, .6, 1.4); mus(41.0, 52.5, C_KE - .3, .30, .5, 3.0, XU); mus(0, 8.0, M_M - .2, .26, .5, 2.0)
drone([0, H2, V1, E1, D1, P1, NO - .05, NO + .05, NO + 2.2, G1, G_CO, G_CO + .5, X_T - .1, X_T, T0[0], TA, B0, S_HS, C2, C_G, M1, M_M, KET, DUR], [.65, .75, .45, .40, .50, .60, .75, .05, .10, .45, .55, .30, .55, .9, .35, .45, .45, .40, .70, .95, .60, .75, .65, 0])
# ---------- tiếng động
dem(0, V1 - .4, .012); dem(D1, P1 + 3, .010); dem(NO + 2.4, G1 - .3, .008)
tim([.9, 2.1, 3.3, 4.5], .16); tim([P1 + .5, P1 + 1.6, P1 + 2.6], .22); tim([NO + 2.6, NO + 3.8, NO + 5.0], .14); tim([G_CO + 1.4, G_CO + 2.4], .2)
chan(V1, V_LT, .10, False); chan(D1, D_DT, .08, False); chan(G_QS - .4, G_TH + .5, .13)
td("voi", E_XO - .35, .70, .35, 2.6); td("quan-reo", E_XO + .1, .55, 0, 3.0, fo=1.0); td("voi", E_DU, .28, .6, 2.4, .5)
put(fx, keng(1300), E_CS, .20); put(fx, keng(900), E_CS + .06, .16)
td("phao", NO, 1.25, 0, 6, fo=2.); put(fx, drum(34, 2.6, .8), NO, 1.1); put(fx, drum(52, 1.0, .9), NO, .7)      # tiếng pháo
nen_mua([(G_QS - .6, 0), (G_QS + .6, 1.6), (G_TH, 1.6), (G_M, 3.2), (G_CO - .3, 3.0), (G_CO + .4, 1.5), (X_T, 3.2), (T0[0] - .6, 2.4), (T0[0] + .6, 0)])
for a, s in ((G_M + .05, .5), (G_NG + 1.2, .35), (X_T - .03, .8), (X_D + .1, .6), (T0[2] + 1.05, .55), (T0[2] + 1.75, .65)): put(fx, drum(36, 2.4, 1.), a, s); put(fx, whoosh(1.6, 80, 900), a + .02, s * .8)      # sấm
td("quan-reo", X_T + .02, .72, 0, 7, fo=1.5); td("quan-reo", X_C + .5, .55, .1, 5, -.5, fo=1.5); td("quan-reo-xa", X_B - .3, 1.8, .2, 7, .5, fo=2.); td("voi", X_C - .4, .85, .35, 2.6, .3); td("quan-reo", X_D + .3, .6, .1, 5, .4, fo=2.4)
td("quan-reo-xa", T0[0] + .6, .9, .2, 7, fo=3.); td("quan-reo-xa", T0[4] - .2, 1.2, .2, 7, fo=3.)
# ---------- đàn, trống, gió
dan([(H2, 'D'), (H2 + .4, 'A'), (V_LT, 'D'), (E_CS + .5, 'F'), (D_NG, 'A'), (D_NG + .5, 'D'), (S_TT, 'D'), (S_HS, 'A'), (C1, 'D'), (C2, 'F'), (C_G + .1, 'D'), (C_G + .3, 'A'), (C_G + .5, 'd'), (M1, 'D'), (KET + .1, 'D'), (KET + .36, 'A'), (KET + .58, 'd')], g=.26); vuot(T0[1] - .3); vuot(T0[8] - .3)
trong([(0, 48, .55), (H2, 46, .40), (V1 - .1, 44, .55), (V_10, 42, .60), (V_3, 48, .34), (V_3 + .4, 48, .34), (V_3 + .8, 47, .38), (E1, 48, .36), (E_XO, 41, .85), (E_VO, 40, .85), (E2, 47, .36), (E_CS, 42, .70), (D1, 47, .34), (D_PH, 45, .45), (D_KR, 46, .40), (G1, 46, .40), (G_KN, 44, .50), (X_T, 38, 1.0), (X_C, 40, .95), (X_B, 43, .80), (X_D, 38, 1.05), (X_D + .55, 44, .7), (X_D + .85, 42, .8),
    *[(a, 44, .50) for a in T0], (S_M, 46, .36), (S_VT, 46, .34), (C1, 46, .34), (C_KE, 44, .46), (C_G, 38, .90), (M_M, 42, .58), (KET + .12, 44, .60)])
gio([(V1 - .6, .9, .14), (V_3 - .5, .8, .10), (E1 - .5, .7, .10), (E_XO - .45, .5, .16), (E2 - .6, .9, .12), (E_LUI - .5, .8, .09), (D_DT - .5, .8, .09), (G1 - .7, .8, .10), (G_CO - .2, 3.0, .16), (T0[0] - 1.0, 1.1, .18), (T0[7] - .5, .9, .12), (T0[9] - .5, 1.2, .12), (T0[10] - .5, 1.0, .12), (B0 - .6, .9, .10), (S_VT - .6, .9, .10), (C1 - .6, .9, .09), (C_KE - .4, 1.4, .12), (M1 - .7, 1.0, .10), (KET - .2, .7, .06)])
put(bed, gong(5.), T0[0] - .35, .30); put(bed, gong(5.), T0[9] - .1, .22); put(bed, gong(5.), C_G, .26)
if __name__ == "__main__":
    # hạ tiếng động ở câu kể ngay sau tiếng pháo và trong tiếng quân reo để lời luôn rõ
    xuat(v, dict(hook=(0, H2 + 3), ke=(V1, P1), tran=(G1, X_T - .2), hich=(X_T, X_D + 1.2), tho=(T0[0], TA), binh=(B0, C1), chot=(C1, KET - .2)), ha=([0, T0[0] - .3, T0[0], TA, B0, KET, DUR], [.52, .52, .46, .48, .55, .55, .50]), nen=1.4, dong=.60, dong_ha=.50)

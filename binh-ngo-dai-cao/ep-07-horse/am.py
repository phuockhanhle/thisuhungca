"""Trộn tiếng tập 7: nhạc của kênh và tiếng động đặt theo lời. Giọng người dùng giữ nguyên."""
from tieng import *
from tl import cue, T0, B0

H2 = cue("Con ngựa ông"); MO = ST[0][2]; TA = sau(ST); BI = B0
KEP = cue("đánh kẹp"); VAY = cue("Bị vây bốn mặt"); CHET = cue("đất chết"); MAT = cue("ông rơi nước mắt", cuoi=True); LUI = cue("Họ đánh lui"); AN = cue("Hơn hai tháng", LUI); VOI = cue("bốn con voi")
NGUA = cue("Rồi tới con ngựa"); MINH = cue("con ngựa của mình", NGUA, True); CHIA = cue("Chia cho quân sĩ"); TRON = cue("Vẫn có người"); HOA = cue("Rồi ông giả"); CH = cue("Những ngày đói"); CH7 = cue("Khi Linh Sơn", CH); MOC = cue("Bốn năm sau"); HOI = cue("Để làm gì")
v = giong(seg("audio/tho.wav", ST, 1.6), seg("audio/binh.wav", SB[:1], 7.) + seg("audio/binh.wav", SB[1:], 5.2))


def lua(a, b, g):
    """lửa trại: nền ấm và tiếng nổ tí tách"""
    n = int((b - a) * SR); x = sosfilt(butter(2, [120, 900], "band", fs=SR, output="sos"), rng.standard_normal(n)) * np.sin(np.pi * np.linspace(0, 1, n)) ** .5; put(bed, x, a, g)
    for _ in range(int((b - a) * 7)): put(bed, chip() * rng.uniform(.2, 1.), a + rng.uniform(.1, b - a - .2), g * 2.2, rng.uniform(-.5, .5))


def dem(a, b, g):
    """côn trùng đêm: vài giọng rung cao, thưa"""
    n = int((b - a) * SR); u = np.arange(n) / SR
    for f, k, p in ((4300, 17, -.6), (4750, 13, .5), (3900, 21, .1)): put(bed, np.sin(2 * np.pi * f * u) * (np.sin(2 * np.pi * k * u) > .2) * (np.sin(2 * np.pi * .43 * u + p * 3) > 0) * np.sin(np.pi * np.linspace(0, 1, n)) ** .5, a, g, p)


def ngua(giay, g):
    """ngựa thở phì: hai luồng hơi rung"""
    n = int(.75 * SR); u = np.arange(n) / SR; x = sosfilt(butter(2, [180, 2400], "band", fs=SR, output="sos"), rng.standard_normal(n)); put(fx, x * (.55 + .45 * np.sin(2 * np.pi * 24 * u)) * np.exp(-((u - .22) / .17) ** 2), giay, g)


def chan(a, b, g):
    """nhiều bước chân và giáp, từ hai bên tiến lại"""
    for i in range(int((b - a) * 5)): put(fx, drum(rng.uniform(70, 95), .16, .8), a + i / 5 + rng.uniform(-.03, .03), g * (.25 + .75 * i / ((b - a) * 5)), .75 * (-1) ** i)


def giot(giay, g):
    n = int(.9 * SR); u = np.arange(n) / SR; f = 620 + 900 * np.exp(-u * 30); put(fx, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-u * 9), giay, g); put(fx, np.sin(2 * np.pi * 1240 * u) * np.exp(-u * 14), giay + .11, g * .35)


mus(19.9, 28.9, .0, .22, .6, 1.8)
mus(0, 8.0, MO - .5, .30, .5, 1.6)
mus(28.92, 38.9, T0[2] - .4, .36, .6, 1.6)
mus(38, 46, T0[4] - .4, .34, .8, 2.0)
mus(0, 8.0, VAY - .3, .26, .4, 1.8)
mus(19.9, 28.95, MAT + .7, .24, .9, 2.0)
mus(19.9, 28.9, CH - .2, .26, .8, 2.2)
mus(0, 8.0, MOC - .2, .22, .4, 1.6)
# nền trầm; tắt gần hết trong giây lặng sau "con ngựa của mình"
drone([0, H2, MO, TA, BI, VAY, CHET, MAT, MAT + 1.2, AN, NGUA, MINH + .15, MINH + .5, CHIA - .2, CHIA + 1, CH, CH7, MOC, HOI, KET, DUR], [.55, .40, .60, .60, .55, .85, .95, .35, .50, .55, .45, .30, .04, .05, .35, .40, .55, .70, .85, .70, 0])
lua(0, H2 + .8, .085); lua(NGUA - .1, MINH + .25, .06); lua(CHIA - .4, TRON, .05); lua(CH - .2, MOC, .045)
dem(0, MO - .2, .010); dem(TRON - .2, HOA, .012); dem(MOC - .1, KET, .013)
ngua(H2 + 1.25, .16); ngua(NGUA + .35, .10)
put(fx, lap_lanh(2.0), H2 - .1, .30); put(fx, lap_lanh(1.6), NGUA - .1, .20); put(fx, lap_lanh(2.8), MINH + .35, .34)
chan(KEP - 2.4, VAY + .5, .16); giot(MAT + 1.15 - 1.3 + 2.6 * .30, .34)
dan([(H2 + .1, 'D'), (H2 + .5, 'A'), (T0[2], 'D'), (T0[5], 'F'), (MAT + .9, 'A'), (MAT + 1.4, 'D'), (VOI, 'F'), (MINH + 1.35, 'D'), (HOA + .1, 'A'), (CH + .1, 'D'), (CH7, 'F'), (KET + .1, 'D'), (KET + .36, 'A'), (KET + .58, 'd')], g=.24)
trong([(0, 48, .50), (MO - .35, 46, .50), (T0[2], 48, .42), (T0[5], 47, .52), (KEP, 48, .36), (VAY, 46, .42), (CHET, 42, .66), (VOI, 47, .28), (CH7, 46, .40), (MOC, 45, .34), (HOI, 43, .56), (KET + .12, 44, .60)])
gio([(MO - .75, .9, .12), (T0[2] - .5, 1.6, .15), (T0[4] - .2, 2.4, .13), (T0[5] - .4, 1.2, .10), (BI - .35, .9, .10), (MINH + .35, 1.6, .10), (HOA - .3, .9, .08), (MOC - .4, 2.2, .10), (KET - .2, .7, .06)])
xuat(v, dict(hook=(0, MO - .4), tho=(MO, TA), binh=(BI, KET - .3)), ha=([0, MO, TA, BI, CH, KET, DUR], [.50, .50, .55, .54, .54, .52, .50]), nen=1.12, dong=.60, dong_ha=.48)

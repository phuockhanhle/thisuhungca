"""Tiếng của tập: giọng, nhạc nền, trống, đàn, gió."""
from tieng import *

MO = ST[0][2]; BINH = SB2[0][2]
v = giong(seg("audio/tho.mp3", ST), seg("audio/binh.mp3", SB, 6))     # số cuối: tăng giọng bình thêm mấy dB cho bằng giọng thơ
# nhạc của kênh hợp đoạn trầm, đoạn chờ. Đoạn thắng trận phải thay bằng nhạc khải hoàn: shared/am-thanh.md
mus(0, MO + 1.5, 0, .5, .002, 1.5); mus(19.9, min(46, 19.9 + BINH - MO + 1), MO - 1, .5, 1, 2); mus(28.9, 46, KET - 14, .28, .6, 3.5)
drone([0, MO, BINH, KET, DUR], [.6, .55, .7, .9, 0])
dan([(BINH + .2, 'D'), (BINH + 1.4, 'A'), (BINH + 2.8, 'G'), (KET - 6, 'D'), (KET - 3, 'A'), (KET + .4, 'd')])
vuot(MO - .8)
trong([(0, 50, .6), (MO, 52, .3), (BINH + .8, 44, .9), (KET, 46, .5)])
gio([(MO - .1, .6, .08), (BINH - .15, .6, .08)])
xuat(v, dict(hook=(0, MO - .3), tho=(MO, BINH - .5), binh=(BINH, KET)))

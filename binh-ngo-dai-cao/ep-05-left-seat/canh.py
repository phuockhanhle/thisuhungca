"""Hình tập 5: chỗ trống bên trái cỗ xe. Mọi giây lấy từ chỉ số chữ: G(i) là giây đọc chữ thứ i của lời bình."""
from may import *
from tl import G

# ---------- ảnh đêm: nâng vùng giữa, giữ đen
SANG = np.array([255 * (1 - (1 - x / 255) ** 1.75) for x in range(256)]).clip(0, 255).astype(np.uint8)
def dem(n): return S('dem-' + n, lambda: cv2.LUT(img(n), SANG))
SAO = [(997, 243), (719, 573), (240, 482), (734, 105), (155, 162), (429, 393)]      # chỗ các ngôi sao trong ảnh
def troi_sao(t, a):
    o = dem('sao-va-la').copy()
    for i, (x, y) in enumerate(SAO):
        r = 14; k = a * (.62 + .38 * math.sin(t * (2.1 + .5 * i) + i * 1.9)); s = (G_[r] * np.array((255, 226, 176)) * k).astype(np.uint8)
        q = o[y - r:y + r + 1, x - r:x + r + 1]; q[:] = cv2.add(q, s); cv2.circle(o, (x, y), 3, tuple(int(c * min(1, k + .2)) for c in (255, 236, 200)), -1, cv2.LINE_AA)
    return o
_y, _x = np.mgrid[-14:15, -14:15]; G_ = {14: np.exp(-(_x ** 2 + _y ** 2) / 34.)[..., None]}

# ---------- lá rơi: hình lá nhỏ, nét gãy, cùng màu lá trong tranh
_R = np.random.default_rng(7).random((24, 6))
def la_spr(k):
    k = ('la', k)
    if k not in CACHE:
        r = np.random.default_rng(k[1] + 40); s = 96; m = np.zeros((s, s), np.uint8); x = np.linspace(-1, 1, 15); w = .46 * np.clip(1 - x ** 2, 0, 1) ** .8 * (1 - .25 * x); c = .16 * np.sin((x + 1) * 1.4)
        tr_ = np.stack([48 + 34 * x, 48 + 34 * (c - w * (1 + .16 * r.standard_normal(15)))], 1); d_ = np.stack([48 + 34 * x, 48 + 34 * (c + w * (1 + .16 * r.standard_normal(15)))], 1)[::-1]
        cv2.fillPoly(m, [np.int32(np.concatenate([tr_, d_]) * 16)], 255, cv2.LINE_AA, 4); cv2.line(m, (83, 53), (93, 60), 255, 2, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), .6).astype(np.float32) / 255
        v = 1 + .5 * cv2.GaussianBlur(r.standard_normal((s, s)).astype(np.float32), (0, 0), 3) * 3; v = np.repeat(v[..., None], 3, 2).astype(np.float32); g = np.stack([48 + 34 * x, 48 + 34 * c], 1); cv2.polylines(v, [np.int32(g * 16)], False, (.5, .5, .5), 2, cv2.LINE_AA, 4); CACHE[k] = (v.clip(.45, 1.35), m)
    return CACHE[k]
def la(o, t, n, col=(120, 78, 50), t0=0., al=.95):
    for i, p in enumerate(_R[:n]):
        u = t - t0 + p[0] * 9; T_ = 6.5 + 3 * p[1]; q = (u % T_) / T_; x = p[2] * 1300 - 60 - 260 * q + 60 * math.sin(u * 1.6 + p[3] * 9); y = -80 + q * 2080; s = .5 + .75 * p[4]; v, m = la_spr(i % 6)
        M = cv2.getRotationMatrix2D((48, 48), 360 * p[5] + 95 * math.sin(u * 1.3 + p[3] * 6), s); M2 = np.float32([[1, 0, 0], [0, .62 + .38 * abs(math.cos(u * 1.9 + p[5] * 5)), 0]]); M[1] *= M2[1, 1]; M[1, 2] += 48 * (1 - M2[1, 1])
        paste(o, cv2.warpAffine(v, M, (96, 96), borderValue=(1, 1, 1)) * np.array(col, np.float32), cv2.warpAffine(m, M, (96, 96)), x - 48, y - 48, al)
    return o
SANGT = dict(shc=(244, 220, 184), sh=.8, blur=12)
KHOI = (92, 78, 66)      # sương cho cảnh đêm

# ---------- hook
def c0(t):
    z = 1.50 - .20 * eo(0, 3.1, t) + .010 * t; o, d = cam('co-xe-trong', t, z, (.33, .84), .05, (-6 * t, 0)); o = fog(o, d, t, .45, v=50); o = la(o, t, 5)
    text(o, 'Một chỗ trống', CX, 335, SC, 104, MUC, 1., **SANGT); b = G(9); hien(o, 'Chờ ai?', 480, 200, SON, t, b, 1.4, SC, 1., 820, **SANGT); return shift(o, shake(t, b, 16))
def c1(t):
    u = t - G(11); o, d = cam('trai', t, 1.06 + .02 * u, (.45, .5), .04 * u, (12 * u, 0), flut=3); o = flick(o, t); o = dust(o, t, 40, sp=40); o = band(o, 400, 200, .45)
    text(o, 'Bình Ngô đại cáo  ·  1428', CX, 290, SC, 52, VANG, sm(G(11) - .1, G(11) + .3, t), **D); hien(o, 'Lam Sơn còn yếu', 370, 104, KEM, t, G(19)); return cap(o)
# lời mời, sao, lá: một cú máy liền, từ trời sao hạ xuống cây trụi lá
def sao_la(t):
    a, b = G(23) - .2, Tw[DONG[2][0][0]][1]; p = sm(a + 2, b, t); o, d = cam('sao-va-la', t, 1.34 - .20 * p, (.52, .06 + .62 * p), .03, (-8 * (t - a) / 3, 0), src=troi_sao(t, 1 - .55 * sm(Tw[DONG[0][-1][-1]][1], T0[2], t))); return fog(o, d, t, .35, KHOI, v=40)
def c2(t):
    o = sao_la(t); hien(o, 'Bên nào?', 400, 150, VANG, t, G(31)); return cap(o)

# ---------- xướng thơ
def tr(k):
    """các dòng của câu thứ k, bỏ dấu phẩy ngắt giọng ở cuối dòng đầu"""
    r = [tw(*x) for x in DONG[k]]
    if k != 4 and k != 5: r[0] = r[0][:-1] + [(r[0][-1][0].rstrip(','), r[0][-1][1])]
    if k == 5: r[1] = r[1][:-1] + [(r[1][-1][0].rstrip(','), r[1][-1][1])]
    return r
T0 = [Tw[d[0][0]][1] - .22 for d in DONG]; T1 = T0[1:] + [G(34) - .35]
def x0(t): o = sao_la(t); text(o, BAI['ten'] + '  ·  ' + BAI['tac_gia'], CX, 280, SCR, 38, VANG, sm(T0[0] + .1, T0[0] + .5, t) * (1 - sm(T1[0] - .4, T1[0], t)), **D); lines(o, t, tr(0), 350, 116, KEM, T0[0], T1[0] + .1, dim=.4, **D); return o
def x1(t): o = sao_la(t); o = la(o, t, 11, (176, 122, 80), T0[1]); lines(o, t, tr(1), 350, 116, KEM, T0[1], T1[1] + .1, dim=.4, **D); return o
def x2(t):
    u = t - T0[2]; o, d = cam('lan-vang', t, 1.22 - .03 * u, (.52, .60), .03 * u, (14 * (u - 1.5), 0), src=dem('lan-vang')); o = fog(o, d, t, .22, KHOI, v=30); lines(o, t, tr(2), 340, 112, KEM, T0[2], T1[2] + .1, dim=.4, **D); return o
def x3(t):
    u = t - T0[3]; o, d = cam('lan-vang', t, 1.62 + .03 * u, (.36, .74), .05 * u, (-16 * (u - 1.5), 0), src=dem('lan-vang')); o = fog(o, d, t, .22, KHOI, v=30); o = band(o, 450, 230, .5); lines(o, t, tr(3), 340, 112, KEM, T0[3], T1[3] + .1, dim=.4, **D); return o
def x4(t):
    u = t - T0[4]; o, d = cam('nuisong', t, 1.10 + .035 * u, (.6, .62), .05 * u, (0, 22 * (u - 1.5))); o = fog(o, d, t, .8, v=60, far=.7); o = band(o, 470, 270, .62, (236, 220, 190)); lines(o, t, tr(4), 330, 104, MUC, T0[4], T1[4] + .1, dim=.42, **L); return o
def x5(t):
    u = t - T0[5]; o, d = cam('co-xe-trong', t, 1.16 - .025 * u, (.47, .56), -.02 * u, (10 * (u - 2), 0)); o = fog(o, d, t, .6, v=70); o = la(o, t, 12, t0=T0[5]); lines(o, t, tr(5), 330, 112, MUC, T0[5], T1[5] + .1, dim=.42, **SANGT); return shift(o, shake(t, Tw[-1][1], 9))

# ---------- giải: chữ 左
def g0(t):
    a = G(34) - .3; o = nen_da(t, t - a, 1.35, .5); b = G(35); q = eo(b - .05, b + .2, t); text(o, '左', CX, 270, HAN, 360, DO, q, 1.35 - .35 * q, sh=.95, blur=14)
    hien(o, 'bên trái', 700, 150, KEM, t, G(37)); hien(o, 'chỗ của người quý nhất', 890, 84, VANG, t, G(45)); return shift(cap(o), shake(t, b, 20))

# ---------- chuyện trong Sử ký
def cong(t):
    a = G(50) - .2; p = sm(a + .3, G(67), t); o, d = cam('ong-gac-cong', t, 1.62 - .20 * p, (.52 + .10 * p, .02 + .72 * p), .05 * p, (-10 * p, 0)); return fog(o, d, t, .7, v=60)
def b0(t):
    o = band(cong(t), 560, 380, .55); hien(o, 'Sử ký', 330, 170, KEM, t, G(54)); hien(o, 'Thời Chiến Quốc', 560, 96, VANG, t, G(56)); text(o, 'hơn 2.200 năm trước', CX, 690, SC, 58, KEM, sm(G(58), G(58) + .3, t), **D); return cap(o)
def b1(t):
    o = band(cong(t), 440, 260, .55); hien(o, 'Em trai vua Ngụy', 330, 100, KEM, t, G(60)); hien(o, 'tìm một người hiền', 470, 80, VANG, t, G(66)); return cap(o, 835, 80, .4)
def b2(t):
    a = G(69) - .15; u = t - a; o, d = cam('ong-gac-cong', t, 1.55 + .02 * u, (.68, .78), .05 * u, (-10 * u, 0)); o = fog(o, d, t, .5, v=50); o = band(o, 420, 270, .5)
    hien(o, '70 tuổi', 290, 150, KEM, t, G(71)); hien(o, 'gác cổng thành', 470, 100, DO, t, G(77), 1.2); return cap(o)
def b3(t):
    a = G(80) - .2; u = t - a; o, d = cam('tiec-bo-do', t, 1.02 + .03 * u, (.5, .55), .05 * u); o = band(o, 420, 230, .3); hien(o, 'Khách đã ngồi đủ', 340, 104, KEM, t, G(85)); return cap(o)
def b4(t):
    a = G(88) - .15; u = t - a; o, d = cam('tiec-bo-do', t, 1.16 + 1.05 * sm(0, 3.4, u) + .02 * u, (.505, .50), .10 * sm(0, 3.4, u)); o = band(o, 440, 270, .68); hien(o, 'Tự đi đón', 320, 128, VANG, t, G(89)); hien(o, 'bên trái, chừa trống', 490, 84, KEM, t, G(96), 1.15); return cap(o)
def b5(t):
    a = G(100) - .2; u = t - a; o, d = cam('em-vua-cam-cuong', t, 1.03 + .014 * u, (.5, .62), .04 * u, (6 * (u - 2), 0)); o = fog(o, d, t, .5, v=50)
    hien(o, 'Em vua cầm cương', 320, 104, MUC, t, G(102), 1., SC, 1., 820, **SANGT); hien(o, 'Người gác cổng', 480, 96, SON, t, G(104), 1., SC, 1., 820, **SANGT); hien(o, 'ngồi chỗ quý nhất', 595, 96, SON, t, G(107), 1.15, SC, 1., 820, **SANGT); return shift(o, shake(t, G(108), 9))
def b6(t):
    a = G(111) - .15; u = t - a; o, d = cam('em-vua-cam-cuong', t, 1.62 + .03 * u, (.32, .74), .06 * u, (-10 * u, 0)); o = fog(o, d, t, .45, v=50); o = band(o, 430, 280, .5)
    text(o, 'nước Triệu bị quân Tần vây', CX, 310, SC, 60, KEM, sm(G(113), G(113) + .3, t), **D); hien(o, 'Cứu được', 400, 160, VANG, t, G(123), 1.25); return shift(cap(o), shake(t, G(123), 12))

# ---------- về với Lê Lợi
def b7(t):
    a = G(125) - .2; u = t - a; o, d = cam('lan-vang', t, 1.12 + .02 * u, (.55, .62), .04 * u, (10 * u, 0), src=dem('lan-vang')); o = fog(o, d, t, .22, KHOI, v=30); hien(o, 'Lê Lợi', 340, 160, KEM, t, G(132)); return cap(o)
def b8(t):
    a = G(134) - .15; u = t - a; p = sm(0, 3.6, u); o, d = cam('lan-vang', t, 1.25 + .42 * p, (.42 - .16 * p, .74 + .06 * p), .05 * p, (-12 * u, 0), src=dem('lan-vang')); o = fog(o, d, t, .22, KHOI, v=30); o = la(o, t, 5, (176, 122, 80), a); o = band(o, 430, 260, .45)
    hien(o, 'Người tài như lá thu', 330, 88, KEM, t, G(135)); hien(o, 'vẫn để dành', 460, 124, VANG, t, G(144), 1.15); return cap(o)
def b9(t):
    a = G(147) - .2; u = t - a; o, d = cam('trai', t, 1.50 + .03 * u, (.30, .74), .05 * u, (10 * u, 0), flut=2); o = flick(o, t); o = band(o, 1000, 240, .62); hien(o, 'Cầm bút', 835, 112, KEM, t, G(153)); hien(o, 'thay Lê Lợi', 965, 100, VANG, t, G(155)); return cap(o, 1235, 80, .5)

# ---------- chốt: cỗ xe đứng yên, người hiện ra trên chỗ trống
def che(p):
    """mặt nạ loang từ chỗ ngồi ra, mép gãy như mực thấm"""
    if 'che' not in CACHE:
        r = np.hypot((gx - 350) / 560, (gy - 1330) / 900); n = noise(QW, QH, (22, 9, 4), 77); q = r * .74 + n * .34; CACHE['che'] = cv2.resize(((q - q.min()) / (q.max() - q.min())).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    return np.clip((p * 1.22 - CACHE['che']) / .16, 0, 1)
def ch(t):
    a = G(158) - .35; u = t - a; img('ngoi-vao'); img('co-xe-trong'); DP['xe'] = DP['ngoi-vao']; IM['xe'] = IM['co-xe-trong']; k = dict(foc=(.45, .60), k=.03 * u / 6, pan=(4 * (u - 3), 0)); z = 1.20 + .012 * u
    o, d = cam('xe', t, z, **k); p = .10 * sm(G(165), G(166) + .1, t) + .24 * np.clip((t - G(166)) / (G(170) + .35 - G(166)), 0, 1) + .66 * sm(G(170) + .1, G(172) + 1.0, t)
    if p > 0: n, _ = cam('ngoi-vao', t, z, **k); m = che(p).astype(np.float32); o = cv2.blendLinear(o, n, 1 - m, m)
    o = fog(o, d, t, .75 - .45 * sm(G(169), G(172) + .6, t), v=45); o = la(o, t, 4, t0=a, al=.95 * (1 - .6 * sm(G(170), G(172), t)))
    text(o, 'Người viết câu thơ ấy', CX, 330, SC, fit('Người viết câu thơ ấy', SC, 84, 800), MUC, sm(G(158), G(158) + .4, t), **SANGT); hien(o, 'đã ngồi vào đó', 450, 118, SON, t, G(170), 1.12, SC, 1., 820, **SANGT); return o

# ---------- móc tập 6
def m0(t):
    a = CHM; u = t - a; o, d = cam('tui-mat', t, 1.08 + .018 * u, (.5, .47), .05 * u, (8 * (u - 3), 0), src=dem('tui-mat')); o = dust(o, t, 26, (190, 140, 90), sp=22, g=.6)
    q = 1 - sm(G(187) - .3, G(187), t); hien(o, 'Nếm mật nằm gai', 330, 116, KEM, t, G(183), 1.15, SC, q); return cap(shift(o, shake(t, G(183), 10)))
def m1(t):
    a = G(187) - .15; u = t - a; o, d = cam('tui-mat', t, 1.55 + .035 * u, (.5, .47), .07 * u, (-8 * u, 0), src=dem('tui-mat')); o = dust(o, t, 26, (190, 140, 90), sp=22, g=.6); o = band(o, 430, 270, .55)
    text(o, 'Tập 6', CX, 285, SC, 72, VANG, sm(G(187), G(187) + .3, t), **D); hien(o, 'Người nếm mật', 370, 96, KEM, t, G(189)); hien(o, 'là vua nước nào?', 485, 110, DO, t, G(194), 1.2); return shift(cap(o), shake(t, G(195), 12))
CHM = round(G(172) + 1.35, 2)      # giữ khung chốt thêm một nhịp lặng rồi mới sang móc

SH_ = [(0, c0), (G(11) - .15, c1), (G(23) - .2, c2), (T0[0], x0), (T0[1], x1), (T0[2], x2), (T0[3], x3), (T0[4], x4), (T0[5], x5), (G(34) - .3, g0), (G(50) - .2, b0), (G(59) - .15, b1), (G(69) - .15, b2), (G(80) - .2, b3), (G(88) - .15, b4),
       (G(100) - .2, b5), (G(111) - .15, b6), (G(125) - .2, b7), (G(134) - .15, b8), (G(147) - .2, b9), (G(158) - .35, ch), (CHM, m0), (G(187) - .15, m1), (KET, lambda t: chu_ky(t, KET)), (DUR, None)]
_l = {1: .2, 2: .28, 5: .28, 7: .28, 8: .28, 9: .22, 10: .25, 13: .28, 15: .28, 17: .28, 19: .24, 20: .32, 21: .32, 23: .32}
LOANG = {SH_[i][0]: v for i, v in _l.items()}
PHU = [(0, T0[0] - .05), (G(34) - .2, KET - .1)]
LOGO_HET = KET

# phụ đề: cảnh giấy sáng dùng chữ mực; cảnh có xe thì đưa lên khỏi người và ngựa
SANG_ = [(SH_[0][0], SH_[1][0]), (SH_[15][0], SH_[16][0]), (SH_[20][0], SH_[21][0])]
def ycap(t):
    if t < SH_[1][0]: return 620 if t < G(9) - .1 else 760
    if SH_[11][0] <= t < SH_[12][0]: return 815
    if SANG_[1][0] <= t < SANG_[1][1]: return 800
    if SANG_[2][0] <= t < SANG_[2][1]: return 700
    return 1205
def caption(o, t, y):
    sg = any(a <= t < b for a, b in SANG_)
    for i, c in enumerate(CAP):
        a = c[0][1] - .08; b = min(c[-1][2] + .35, CAP[i + 1][0][1] - .08 if i + 1 < len(CAP) else 1e9)
        if a <= t < b: words(o, [(w, s) for w, s, _ in c], CX, y, VN, 50, MUC if sg else KEM, t, a - .25, b + .25, dim=.55, loai='phụ đề', **(dict(shc=(248, 226, 192), sh=.95, blur=9) if sg else dict(sh=.95, blur=8)))
phu_de("""Có một cỗ xe,|luôn chừa trống một chỗ.|Chờ ai?|Nguyễn Trãi nhắc tới nó,|khi kể lúc Lam Sơn còn yếu.|Nghe nhé.|Để ý xem, chỗ trống ấy,|ở bên nào.|Phía tả, là bên trái.|Trên xe thời cổ,|đó là chỗ của người quý nhất.|Chuyện này, gốc ở Sử ký.|Thời Chiến Quốc,|em trai vua nước Ngụy,|nghe tiếng một người hiền.|Người ấy bảy mươi tuổi, nghèo,|làm nghề gác cổng thành.|Ông bày tiệc lớn,|mời khách ngồi đủ,|rồi tự đánh xe|đi đón ông già.|Bên trái, chừa trống.|Em vua cầm cương.|Người gác cổng,|ngồi chỗ quý nhất.|Về sau, nước Triệu bị vây,|chính ông già ấy bày kế,|cứu được.|Nguyễn Trãi mượn chuyện ấy,|nói về Lê Lợi.|Người tài thưa như lá mùa thu,|chỗ bên trái, vẫn để dành.|Rồi có một người tìm đến,|cầm bút thay Lê Lợi.|Người viết câu thơ|về chỗ trống ấy,|chính là người,|đã ngồi vào đó.|Cũng bài cáo ấy, có bốn chữ,|ai cũng thuộc:|nếm mật nằm gai.|Tập tới: người nếm mật|ngày xưa,|là vua nước nào?""", {15: (2, 5, '70 tuổi,')})
if __name__ == "__main__": chay(globals())

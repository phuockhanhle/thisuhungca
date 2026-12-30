"""Tập 8: dòng thời gian. Kể (Bá Lực) → xướng (bndc-5.mp3) → bình, chốt, móc. Mốc chữ do chuan_bi.py ghi vào audio/."""
from moc import *
from pathlib import Path

BAI = dict(ten='Bình Ngô đại cáo', tac_gia='Nguyễn Trãi', dich='')      # trang đối chiếu ghi Bùi Kỷ, chưa so sách in nên không ghi người dịch
THO = """
Đem đại nghĩa|để thắng hung tàn,
Lấy chí nhân|để thay cường bạo.
Trận Bồ Đằng|sấm vang chớp giật,
Miền Trà Lân|trúc chẻ tro bay.
Sĩ khí đã hăng,|Quân thanh càng mạnh.
Trần Trí, Sơn Thọ|nghe hơi mà mất vía,
Lý An, Phương Chính|nín thở cầu thoát thân.
Thừa thắng đuổi dài,|Tây Kinh quân ta|chiếm lại,
Tuyển binh tiến đánh,|Đông Đô đất cũ|thu về.
Ninh Kiều|máu chảy thành sông,|tanh trôi vạn dặm,
Tốt Động|thây chất đầy nội,|nhơ để ngàn năm.
"""
FPS = 24
B = doc("audio/binh.json"); T = doc("audio/tho.json")[2:96]; P = json.loads(Path("audio/parts.json").read_text())      # thơ: bỏ "Trọn hay:", dừng ở "ngàn năm."
tron = lambda s: s.lower().strip('.,:;!?…“”"')
HOOK = next(i for i, q in enumerate(B) if q["text"] == "Mùa")


def cho_nghi(a, b, dat, cho, B=B):
    """đoạn [a, b] của file nguồn đặt ở giây `dat`; cho: [(cụm chữ, số giây lặng tối thiểu sau cụm)]. Không kéo giãn giọng, chỉ chèn lặng"""
    o = []; bd = a; f = dat
    for cum, s in cho:
        p = [tron(w) for w in cum.split()]; i = next(i for i in range(len(B)) if [tron(x["text"]) for x in B[i:i + len(p)]] == p and B[i]["start"] >= bd) + len(p) - 1
        c, n = B[i]["end"], B[i + 1]["start"]; cat = c + min(.22, max(.02, (n - c) / 2)); o.append((round(bd, 3), round(cat, 3), round(f, 3))); f += cat - bd + max(0., s - (n - c)); bd = cat
    return o + [(round(bd, 3), b, round(f, 3))]


SB1 = cho_nghi(P["A"][0], P["A"][1], .04, [("một tiếng pháo", .75), ("của giặc", 1.25), ("hai mươi sáu", .5), ("ra khỏi Đông Quan", .45), ("mấy chục dặm", .8), ("vài nghìn quân", 1.05),
    ("ruộng lầy", .6), ("xông ra", .75), ("vỡ", 1.1), ("mẹo ấy", .45), ("lên khiên", .75), ("chông sắt", 1.15)])
SB1 += cho_nghi(P["B"][0], P["B"][1], round(sau(SB1) + .45, 3), [("trong đêm", .75), ("tên do thám", .45), ("cùng đánh", 1.0), ("ai rút", .55), ("truyền xuống", .6), ("nằm im", 1.35), ("Canh năm", .65), ("nổ pháo", 3.9), ("nhúc nhích", 1.2),
    ("qua sông", .6), ("có phục binh", .5), ("không nghe", .95), ("Trời mưa", .45), ("Đường lầy", .45), ("rối tung", 1.35), ("cỏ động", 1.7), ("Tốt Động", .4), ("Chúc Động", .5)])
ST = [(1.36, 43.35, round(sau(SB1) + 1.5, 3))]
SB3 = cho_nghi(P["D"][0], P["D"][1], round(sau(ST) + 1.35, 3), [("chảy được", .5), ("như vậy", .9), ("vạn người", .95), ("cửa thành", .9), ("mà đánh", .6), ("tới cứu", 1.2), ("mà sống", 1.0), ("kẻ bị vây", .55), ("là giặc", 1.9), ("là tướng", .45), ("con mọt", .9)])
SB = SB1 + SB3
KET = round(sau(SB3) + .7, 2); DUR = round(KET + 3.1, 2)
Bw = xep(B, SB); Tw = xep(T, ST); DONG = chia_dong(THO, Tw)
T0 = [round(Tw[d[0][0]][1] - .12, 3) for d in DONG]
B0 = Bw[P["D"][2]][1] - .25; TA = sau(ST)


def cue(cum, sau_=0, cuoi=False):
    """giây bắt đầu (hoặc kết thúc) của một cụm chữ trong lời kể"""
    p = [tron(w) for w in cum.split()]
    for i in range(len(Bw) - len(p) + 1):
        if Bw[i][1] >= sau_ - .03 and [tron(x[0]) for x in Bw[i:i + len(p)]] == p: return Bw[i + len(p) - 1][2] if cuoi else Bw[i][1]
    raise ValueError(f"Không tìm thấy '{cum}' sau giây {sau_}")


# mốc chung cho hình, chữ, tiếng
H2 = cue("Tiếng pháo ấy"); V1 = cue("Mùa đông"); V_10 = cue("mười vạn quân"); V_3 = cue("Chia ba đường"); V_LT = cue("Đứng chắn")
E1 = cue("Trận đầu"); E_SA = cue("Giặc đuổi theo"); E_XO = cue("Voi xông ra"); E_VO = cue("vỡ", E_XO); E2 = cue("Trận sau"); E_DU = cue("Voi ta đuổi"); E_CH = cue("Trong khiên"); E_CS = cue("chông sắt"); E_LUI = cue("Lý Triện phải lui")
D1 = cue("Đinh Lễ"); D_3 = cue("Ba nghìn quân"); D_DT = cue("Vừa tới nơi"); D_KH = cue("Hắn khai"); D_PH = cue("Hễ pháo nổ"); D_KR = cue("Không ai rút"); D_NG = cue("Nghe pháo")
P1 = cue("Canh năm", D_NG); NO = round(cue("nổ pháo", P1, True) + .45, 3); P_IM = cue("Không một ai"); G1 = cue("Vương Thông nghe"); G_QS = cue("thúc cả"); G_TH = cue("Thượng thư"); G_KN = cue("Vương Thông không nghe"); G_M = cue("Trời mưa"); G_NG = cue("Người ngựa"); G_CO = cue("Rồi cỏ động")
X_T = cue("Tốt Động"); X_C = cue("Chúc Động"); X_B = cue("Bốn phía"); X_D = cue("phục binh đứng dậy")
S1 = B0 + .25; S_TT = cue("Đó không phải"); S_M = cue("Sử nhà Minh"); S_VT = cue("Vương Thông bị thương"); S_HT = cue("Hôm trước"); S_HS = cue("Hôm sau"); C1 = cue("Bốn năm trước"); C2 = cue("Từ sáng"); C_KE = cue("kẻ bị vây"); C_G = cue("là giặc", C_KE); M1 = cue("Trong số giặc"); M_M = cue("là con mọt"); M_Q = cue("Hắn đã gặm")

if __name__ == "__main__": in_ra(Bw, Tw); print("T0", T0); print(f"NO={NO} B0={B0:.2f} KET={KET} DUR={DUR}")

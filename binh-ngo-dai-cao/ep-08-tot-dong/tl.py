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
B = doc("audio/binh.json"); T = doc("audio/tho.json")[2:96]      # thơ: bỏ "Trọn hay:", dừng ở "ngàn năm."
tron = lambda s: s.lower().strip('.,:;!?…“”"')
HOOK = next(i for i, q in enumerate(B) if q["text"] == "Mùa")

# Mốc HÌNH: giây cắt cảnh của 50 cảnh 3D đã vẽ (canh3d.py dùng đúng các số này). Đổi số nào là phải vẽ lại khung quanh chỗ đó.
H2, V1, V_3, V_LT, E1, E_SA, E_XO, E2, E_DU, E_CH, E_LUI = 5.39, 9.28, 16.595, 20.435, 24.445, 27.892, 30.372, 34.514, 39.385, 42.082, 45.208
D1, D_3, D_DT, D_KH, D_PH, D_KR, D_NG = 48.46, 50.7, 53.77, 56.06, 58.38, 61.06, 64.308
P1, NO, G1, G_QS, G_TH, G_KN, G_M, G_NG, G_CO = 67.259, 71.093, 76.879, 79.047, 81.007, 84.667, 86.993, 89.293, 93.123
X_T, X_C, X_D, B0 = 96.143, 97.13, 98.06, 144.7
S_M, S_VT, S_HT, S_HS, C1, C2, C_KE, M1, KET = 152.99, 157.54, 161.76, 164.68, 169.336, 174.305, 175.563, 179.625, 189.95

# Mốc LỜI: mỗi câu một mốc. Lặng chỉ nằm giữa hai câu; lời thu một lần, giữ nguyên nhịp trong câu.
CAU = [.38, 5.35, 9.28, 16.55, 20.4, 24.3, 28.1, 30.5, 34.5, 37.3, 39.75, 45.2,       # hook, mười vạn, voi và chông
       48.6, 53.7, 56.3, 61.0, 62.95, 67.9,                                          # tên do thám, nổ pháo
       74.5, 76.88, 81.3, 87.5, 93.1, 96.5,                                          # qua sông, phục binh tràn ra
       144.95, 148.9, 153.0, 157.5, 161.7, 164.75, 169.3, 174.3, 179.6, 184.0, 186.6]      # bình, chốt, móc
ST = [(1.36, 43.35, 101.45)]
SB = dat_cau(B, CAU, "audio/binh.wav")
DUR = round(KET + 3.1, 2)
Bw = xep(B, SB); Tw = xep(T, ST); DONG = chia_dong(THO, Tw)
T0 = [round(Tw[d[0][0]][1] - .12, 3) for d in DONG]
TA = sau(ST)


def cue(cum, sau_=0, cuoi=False):
    """giây bắt đầu (hoặc kết thúc) của một cụm chữ trong lời kể"""
    p = [tron(w) for w in cum.split()]
    for i in range(len(Bw) - len(p) + 1):
        if Bw[i][1] >= sau_ - .03 and [tron(x[0]) for x in Bw[i:i + len(p)]] == p: return Bw[i + len(p) - 1][2] if cuoi else Bw[i][1]
    raise ValueError(f"Không tìm thấy '{cum}' sau giây {sau_}")


# chỗ rung, chỗ đập chữ: theo lời
E_VO = cue("vỡ trận"); E_CS = cue("chông sắt"); C_G = cue("là giặc", C_KE - .5); M_M = cue("là con mọt"); M_Q = cue("Hắn đã gặm"); P_IM = cue("Không một ai", NO); S_TT = cue("Đó không phải"); V_10 = cue("mười vạn quân"); S1 = B0 + .25
X_TR = cue("tràn ra")
assert cue("nổ pháo", P1, True) < NO - .3 and SB[-1][2] + SB[-1][1] - SB[-1][0] < KET - .3 and SB[23][2] + SB[23][1] - SB[23][0] < T0[0] - .3

if __name__ == "__main__": in_ra(Bw, Tw); print("T0", T0); print(f"NO={NO} B0={B0:.2f} KET={KET} DUR={DUR}")

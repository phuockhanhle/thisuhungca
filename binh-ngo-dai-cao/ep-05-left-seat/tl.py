"""Dòng thời gian tập 5. Chạy `dung.py moc` để xem chỉ số và giây của từng chữ.
Đổi bản đọc: chép file khác thành audio/tho.* hoặc audio/binh.* rồi dựng lại; mọi mốc tự tính theo chỉ số chữ."""
from moc import *

BAI = dict(ten='Bình Ngô đại cáo', tac_gia='Nguyễn Trãi', dich='Bản dịch Ngô Tất Tố')
THO = """
Lại ngặt vì:|Tuấn kiệt|như sao buổi sớm,
Nhân tài|như lá mùa thu,
Việc bôn tẩu|thiếu kẻ đỡ đần,
Nơi duy ác|hiếm người bàn bạc,
Tấm lòng cứu nước,|vẫn đăm đăm|muốn tiến về Đông,
Cỗ xe cầu hiền,|thường chăm chắm|còn dành phía tả.
"""

FPS = 30
GIAT_CU = True      # tập đã duyệt, có một chỗ thêm lặng ở dấu phẩy
T = doc("audio/tho.json"); B = doc("audio/binh.json")
HOOK = 34                          # số chữ của phần hook trong file bình

SB1 = tach(B[:HOOK], .05)
ST = tach(T, sau(SB1) + .6, toi_da=1.1)      # giữ nguyên nhịp nghỉ của người đọc
# phần bình chia khúc: (từ chữ, tới chữ, khoảng lặng trước khúc)
KHUC = [(34, 50, .95), (50, 80, .45), (80, 100, .45), (100, 111, .55), (111, 125, .45), (125, 147, .55), (147, 158, .55), (158, 169, .85), (169, 173, .3), (173, 187, 1.4), (187, 198, .35)]
SB2 = []; _f = sau(ST)
for a, b, nghi in KHUC:
    q = tach(B[a:b], _f + nghi)
    if b < len(B): x, y, z = q[-1]; q[-1] = (x, round(min(y, B[b]["start"] - .08), 2), z)   # không lấn sang chữ đầu khúc sau
    SB2 += q; _f = sau(SB2)
SB = SB1 + SB2
KET = round(sau(SB2) + .55, 2)
DUR = round(KET + 3.1, 1)
Bw = xep(B, SB); Tw = xep(T, ST)
DONG = chia_dong(THO, Tw)
G = lambda i: Bw[i][1]             # giây phim của chữ thứ i trong lời bình

if __name__ == "__main__":
    in_ra(Bw, Tw); print("KET =", KET, " DUR =", DUR)

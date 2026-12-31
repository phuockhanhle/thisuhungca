"""Dòng thời gian. Chạy `dung.py moc` để xem chỉ số và giây của từng chữ."""
from moc import *

# Điền hai mục này trước tiên. BAI hiện ở đầu phần thơ và ở chữ ký cuối phim.
BAI = dict(ten='Tên bài', tac_gia='Tác giả', dich='')        # dich: 'Bản dịch ...', để trống nếu không có
THO = """
Dòng một của bài thơ,|xuống dòng ở dấu gạch đứng,
mỗi dòng văn bản ở đây|là một cảnh trên phim.
"""

FPS = 30
T = doc("audio/tho.json"); B = doc("audio/binh.json")
HOOK = 2                           # số CÂU của phần hook trong file bình
GIONG = "audio/binh.mp3"

# Mỗi câu của lời bình là một khối, nhịp trong câu giữ nguyên như lúc thu. Cần chờ hình thì thay None bằng giây phim
# muốn câu đó bắt đầu. Đừng cắt câu làm đôi: lúc trộn tiếng máy sẽ dừng.
CAU = [None] * len(cac_cau(B)); CAU[0] = .3
SB1 = dat_cau(B, CAU, GIONG)[:HOOK]          # hook
ST = tach(T, sau(SB1) + .5)                  # xướng thơ
CAU[HOOK] = CAU[HOOK] or sau(ST) + .9
SB = dat_cau(B, CAU, GIONG); SB2 = SB[HOOK:] # bình, chốt, móc tập sau
KET = round(sau(SB2) + .35, 2)     # chữ ký kênh bắt đầu
DUR = round(KET + 3.1, 1)
Bw = xep(B, SB); Tw = xep(T, ST)
DONG = chia_dong(THO, Tw)          # [[(chữ đầu, chữ cuối), ...] cho từng cảnh thơ]

if __name__ == "__main__":
    in_ra(Bw, Tw); print("SB =", SB, "\nST =", ST, "\nKET =", KET, " DUR =", DUR)

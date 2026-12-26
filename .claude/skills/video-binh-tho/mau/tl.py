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
HOOK = 24                          # số chữ của phần hook trong file bình

# Bản nháp: tự cắt ở chỗ nghỉ rồi xếp nối nhau. Muốn chỉnh tay một chỗ, in ra rồi thay bằng
# danh sách (giây đầu, giây cuối trong file giọng, giây đặt vào phim).
SB1 = tach(B[:HOOK], .05)          # hook
ST = tach(T, sau(SB1) + .5)        # xướng thơ
SB2 = tach(B[HOOK:], sau(ST) + .9) # bình, chốt, móc tập sau
SB = SB1 + SB2
KET = round(sau(SB2) + .35, 2)     # chữ ký kênh bắt đầu
DUR = round(KET + 3.1, 1)
Bw = xep(B, SB); Tw = xep(T, ST)
DONG = chia_dong(THO, Tw)          # [[(chữ đầu, chữ cuối), ...] cho từng cảnh thơ]

if __name__ == "__main__":
    in_ra(Bw, Tw); print("SB =", SB, "\nST =", ST, "\nKET =", KET, " DUR =", DUR)

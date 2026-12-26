"""Dòng thời gian. Chạy `dung.py moc` để xem chỉ số và giây của từng chữ."""
from moc import *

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

if __name__ == "__main__":
    in_ra(Bw, Tw); print("SB =", SB, "\nST =", ST, "\nKET =", KET, " DUR =", DUR)

"""Tập 6: timeline theo file giọng người dùng thu, dùng mốc ASR; không tua nhanh.

THISU_PREVIEW=1 cho phép soát HÌNH với mốc xướng minh hoạ tạm (chưa phải
mốc thật). Không được xuất bản cuối khi thiếu audio/tho.wav và audio/tho.json.
"""
from moc import *
from pathlib import Path
import os,re,sys

BAI = dict(ten='Bình Ngô đại cáo', tac_gia='Nguyễn Trãi', dich='Bản dịch Ngô Tất Tố')
THO = """
Ta đây:|Núi Lam Sơn dấy nghĩa,
Chốn hoang dã|nương mình.
Ngẫm thù lớn|há đội trời chung,
Căm giặc nước|thề không cùng sống.
Đau lòng nhức óc,|chốc đà|mười mấy năm trời,
Nếm mật nằm gai,|há phải một hai|sớm tối.
Quên ăn vì giận,|sách lược thao|suy xét đã tinh,
Ngẫm trước đến nay,|lẽ hưng phế|đắn đo càng kỹ.
Những trằn trọc|trong cơn mộng mị,
Chỉ băn khoăn|một nỗi đồ hồi.
"""
FPS=24
CHOT_HET=57.0        # giây nguồn: hết "Bình Ngô đại cáo."; phần sau là móc cũ (hai chữ gọi vua Minh), đã bỏ
B=doc("audio/binh.json",den=CHOT_HET)
PARTS=json.loads(Path("audio/parts.json").read_text())
P=PARTS["binh"]
HOOK=P["hook"]["word_end"]
PREVIEW=not Path("audio/tho.json").exists() or not Path("audio/tho.wav").exists() or "tho" not in PARTS
if PREVIEW:
    if os.getenv("THISU_PREVIEW")!="1":
        raise RuntimeError("Thiếu xướng đúng 10 câu: chạy prepare_audio.py --tho xuong.mp3. THISU_PREVIEW=1 chỉ để xem nháp hình.")
    if "xuat" in sys.argv and os.getenv("THISU_SAMPLE")!="1":
        raise RuntimeError("Chưa có xướng thật; chỉ soát khung, không xuất phim thiếu giọng.")
    T=[]; at=.06
    for line in THO.strip().splitlines():
        for w in line.replace("|"," ").split():
            T.append(dict(text=w,start=round(at,3),end=round(at+.36,3)))
            at+=.40
        at+=.54
    tho_len=round(at+.10,3)
else:
    T=doc("audio/tho.json");tho_len=PARTS["tho"]["end"]
# B giữ nguyên khoảng nghỉ trong mỗi clip và các dấu ngắt của diễn viên.
# Chỉ chen nghỉ 0,7 s để vào xướng và 0,6 s để trở về lời bình.
H=P["hook"]; L=P["binh"]; C=P["chot"]
SB1=[(H["start"],H["end"],.04)]
ST=[(0,tho_len,round(sau(SB1)+.72,3))]
if PREVIEW and "xuat" in sys.argv:
    a,b=map(int,sys.argv[2:4])
    if a/FPS<sau(ST) and b/FPS>ST[0][2]:
        raise RuntimeError("Đoạn sample không được chứa vùng xướng chưa thu.")
SB2=[(L["start"],L["end"],round(sau(ST)+.66,3))]
SB2.append((C["start"],CHOT_HET,round(sau(SB2)+.55,3)))
SB=SB1+SB2
SK=[(.08,8.52,96.12)]   # móc thu riêng, dẫn sang tập 7; đặt đúng chỗ móc cũ bắt đầu
assert SK[0][2]>sau(SB2)+.6
KET=round(sau(SK)+.5,2)
DUR=round(KET+3.1,2)
Bw=xep(B,SB)+xep(doc("audio/ket.json"),SK);Tw=xep(T,ST); DONG=chia_dong(THO,Tw)
G=lambda i:Bw[i][1]
T0=[ST[0][2]]+[round(Tw[d[0][0]][1]-.12,3) for d in DONG[1:]]
B0=G(HOOK)-.25
def plain(s):return s.lower().strip('.,:;!?…“”"')
def cue(phrase,after=0):
    p=[plain(w) for w in phrase.split()]
    for i in range(len(Bw)-len(p)+1):
        if G(i)>=after-.03 and [plain(x[0]) for x in Bw[i:i+len(p)]]==p:
            return G(i)
    raise ValueError(f"Không tìm thấy câu '{phrase}' sau {after}")
if __name__=="__main__":
    in_ra(Bw,Tw); print(f"KET={KET:.2f} DUR={DUR:.2f} PREVIEW={PREVIEW}")

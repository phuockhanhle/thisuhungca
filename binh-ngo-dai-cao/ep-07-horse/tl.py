"""Tập 7: dòng thời gian theo giọng người dùng thu. Mốc chữ do chuan_bi.py ghi vào audio/."""
from moc import *
from pathlib import Path
import sys

BAI = dict(ten='Bình Ngô đại cáo', tac_gia='Nguyễn Trãi', dich='')      # chưa đối chiếu sách in nên không ghi người dịch
THO = """
Phần vì giận|quân thù ngang dọc,
Phần vì lo|vận nước khó khăn.
Khi Linh Sơn|lương hết mấy tuần,
Lúc Khôi Huyện|quân không một đội.
Trời thử lòng|trao cho mệnh lớn,
Ta gắng chí|khắc phục gian nan.
"""
FPS = 24
B = doc("audio/binh.json"); T = doc("audio/tho.json"); P = json.loads(Path("audio/parts.json").read_text()); HOOK = P["hook"][2]; NHAP = P["nhap"]
if NHAP and "xuat" in sys.argv: raise RuntimeError("Đang dùng mốc ước tính. Chạy chuan_bi.py với ba file giọng thật rồi mới xuất.")
tron = lambda s: s.lower().strip('.,:;!?…“”"')


def cho_nghi(a, b, dat, cho, B=B, HOOK=HOOK):
    """đoạn [a, b] của file nguồn đặt ở giây `dat`; cho: [(cụm chữ, số giây lặng tối thiểu sau cụm)]. Không kéo giãn giọng, chỉ chèn lặng"""
    o = []; bd = a; f = dat
    for cum, s in cho:
        p = [tron(w) for w in cum.split()]; i = next(i for i in range(HOOK, len(B)) if [tron(x["text"]) for x in B[i:i + len(p)]] == p and B[i]["start"] >= bd) + len(p) - 1
        c, n = B[i]["end"], B[i + 1]["start"]; cat = c + min(.22, max(.02, (n - c) / 2)); o.append((round(bd, 3), round(cat, 3), round(f, 3))); f += cat - bd + max(0., s - (n - c)); bd = cat
    return o + [(round(bd, 3), b, round(f, 3))]


SB1 = [(P["hook"][0], P["hook"][1], .04)]
ST = cho_nghi(*P["tho"], round(sau(SB1) + .85, 3), [("ngang dọc", .62), ("khó khăn", 1.1), ("mấy tuần", .62), ("một đội", 1.1), ("mệnh lớn", .75)], T, 0)
SB2 = cho_nghi(*P["binh"], round(sau(ST) + .75, 3), [("đánh kẹp hai đầu", .7), ("ông rơi nước mắt", 1.3), ("và măng", .9), ("bốn con voi", 1.35), ("con ngựa của mình", 1.7), ("Chia cho quân sĩ", 1.3), ("để quân được nghỉ", .9), ("đúng bảy chữ", .7), ("hết mấy tuần", 1.2)])
SB = SB1 + SB2
KET = round(sau(SB2) + .75, 2); DUR = round(KET + 3.1, 2)
Bw = xep(B, SB); Tw = xep(T, ST); DONG = chia_dong(THO, Tw)
T0 = [ST[0][2]] + [round(Tw[d[0][0]][1] - .12, 3) for d in DONG[1:]]
B0 = Bw[HOOK][1] - .25


def cue(cum, sau_=0, cuoi=False):
    """giây bắt đầu (hoặc kết thúc) của một cụm chữ trong lời bình"""
    p = [tron(w) for w in cum.split()]
    for i in range(len(Bw) - len(p) + 1):
        if Bw[i][1] >= sau_ - .03 and [tron(x[0]) for x in Bw[i:i + len(p)]] == p: return Bw[i + len(p) - 1][2] if cuoi else Bw[i][1]
    raise ValueError(f"Không tìm thấy '{cum}' sau giây {sau_}")


if __name__ == "__main__": in_ra(Bw, Tw); print(f"KET={KET} DUR={DUR} NHAP={NHAP}")

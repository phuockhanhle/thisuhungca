"""Mốc thời gian: từ file giọng (giây nguồn) sang trục phim (giây phim)."""
import json


def bo_tag(ws):
    """Bỏ các từ nằm trong [chỉ dẫn giọng] của ElevenLabs."""
    o, tag = [], False
    for w in ws:
        if w.get("type", "word") != "word" or not w["text"].strip():
            continue
        if w["text"].startswith("["):
            tag = True
        if not tag:
            o.append(w)
        if w["text"].endswith("]"):
            tag = False
    return o


def doc(f, den=None):
    """Đọc file từ (json). den: chỉ lấy các từ bắt đầu trước giây nguồn này."""
    ws = bo_tag(json.load(open(f, encoding="utf-8")))
    return [w for w in ws if den is None or w["start"] < den]


def xep(ws, segs):
    """segs: [(giây nguồn đầu, giây nguồn cuối, giây phim)] -> [(chữ, giây phim đầu, giây phim cuối)]"""
    def mp(s):
        b = min(segs, key=lambda g: 0 if g[0] - .03 <= s < g[1] - .05 else min(abs(s - g[0]), abs(s - g[1])))
        return s - b[0] + b[2]
    return [(w["text"].replace("...", ","), mp(w["start"]), mp(w["start"]) + w["end"] - w["start"]) for w in ws]


def tach(ws, dat, nghi=.28, toi_da=.65):
    """Tự cắt lời thành đoạn ở chỗ nghỉ dài hơn `nghi` giây, xếp lên phim từ giây `dat`.
    Khoảng nghỉ dài hơn `toi_da` được rút còn `toi_da`. Trả về segs cho xep()."""
    o = []; a = max(0, ws[0]["start"] - .06); f = dat
    for i, w in enumerate(ws):
        n = ws[i + 1] if i + 1 < len(ws) else None; g = n["start"] - w["end"] if n else 9
        if g > nghi:
            b = w["end"] + min(.14, g / 2); o.append((round(a, 2), round(b, 2), round(f, 2)))
            if n: a2 = max(b, n["start"] - .06); f += (b - a) + max(0, min(g, toi_da) - (b - w["end"]) - (n["start"] - a2)); a = a2
    return o


def sau(segs):
    """giây phim lúc đoạn cuối kết thúc"""
    a, b, f = segs[-1]; return round(f + b - a, 2)


def in_ra(Bw, Tw):
    """Chạy `python3 tl.py` để xem chỉ số từng chữ của thơ (dùng cho tw) và giây phim của lời bình."""
    print(" | ".join(f"{i} {a} {b:.2f}" for i, (a, b, _) in enumerate(Tw)))
    print(" ".join(f"{a}@{b:.2f}" for a, b, _ in Bw))
    for ten, w in (("thơ", Tw), ("bình", Bw)):
        x = [b for _, b, _ in w]
        assert x == sorted(x), f"Mốc {ten} bị lùi: xem lại các đoạn trong tl.py"


def chia_dong(tho, Tw):
    """tho: mỗi dòng văn bản là một cảnh, dấu | là chỗ xuống dòng trên hình. Phải khớp từng chữ với lời đọc.
    Trả về [[(chữ đầu, chữ cuối), ...], ...] theo chỉ số trong Tw, đưa thẳng vào tw()."""
    o = []; i = 0
    for c in tho.strip().splitlines():
        canh = []
        for d in c.split("|"):
            w = d.split(); that = [a for a, _, _ in Tw[i:i + len(w)]]; tron = lambda x: [a.lower().strip('.,:;!?…"“”') for a in x]
            assert tron(w) == tron(that), f"THO trong tl.py lệch lời đọc ở chữ {i}: {' '.join(w)} / {' '.join(that)}"
            canh.append((i, i + len(w))); i += len(w)
        o.append(canh)
    assert i == len(Tw), f"THO thiếu {len(Tw) - i} chữ cuối của file thơ"
    return o

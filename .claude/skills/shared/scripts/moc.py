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


def cac_cau(ws):
    """[(chữ đầu, chữ cuối)]: các câu trọn vẹn, cắt ở . ? !"""
    o = []; a = 0
    for i, w in enumerate(ws):
        if w["text"].rstrip('”"')[-1:] in ".?!" or i == len(ws) - 1: o.append((a, i)); a = i + 1
    return o


def dat_cau(ws, moc, wav, nghi=.35):
    """Xếp lời kể lên phim, MỖI CÂU LÀ MỘT KHỐI. moc: giây phim muốn câu thứ i bắt đầu, None là nối tiếp câu trước.
    Lặng chỉ nằm giữa hai câu, không bao giờ nằm trong câu: chèn lặng giữa câu nghe giật (tập 8, bản 1).
    Câu trước chưa dứt thì câu sau tự lùi, cách ít nhất `nghi` giây. Chỗ cắt là điểm im nhất giữa hai câu, dò trong `wav`."""
    import subprocess
    import numpy as np
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], check=True, capture_output=True).stdout, np.float32)
    e = np.array([np.abs(x[i:i + 320]).mean() for i in range(0, len(x), 160)])      # mỗi 10 ms
    C = cac_cau(ws); assert len(moc) == len(C), f"có {len(C)} câu nhưng {len(moc)} mốc"
    cat = [0.]
    for (_, b), (a2, _) in zip(C, C[1:]):
        i, j = int((ws[b]["start"] + .10) * 100), int((ws[a2]["start"] + .10) * 100); im = e[i:j] < max(.004, e[i:j].min() * 2.5); k = m = 0; tot = (0, i + int(e[i:j].argmin()), i + int(e[i:j].argmin()))
        for n, v in enumerate([*im, False]):
            if v: k += 1
            else:
                if k > tot[0]: tot = (k, i + n - k, i + n)
                k = 0
        cat.append((tot[1] + tot[2]) / 200)
    cat.append(len(x) / 16000); o = []; f = 0.
    for n, (a, b) in enumerate(C):
        i, j = int(cat[n] * 100), int(cat[n + 1] * 100); on = np.where(e[i:j] > .003)[0]; dau, cuoi = (i + on[0]) / 100, (i + on[-1]) / 100
        A, B = max(cat[n], dau - .10), min(cat[n + 1], cuoi + .22); p = max(f, moc[n] if moc[n] is not None else f)
        if moc[n] is not None and p - moc[n] > .02: print(f"  câu {n} lùi {p - moc[n]:.2f} giây vì câu trước chưa dứt: {' '.join(w['text'] for w in ws[a:a + 5])}...")
        o.append(tuple(round(float(v), 3) for v in (A, B, p - (dau - A)))); f = p + (cuoi - dau) + nghi
    return o


def kiem_giat(ws, segs, cho=.12):
    """Dừng nếu có chỗ chèn thêm lặng vào giữa câu. ws: chữ của lời bình; segs: SB trong tl.py"""
    het = [ws[b]["start"] for _, b in cac_cau(ws)]; loi = []
    for (a, b, f), (a2, _, f2) in zip(segs, segs[1:]):
        them = (f2 - f) - (a2 - a)
        i = max([k for k, w in enumerate(ws) if w["start"] < b - .02], default=None)
        if them > cho and i is not None and i + 1 < len(ws) and ws[i]["start"] not in het: loi.append(f"thêm {them:.2f} giây sau chữ '{ws[i]['text']}' ({' '.join(w['text'] for w in ws[max(0, i - 3):i + 3])})")
    assert not loi, "Chèn lặng vào giữa câu, nghe sẽ giật. Dùng dat_cau():\n  " + "\n  ".join(loi)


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

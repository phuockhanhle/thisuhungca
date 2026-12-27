#!/usr/bin/env python3
"""Lay giay bat dau cua tung chu trong ban thu giong, dua tren loi da biet.

    python3 khop_chu.py giong.mp3 "Mạc vị xuân tàn hoa lạc tận ..." [--luc 3.0] [--ra audio/tho.json]

Can: ffmpeg va pip install faster-whisper (lan dau tai mo hinh "small", khoang 480 MB).
May nghe sai chu cung khong sao: loi lay tu tham so, may chi cho moc thoi gian.
Chu nao phai doan moc thi co dau *; nghe lai cac chu do.
Giong tao bang ElevenLabs thi khong can file nay: dung thang truong "words" ma ElevenLabs tra ve.
"""
import argparse, difflib, json, re, subprocess, unicodedata
import numpy as np

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("giong")
p.add_argument("loi")
p.add_argument("--luc", type=float, default=0., help="cong them vao moi moc: giay dat giong trong video")
p.add_argument("--mo_hinh", default="small")
p.add_argument("--ra", help="ghi moc ra file json [{text,start,end}] (giay cua file giong, khong cong --luc)")
a = p.parse_args()
from faster_whisper import WhisperModel

am = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", a.giong, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], check=True, capture_output=True).stdout, np.float32)
doan, _ = WhisperModel(a.mo_hinh, device="cpu", compute_type="int8").transcribe(am, language="vi", word_timestamps=True, beam_size=5, initial_prompt=a.loi)
nghe = [(w.word.strip(), w.start, w.end) for d in doan for w in d.words]
h = 160                                      # sau khoang nghi, may hay bao som: day moc toi luc co tieng that
nl = 20 * np.log10(np.sqrt((am[:len(am) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-9)
co_tieng = nl > nl.max() - 34


def toi_tieng(b, e):
    i, j = int(b * 100), min(int(e * 100), len(co_tieng))
    im = [k for k in range(i, j) if not co_tieng[k]]
    lang = [k for k in im if k < i + (j - i) * .8]
    if len(lang) >= 8:
        i = lang[-1] + 1
    return i / 100


nghe = [(w, toi_tieng(b, e), e) for w, b, e in nghe]
tron = lambda s: re.sub(r"\W", "", unicodedata.normalize("NFD", s.lower().replace("đ", "d")).encode("ascii", "ignore").decode())
tu = a.loi.split()
moc = [None] * len(tu)
for i, j, n in difflib.SequenceMatcher(None, [tron(x) for x in tu], [tron(x[0]) for x in nghe], autojunk=False).get_matching_blocks():
    for k in range(n):
        moc[i + k] = nghe[j + k][1]
biet = [i for i, m in enumerate(moc) if m is not None]
if len(biet) < max(2, len(tu) * .4):
    raise SystemExit("May nghe khop qua it chu. Kiem tra lai loi. May nghe duoc: " + " ".join(x[0] for x in nghe))
day = np.interp(range(len(tu)), biet, [moc[i] for i in biet])
ra = [round(float(t) + a.luc, 2) for t in day]
print("  ".join(f"{w}{'' if m is not None else '*'} {t}" for w, m, t in zip(tu, moc, ra)))
print("vao:", ra)
if a.ra:
    het = [min(float(day[i + 1]), float(day[i]) + .6) if i + 1 < len(tu) else len(am) / 16000 for i in range(len(tu))]
    json.dump([dict(text=w, start=round(float(b), 3), end=round(float(e), 3)) for w, b, e in zip(tu, day, het)], open(a.ra, "w", encoding="utf-8"), ensure_ascii=False)
    print("da ghi", a.ra)
print(f"giong dai {len(am) / 16000:.2f}s; doan moc {len(tu) - len(biet)}/{len(tu)} chu")

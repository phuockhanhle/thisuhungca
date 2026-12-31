"""Nhận ba file giọng của tập 7, lấy mốc từng chữ, ghép thành audio/binh.wav và audio/tho.wav.

  python3 chuan_bi.py A.mp3 B.mp3 C.mp3    giọng thật: A hook, B xướng, C bình tới hết móc
  python3 chuan_bi.py nhap                 mốc ước tính và tiếng rè thay giọng, chỉ để soát hình; không xuất được phim
Lời lấy từ kich-ban.md. Chữ có dấu * là mốc máy phải đoán, nghe lại bằng tai. Không commit mp3, wav."""
import json, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
SR = 48000; A = Path("audio"); A.mkdir(exist_ok=True); CC = Path("../../.claude/skills/shared/scripts/cong_cu.py")


def loi():
    s = Path("kich-ban.md").read_text(encoding="utf-8").split("## Bảng cảnh")[0]; o = {}
    for m in re.split(r"^### ", s, flags=re.M)[1:]: o[m[0]] = " ".join(d[1:].strip() for d in m.splitlines()[1:] if d.startswith(">") and d[1:].strip())
    return o


def ghi(f, x):
    with wave.open(str(f), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x.clip(-1, 1) * 32767).astype("<i2").tobytes())


def that(f, chu, ten):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], check=True, capture_output=True).stdout, np.float32)
    j = Path(f).with_suffix(".json")                                          # mốc có sẵn của ElevenLabs, chỉ có ở lời ngắn
    if j.exists():
        w = json.loads(j.read_text())
        if [q["text"] for q in w] == chu.split(): return x, [{k: q[k] for k in ("text", "start", "end")} for q in w]
    r = A / f"{ten}.tam.json"; subprocess.run([sys.executable, str(CC), "khop", f, chu, "--ra", str(r)], check=True); w = json.loads(r.read_text()); r.unlink(); return x, w


def nhap(chu, nhip):
    t = .05; w = []
    for c in chu.split(): w.append(dict(text=c, start=round(t, 3), end=round(t + nhip * .92, 3))); t += nhip + (.62 if c[-1] in ".:?" else .22 if c[-1] == "," else 0)
    x = np.zeros(int((t + .2) * SR), np.float32); r = np.random.default_rng(1)
    for q in w: a, b = int(q["start"] * SR), int(q["end"] * SR); x[a:b] = r.standard_normal(b - a) * .05          # tiếng rè nhỏ thay giọng, để trộn thử
    return x, w


if __name__ == "__main__":
    L = loi(); a = sys.argv[1:]
    if a == ["nhap"]: P = {k: nhap(L[k], n) for k, n in (("A", .30), ("B", .43), ("C", .275))}
    elif len(a) == 3: P = {k: that(f, L[k], k) for k, f in zip("ABC", a)}
    else: sys.exit(__doc__)
    (xa, wa), (xb, wb), (xc, wc) = P["A"], P["B"], P["C"]; nghi = np.zeros(int(.25 * SR), np.float32); d = (len(xa) + len(nghi)) / SR
    for ten, w, chu in (("A", wa, L["A"]), ("B", wb, L["B"]), ("C", wc, L["C"])): assert [q["text"] for q in w] == chu.split(), f"đoạn {ten} lệch kịch bản"
    ghi(A / "binh.wav", np.concatenate([xa, nghi, xc])); ghi(A / "tho.wav", xb); J = lambda f, x: (A / f).write_text(json.dumps(x, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    J("binh.json", wa + [dict(q, start=round(q["start"] + d, 3), end=round(q["end"] + d, 3)) for q in wc]); J("tho.json", wb)
    J("parts.json", dict(nhap=a == ["nhap"], hook=[0, round(len(xa) / SR, 3), len(wa)], binh=[round(d, 3), round(d + len(xc) / SR, 3)], tho=[0, round(len(xb) / SR, 3)], nguon=a if len(a) == 3 else []))
    print("hook", round(len(xa) / SR, 1), "thơ", round(len(xb) / SR, 1), "bình", round(len(xc) / SR, 1), "giây")

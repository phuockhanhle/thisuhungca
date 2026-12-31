"""Giọng tập 8: audio/ke.mp3 (lời kể, một lần đọc) thành binh.wav, san âm lượng từng câu; audio/tho.mp3 (bndc-5.mp3 của người dùng) thành tho.wav.
Mốc chữ: ke.json, tho.json. Không commit mp3, wav."""
import json, subprocess, wave
from pathlib import Path
import numpy as np
from moc import cac_cau
SR = 48000; A = Path("audio")
ld = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], check=True, capture_output=True).stdout, np.float32).copy()


def ghi(f, x):
    with wave.open(str(f), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x.clip(-1, 1) * 32767).astype("<i2").tobytes())


x = ld(A / "ke.mp3"); w = json.loads((A / "ke.json").read_text()); C = cac_cau(w); db = lambda y: 20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9)
to = [db(x[int(w[a]["start"] * SR):int(w[b]["end"] * SR)]) for a, b in C]; dich = float(np.median(to))
# câu nhỏ được nâng tối đa 3,5 dB, câu to hạ tối đa 1,5 dB; mức đổi dần trong khoảng lặng giữa hai câu
ts, gs = [], []
for (a, b), r in zip(C, to): q = float(np.clip((dich - r) * .8, -1.5, 3.5)); ts += [w[a]["start"], w[b]["end"]]; gs += [q, q]
x *= 10 ** (np.interp(np.arange(len(x)) / SR, ts, gs) / 20).astype(np.float32)
ghi(A / "binh.wav", x); (A / "binh.json").write_text(json.dumps(w, ensure_ascii=False, indent=0) + "\n"); ghi(A / "tho.wav", ld(A / "tho.mp3"))

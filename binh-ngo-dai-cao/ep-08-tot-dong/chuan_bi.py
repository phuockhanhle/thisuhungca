"""Ghép giọng tập 8: audio/A.mp3, B.mp3, D.mp3 (kể) thành binh.wav; audio/tho.mp3 (bndc-5.mp3 của người dùng) thành tho.wav.
Mốc chữ: A.json, B.json, D.json, tho.json. Không commit mp3, wav."""
import json, subprocess, wave
from pathlib import Path
import numpy as np
SR = 48000; A = Path("audio")
ld = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], check=True, capture_output=True).stdout, np.float32)


def ghi(f, x):
    with wave.open(str(f), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x.clip(-1, 1) * 32767).astype("<i2").tobytes())


xs, ws, P, t = [], [], {}, 0.
for k in "ABD":
    x = ld(A / f"{k}.mp3"); d = len(x) / SR; w = json.loads((A / f"{k}.json").read_text())
    P[k] = [round(t, 3), round(t + d, 3), len(ws)]; ws += [dict(text=q["text"], start=round(q["start"] + t, 3), end=round(q["end"] + t, 3)) for q in w]; xs += [x, np.zeros(int(.25 * SR), np.float32)]; t += d + .25
ghi(A / "binh.wav", np.concatenate(xs)); (A / "binh.json").write_text(json.dumps(ws, ensure_ascii=False, indent=0) + "\n")
ghi(A / "tho.wav", ld(A / "tho.mp3")); (A / "parts.json").write_text(json.dumps(P)); print(P, len(ws))

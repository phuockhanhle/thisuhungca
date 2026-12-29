"""Vẽ khung 3D ra out/3d/khung. ve3d.py chup 1,2.5,...  (vài khung)  |  ve3d.py ve [từ tới]  (cả đoạn, giây phim)"""
import glob, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
import cv2
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/graphics-3d/scripts"))
from dung import HF
FPS = 24; R = Path("out/3d").resolve(); K = R / "khung"; K.mkdir(exist_ok=True)
if sys.argv[1] == "chup":
    t = Path(tempfile.mkdtemp()); r = subprocess.run(["npx", "--yes", HF, "snapshot", str(R), "--at", ",".join(f"{int(float(x) * FPS) / FPS:.4f}" for x in sys.argv[2].split(",")), "--no-end", "--no-browser-gpu", "-o", str(t)], capture_output=True, text=True, cwd=R); fs = glob.glob(str(t / "frame*.png"))
    if not fs: sys.exit((r.stdout + r.stderr)[-2500:])
    for f in fs: cv2.imwrite(str(K / f"{round(float(re.search(r'at-(.+?)s\.png', f)[1]) * FPS):05d}.jpg"), cv2.resize(cv2.imread(f), (1080, 1920)), [1, 95])
    shutil.rmtree(t)
else:
    a, b = map(float, sys.argv[2:4]); i0 = round(a * FPS); f = R / f"doan-{i0:05d}.mp4"
    subprocess.run(["npx", "--yes", HF, "render", ".", "--fps", str(FPS), "--crf", "10", "--start", f"{i0 / FPS:.5f}", "--end", f"{round(b * FPS) / FPS:.5f}", "-o", f.name, "--no-browser-gpu", "--quiet"], check=True, cwd=R)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(f), "-start_number", str(i0), "-q:v", "2", str(K / "%05d.jpg")], check=True); f.unlink()

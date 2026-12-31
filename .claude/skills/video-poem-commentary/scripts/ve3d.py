#!/usr/bin/env python3
"""Vẽ khung 3D (skill graphics-3d) để engine bình thơ phủ chữ lên. Chạy trong thư mục của tập, sau khi `dung.py xay out/3d`.

  ve3d.py chup 1,2.5,40     vài khung để xem thử -> out/3d/khung
  ve3d.py nhap [từ tới]     cả phim cỡ nháp (nét bằng một nửa, một giây vẽ một nửa số khung): nhanh hơn chừng 4 lần, để duyệt nhịp trước
  ve3d.py het [từ tới]      cả phim cỡ thật; khung đã xong thì bỏ qua, chạy lại được khi đứt giữa chừng. Khung nháp tự được vẽ lại
  ve3d.py xoa 88 96.5       xoá khung của một đoạn để vẽ lại sau khi sửa cảnh
"""
import glob, json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path
import cv2
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "graphics-3d/scripts"))
from dung import HF, ve_thang
R = Path("out/3d").resolve(); K = R / "khung"; GPU = [] if os.environ.get("CO_GPU") else ["--no-browser-gpu"]
CJ = json.loads((R / "canh.json").read_text(encoding="utf-8")); FPS = CJ.get("fps", 24); DAI = CJ["thoi_luong"]
co = lambda i: (K / f"{i:05d}.jpg").exists(); NHAP = K / "NHAP"      # có file này: khung trong thư mục là bản nháp


def nhap(x, z):
    """vẽ nửa cỡ, cách một khung, rồi phóng lên và nhân đôi cho đủ số khung canh.py cần"""
    t = Path(tempfile.mkdtemp()); ds = [i for i in range(int(x * FPS), min(round(z * FPS), round(DAI * FPS) - 1)) if i % 2 == 0 and not co(i)]
    if not NHAP.exists() and any(K.glob("*.jpg")): sys.exit("Trong out/3d/khung đang có khung thật. Muốn vẽ nháp thì chuyển thư mục đó đi chỗ khác trước, để không mất công đã vẽ.")
    NHAP.touch()
    if not ve_thang(R, t, ds, FPS, .5): sys.exit("Không vẽ nháp được trên máy này")
    for i in ds:
        im = cv2.resize(cv2.imread(str(t / f"{i:05d}.jpg")), (1080, 1920), interpolation=cv2.INTER_LINEAR); [cv2.imwrite(str(K / f"{j:05d}.jpg"), im, [1, 85]) for j in (i, i + 1)]
    shutil.rmtree(t); print(f"Xong nháp: {len(ds)} khung. Giờ chạy `dung.py xuat nhap.mp4`; vẽ thật bằng `ve3d.py het`")


def chup(ds):
    t = Path(tempfile.mkdtemp()); r = subprocess.run(["npx", "--yes", HF, "snapshot", str(R), "--at", ",".join(f"{int(float(x) * FPS) / FPS:.4f}" for x in ds.split(",")), "--no-end", *GPU, "-o", str(t)], capture_output=True, text=True, cwd=R); fs = glob.glob(str(t / "frame*.png"))
    if not fs: sys.exit((r.stdout + r.stderr)[-2500:])
    for f in fs: cv2.imwrite(str(K / f"{round(float(re.search(r'at-(.+?)s\.png', f)[1]) * FPS):05d}.jpg"), cv2.resize(cv2.imread(f), (1080, 1920)), [1, 95])
    shutil.rmtree(t)


def ve(i0, i1):
    f = R / f"doan-{i0:05d}.mp4"
    for lan in (1, 2):      # trình duyệt đôi khi chết giữa chừng khi máy bận: thử lại một lần
        r = subprocess.run(["npx", "--yes", HF, "render", ".", "--fps", str(FPS), "--crf", "10", "--start", f"{i0 / FPS:.5f}", "--end", f"{i1 / FPS:.5f}", "-o", f.name, *GPU, "--quiet"], cwd=R, capture_output=True, text=True)
        if r.returncode == 0: break
        print(f"lỗi lần {lan} ở {i0 / FPS:.1f} giây", flush=True)
    else: sys.exit((r.stdout + r.stderr)[-2500:])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(f), "-start_number", str(i0), "-q:v", "2", str(K / "%05d.jpg")], check=True); f.unlink()


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("chup", "nhap", "het", "xoa"): sys.exit(__doc__)
    K.mkdir(exist_ok=True)
    if a[0] == "chup": chup(a[1])
    elif a[0] == "xoa":
        for i in range(int(float(a[1]) * FPS), int(float(a[2]) * FPS) + 1): (K / f"{i:05d}.jpg").unlink(missing_ok=True)
    else:
        x, z = (float(v) for v in a[1:3]) if len(a) > 2 else (0, DAI); i, het = int(x * FPS), min(round(z * FPS), round(DAI * FPS) - 1)
        if a[0] == "nhap": sys.exit(nhap(x, z))
        if NHAP.exists(): [f.unlink() for f in K.glob("*.jpg")]; NHAP.unlink(); print("Đã bỏ khung nháp, vẽ lại cỡ thật")
        if ve_thang(R, K, [k for k in range(i, het) if not co(k)], FPS): sys.exit()
        print("Không vẽ thẳng được, chuyển sang HyperFrames")
        while i < het:
            while i < het and co(i): i += 1
            j = i
            while j < het and j - i < 8 * FPS and not co(j): j += 1
            if j > i: ve(i, j); print(f"xong {i / FPS:.1f}-{j / FPS:.1f} {time.strftime('%H:%M:%S')}", flush=True)
            i = j

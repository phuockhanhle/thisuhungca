#!/usr/bin/env python3
"""Đủ thành phần rồi thì ra phim. Một lệnh, chạy từ đâu cũng được:

    python3 render.py THU_MUC_CUA_TAP            phim thật, 1080x1920
    python3 render.py THU_MUC_CUA_TAP --nhap     phim nháp, nhanh hơn nhiều, để xem nhịp

Tự nhận kiểu phim, tự dùng GPU nếu máy có, tự làm tiếp nếu lần trước bị ngắt."""
import os, platform, shutil, subprocess, sys, time
from pathlib import Path

SK = Path(__file__).resolve().parent / ".claude/skills"; G3 = SK / "graphics-3d/scripts/dung.py"; BINH = SK / "video-poem-commentary/scripts"; CC = SK / "shared/scripts/cong_cu.py"


def chay(*a): 
    if subprocess.run([sys.executable, *map(str, a)]).returncode: sys.exit(f"Dừng ở bước: {Path(a[0]).name} {' '.join(map(str, a[1:]))}")


def moi_hon(a, *b):
    """a chưa có, hoặc cũ hơn một trong các file b"""
    return not Path(a).exists() or any(Path(x).exists() and Path(x).stat().st_mtime > Path(a).stat().st_mtime for x in b)


def thieu(*ds):
    d = [f"  - {ten}: {f}" for f, ten in ds if not Path(f).exists()]
    if d: sys.exit("Chưa đủ thành phần:\n" + "\n".join(d))


def binh_tho(nhap):
    thieu(("tl.py", "dòng thời gian"), ("am.py", "phần trộn tiếng"))
    if Path("canh3d.py").exists():      # hình là cảnh 3D, chữ phủ sau
        if moi_hon("out/3d/canh.json", "canh3d.py", "tl.py"): chay("canh3d.py")
        if moi_hon("out/3d/index.html", "out/3d/canh.json", *(SK / "graphics-3d/template/lib").glob("*.js")): chay(G3, "xay", "out/3d")
        chay(BINH / "ve3d.py", "nhap" if nhap else "het")
    if moi_hon("audio/mix.wav", "am.py", "tl.py"): chay(BINH / "dung.py", "tieng")
    ten = Path.cwd().name + ("-nhap" if nhap else "") + ".mp4"; chay(BINH / "dung.py", "xuat", ten); return Path("out") / ten


def tho_3d(nhap):
    thieu(("assets/tieng.wav", "tiếng đã trộn (video-poem-3d/scripts/tieng.py)")); chay(G3, "xay", "."); ra = Path(Path.cwd().name + ("-nhap" if nhap else "") + ".mp4")
    if nhap: chay(G3, "nhap", ".", ra); return ra
    chay(G3, "so", "."); chay(G3, "xuat", ".", "khong-logo.mp4"); chay(CC, "logo", "khong-logo.mp4", ra); Path("khong-logo.mp4").unlink(); return ra


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("-")]
    if len(a) != 1 or not Path(a[0]).is_dir(): sys.exit(__doc__)
    if "KHONG_GPU" not in os.environ and (platform.system() == "Darwin" or shutil.which("nvidia-smi")): os.environ["CO_GPU"] = "1"
    if not shutil.which("ffmpeg") or not shutil.which("npx"): sys.exit("Máy thiếu ffmpeg hoặc Node 22: brew install ffmpeg node")
    os.chdir(a[0]); os.environ["PYTHONPATH"] = os.pathsep.join(map(str, (Path.cwd(), BINH, SK / "shared/scripts"))); t = time.time(); nhap = "--nhap" in sys.argv
    if Path("canh.py").exists(): ra = binh_tho(nhap)
    elif Path("canh.json").exists(): ra = tho_3d(nhap)
    else: sys.exit("Không thấy canh.py hay canh.json trong thư mục này")
    print(f"\nXONG sau {(time.time() - t) / 60:.0f} phút: {ra.resolve()}")

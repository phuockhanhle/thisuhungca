#!/usr/bin/env python3
"""Xuất phim trên máy của GitHub khi máy đang dùng không có GPU (iPad, phiên Claude trên web).

  github.py ghep HINH.mp4 TIENG.wav RA.mp4            ghép tiếng vào hình tải về, không nén lại hình (chạy ở máy mình)
  github.py chia THU_MUC_RA                           workflow gọi: dựng dự án, chia đoạn
  github.py noi THU_MUC_DOAN RA.mp4                   workflow gọi: nối các đoạn, đếm khung, gắn logo và chữ ký, nén

Cách làm trọn vẹn: references/xuat-github.md"""
import json, os, shutil, subprocess, sys
from pathlib import Path

DAY = Path(__file__).resolve().parent; REPO = DAY.parents[3]; TS = DAY.parents[1] / "shared/assets"; KET = TS / "chu-ky-cuoi.mp4"; MAY = 20      # gói GitHub Free chạy được 20 việc cùng lúc


def loi(s): sys.exit("LỖI: " + s)


def dem(f): return int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout.strip().strip(","))


def chia_doan(dai, may=MAY):
    """mốc cắt nằm trên nửa giây, để khớp đúng khung ở cả 24, 30 và 60 hình/giây"""
    n = int(dai * 2); may = max(1, min(may, n)); m = [round(i * n / may) / 2 for i in range(may)] + [dai]
    return [dict(so=f"{i:02d}", tu=m[i], den=m[i + 1]) for i in range(may)]


def chia(ra):
    q = json.loads((REPO / ".github/xuat.json").read_text(encoding="utf-8")) if not os.environ.get("DU_AN") else dict(du_an=os.environ["DU_AN"], fps=os.environ.get("FPS"), het=os.environ.get("HET"))
    da = (REPO / q["du_an"]).resolve(); fps = int(q.get("fps") or 30); ra = Path(ra)
    if REPO not in da.parents or not (da / "canh.json").exists(): loi(f"không thấy canh.json trong {q['du_an']}")
    if fps not in (24, 30, 60): loi("fps phải là 24, 30 hoặc 60")
    shutil.copytree(da, ra, ignore=shutil.ignore_patterns("audio", "out", "assets", "lib", "*.mp4", "*.md")); subprocess.run([sys.executable, str(DAY / "dung.py"), "xay", str(ra)], check=True)
    shutil.rmtree(ra / "images", ignore_errors=True); dai = float(json.loads((ra / "canh.json").read_text(encoding="utf-8"))["thoi_luong"]); dai = min(dai, float(q.get("het") or dai)); d = chia_doan(dai)
    print(f"{q['du_an']}: {dai:g} giây, {fps} hình/giây, {len(d)} đoạn"); o = os.environ.get("GITHUB_OUTPUT")
    if o: open(o, "a").write(f"doan={json.dumps(d)}\nfps={fps}\n")


def noi(thu_muc, ra):
    d = json.loads(os.environ["DOAN"]); fps = int(os.environ["FPS"]); fs = [Path(thu_muc) / f"{x['so']}.mp4" for x in d]; thieu = [f.name for f in fs if not f.exists()]
    if thieu: loi("thiếu đoạn " + ", ".join(thieu))
    for x, f in zip(d, fs):
        can, co = round((x["den"] - x["tu"]) * fps), dem(f)
        if co != can: loi(f"đoạn {x['so']} có {co} khung, đáng ra {can}: tiếng sẽ lệch hình")
    ds = Path(thu_muc) / "ds.txt"; ds.write_text("".join(f"file '{f.resolve()}'\n" for f in fs)); n = sum(dem(f) for f in fs)
    logo = TS / ("logo-goc-nen-sang.png" if os.environ.get("LOGO") == "sang" else "logo-goc-1080x1920.png")
    fc = f"[0:v]setsar=1,format=yuv420p[a];[a][1:v]overlay=0:0,format=yuv420p,setpts=N/{fps}/TB[p];[2:v]scale=1080:1920,setsar=1,fps={fps},format=yuv420p[k];[p][k]concat=n=2:v=1:a=0[v]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(ds), "-i", str(logo), "-i", str(KET), "-filter_complex", fc, "-map", "[v]", "-r", str(fps), "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", str(ra)], check=True)
    print(f"Đã nối {len(fs)} đoạn: {n} khung phim, {dem(ra) - n} khung chữ ký, {os.path.getsize(ra) / 1e6:.0f} MB")


def ghep(hinh, tieng, ra):
    sys.path.insert(0, str(DAY.parents[1] / "shared/scripts")); import cong_cu
    k = cong_cu.dai(KET); a = cong_cu.dai(hinh) - k; b = cong_cu.dai(tieng)
    if abs(a - b) > .1: print(f"CHÚ Ý: hình {a:.2f} giây (không kể chữ ký), tiếng {b:.2f} giây. Phim thử thì không sao, phim thật thì có gì đó sai")
    fc = f"[1:a]aresample=48000,aformat=channel_layouts=stereo,alimiter=limit=0.84:level=0,apad,atrim=duration={a}[p];[2:a]aresample=48000,aformat=channel_layouts=stereo[k];[p][k]concat=n=2:v=0:a=1[t]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(hinh), "-i", str(tieng), "-i", str(KET), "-filter_complex", fc, "-map", "0:v", "-map", "[t]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(ra)], check=True); cong_cu.kiem(str(ra))


if __name__ == "__main__":
    L = dict(chia=(chia, 1), noi=(noi, 2), ghep=(ghep, 3)); a = sys.argv[1:]
    if not a or a[0] not in L or len(a) - 1 < L[a[0]][1]: sys.exit(__doc__)
    L[a[0]][0](*a[1:])

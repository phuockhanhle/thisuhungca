#!/usr/bin/env python3
"""Dựng một tập bình thơ. Chạy trong thư mục của tập (trừ `tao` và `logo`).

  dung.py tao THU_MUC                 tạo tập mới từ mẫu
  dung.py giong KET_QUA.json          lấy mp3 và mốc từng chữ từ kết quả ElevenLabs đã lưu
  dung.py nghe audio/binh.mp3 ...     nhận dạng tiếng Việt độc lập, để bắt lỗi đọc
  dung.py lang audio/binh.mp3         in khoảng lặng, để cắt đoạn trong tl.py
  dung.py nhan THU_MUC_ANH            nhận ảnh mới: cắt 9:16, phóng nét, tính độ sâu
  dung.py moc                         in mốc giờ từng chữ trên trục phim
  dung.py soi 1,5.2,30                vẽ thử vài khung -> out/soi.jpg
  dung.py khung 12.5                  một khung đủ cỡ -> out/khung.png
  dung.py tieng                       trộn tiếng -> audio/mix.wav
  dung.py xuat TEN.mp4                vẽ cả phim (chạy nhiều nhân), ghép tiếng, tự kiểm
  dung.py kiem PHIM.mp4               độ dài, âm lượng, khung đen, ảnh ghép
  dung.py logo CLIP.mp4 RA.mp4        gắn logo góc và chữ ký cuối vào một clip bất kỳ
"""
import json, os, re, shutil, subprocess, sys, urllib.request
from pathlib import Path

DAY = Path(__file__).resolve().parent; GOC = DAY.parent; TS = GOC / "tai-san"
KHO = Path(os.environ.get("THI_SU_CACHE", Path.home() / ".cache" / "thi-su"))
SAU = "https://github.com/fabio-sim/Depth-Anything-ONNX/releases/download/v2.0.0/depth_anything_v2_vits_dynamic.onnx"
NGHE = "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-zipformer-vi-int8-2025-04-20.tar.bz2"


def sh(*a, **k): return subprocess.run([str(x) for x in a], check=True, **k)


def tai(url, f):
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True); print("Tải", url.split("/")[-1], "(chỉ lần đầu)")
        tam = f.with_suffix(".tam"); sh("curl", "-sSfL", "-o", tam, url); tam.replace(f)
    return f


def py(file, *a, **k):
    e = dict(os.environ, PYTHONPATH=os.pathsep.join([str(Path.cwd()), str(DAY)])); return subprocess.run([sys.executable, file, *map(str, a)], env=e, **k)


def tao(ten):
    d = Path(ten); assert not (d / "canh.py").exists(), f"{d} đã có canh.py"; d.mkdir(parents=True, exist_ok=True)
    [shutil.copy(x, d) for x in (GOC / "mau").glob("*.py")]; [(d / x).mkdir(exist_ok=True) for x in ("audio", "img", "out")]; print("Đã tạo", d)


def giong(f):
    sys.path.insert(0, str(DAY)); from moc import bo_tag
    d = json.load(open(f, encoding="utf-8")); Path("audio").mkdir(exist_ok=True); link = {x["generation_id"]: x for x in d.get("generation_links", [])}
    for i, m in enumerate(d.get("media", [])):
        n = f"audio/{m['generation_id'][:6]}"; u = link.get(m["generation_id"], m).get("download_url") or m["url"]; sh("curl", "-sSfL", "-o", n + ".mp3", u)
        w = bo_tag(m.get("words") or []); print(n + ".mp3", m.get("duration_secs"), "giây,", len(w), "chữ")
        if w: json.dump(w, open(n + ".json", "w", encoding="utf-8"), ensure_ascii=False)
        else: print("   chưa có mốc chữ (lời dài hay bị vậy): gọi creative_transcribe_audio cho bản này, lưu kết quả rồi chạy lại lệnh `giong` với file đó")
    for i, x in enumerate(d.get("transcripts", [])):
        n = f"audio/chep-{x['generation_id'][:6]}.json"; w = bo_tag(x["words"]); json.dump(w, open(n, "w", encoding="utf-8"), ensure_ascii=False); print(n, len(w), "chữ:", " ".join(a["text"] for a in w[:9]), "...")


def nghe(*fs):
    import numpy as np, sherpa_onnx
    g = tai(NGHE, KHO / "nghe.tar.bz2"); d = KHO / "nghe"
    if not d.exists(): d.mkdir(); sh("tar", "xjf", g, "-C", d, "--strip-components", "1")
    p = lambda s: str(sorted(d.glob(s))[0])
    r = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=p("encoder*.onnx"), decoder=p("decoder*.onnx"), joiner=p("joiner*.onnx"), tokens=str(d / "tokens.txt"), num_threads=2)
    for f in fs:
        a = np.frombuffer(sh("ffmpeg", "-v", "error", "-i", f, "-ac", 1, "-ar", 16000, "-f", "f32le", "-", capture_output=True).stdout, np.float32); out = []; n = 14 * 16000
        for i in range(0, len(a), n):
            s = r.create_stream(); s.accept_waveform(16000, np.concatenate([np.zeros(4000, np.float32), a[max(0, i - 3000):i + n + 3000], np.zeros(8000, np.float32)])); r.decode_stream(s); out.append(s.result.text)
        print(f"== {f}\n" + " / ".join(out).lower())
    print("(Chữ ngân dài khi xướng thơ hay bị bỏ sót, không hẳn là đọc sai. Vẫn cần người nghe bằng tai.)")


def lang(f):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "silencedetect=n=-38dB:d=0.18", "-f", "null", "-"], capture_output=True, text=True).stderr
    a = re.findall(r"silence_start: ([\d.]+)", e); b = re.findall(r"silence_end: ([\d.]+)", e); print(" ".join(f"[{float(x):.2f}-{float(y):.2f}]" for x, y in zip(a, b)))


def nhan(tm):
    import cv2, numpy as np, onnxruntime as ort
    from PIL import Image, ImageOps
    s = ort.InferenceSession(str(tai(SAU, KHO / "sau.onnx"))); Path("img").mkdir(exist_ok=True)
    for f in sorted(Path(tm).rglob("*")):
        if f.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp") or "__MACOSX" in str(f) or f.name.endswith(".sau.png"): continue
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB"); w, h = im.size
        if abs(w / h - 9 / 16) > .02: print(f"! {f.name}: {w}x{h} không phải 9:16, sẽ bị cắt mép")
        im = ImageOps.fit(im, (1152, 2048), Image.LANCZOS); a = np.asarray(im)[:, :, ::-1].copy()
        if w < 1152: a = cv2.addWeighted(a, 1.35, cv2.GaussianBlur(a, (0, 0), 1.4), -.35, 0)
        cv2.imwrite(f"img/{f.stem}.jpg", a, [1, 92])
        x = cv2.resize(a[:, :, ::-1], (518, 924), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        x = ((x - [.485, .456, .406]) / [.229, .224, .225]).astype(np.float32).transpose(2, 0, 1)[None]
        d = s.run(None, {s.get_inputs()[0].name: x})[0].squeeze(); d = (d - d.min()) / (d.max() - d.min()); d = cv2.dilate(d, np.ones((5, 5)))
        d = cv2.GaussianBlur(cv2.resize(d, (288, 512), interpolation=cv2.INTER_AREA), (0, 0), 1.75); cv2.imwrite(f"img/{f.stem}.sau.png", (d.clip(0, 1) * 65535).astype(np.uint16)); print("nhận", f.stem, f"({w}x{h})")


def kiem(f):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-vf", "blackdetect=d=0.2:pix_th=0.03", "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr
    d = float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f, capture_output=True, text=True).stdout)
    i = re.findall(r"I:\s+(-[\d.]+) LUFS", e); p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)
    print(f"{f}: {d:.1f} giây, {os.path.getsize(f) / 1e6:.0f} MB, {i[-1] if i else '?'} LUFS (đích -14), đỉnh {p[-1] if p else '?'} dBFS"); [print("! khung đen:", x) for x in re.findall(r"black_start:\S+ black_end:\S+", e)]
    ra = Path(f).with_suffix(".soat.jpg"); sh("ffmpeg", "-y", "-v", "error", "-i", f, "-vf", f"fps={32 / d:.4f},scale=180:-2,tile=8x4", "-frames:v", 1, ra); print("Nhìn ảnh ghép:", ra)


NEN = "-c:v libx264 -preset veryfast -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart".split()


def xuat(ten):
    Path("out").mkdir(exist_ok=True); assert Path("audio/mix.wav").exists(), "chạy `dung.py tieng` trước"
    n = int(py("canh.py", "so", check=True, capture_output=True, text=True).stdout.split()[-1]); k = max(1, min(8, os.cpu_count() or 2)); m = [n * i // k for i in range(k + 1)]
    e = dict(os.environ, PYTHONPATH=os.pathsep.join([str(Path.cwd()), str(DAY)])); print(f"{n} khung, {k} tiến trình")
    ps = [subprocess.Popen([sys.executable, "canh.py", "xuat", str(m[i]), str(m[i + 1]), f"out/p{i}.mp4"], env=e) for i in range(k)]
    assert all([p.wait() == 0 for p in ps]), "có phần vẽ bị lỗi, xem ở trên"
    Path("out/ds.txt").write_text("".join(f"file 'p{i}.mp4'\n" for i in range(k))); f = f"out/{ten}"
    sh("ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", "out/ds.txt", "-i", "audio/mix.wav", "-map", "0:v", "-map", "1:a", *NEN, f); [Path(f"out/p{i}.mp4").unlink() for i in range(k)]; kiem(f)


def the_ket(w, h, f):
    """tấm chữ ký vẽ lại cho khổ không phải 9:16"""
    from PIL import Image, ImageDraw, ImageFont, ImageOps
    r = h / 1080 if w >= h else w / 1080; im = ImageOps.fit(Image.open(TS / "giay.jpg").convert("RGB"), (w, h)); l = Image.open(TS / "logo.png").convert("RGBA").resize((int(470 * r),) * 2, Image.LANCZOS)
    y = int(h / 2 - 390 * r); im.paste(l, ((w - l.width) // 2, y), l); d = ImageDraw.Draw(im)
    d.text((w / 2, y + 560 * r), "Thi Sử Hùng Ca", font=ImageFont.truetype(str(TS / "phong/BonaNovaSC-Bold.ttf"), int(96 * r)), fill=(38, 22, 14), anchor="mm")
    d.text((w / 2, y + 680 * r), "@thi.s.hng.ca", font=ImageFont.truetype(str(TS / "phong/BeVietnamPro-SemiBold.ttf"), int(42 * r)), fill=(178, 34, 24), anchor="mm"); im.save(f)


def logo(vao, ra):
    j = json.loads(sh("ffprobe", "-v", "error", "-show_streams", "-of", "json", vao, capture_output=True, text=True).stdout)["streams"]; v = [s for s in j if s["codec_type"] == "video"][0]; w, h = int(v["width"]), int(v["height"])
    xoay = [abs(int(x.get("rotation", 0))) for x in v.get("side_data_list", [])]
    if any(x in (90, 270) for x in xoay): w, h = h, w
    w, h = w // 2 * 2, h // 2 * 2; co = any(s["codec_type"] == "audio" for s in j); r = min(w, h) / 1080
    a = "[0:a]aresample=48000,aformat=channel_layouts=stereo[a0]" if co else "anullsrc=r=48000:cl=stereo[a0]"
    d = float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vao, capture_output=True, text=True).stdout)
    ket = ["-i", TS / "chu-ky-cuoi.mp4"]; hinh = "[2:v]"
    if abs(w / h - 9 / 16) > .03: tam = Path(ra).with_suffix(".tam.png"); the_ket(w, h, tam); ket += ["-loop", "1", "-t", "3.2", "-i", tam]; hinh = "[3:v]fade=t=in:d=0.4:color=white,"
    else: tam = None
    fc = (f"[0:v]scale={w}:{h},setsar=1,fps=30,format=yuv420p[v];[1:v]scale=iw*{r}:-1[l];[v][l]overlay=0:0,format=yuv420p,trim=duration={d}[v0];"
          f"{hinh}scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1,fps=30,format=yuv420p[v1];{a};[a0]apad,atrim=duration={d}[a00];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[v0][a00][v1][a1]concat=n=2:v=1:a=1[vo][ao]")
    sh("ffmpeg", "-y", "-v", "error", "-i", vao, "-i", TS / "logo-goc-1080x1920.png", *ket, "-filter_complex", fc, "-map", "[vo]", "-map", "[ao]", *NEN, ra); tam and tam.unlink(); kiem(ra)


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"): print(__doc__); return
    c, a = a[0], a[1:]
    if c == "moc": sys.exit(py("tl.py").returncode)
    if c == "tieng": Path("audio").mkdir(exist_ok=True); sys.exit(py("am.py").returncode)
    if c in ("soi", "khung"):
        Path("out").mkdir(exist_ok=True); f = "out/soi.jpg" if c == "soi" else "out/khung.png"; r = py("canh.py", c, a[0], f).returncode; print("Nhìn:", f) if r == 0 else None; sys.exit(r)
    lenh = dict(tao=tao, giong=giong, nghe=nghe, lang=lang, nhan=nhan, xuat=xuat, kiem=kiem, logo=logo)
    if c not in lenh: sys.exit(f"Không có lệnh {c}\n{__doc__}")
    lenh[c](*a)


if __name__ == "__main__":
    main()

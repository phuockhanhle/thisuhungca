#!/usr/bin/env python3
"""Công cụ chung cho mọi loại video của kênh. Chạy ở thư mục nào cũng được.

  Giọng
    cong_cu.py giong KET_QUA.json            lấy mp3 và mốc từng chữ từ kết quả ElevenLabs đã lưu -> audio/
    cong_cu.py khop giong.mp3 "lời" --luc 3  lấy mốc từng chữ cho giọng tự thu (Whisper)
    cong_cu.py nghe FILE.mp3 ...             nhận dạng tiếng Việt độc lập, để bắt lỗi đọc
    cong_cu.py lang FILE.mp3                 in các khoảng lặng
  Ảnh
    cong_cu.py nhan THU_MUC_ANH [RA=img]     cắt 9:16, phóng nét, tính độ sâu -> RA/ten.jpg và RA/ten.sau.png
    cong_cu.py sau ANH RA.png                chỉ tính độ sâu cho một ảnh (trắng gần, đen xa), giữ nguyên khổ
  Phim
    cong_cu.py kiem PHIM.mp4                 độ dài, âm lượng, khung đen, khung giật, ảnh ghép để nhìn
    cong_cu.py nen GOC.mp4 RA.mp4            nén lại theo mức đăng TikTok
    cong_cu.py logo CLIP.mp4 RA.mp4 [--sang] gắn logo góc và chữ ký 3 giây ở cuối; --sang cho phim nền giấy sáng
"""
import json, os, re, subprocess, sys
from pathlib import Path

DAY = Path(__file__).resolve().parent; CHUNG = DAY.parent; TS = CHUNG / "tai-san"
KHO = Path(os.environ.get("THI_SU_CACHE", Path.home() / ".cache" / "thi-su"))
SAU = "https://github.com/fabio-sim/Depth-Anything-ONNX/releases/download/v2.0.0/depth_anything_v2_vits_dynamic.onnx"
NGHE = "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-zipformer-vi-int8-2025-04-20.tar.bz2"
NEN = "-c:v libx264 -preset veryfast -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart".split()


def sh(*a, **k): return subprocess.run([str(x) for x in a], check=True, **k)


def tai(url, f):
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True); print("Tải", url.split("/")[-1], "(chỉ lần đầu)")
        tam = f.with_suffix(".tam"); sh("curl", "-sSfL", "-o", tam, url); tam.replace(f)
    return f


def dai(f): return float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f, capture_output=True, text=True).stdout)


# ---------------------------------------------------------------- giọng
def giong(f):
    from moc import bo_tag
    d = json.load(open(f, encoding="utf-8")); Path("audio").mkdir(exist_ok=True); link = {x["generation_id"]: x for x in d.get("generation_links", [])}
    for m in d.get("media", []):
        n = f"audio/{m['generation_id'][:6]}"; u = link.get(m["generation_id"], m).get("download_url") or m["url"]; sh("curl", "-sSfL", "-o", n + ".mp3", u)
        w = bo_tag(m.get("words") or []); print(n + ".mp3", m.get("duration_secs"), "giây,", len(w), "chữ")
        if w: json.dump(w, open(n + ".json", "w", encoding="utf-8"), ensure_ascii=False)
        else: print("   chưa có mốc chữ (lời dài hay bị vậy): gọi creative_transcribe_audio cho bản này, lưu kết quả rồi chạy lại lệnh `giong` với file đó")
    for x in d.get("transcripts", []):
        n = f"audio/chep-{x['generation_id'][:6]}.json"; w = bo_tag(x["words"]); json.dump(w, open(n, "w", encoding="utf-8"), ensure_ascii=False); print(n, len(w), "chữ:", " ".join(a["text"] for a in w[:9]), "...")


def khop(*a): sys.exit(subprocess.run([sys.executable, DAY / "khop_chu.py", *a]).returncode)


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


# ---------------------------------------------------------------- ảnh
_phien = None
def do_sau(rgb):
    """ảnh RGB uint8 -> độ sâu 0..1 (1 là gần), khổ nhỏ, cùng tỉ lệ"""
    global _phien
    import cv2, numpy as np, onnxruntime as ort
    if _phien is None: _phien = ort.InferenceSession(str(tai(SAU, KHO / "sau.onnx")))
    h, w = rgb.shape[:2]; k = 924 / max(h, w); s = (max(14, round(w * k / 14) * 14), max(14, round(h * k / 14) * 14))
    x = cv2.resize(rgb, s, interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    x = ((x - [.485, .456, .406]) / [.229, .224, .225]).astype(np.float32).transpose(2, 0, 1)[None]
    d = _phien.run(None, {_phien.get_inputs()[0].name: x})[0].squeeze(); d = (d - d.min()) / (d.max() - d.min())
    return cv2.dilate(d, np.ones((5, 5)))


def nhan(tm, ra="img"):
    import cv2, numpy as np
    from PIL import Image, ImageOps
    Path(ra).mkdir(parents=True, exist_ok=True)
    for f in sorted(Path(tm).rglob("*")):
        if f.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp") or "__MACOSX" in str(f) or f.name.endswith(".sau.png") or f.stem == "soat-anh": continue
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB"); w, h = im.size
        if abs(w / h - 9 / 16) > .02: print(f"! {f.name}: {w}x{h} không phải 9:16, sẽ bị cắt mép")
        im = ImageOps.fit(im, (1152, 2048), Image.LANCZOS); a = np.asarray(im)[:, :, ::-1].copy()
        if w < 1152: a = cv2.addWeighted(a, 1.35, cv2.GaussianBlur(a, (0, 0), 1.4), -.35, 0)
        cv2.imwrite(f"{ra}/{f.stem}.jpg", a, [1, 92])
        d = cv2.GaussianBlur(cv2.resize(do_sau(a[:, :, ::-1]), (288, 512), interpolation=cv2.INTER_AREA), (0, 0), 1.75)
        cv2.imwrite(f"{ra}/{f.stem}.sau.png", (d.clip(0, 1) * 65535).astype(np.uint16)); print("nhận", f.stem, f"({w}x{h})")


def sau(vao, ra):
    import cv2, numpy as np
    im = cv2.imread(vao); assert im is not None, f"không đọc được {vao}"; h, w = im.shape[:2]
    d = cv2.resize(do_sau(im[:, :, ::-1]), (w // 2, h // 2), interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(ra, (cv2.GaussianBlur(d, (0, 0), 2).clip(0, 1) * 255).astype(np.uint8)); print("đã ghi", ra)


# ---------------------------------------------------------------- phim
def giat(f, moc=32):
    """khung nhảy đột ngột (nhấp nháy, lỗi dựng) và các khung nhỏ để ghép"""
    import cv2, numpy as np
    c = cv2.VideoCapture(f); fps = c.get(cv2.CAP_PROP_FPS); n = int(c.get(cv2.CAP_PROP_FRAME_COUNT)); can = {int(x) for x in np.linspace(.3 * fps, max(1, n - .4 * fps), moc)}
    o, nhay, truoc, i = [], [0.], None, 0
    while True:
        ok, a = c.read()
        if not ok: break
        g = cv2.resize(a, (135, 240), interpolation=cv2.INTER_AREA).astype(np.float32)
        if truoc is not None: nhay.append(float(np.abs(g - truoc).mean()))
        truoc = g
        if i in can:
            k = cv2.resize(a, (180, round(180 * a.shape[0] / a.shape[1])), interpolation=cv2.INTER_AREA); s = f"{i / fps:.1f}"
            cv2.putText(k, s, (6, 18), 0, .5, (0, 0, 0), 4); cv2.putText(k, s, (6, 18), 0, .5, (255, 255, 255), 1); o.append(k)
        i += 1
    d = nhay; loi = [round(k / fps, 2) for k in range(2, len(d) - 1) if d[k] > 9 and d[k] > 2.5 * max(d[k - 1], d[k + 1])]
    while len(o) % 8: o.append(np.zeros_like(o[0]))
    ra = Path(f).with_suffix(".soat.jpg"); cv2.imwrite(str(ra), np.vstack([np.hstack(o[k:k + 8]) for k in range(0, len(o), 8)]), [1, 88]); return loi, ra


def kiem(f):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-vf", "blackdetect=d=0.2:pix_th=0.03", "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr
    i = re.findall(r"I:\s+(-[\d.]+) LUFS", e); p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)
    print(f"{f}: {dai(f):.1f} giây, {os.path.getsize(f) / 1e6:.0f} MB, {i[-1] if i else 'không tiếng'} LUFS (đích -14), đỉnh {p[-1] if p else '?'} dBFS")
    for x in re.findall(r"black_start:\S+ black_end:\S+", e): print("! khung đen:", x)
    loi, ra = giat(f); print("Giây có hình nhảy đột ngột:", ", ".join(map(str, loi)) or "không có", "(cắt cảnh và cú loé cố ý cũng hiện ở đây)"); print("Nhìn ảnh ghép:", ra)


def nen(vao, ra): sh("ffmpeg", "-y", "-v", "error", "-i", vao, *NEN, ra); kiem(ra)


def the_ket(w, h, f):
    """tấm chữ ký vẽ lại cho khổ không phải 9:16"""
    from PIL import Image, ImageDraw, ImageFont, ImageOps
    r = h / 1080 if w >= h else w / 1080; im = ImageOps.fit(Image.open(TS / "giay.jpg").convert("RGB"), (w, h)); l = Image.open(TS / "logo.png").convert("RGBA").resize((int(470 * r),) * 2, Image.LANCZOS)
    y = int(h / 2 - 390 * r); im.paste(l, ((w - l.width) // 2, y), l); d = ImageDraw.Draw(im)
    d.text((w / 2, y + 560 * r), "Thi Sử Hùng Ca", font=ImageFont.truetype(str(TS / "phong/BonaNovaSC-Bold.ttf"), int(96 * r)), fill=(38, 22, 14), anchor="mm")
    d.text((w / 2, y + 680 * r), "@thi.s.hng.ca", font=ImageFont.truetype(str(TS / "phong/BeVietnamPro-SemiBold.ttf"), int(42 * r)), fill=(178, 34, 24), anchor="mm"); im.save(f)


def logo(vao, ra, *co):
    j = json.loads(sh("ffprobe", "-v", "error", "-show_streams", "-of", "json", vao, capture_output=True, text=True).stdout)["streams"]; v = [s for s in j if s["codec_type"] == "video"][0]; w, h = int(v["width"]), int(v["height"])
    xoay = [abs(int(x.get("rotation", 0))) for x in v.get("side_data_list", [])]
    if any(x in (90, 270) for x in xoay): w, h = h, w
    w, h = w // 2 * 2, h // 2 * 2; tieng = any(s["codec_type"] == "audio" for s in j); r = min(w, h) / 1080
    a = "[0:a]aresample=48000,aformat=channel_layouts=stereo[a0]" if tieng else "anullsrc=r=48000:cl=stereo[a0]"; d = dai(vao)
    ket = ["-i", TS / "chu-ky-cuoi.mp4"]; hinh = "[2:v]"
    if abs(w / h - 9 / 16) > .03: tam = Path(ra).with_suffix(".tam.png"); the_ket(w, h, tam); ket += ["-loop", "1", "-t", "3.2", "-i", tam]; hinh = "[3:v]fade=t=in:d=0.4:color=white,"
    else: tam = None
    fc = (f"[0:v]scale={w}:{h},setsar=1,fps=30,format=yuv420p[v];[1:v]scale=iw*{r}:-1[l];[v][l]overlay=0:0,format=yuv420p,trim=duration={d}[v0];"
          f"{hinh}scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1,fps=30,format=yuv420p[v1];{a};[a0]apad,atrim=duration={d}[a00];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[v0][a00][v1][a1]concat=n=2:v=1:a=1[vo][ao]")
    sh("ffmpeg", "-y", "-v", "error", "-i", vao, "-i", TS / ("logo-goc-nen-sang.png" if "--sang" in co else "logo-goc-1080x1920.png"), *ket, "-filter_complex", fc, "-map", "[vo]", "-map", "[ao]", *NEN, ra); tam and tam.unlink(); kiem(ra)


LENH = dict(giong=giong, khop=khop, nghe=nghe, lang=lang, nhan=nhan, sau=sau, kiem=kiem, nen=nen, logo=logo)
if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in LENH: sys.exit(__doc__)
    LENH[a[0]](*a[1:])

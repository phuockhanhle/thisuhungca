#!/usr/bin/env python3
"""Công cụ chung cho mọi loại video của kênh. Chạy ở thư mục nào cũng được.

  Giọng
    cong_cu.py giong KET_QUA.json            lấy mp3 và mốc từng chữ từ kết quả ElevenLabs đã lưu -> audio/
    cong_cu.py khop giong.mp3 "lời" --luc 3  lấy mốc từng chữ cho giọng tự thu (Whisper)
    cong_cu.py nghe FILE.mp3 ...             nhận dạng tiếng Việt độc lập, để bắt lỗi đọc
    cong_cu.py lang FILE.mp3                 in các khoảng lặng
    cong_cu.py deu GIONG [MOC.json]          đo giọng có đều không: câu lệch cao độ, thì thầm, nhỏ hẳn, ngắt giữa câu. Chạy cho mọi bản kể, trước khi dựng
    cong_cu.py nhac NHAC.mp3 ...             giọng trưởng hay thứ, nhịp, độ sáng của nhạc (cần pip install librosa)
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

DAY = Path(__file__).resolve().parent; CHUNG = DAY.parent; TS = CHUNG / "assets"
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


def _cao(x, sr=16000):
    """cao độ từng 10 ms của đoạn có tiếng, bỏ đoạn vô thanh"""
    import numpy as np
    o = []; n = 1280; keu = 0
    for i in range(0, len(x) - n, 160):
        q = x[i:i + n]
        if np.sqrt((q ** 2).mean()) < .008: continue
        keu += 1; q = q - q.mean(); a = np.fft.irfft(np.abs(np.fft.rfft(q, 2 * n)) ** 2)[:n]; a = a / (a[0] + 1e-9); lo, hi = sr // 330, sr // 65; k = lo + a[lo:hi].argmax()
        if a[k] > .5: o.append(sr / k)
    return np.array(o), len(o) / max(1, keu)


def deu(f, moc=None):
    """Giọng kể phải là một người, một lần đọc. Ngưỡng đặt theo tập 8: bản bị chê có câu cao gấp 1,9 lần cả bài và nhiều câu thì thầm; bản sửa nằm trong 0,8-1,3."""
    import numpy as np
    from moc import cac_cau
    ws = json.loads(Path(moc or Path(f).with_suffix(".json")).read_text(encoding="utf-8")); x = np.frombuffer(sh("ffmpeg", "-v", "error", "-i", f, "-ac", 1, "-ar", 16000, "-f", "f32le", "-", capture_output=True).stdout, np.float32); D = []
    for a, b in cac_cau(ws):
        q = x[int(ws[a]["start"] * 16000):int(ws[b]["end"] * 16000)]; h, v = _cao(q); D.append((ws[a]["start"], float(np.median(h)) if len(h) > 5 else 0., v, 20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9), max([ws[i + 1]["start"] - ws[i]["end"] for i in range(a, b)] or [0]), " ".join(w["text"] for w in ws[a:b + 1])))
    g = float(np.median([d[1] for d in D if d[1]])); to = float(np.median([d[3] for d in D])); xau = 0; print(f"{f}: {len(D)} câu, cao độ giữa {g:.0f} Hz, âm lượng giữa {to:.1f} dB")
    for t, h, v, r, n, c in D:
        loi = [m for d, m in ((v < .30, "thì thầm"), (h and v >= .30 and not .70 < h / g < 1.40, f"lệch giọng: {h:.0f} Hz, gấp {h / g:.2f} lần cả bài"), (r < to - 7, f"nhỏ hơn cả bài {to - r:.0f} dB"), (n > .75, f"ngắt {n:.2f} giây giữa câu")) if d]
        if loi: xau += 1; print(f"  {t:6.1f}s  {'; '.join(loi)}: {c[:60]}")
    print("ĐỀU: dùng được, vẫn cần người nghe" if not xau else f"KHÔNG ĐỀU: {xau} câu lệch. Thu lại cả bài trong một lần đọc, một chỉ dẫn"); return xau


def nhac(*fs):
    import librosa, numpy as np
    TR = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]); TH = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]); N = "Đô Đô# Rê Rê# Mi Fa Fa# Sol Sol# La La# Si".split()
    def giong_(c): return max([(np.corrcoef(np.roll(TR, k), c)[0, 1], N[k] + " trưởng") for k in range(12)] + [(np.corrcoef(np.roll(TH, k), c)[0, 1], N[k] + " thứ") for k in range(12)])[1]
    for f in fs:
        y, sr = librosa.load(f, sr=22050); c = librosa.feature.chroma_cqt(y=librosa.effects.harmonic(y, margin=4), sr=sr); n = c.shape[1]; o = librosa.onset.onset_detect(y=y, sr=sr)
        print(f"{f}: {giong_(c.mean(1))}; từng phần sáu: {', '.join(giong_(c[:, i * n // 6:(i + 1) * n // 6].mean(1)) for i in range(6))}; nhịp {float(np.atleast_1d(librosa.beat.beat_track(y=y, sr=sr)[0])[0]):.0f}; độ sáng {librosa.feature.spectral_centroid(y=y, sr=sr).mean():.0f} Hz; {len(o) / (len(y) / sr):.1f} nốt mỗi giây")
    print("Máy chỉ đoán giọng trưởng hay thứ, không biết nghe vui hay buồn. Trưởng và thứ song song (La trưởng, Si thứ) hay lẫn nhau.")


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
    d.text((w / 2, y + 560 * r), "Thi Sử Hùng Ca", font=ImageFont.truetype(str(TS / "fonts/BonaNovaSC-Bold.ttf"), int(96 * r)), fill=(38, 22, 14), anchor="mm")
    d.text((w / 2, y + 680 * r), "@thi.s.hng.ca", font=ImageFont.truetype(str(TS / "fonts/BeVietnamPro-SemiBold.ttf"), int(42 * r)), fill=(178, 34, 24), anchor="mm"); im.save(f)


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


LENH = dict(giong=giong, khop=khop, nghe=nghe, lang=lang, deu=deu, nhac=nhac, nhan=nhan, sau=sau, kiem=kiem, nen=nen, logo=logo)
if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in LENH: sys.exit(__doc__)
    sys.exit(1 if LENH[a[0]](*a[1:]) else 0)      # chỉ `deu` trả về số câu lỗi

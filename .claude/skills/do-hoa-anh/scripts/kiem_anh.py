#!/usr/bin/env python3
"""Soát nhanh bộ ảnh trước khi dựng phim.

python kiem_anh.py THU_MUC [--prompt prompt-anh.md] [--ra soat-anh.jpg]

Kiểm: thiếu file so với prompt, khổ 9:16, cỡ, viền, độ trống của hai vùng đặt chữ.
Ghép soat-anh.jpg: khung xanh là vùng trống, khung đỏ là vùng rối, chữ đặt vào đó sẽ khó đọc.
Script không biết ảnh có đúng nội dung hay không. Vẫn phải tự nhìn theo tiêu chí trong prompt.
Cần: pip install pillow numpy
"""
import argparse, re, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageOps

VUNG = {"tren": (0.15, 0.35), "giua": (0.48, 0.62)}  # vùng đặt chữ, theo chiều cao khung
NGUONG = 0.080  # độ rối; chỉnh theo 8 ảnh của tập 1 (bia 0.077 đọc tốt, bonvua 0.085 đã vướng mặt người)


def doc(p):
    im = Image.open(p)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        nen = Image.new("RGBA", im.size, (255, 255, 255, 255))
        im = Image.alpha_composite(nen, im)
    return ImageOps.exif_transpose(im).convert("RGB")


def do_roi(g, a, b):
    h, w = g.shape
    v = g[int(h * a):int(h * b), int(w * 0.11):int(w * 0.82)]  # vùng an toàn bề ngang
    dx = np.abs(np.diff(v, axis=1))[:-1]
    dy = np.abs(np.diff(v, axis=0))[:, :-1]
    return float((dx + dy).mean())


def co_vien(g):
    """Viền: cả bốn mép đều là dải gần như một màu."""
    h, w = g.shape
    k = max(2, w // 100)
    return all(m.std() < 0.012 for m in (g[:k], g[-k:], g[:, :k], g[:, -k:]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("thu_muc")
    ap.add_argument("--prompt")
    ap.add_argument("--ra", default="soat-anh.jpg")
    o = ap.parse_args()
    tm = Path(o.thu_muc)
    ra = Path(o.ra)
    co = {p.name: p for p in sorted(tm.iterdir())
          if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp") and p.name != ra.name and not p.name.endswith(".sau.png")}
    loi = 0
    if o.prompt:
        txt = Path(o.prompt).read_text(encoding="utf-8")
        can = re.findall(r"^ẢNH \d+: *([\w.-]+\.png)", txt, re.M)
        for t in can:
            if t not in co:
                loi += 1
                print(f"THIẾU  {t}")
        for t in co:
            if can and t not in can:
                print(f"LẠ     {t}: không có trong prompt, kiểm lại tên")
    o_anh = []
    for ten, p in co.items():
        im = doc(p)
        w, h = im.size
        g = np.asarray(im.convert("L").resize((360, 640), Image.LANCZOS), np.float32) / 255
        ghi = []
        if abs(w / h - 9 / 16) > 0.02:
            ghi.append(f"khổ {w}x{h}, không phải 9:16")
        if w < 900:
            ghi.append(f"rộng {w}, quá nhỏ, phóng lên sẽ mờ")   # ChatGPT thường trả 936-1024, lệnh nhan tự phóng nét
        if co_vien(g):
            ghi.append("có thể có viền")
        roi = {k: do_roi(g, *v) for k, v in VUNG.items()}
        trong = [k for k, r in roi.items() if r < NGUONG]
        if not trong:
            ghi.append("cả hai vùng chữ đều rối, phải thêm dải nền sau chữ")
        nang = any("khổ" in x or "viền" in x for x in ghi)
        loi += nang
        so = ", ".join(f"{k} {r:.3f}" for k, r in roi.items())
        print(f"{'HỎNG ' if nang else 'XEM  ' if ghi else 'ỔN   '}  {ten}: độ rối {so}" + (". " + "; ".join(ghi) if ghi else ""))
        n = ImageOps.contain(im, (270, 480))
        kh = Image.new("RGB", (270, 510), "white")
        kh.paste(n, ((270 - n.width) // 2, 0))
        d = ImageDraw.Draw(kh)
        for k, (a, b) in VUNG.items():
            d.rectangle((n.width * 0.11, n.height * a, n.width * 0.82, n.height * b),
                        outline=(30, 150, 60) if k in trong else (210, 40, 30), width=3)
        d.text((6, 488), ten, fill="black")
        o_anh.append(kh)
    if not o_anh:
        sys.exit("Không thấy ảnh nào trong " + str(tm))
    cot = min(4, len(o_anh))
    hang = -(-len(o_anh) // cot)
    b = Image.new("RGB", (cot * 270, hang * 510), "white")
    for i, k in enumerate(o_anh):
        b.paste(k, (i % cot * 270, i // cot * 510))
    b.save(ra, quality=90)
    print("Đã ghép", ra)
    sys.exit(1 if loi else 0)


if __name__ == "__main__":
    main()

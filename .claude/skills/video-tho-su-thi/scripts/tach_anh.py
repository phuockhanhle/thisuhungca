#!/usr/bin/env python3
"""Chuẩn bị ảnh cho cảnh three.js.

  tach_anh.py tach src/dao.png assets/dao        # bảng nhiều vật trên nền trong suốt -> dao0.png, dao1.png...
  tach_anh.py sau  src/vua.png assets/vua --mo-hinh model/depth.onnx   # -> vua.jpg và vua_sau.png (trắng gần, đen xa)

Mô hình: https://huggingface.co/onnx-community/depth-anything-v2-small (tệp onnx/model.onnx)
"""
import argparse, sys
import cv2, numpy as np


def tach(vao, ra, nho_nhat):
    from scipy import ndimage as nd
    im = cv2.imread(vao, cv2.IMREAD_UNCHANGED)
    if im is None or im.ndim < 3 or im.shape[2] != 4:
        sys.exit(f"{vao}: cần ảnh PNG có kênh trong suốt")
    a = im[..., 3]
    nhan, _ = nd.label(cv2.dilate((a > 40).astype(np.uint8), np.ones((9, 9))))
    vat = [(s, i + 1) for i, s in enumerate(nd.find_objects(nhan)) if (nhan[s] == i + 1).sum() > nho_nhat]
    giua = im.shape[0] / 2  # xếp theo hai hàng: trên rồi dưới, trái sang phải
    vat.sort(key=lambda v: ((v[0][0].start + v[0][0].stop) / 2 > giua, v[0][1].start))
    for k, (s, i) in enumerate(vat):
        c = im[s].copy()
        c[..., 3] = np.where(nhan[s] == i, c[..., 3], 0)
        ys = np.where((c[..., 3] > 128).any(1))[0]
        xs = np.where((c[..., 3] > 128).any(0))[0]
        # giữ mép dưới cắt phẳng để vật đứng khít mặt nước hoặc mặt đất
        c = c[max(ys[0] - 6, 0):ys[-1] + 1, max(xs[0] - 6, 0):xs[-1] + 7]
        al = c[..., 3]
        # loang màu ra vùng trong suốt để mép không dính viền trắng
        idx = nd.distance_transform_edt(al <= 200, return_distances=False, return_indices=True)
        o = cv2.copyMakeBorder(np.dstack([c[..., :3][idx[0], idx[1]], al]), 8, 0, 8, 8, cv2.BORDER_REPLICATE)
        o[:8, :, 3] = 0; o[:, :8, 3] = 0; o[:, -8:, 3] = 0
        cv2.imwrite(f"{ra}{k}.png", o)
        print(f"{ra}{k}.png {o.shape[1]}x{o.shape[0]}")


def sau(vao, ra, mo_hinh):
    import onnxruntime as ort
    im = cv2.imread(vao)
    if im is None:
        sys.exit(f"không đọc được {vao}")
    h, w = im.shape[:2]
    k = 924 / max(h, w)
    H, W = max(14, round(h * k / 14) * 14), max(14, round(w * k / 14) * 14)
    x = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)[..., ::-1] / 255.0
    x = ((x - [.485, .456, .406]) / [.229, .224, .225]).astype(np.float32).transpose(2, 0, 1)[None]
    S = ort.InferenceSession(mo_hinh)
    d = S.run(None, {S.get_inputs()[0].name: x})[0].squeeze()
    d = (d - d.min()) / (d.max() - d.min())
    d = (cv2.resize(d, (w // 2, h // 2), interpolation=cv2.INTER_CUBIC).clip(0, 1) * 255).astype(np.uint8)
    d = cv2.GaussianBlur(cv2.dilate(d, np.ones((5, 5))), (0, 0), 3)  # nới và làm mềm mép, đỡ kéo giãn viền
    cv2.imwrite(f"{ra}_sau.png", d)
    cv2.imwrite(f"{ra}.jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 94])
    print(f"{ra}.jpg, {ra}_sau.png")


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
q = p.add_subparsers(dest="viec", required=True)
t = q.add_parser("tach"); t.add_argument("vao"); t.add_argument("ra"); t.add_argument("--nho-nhat", type=int, default=15000)
s = q.add_parser("sau"); s.add_argument("vao"); s.add_argument("ra"); s.add_argument("--mo-hinh", default="model/depth.onnx")
a = p.parse_args()
tach(a.vao, a.ra, a.nho_nhat) if a.viec == "tach" else sau(a.vao, a.ra, a.mo_hinh)

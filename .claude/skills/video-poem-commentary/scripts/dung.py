#!/usr/bin/env python3
"""Dựng một tập bình thơ. Chạy trong thư mục của tập (trừ `tao` và `logo`).

  dung.py tao THU_MUC                 tạo tập mới từ mẫu
  dung.py giong KET_QUA.json          lấy mp3 và mốc từng chữ từ kết quả ElevenLabs đã lưu
  dung.py nghe audio/binh.mp3 ...     nhận dạng tiếng Việt độc lập, để bắt lỗi đọc
  dung.py khop giong.mp3 "lời" --ra audio/tho.json   mốc từng chữ cho giọng tự thu
  dung.py deu audio/binh.mp3          giọng có đều không: câu lệch giọng, thì thầm, ngắt giữa câu. Bắt buộc trước khi dựng
  dung.py nhac audio/nhac.mp3         nhạc giọng trưởng hay thứ, nhịp, độ sáng
  dung.py lang audio/binh.mp3         in khoảng lặng, để cắt đoạn trong tl.py
  dung.py nhan THU_MUC_ANH            nhận ảnh mới: cắt 9:16, phóng nét, tính độ sâu
  dung.py moc                         in mốc giờ từng chữ trên trục phim
  dung.py soi 1,5.2,30                vẽ thử vài khung -> out/soi.jpg
  dung.py soat                        đi qua cả phim, báo chữ khó đọc, chữ đè chữ, cảnh tối, ảnh lặp. Chạy trước khi xuất
  dung.py khung 12.5                  một khung đủ cỡ -> out/khung.png
  dung.py tieng                       trộn tiếng -> audio/mix.wav, rồi tự đo giọng bình có đều không
  dung.py xuat TEN.mp4                vẽ cả phim (chạy nhiều nhân), ghép tiếng, tự kiểm
  dung.py kiem PHIM.mp4               độ dài, âm lượng, khung đen, ảnh ghép
  dung.py logo CLIP.mp4 RA.mp4        gắn logo góc và chữ ký cuối vào một clip bất kỳ
"""
import os, shutil, subprocess, sys
from pathlib import Path

DAY = Path(__file__).resolve().parent; GOC = DAY.parent; CHUNG = GOC.parent / "shared"
sys.path.append(str(CHUNG / "scripts"))
from cong_cu import LENH, NEN, deu, kiem, sh          # giong, khop, nghe, lang, nhan, kiem, logo nằm ở đây
MOI = dict(os.environ, PYTHONPATH=os.pathsep.join([str(Path.cwd()), str(DAY), str(CHUNG / "scripts")]))


def py(file, *a, **k):
    return subprocess.run([sys.executable, file, *map(str, a)], env=MOI, **k)


def tao(ten):
    d = Path(ten); assert not (d / "canh.py").exists(), f"{d} đã có canh.py"; d.mkdir(parents=True, exist_ok=True)
    [shutil.copy(x, d) for x in (GOC / "template").glob("*.py")]; [(d / x).mkdir(exist_ok=True) for x in ("audio", "img", "out")]; print("Đã tạo", d, "- điền BAI và THO trong tl.py trước tiên")


def xuat(ten):
    if Path("out/3d/khung/NHAP").exists(): print("CHÚ Ý: khung 3D đang là bản NHÁP, phim này chỉ để duyệt. Vẽ thật: ve3d.py het")
    Path("out").mkdir(exist_ok=True); assert Path("audio/mix.wav").exists(), "chạy `dung.py tieng` trước"
    n = int(py("canh.py", "so", check=True, capture_output=True, text=True).stdout.split()[-1]); k = max(1, min(8, os.cpu_count() or 2)); m = [n * i // k for i in range(k + 1)]
    print(f"{n} khung, {k} tiến trình")
    ps = [subprocess.Popen([sys.executable, "canh.py", "xuat", str(m[i]), str(m[i + 1]), f"out/p{i}.mp4"], env=MOI) for i in range(k)]
    assert all([p.wait() == 0 for p in ps]), "có phần vẽ bị lỗi, xem ở trên"
    Path("out/ds.txt").write_text("".join(f"file 'p{i}.mp4'\n" for i in range(k))); f = f"out/{ten}"
    sh("ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", "out/ds.txt", "-i", "audio/mix.wav", "-map", "0:v", "-map", "1:a", *NEN, f); [Path(f"out/p{i}.mp4").unlink() for i in range(k)]; kiem(f)


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"): print(__doc__); return
    c, a = a[0], a[1:]
    if c == "moc": sys.exit(py("tl.py").returncode)
    if c == "tieng":
        Path("audio").mkdir(exist_ok=True); r = py("am.py").returncode; f = next((x for x in ("audio/binh.wav", "audio/binh.mp3") if Path(x).exists()), None)
        if r == 0 and f and Path("audio/binh.json").exists(): deu(f)      # chỉ báo, không chặn: câu nào lệch giọng thì thu lại
        sys.exit(r)
    if c == "soat": sys.exit(py("canh.py", "soat").returncode)
    if c in ("soi", "khung"):
        Path("out").mkdir(exist_ok=True); f = "out/soi.jpg" if c == "soi" else "out/khung.png"; r = py("canh.py", c, a[0], f).returncode; print("Nhìn:", f) if r == 0 else None; sys.exit(r)
    lenh = dict(LENH, tao=tao, xuat=xuat)
    if c not in lenh: sys.exit(f"Không có lệnh {c}\n{__doc__}")
    lenh[c](*a)


if __name__ == "__main__":
    main()

# Phần dùng chung

Không phải skill. Sáu skill bên cạnh gọi tới thư mục này, nên **đừng chép riêng một skill đi nơi khác mà thiếu `chung/`**.

| File | Khi nào đọc |
| --- | --- |
| [giong-doc.md](giong-doc.md) | Thu giọng, lấy mốc từng chữ, kiểm lỗi đọc |
| [am-thanh.md](am-thanh.md) | Nhạc, trống, cân giọng với nền |
| [khung-hinh.md](khung-hinh.md) | Vùng an toàn, chữ trên hình, logo, kiểm trước khi đăng |
| `scripts/cong_cu.py` | Giọng, độ sâu ảnh, kiểm phim, nén, gắn logo. Chạy không tham số để xem lệnh |
| `scripts/nhac_cu.py` | Đàn, trống, chiêng, đục đá, gió, chuông, sóng: tổng hợp bằng code |
| `scripts/moc.py` | Đổi giây trong file giọng sang giây phim |
| `tai-san/` | Phông, logo, chữ ký, nhạc, ảnh dùng chung ([nguồn](tai-san/NGUON.md)) |

## Cài một lần

```
python3 -m venv ~/.venv-thisu && source ~/.venv-thisu/bin/activate
pip install -r .claude/skills/chung/requirements.txt
```

Cần thêm `ffmpeg`. Hai skill `do-hoa-3d` và `do-hoa-thuy-mac` cần Node.js 22.19 trở lên; `do-hoa-thuy-mac` cần thêm `gcc` và `git`. Trên web của Claude thì dùng `pip install --break-system-packages`. Model độ sâu (99 MB) và nghe tiếng Việt (60 MB) tự tải lần đầu.

Đang có sẵn `opencv-python` hoặc `opencv-python-headless` thì gỡ ra trước rồi cài `opencv-contrib-python-headless`: hai bản cài chồng nhau sẽ hỏng.

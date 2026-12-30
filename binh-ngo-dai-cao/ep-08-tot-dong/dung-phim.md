# Dựng tập 8: Tốt Động, chờ tiếng pháo

Phim dọc 1080×1920, 24 fps, 193 giây, 50 cảnh. Toàn bộ là tranh tách lớp, máy quay di chuyển. **Không dùng ảnh thành video**: đã thử bằng Kling, người dùng không duyệt.

## Dựng lại từ đầu

Trong thư mục này, với `S=../../.claude/skills`:

```
python3 chuan_bi.py                                              # ghép giọng, ghi mốc
python3 tl.py                                                    # xem mốc
python3 canh3d.py && python3 $S/graphics-3d/scripts/dung.py xay out/3d      # tách 37 ảnh, khoảng 10 phút
python3 $S/video-poem-commentary/scripts/ve3d.py het             # vẽ khung 3D
python3 $S/video-poem-commentary/scripts/dung.py tieng
python3 $S/video-poem-commentary/scripts/dung.py xuat Binh-Ngo-dai-cao-tap-8.mp4
```

Cần có sẵn trong `audio/` (không commit): `A.mp3`, `B.mp3`, `D.mp3` (mã ở [kich-ban.md](kich-ban.md)), `tho.mp3` (là `bndc-5.mp3` của người dùng) và các file dưới đây.

## Nhạc và tiếng động

ElevenLabs, flow `RnbLAgziOSyHxHtqLyKr`, 30/12/2026.

| File | Generation | Dùng ở |
| --- | --- | --- |
| `nhac-xuong.mp3` (56 giây) | `Yh9PsYjkSZCsV0Hk3XYM` | Cả phần xướng, câu chốt |
| `nhac-ke.mp3` (62 giây) | `BlOkT0R1Xeoa5cHkI0o2` | Bốn hồi kể |
| `quan-reo.mp3` | `VtJSGoArBq718WvzzQVp` | Voi xông ra, phục binh đứng dậy |
| `quan-reo-xa.mp3` | `zYo1t2Xd4dOJKw6tkpNw` | Lớp xa |
| `voi.mp3` | `Ue9DFqqjf7qX0kXeWC9S` | Voi rống |
| `phao.mp3` | `mm3oaK0ly6QQEyU1ExfY` | Tiếng pháo hiệu |
| `mua.mp3` (22 giây, nối vòng) | `FN9GGiLJOU5hQ4dpAJrg` | Từ lúc qua sông tới hết trận |

## Quyết định về hình

- **Bản đồ trận là một bức tranh** (`ba-duong`), bốn lần dùng: ba đường quân Minh, đường lui về Cao Bộ, mũi đánh vòng sau lưng, phục binh từ các phía. Đoàn đuốc do code vẽ, đường đi nằm trong `D1_`, `D2_`, `D3_`.
- **Tiếng pháo:** mốc `NO` trong `tl.py`. Pháo loé, khói, rung, rồi 3,9 giây không có lời. Đừng rút ngắn khoảng lặng này.
- **Phục binh:** `nam-co` (cuối tập 7) và `dung-day` cùng một cánh đồng, cùng chỗ đặt máy, cắt thẳng sang nhau.
- **Lửa trại sáng lên quanh thành** ở câu chốt: `vay-toi` là `vay-thanh` đã dập lửa bằng code, chồng mờ sang bản có lửa đúng lúc đọc "kẻ bị vây".
- Ảnh ngày đổi thành đêm hoặc trời mưa bằng tham số `dem` của hàm `dat`. Chỉ hạ gamma thì ảnh ngả cam, không ra đêm.
- Ảnh video cũ của người dùng có chữ in sẵn (tên trận, chữ Hán trên cờ): đã xoá bằng code. Cảnh cuối cắt từ ảnh Lý Lượng, bỏ phần có người.

- **Dải nền của chữ phải vào cùng lúc với cảnh.** Cảnh cắt thẳng thì chữ không được hiện trước mốc cắt, kẻo tối sầm vài khung trên cảnh cũ.

## Đã kiểm

30/12/2026, trên file xuất ra:

- Dài 193 giây, −14,2 LUFS, đỉnh −1,8 dBFS. Đủ 4.633 khung.
- Máy nghe lại cả phim: lời kể khớp kịch bản. Máy nghe nhầm ở vài chữ ngân dài khi xướng và tên riêng ("Lý Triện", "Đinh Lễ"); cần người nghe lại.
- Giọng hơn nền ít nhất 6,8 dB ở mọi phần có lời kể. Riêng ba câu hịch cách 3 dB, cố ý cho hùng.
- Quét từng khung: chỗ hình đổi đột ngột duy nhất ngoài lúc cắt cảnh là tiếng pháo ở 71,1 giây.
- Màu theo bảng màu: 15 trong 17 ảnh của tập đạt, sắc lệch 0,5–3,2. `ngua-khong-chu` và `tran-hiep` tối hơn chuẩn, giữ vậy vì là cảnh khép và cảnh trời mưa.

Chờ người dùng nghe: "Canh năm" ở giây đầu, "chông sắt", "nhúc nhích".

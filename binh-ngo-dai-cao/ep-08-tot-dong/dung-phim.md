# Dựng tập 8: Tốt Động, chờ tiếng pháo

Phim dọc 1080×1920, 24 fps, 193 giây, 49 cảnh. Toàn bộ là tranh tách lớp, máy quay di chuyển. **Không dùng ảnh thành video**: đã thử bằng Kling, người dùng không duyệt.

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

Cần có sẵn trong `audio/` (không commit): `ke.mp3` (mã ở [kich-ban.md](kich-ban.md)), `tho.mp3` (là `bndc-5.mp3` của người dùng) và các file dưới đây.

## Nhạc và tiếng động

ElevenLabs, flow `RnbLAgziOSyHxHtqLyKr`, 30/12/2026.

| File | Generation | Dùng ở |
| --- | --- | --- |
| `nhac-thang.mp3` (52 giây, La trưởng, 108 nhịp) | `wtHbqYDJxvJ2iluAeLQT` | Từ lúc phục binh tràn ra tới hết phần xướng, câu chốt |
| *không dùng nữa* | `Yh9PsYjkSZCsV0Hk3XYM` | Nhạc xướng bản 1, Rê thứ, nghe bi |
| `nhac-ke.mp3` (62 giây) | `BlOkT0R1Xeoa5cHkI0o2` | Bốn hồi kể |
| `quan-reo.mp3` | `VtJSGoArBq718WvzzQVp` | Voi xông ra, phục binh tràn ra, mỗi chỗ một lần |
| `voi.mp3` | `Ue9DFqqjf7qX0kXeWC9S` | Voi rống |
| `phao.mp3` | `mm3oaK0ly6QQEyU1ExfY` | Tiếng pháo hiệu |
| `mua.mp3` (22 giây, nối vòng) | `FN9GGiLJOU5hQ4dpAJrg` | Từ lúc qua sông tới hết trận |

## Quyết định về hình

- **Bản đồ trận là một bức tranh** (`ba-duong`), ba lần dùng: ba đường quân Minh, đường lui về Cao Bộ, mũi đánh vòng sau lưng. Đoàn đuốc do code vẽ, đường đi nằm trong `D1_`, `D2_`, `D3_`.
- **Tiếng pháo:** mốc `NO` trong `tl.py`. Pháo loé, khói, rung, rồi 3,9 giây không có lời. Đừng rút ngắn khoảng lặng này.
- **Phục binh:** `nam-co` (cuối tập 7) và `dung-day` cùng một cánh đồng, cùng chỗ đặt máy, cắt thẳng sang nhau.
- **Lửa trại sáng lên quanh thành** ở câu chốt: `vay-toi` là `vay-thanh` đã dập lửa bằng code, chồng mờ sang bản có lửa đúng lúc đọc "kẻ bị vây".
- Ảnh ngày đổi thành đêm hoặc trời mưa bằng tham số `dem` của hàm `dat`. Chỉ hạ gamma thì ảnh ngả cam, không ra đêm.
- Ảnh video cũ của người dùng có chữ in sẵn (tên trận, chữ Hán trên cờ): đã xoá bằng code. Cảnh cuối cắt từ ảnh Lý Lượng, bỏ phần có người.

- **Dải nền của chữ phải vào cùng lúc với cảnh.** Cảnh cắt thẳng thì chữ không được hiện trước mốc cắt, kẻo tối sầm vài khung trên cảnh cũ.

- **Mốc hình và mốc lời tách riêng** trong `tl.py`. Mốc hình là số cố định của khung đã vẽ; mốc lời là `CAU`, mỗi câu một số. Thu lại giọng thì chỉ chỉnh `CAU`, hầu như không phải vẽ lại khung.

## Bản 2: sửa theo người dùng, 31/12/2026

| Người dùng nghe thấy | Nguyên nhân | Đã sửa |
| --- | --- | --- |
| "Canh năm" có tiếng rè | Tiếng dế tạo bằng code, ba vệt 3,9–4,75 kHz nhấp nháy | Bỏ hẳn |
| Đoạn Đinh Lễ đổi hẳn giọng | Thu ba khối, chín chỉ dẫn; khối này cao 242–267 Hz, cả bài 139 Hz | Thu lại một lần, một chỉ dẫn |
| Tốt Động, Chúc Động giật, như bị lặp | Câu hai chữ, chèn lặng, bốn lớp quân reo cùng một file | Một câu liền, một tiếng reo; bỏ cảnh bản đồ 0,6 giây |
| "Kẻ bị vây", "ông gọi hắn" bị giật | Lặng 0,49 giây chèn giữa câu, dấu phẩy giữa chủ và vị ngữ | Viết liền, lặng chỉ nằm giữa hai câu |
| Nhạc xướng thê thảm | Prompt ghi "D minor, grave, solemn, cello, oboe"; nền trầm giọng Rê | Nhạc khải hoàn La trưởng, tắt nền trầm |

Luật và lệnh kiểm tương ứng đã ghi vào skill: `giong-doc.md`, `am-thanh.md`, `cong_cu.py deu`, `cong_cu.py nhac`, `moc.dat_cau`, `moc.kiem_giat`.

## Đã kiểm

31/12/2026, trên file xuất ra (bản 2):

- Dài 193 giây, −14,1 LUFS, đỉnh −1,8 dBFS. Đủ 4.633 khung, giải mã sạch.
- Máy nghe lại cả phim: lời kể khớp kịch bản. Máy nghe nhầm ở vài chữ ngân dài khi xướng và tên riêng ("Lý Triện", "Đinh Lễ"); cần người nghe lại.
- `deu`: 35 câu, cao độ 119–182 Hz, ĐỀU. Giọng hơn nền ít nhất 7,3 dB ở mọi phần.
- Quét từng khung: chỗ hình đổi đột ngột duy nhất ngoài lúc cắt cảnh là tiếng pháo ở 71,1 giây.
- Màu theo bảng màu: 15 trong 17 ảnh của tập đạt, sắc lệch 0,5–3,2. `ngua-khong-chu` và `tran-hiep` tối hơn chuẩn, giữ vậy vì là cảnh khép và cảnh trời mưa.

Chờ người dùng nghe: giọng kể mới và nhạc phần xướng.

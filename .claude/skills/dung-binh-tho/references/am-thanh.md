# Tiếng

`am.py` mở đầu bằng `from tieng import *`. Có sẵn `ST`, `SB`, `DUR` từ `tl.py`.

| Hàm | Làm gì |
| --- | --- |
| `giong(thơ, bình)`, `seg(file, segs, dB)` | Ghép giọng. Thơ có vang nhẹ, bình khô. Giọng bình thường nhỏ hơn, cần tăng khoảng 6 dB |
| `mus(a,b,f,g,fi,fo)` | Nhạc `tai-san/nhac.mp3` từ giây a tới b, đặt vào giây f, âm lượng g |
| `drone([mốc],[mức])` | Nền trầm liên tục, để không có chỗ câm |
| `dan([(giây,'D'),...])` | Đàn tranh. Nốt: D F G A C d a f |
| `vuot(giây)` | Vuốt dây, dùng ngay trước khi vào thơ |
| `trong([(giây,tần số,lượng)])` | 42–46 trống lớn ở chữ chốt, 50–60 nhịp chuyển cảnh |
| `gio([(giây,dài,lượng)])` | Tiếng gió chuyển cảnh, đặt sớm hơn 0,1–0,2 giây |
| `duc_da(giây)` | Đục đá khi khắc chữ |
| `put(fx, âm, giây, g, pan)` | Đặt âm tự làm. `load(file)` đọc file ngoài |
| `xuat(v, {phần:(từ,tới)}, ha=, nen=, dong=)` | Trộn, đưa về −14 LUFS |

## Nhạc nền (46 giây)

| Giây trong file | Dùng cho |
| --- | --- |
| 0–10 | Hook, mở có trống |
| 19,9–29 | Vào thơ |
| 28,9–39 | Cao trào |
| 38–46 | Kết, lắng xuống |

Nhạc tạo bằng ElevenLabs. Bài mới nên cùng chất: đàn tranh, trống, không lời.

## Cân bằng

- Người dùng từng chê nhạc lấn giọng. Mục tiêu: giọng hơn nền **ít nhất 5 dB**, tốt nhất 7–12 dB.
- To quá thì hạ `nen` (0,95 xuống 0,78) hoặc tăng mức hạ trong `ha`.
- Trống chỉ ở 5–8 chữ quan trọng nhất. Chữ nào cũng trống thì không chữ nào nổi.
- Chỗ buồn nhất: để gần như im, một tiếng đàn.

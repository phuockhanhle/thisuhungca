# Tiếng của video bình thơ

Nguyên tắc cân bằng và nhạc nền: [shared/am-thanh.md](../../shared/am-thanh.md).

`am.py` mở đầu bằng `from tieng import *`. Có sẵn `ST`, `SB`, `DUR` từ `tl.py`.

| Hàm | Làm gì |
| --- | --- |
| `giong(thơ, bình)`, `seg(file, segs, dB)` | Ghép giọng. Thơ có vang nhẹ, bình khô. Giọng bình thường nhỏ hơn, cần tăng khoảng 6 dB |
| `mus(a,b,f,g,fi,fo)` | Nhạc từ giây a tới b, đặt vào giây f, âm lượng g |
| `drone([mốc],[mức])` | Nền trầm liên tục, để không có chỗ câm |
| `dan([(giây,'D'),...])` | Đàn tranh. Nốt: D F G A C d a f |
| `vuot(giây)` | Vuốt dây, dùng ngay trước khi vào thơ |
| `trong([(giây,tần số,lượng)])` | 42–46 trống lớn ở chữ chốt, 50–60 nhịp chuyển cảnh |
| `gio([(giây,dài,lượng)])` | Tiếng gió chuyển cảnh, đặt sớm hơn 0,1–0,2 giây |
| `duc_da(giây)` | Đục đá khi khắc chữ |
| `put(fx, âm, giây, g, pan)` | Đặt âm bất kỳ: `gong()`, `keng()`, `lap_lanh()` trong `nhac_cu.py`, hoặc `load(file)` |
| `xuat(v, {phần:(từ,tới)}, ha=, nen=, dong=)` | Trộn, đưa về −14 LUFS, in chênh lệch giọng và nền |

Trước khi trộn, `tieng.py` tự chặn nếu `SB` có đoạn chèn lặng vào giữa câu.

Nền to quá thì hạ `nen` (0,95 xuống 0,78) hoặc tăng mức hạ trong `ha`.

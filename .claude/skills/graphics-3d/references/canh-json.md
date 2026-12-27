# canh.json của cảnh 3D

Hai mẫu chạy được ngay với ảnh trong repo: `examples/bay-va-lop.json` (bay, tách lớp, khắc bia) và `examples/kiem-hoa-but.json` (mưa, đèn, hạt).

## Khoá chung

| Khoá | Ý nghĩa |
| --- | --- |
| `thoi_luong`, `fps` | Độ dài (giây), khung mỗi giây (mặc định 24) |
| `kho_anh` | Thư mục ảnh khác, tính từ gốc repo. Máy tìm ở `DU_AN/images` trước, rồi kho này, rồi kho chung |
| `bang_mau` | File `bang-mau.json` của skill `graphics-image`, tính từ thư mục dự án |
| `mau` | Sửa từng màu: `giay`, `suong`, `troi`, `nuoc`, `muc`, `sang` (mã hex) |
| `hat_giong` | Đổi số để có cách rải núi, bụi khác |
| `canh` | Danh sách cảnh. Mỗi cảnh có `kieu`, `den` (giây kết thúc), `vao` |
| `vao` | Cách chuyển vào cảnh: `{"kieu": "mo" hoặc "muc" hoặc "vang" hoặc "cat", "dai": 0.8}`. Nằm vắt qua mốc, nửa trước nửa sau |

**Giờ trong `may` tính từ đầu cảnh. Mọi giờ khác tính theo phim.**

## `lop`: tách lớp một ảnh

| Khoá | Ý nghĩa |
| --- | --- |
| `anh`, `lop` | Tên ảnh, số lớp tối đa (mặc định 3) |
| `may` | `[[giây, ngang, dọc, tiến, xoay ngang, ngẩng], ...]`. Ngang: + sang phải. Tiến: 0 là đúng ảnh gốc, 1 là vào rất gần. Hai số cuối bỏ được |
| `bam` | 1: máy quay luôn hướng về chủ thể (mặc định). 0: nhìn thẳng |
| `tieu` | Độ sâu của chủ thể mà máy quay hướng về, 0 xa tới 1 gần (mặc định 0,6) |
| `suong`, `toi` | Sương giữa các lớp (0,1–0,5); làm tối cả cảnh (0–1) |
| `vai` | Mức gợn của vải đỏ (mặc định 1, tắt bằng 0) |
| `den_sang` | Đèn lập loè, tối đa 4: `[[x, y, bán kính, mức], ...]`, x y từ 0 tới 1 tính từ góc trên trái của **ảnh** |

## `bay`: bay xuyên cảnh

| Khoá | Ý nghĩa |
| --- | --- |
| `may` | `[[giây, x, cao, z, xoay ngang, ngẩng], ...]`. Bay về phía trước là z **giảm**. Độ cao 10–35 |
| `tam` | Từng vật: `tranh`, `x`, `z`, `cao`, tuỳ chọn `lat`, `sang`, `y`, `di: [tốc độ]` (thuyền trôi và nhấp nhô) |
| `rai` | Rải ngẫu nhiên hai bên: `tranh` (danh sách), `so`, `z: [từ, tới]`, `trong` (lối đi ở giữa), `rong`, `cao: [thấp, cao]` |
| `mat` | `nuoc` phản chiếu (mặc định) hoặc `suong` |
| `mat_troi`, `mau_mat_troi`, `nang` | `[góc ngang, góc cao, cỡ]` độ; mã hex; mức ánh nắng |
| `troi`, `mau_troi`, `mau_suong`, `mau_nuoc` | Ảnh trời hoặc mã hex |
| `suong` | Độ dày sương, 0,0015–0,004. Nền sáng dùng số nhỏ |
| `song` | Mức sóng (mặc định 1) |

## `khac`: chữ khắc

`anh`, `may: [[giây, phóng, x, y], ...]`, `mau_chu`, `toi`, và `chu: [{"c", "x", "y", "co", "luc", "dai", "phong"}, ...]`. `x`, `y` là tâm chữ, 0–1. Cả một cụm quốc ngữ khắc từ trái sang; mỗi chữ Hán một mục, khắc từ trên xuống. Tối đa 48 mục. `phong` là `SC` hoặc `Han`, để trống thì tự chọn.

## `hat`: hạt tạo hình, phủ lên cảnh bất kỳ

`tu`, `den`, `hinh` (danh sách `{"chu"}` hoặc `{"anh"}`, kèm `co`, `x`, `y` theo điểm ảnh), `moc` (giây bắt đầu đổi sang hình kế tiếp), `doi` (một lần đổi mất mấy giây), `vo` (giây vỡ tan), `mau`, `nen` (làm tối phía sau).

Hình phải đứng yên ít nhất 1 giây để người xem nhận ra. Ảnh cho hạt: nét sáng trên nền đen, có viền và gân thì mới ra nét.

## `vfx`

Mỗi mức là một số, hoặc các mốc `[[giây, mức], ...]`.

| Khoá | Ý nghĩa |
| --- | --- |
| `bui`, `tan_lua`, `mua` | Bụi vàng, tàn lửa bay lên, mưa |
| `tia`, `nguon_tia` | Tia nắng, `[x, y]` từ góc trên trái. Chỉ hợp cảnh tối có một nguồn sáng |
| `loe`, `rung` | `[[giây, mức], ...]` cú loé sáng, cú rung máy |
| `quang`, `nguong_sang` | Quầng quanh chỗ sáng và ngưỡng bắt đầu có quầng |
| `toi_goc`, `van_giay` | Tối bốn góc, vân giấy |
| `mo_tu_den`, `tat_ve_den` | `true` để mở và kết bằng màn đen |

## `chu`

`dong` (1–2 dòng), `vao` (giây từng chữ) hoặc `tu` và `den` để chia đều, `ra`, `y`, `co`, `mau` (`sang` hoặc `muc`), `nen: true` để có dải nền phía sau, `phu` (dòng phiên âm nhỏ).

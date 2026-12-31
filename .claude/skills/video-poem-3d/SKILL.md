---
name: video-poem-3d
description: Dựng video dọc chỉ đọc thơ, trên nền tranh chuyển động 3D và VFX (ảnh tách lớp, khắc bia, hạt vàng, lửa khói, sét), cho kênh Thi Sử Hùng Ca. Dùng khi người dùng muốn video đọc thơ sử thi, thơ chiến trận, hịch, cáo, thơ có nhân vật, hoặc video thơ hoành tráng, không có lời bình. Không dùng khi cần lời bình (video-poem-commentary) hoặc tranh mực tĩnh lặng (video-poem-ink-wash).
---

# Video đọc thơ, đồ hoạ 3D

Chỉ có thơ và hình. Không lời dẫn, không giảng giải. Dài 20–60 giây.

Hình do skill `graphics-3d` dựng, ảnh do `graphics-image` xin từ ChatGPT: **đọc hai skill đó khi tới bước của chúng**. Skill này lo ý tưởng, lời, giọng, nhịp, cổng duyệt và xuất phim.

## Nguyên tắc

1. **Một bài, một ẩn dụ.** Tìm chỗ bài thơ *đổi trạng thái* rồi cho hình đổi theo. *Truyền Đăng*: "yển vũ, tu văn" thì kiếm hoá thành bút. Không có ẩn dụ thì chưa dựng.
2. **Màu theo ý thơ,** không mặc định lửa đỏ chiến trường. Thơ thái bình đi từ đêm sang bình minh.
3. **Bối cảnh lấy từ bài thơ,** không lấy từ mẫu hay từ phim trước. Bảng "Từ bài thơ ra cảnh" trong `graphics-3d`.
4. **Một phim, một chất liệu.** Có tranh thì mọi cảnh là tranh, code chỉ thêm chuyển động. Bảng cảnh ghi rõ mỗi cảnh dùng ảnh nào; cảnh chưa có ảnh là cảnh chưa xong.
5. **Duyệt rẻ trước, xuất đắt sau.** Bốn cổng dưới đây.

## Bốn cổng duyệt

| Cổng | Đưa người dùng xem | Được duyệt mới làm |
| --- | --- | --- |
| 1. Lời và ý tưởng | Lời chốt, dị bản, nguồn, ẩn dụ, bảng cảnh (câu → hình → kiểu cảnh → chuyển động) | Thu giọng |
| 2. Giọng | Hai bản đọc; người dùng chọn **bằng tai** | Xin ảnh |
| 3. Khung tĩnh | `so.jpg`: mọi cảnh xếp cạnh nhau, không cảnh nào lệch. Kèm `xem.jpg`: mỗi cảnh 2–3 khung, có chữ thật | Trộn tiếng, xuất |
| 4. Phim | File đã nén, kèm điều chưa kiểm được | Đăng |

## Quy trình

`$D` là `python3 .claude/skills/graphics-3d/scripts/dung.py`, `$V` là `.claude/skills/video-poem-3d/scripts`, `$C` là `.claude/skills/shared/scripts/cong_cu.py`.

1. **Chốt lời.** Đối chiếu nguyên văn ít nhất hai nguồn, ghi dị bản, ghi ai dịch.
2. **Giọng.** Cả bài đọc một lần. Cách thu, lấy mốc chữ: [shared/giong-doc.md](../shared/giong-doc.md). Cần thời gian cho hình thì chèn lặng giữa **hai câu trọn vẹn** (không vào trong câu) bằng `tieng.doan_giong`, không kéo giãn giọng.
3. **Tra trang phục, vũ khí, kiến trúc đúng thời,** lưu nguồn. Rồi mới xin ảnh.
4. **Ảnh** theo `graphics-image`. Rút bảng màu trước, dùng chung cho mọi ảnh và cho `canh.json`.
5. **Dựng cảnh** theo `graphics-3d`. Mốc `vao` của chữ là mốc giọng cộng giây đặt giọng. Đầu cảnh đặt sớm hơn chữ đầu của câu khoảng 0,3 giây.
6. **Tiếng:** `python3 $V/tieng.py <dự-án> --giong tho.mp3 --luc 1.2`, rồi `$D xay <dự-án>` một lần để trang nhận file tiếng. Trống, chiêng, đục đá, gió, lửa, sấm tự đặt theo `rung`, `loe`, `khac`, `vao`, `co`, `lua`, `set`. Chỉnh tay bằng khoá `tieng` trong `canh.json` (xem đầu file `tieng.py`).
7. **Xuất, gắn logo:** một lệnh `python3 <gốc repo>/render.py <dự-án>` làm hết (thêm `--nhap` để xem nháp). Hoặc từng bước:

   ```
   $D so <dự-án>                              # còn cảnh lệch thì xuat không chạy
   $D xuat <dự-án> phim.mp4
   python3 $C logo phim.mp4 dang.mp4          # phim nền giấy sáng thì thêm --sang
   ```
8. **Kiểm** theo [shared/khung-hinh.md](../shared/khung-hinh.md).

## Nhịp

| Phần | Giây | Hình |
| --- | --- | --- |
| Mở | 0–2 | Khung đầu đã chuyển động. Không mở từ màn đen dài |
| Thơ | theo giọng | Mỗi câu hoặc cặp câu một cảnh, 3–6 giây. Xen cảnh rộng với cảnh gần |
| Cao trào | 2–4 | Chỗ ẩn dụ đổi trạng thái: `hat`, `khac`, hoặc `rung` cộng `loe`. **Một lần** |
| Lặng | 0,5–1 | Trước câu quan trọng nhất: hình gần đứng yên, nền gần im |
| Kết | 2–3 | Tên bài, tác giả. Chữ ký do lệnh `logo` nối |

Làm bằng OpenMontage thì đọc [references/openmontage.md](references/openmontage.md).

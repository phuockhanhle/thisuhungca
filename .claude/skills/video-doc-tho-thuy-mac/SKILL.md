---
name: video-doc-tho-thuy-mac
description: Dựng video dọc chỉ đọc thơ, trên nền tranh thuỷ mặc loang mực, cho kênh Thi Sử Hùng Ca. Giọng đọc cả bài, thơ hiện từng chữ, núi sông thấm ra từ nét bút đúng lúc đọc tới. Dùng khi người dùng muốn video đọc thơ, ngâm thơ, thơ thiền, thơ phong cảnh, kiểu tranh mực. Không dùng khi cần lời bình (video-binh-tho) hoặc cảnh người, trận đánh, 3D (video-doc-tho-do-hoa).
---

# Video đọc thơ, tranh thuỷ mặc

Chỉ có thơ. Không lời dẫn, không giảng giải. Dài 12–40 giây. Hợp với bài ngắn, tĩnh, có phong cảnh: thơ thiền, thơ thu, thơ đề núi.

Hình do skill `do-hoa-thuy-mac` vẽ: **đọc skill đó trước khi sửa `canh.json`**. Skill này lo lời, giọng, nhịp và xuất phim.

## Quy trình

`$T` là `.claude/skills/do-hoa-thuy-mac/scripts`, `$V` là `.claude/skills/video-doc-tho-thuy-mac/scripts`, `$C` là `.claude/skills/chung/scripts/cong_cu.py`.

1. **Chốt lời thơ.** Đối chiếu nguyên văn ít nhất hai nguồn, ghi tác giả, người dịch, dị bản. Người dùng duyệt rồi mới thu giọng: đổi lời sau đó là làm lại gần hết.
2. **Quyết định nét bút hoá thành gì ở câu cuối** (cành mai, mái chùa, sườn núi). Nói ý này với người dùng trong một câu trước khi vẽ.
3. **Giọng:** cả bài đọc một lần, một sắc thái. Cách thu và lấy mốc chữ: [chung/giong-doc.md](../chung/giong-doc.md). Hai bản đọc, người dùng chọn bằng tai.
4. **Xếp nhịp.** Đặt giọng vào khoảng giây 3, sau giọt mực. Trong `canh.json`: `vao` của mỗi đoạn thơ là mốc chữ cộng giây đặt giọng; mốc giây trên `duong` cho ngòi bút tới núi **ngay trước** câu nói về núi đó.
5. **Vẽ và chụp thử** theo skill `do-hoa-thuy-mac`, tới khi mọi khung đều ổn.
6. **Tiếng:** `python3 $V/tieng.py <dự-án> --giong tho.mp3 --luc 3.0`, rồi chạy lại `python3 $T/dung_tranh.py <dự-án>` một lần để trang nhận file tiếng.
7. **Xuất, gắn logo:**

   ```
   cd <dự-án>
   npx --yes hyperframes@0.10.71 render . --fps 24 --crf 15 -o goc.mp4 --no-browser-gpu
   python3 $C logo goc.mp4 dang.mp4 --sang
   ```

   Máy 2 nhân không GPU: 16 giây phim mất khoảng 7 phút, chạy với giới hạn thời gian dài. Máy có GPU thì bỏ `--no-browser-gpu`.
8. **Kiểm** theo [chung/khung-hinh.md](../chung/khung-hinh.md).

## Nhịp

| Phần | Giây | Hình |
| --- | --- | --- |
| Mở | 0–3 | Giọt mực rơi ngay giây đầu, vết loang nở ra |
| Thơ | theo giọng | Mỗi lần một cặp câu, 2 dòng. Đoạn trước tắt hẳn rồi đoạn sau mới hiện |
| Câu cuối | thêm 1–2 giây lặng | Nét bút dừng, hình chốt hiện ra, màu nhấn duy nhất xuất hiện |
| Tên bài, dấu triện | 2–3 giây | Đứng yên |
| Chữ ký | 3 giây | Lệnh `logo` tự nối |

Bài dài quá 8 câu thì chia hai phần, hoặc chuyển sang `video-doc-tho-do-hoa`: bức cuộn rộng tối đa 8192 điểm ảnh.

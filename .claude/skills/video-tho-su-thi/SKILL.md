---
name: video-tho-su-thi
description: Dựng video dọc cho thơ, hịch, cáo và truyện cổ Việt Nam bằng three.js + GSAP + HyperFrames, giọng ElevenLabs khớp từng chữ. Dùng khi làm hoặc sửa một tập của kênh Thi Sử Hùng Ca, khi cần cảnh bay xuyên 3D, ảnh nổi 2.5D, chữ Hán khắc đá, hạt tạo hình, hoặc khi OpenMontage cần một cảnh three.js tự viết.
---

# Video thơ sử thi

AI chỉ vẽ ảnh tĩnh, đọc giọng và làm nhạc. Chuyển động, ánh sáng, khói lửa, máy quay do code vẽ, nên sửa được từng chi tiết. Bản mẫu chạy được: `vi-du/truyen-dang/`.

## Nguyên tắc

1. **Một bài, một ẩn dụ.** Tìm chỗ bài thơ *đổi trạng thái* rồi cho hình đổi theo. *Truyền Đăng*: "yển vũ, tu văn" → kiếm hoá thành bút. Không có ẩn dụ thì chưa dựng.
2. **Màu theo ý thơ,** không mặc định lửa đỏ chiến trường. Thơ thái bình đi từ đêm sang bình minh.
3. **Duyệt rẻ trước, xuất đắt sau.** Người dùng duyệt ở bốn cổng dưới đây. Không xuất cả phim khi chưa qua cổng 3.
4. **Mỗi cảnh một file.** Sửa cảnh nào xuất lại cảnh đó.
5. **Khung hình chỉ phụ thuộc vào `t`.** Không đồng hồ thật, không `Math.random()`.

## Quy trình

| Cổng | Đưa người dùng xem | Được duyệt mới làm |
|---|---|---|
| 1. Lời và ý tưởng | Lời chốt, dị bản, nguồn, ẩn dụ, bảng cảnh (câu → hình → chuyển động) | Tạo giọng |
| 2. Giọng | Hai bản đọc; người dùng chọn **bằng tai** | Tạo ảnh |
| 3. Phim nháp | Giọng thật + mỗi cảnh 1–2 khung tĩnh, khổ 540×960, ghép theo đúng mốc | Dựng chuyển động |
| 4. Từng cảnh | Từng file cảnh ngắn | Ghép, trộn tiếng, xuất bản cuối |

1. **Chốt lời.** Đối chiếu nguyên văn ít nhất hai nguồn, ghi dị bản, ghi ai dịch. Đổi lời sau bước này là làm lại gần hết.
2. **Giọng.** Xem `references/am-thanh.md`. Lấy mốc từng chữ, rồi xếp từng câu lên trục thời gian; chèn lặng *giữa* câu, không kéo giãn giọng.
3. **Tra trang phục, vũ khí, kiến trúc đúng thời,** lưu nguồn. Rồi mới viết câu lệnh ảnh.
4. **Ảnh.** Nhiều vật nhỏ (đảo, thuyền, lính) đặt chung một bảng nền trong suốt rồi tách bằng `scripts/tach_anh.py`, rẻ hơn tạo từng ảnh. Dùng chung một câu tả chất liệu và một hướng sáng cho mọi ảnh.
5. **Dựng cảnh.** Chọn cách A, B, C, D trong `references/ky-thuat-canh.md`.
6. **Chụp thử** ở lúc nhiều thứ trên màn hình nhất và ở giữa mỗi lần chuyển cảnh: `npx hyperframes snapshot . --at 0.8,3.6,8.6`.
7. **`npx hyperframes check .` phải sạch lỗi thật** trước khi xuất (xem Bẫy).
8. **Xuất:** `npx hyperframes render . --fps 24 --crf 15 -o phim.mp4`, rồi `scripts/soat_phim.py phim.mp4 soat.jpg` và nhìn tấm ảnh ghép.
9. **Nén:** `ffmpeg -i phim.mp4 -c:v libx264 -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart dang.mp4`

## Chữ trên hình (1080×1920)

- **Vùng an toàn cho cả TikTok, Reels và Shorts: x 120–880, y 300–1240.** Riêng TikTok: x 120–950, y 250–1240. Đo bằng HyperFrames 0.10.71; đo lại khi nền tảng đổi giao diện.
- Tối đa 2 dòng chính và 1 dòng phiên âm. Dòng chính 80–90 px, phiên âm từ 45 px.
- Chữ không theo giọng: giữ ít nhất 0,5 giây + 0,3 giây mỗi từ.
- Phông phải đủ dấu tiếng Việt. Đã thử tốt: Bona Nova SC (dáng khắc đá), Cormorant Garamond. Chữ Hán phồn thể: LXGW WenKai TC, chỉ lấy các tệp con chứa chữ cần dùng.
- Khi từng từ hiện dần, dòng canh giữa trông lệch. Hiện cả dòng rồi *sáng dần* từng từ sẽ yên mắt hơn.

## Bẫy đã gặp

| Hiện tượng | Nguyên nhân và cách sửa |
|---|---|
| Xuất phim tự huỷ sau khoảng 1 phút | Chạy bằng `&` trong shell rồi shell thoát. Giữ tiến trình cha sống, hoặc dùng `--background` |
| `check` báo lỗi `requestanimationframe_in_composition` ở `three.module.js` | Báo nhầm: nằm trong thư viện, cảnh không gọi tới. Lỗi ở tệp *của mình* thì phải sửa |
| Vàng cháy thành vàng chanh | Bộ đệm 8 bit bị tràn. Dùng `HalfFloatType`, nén vùng sáng theo kênh lớn nhất rồi mới pha về trắng ấm |
| Mặt trời xám sau khối hạt | Lớp nền tối phủ lên vùng đã tràn trắng. Cho mặt trời mọc sau khi hạt tan |
| Đèn, hạt thành vệt khổng lồ trong bóng nước | `gl_PointSize` tính theo pixel, bộ đệm phản chiếu nhỏ hơn. Nhân tỉ lệ khi vẽ lượt phản chiếu |
| Núi vỡ hạt khi máy bay sát | Tấm tranh quá gần. Mờ dần khi cách dưới 24 đơn vị và cho đường bay vòng qua |
| Lửa lơ lửng cạnh đỉnh núi | Đừng đoán toạ độ. Tìm điểm cao nhất từ kênh trong suốt lúc tải ảnh |
| Đảo lộ là miếng bìa khi nhìn từ trên | Tấm tranh chỉ hợp góc ngẩng dưới khoảng 15°. Nhìn từ trên thì cần khối 3D thật (Blender, GLB) |
| Nhấp nháy, thiếu ảnh khi xuất | Dùng số ngẫu nhiên có hạt giống; báo sẵn sàng qua `window.__hf.buildReady` |

## Trước khi giao

- [ ] `hyperframes check` không còn lỗi thật, chữ trong vùng an toàn
- [ ] `soat_phim.py`: khung nhảy đột ngột chỉ trùng cú loé cố ý, độ lớn quanh −14 LUFS
- [ ] Người dùng đã nghe bằng tai. Máy chép lời chỉ bắt được sai chữ, không bắt được sai sắc thái
- [ ] Đúng tác giả, người dịch; có ghi dị bản, giai thoại
- [ ] Nói rõ chi tiết nào phỏng dựng; bật nhãn nội dung AI

## Dùng cùng OpenMontage

Xem `references/openmontage.md`.

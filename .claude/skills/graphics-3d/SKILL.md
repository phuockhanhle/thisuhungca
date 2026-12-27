---
name: graphics-3d
description: Biến ảnh phẳng thành cảnh 3D chuyển động bằng three.js và VFX, chỉ cần một file canh.json. Tự tách ảnh ChatGPT thành nhiều lớp cho máy quay đi xuyên qua, bay qua vịnh núi có mặt nước phản chiếu, khắc chữ lên bia đá, hạt vàng tụ thành hình, mưa, tàn lửa, tia nắng, chuyển cảnh mực loang. Dùng khi cần ảnh nổi 3D, video 3D từ ảnh, bay xuyên cảnh, parallax, hiệu ứng VFX, particle, chữ khắc đá.
---

# Đồ hoạ 3D: three.js + VFX + ảnh

AI chỉ vẽ ảnh tĩnh. Chuyển động, ánh sáng, sương, lửa, máy quay do code vẽ, nên sửa được từng chi tiết và xuất lại ra đúng khung cũ. Skill này chỉ lo **hình**. Lời thơ, giọng và nhịp: skill `video-poem-3d`.

## Quy trình

`$D` là `python3 .claude/skills/graphics-3d/scripts/dung.py`.

1. **Chọn kiểu cho từng cảnh** theo bảng dưới.
2. `$D tao DU_AN [examples/kiem-hoa-but.json]`, chép ảnh 9:16 vào `DU_AN/images/`. Ảnh lấy từ skill `graphics-image`.
3. Sửa `canh.json`. Mọi khoá: [references/canh-json.md](references/canh-json.md).
4. `$D xay DU_AN`. Lệnh báo chữ ra ngoài vùng an toàn và máy quay làm lộ mép ảnh. **Mở `assets/<ảnh>_lop.jpg` ra nhìn**: mỗi vật phải nằm trọn trong một lớp.
5. `$D xem DU_AN 0.5,2,4,...` rồi mở `xem.jpg`. Mỗi cảnh xem khung đầu, khung cuối và giữa lần chuyển cảnh. Rẻ, nên làm nhiều lần. **Chưa xem hết các cảnh thì chưa xuất.**
6. `$D xuat DU_AN phim.mp4`. Máy 2 nhân không GPU: 22 giây phim mất khoảng 16 phút, giữ tiến trình sống tới khi xong. Máy có GPU thì đặt `CO_GPU=1`.

Cài đặt: [shared/README.md](../shared/README.md).

## Chọn kiểu cảnh

| `kieu` | Hợp với | Cần | Giới hạn |
| --- | --- | --- | --- |
| **`lop`** | Hầu hết mọi ảnh: người, thuyền, trận đánh | Một ảnh phẳng | Người không đổi tư thế; máy quay đi quá xa thì thấy phần vẽ tiếp |
| **`bay`** | Vịnh đảo, núi, đoàn thuyền | Vật rời nền trong suốt, hoặc núi đá vôi vẽ sẵn `dv1`–`dv8` | Nhìn từ trên xuống (ngẩng dưới −15°) lộ là tấm bìa |
| **`khac`** | Câu đắt nhất của bài | Ảnh có mặt phẳng trống. Có sẵn `bia` | Khắc quét theo chữ, chưa theo từng nét bút |
| **`hat`** (phủ lên cảnh khác) | Một khoảnh khắc cao trào | Chữ, hoặc hình sáng trên nền đen. Có sẵn `kiem`, `but` | Dùng một lần mỗi phim |

Người phải *hành động* (đi, rút gươm, ngựa phi) thì không kiểu nào đủ: dùng model ảnh-thành-video cho riêng cảnh đó.

## Làm cho đẹp

- **Một cảnh, một chuyển động.** Tiến vào, hoặc lướt ngang. Không vừa tiến vừa lướt vừa xoay.
- **Cảnh `lop`: độ tiến từ 0,3 trở lên thì mới lướt ngang được.** Lướt ngang trong khoảng ±0,15 là vừa. Lệnh `xay` báo khi lộ mép.
- **Ba lớp là mặc định.** Tăng lên 4 khi vật ở gần (cọc, giáo) bị kéo dính vào nền. Giảm khi một vật bị cắt đôi.
- **Màu:** thêm `"bang_mau": "bang-mau.json"` (từ `graphics-image`) để sương, nước, chữ khắc cùng màu với ảnh.
- **Trên nền giấy sáng, nhấn bằng một mảng đỏ** (mặt trời, vải), đừng dùng `tia` hay `quang` cao: giấy sẽ cháy trắng.
- **Chuyển cảnh:** `muc` khi đổi thời gian hoặc nơi chốn, `vang` tối đa một lần mỗi phim, còn lại `cat` theo tiếng trống.
- `rung` và `loe` chỉ ở một hai cú trống lớn.

Kỹ thuật bên trong, cách thêm kiểu cảnh mới và lỗi đã gặp: [references/ky-thuat.md](references/ky-thuat.md).

## Ảnh rời cho cảnh bay

`tach_anh.py tach bang-thuyen.png DU_AN/images/thuyen` cắt một bảng nhiều vật trên nền trong suốt thành `thuyen0.png`, `thuyen1.png`... Xin ChatGPT cả bảng một lần rẻ hơn xin từng vật.

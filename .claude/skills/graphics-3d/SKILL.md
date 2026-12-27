---
name: graphics-3d
description: Dựng cảnh 3D chuyển động bằng three.js và VFX cho mọi bối cảnh, chỉ cần một file canh.json. Có hai cách, tách ảnh ChatGPT thành nhiều lớp cho máy quay đi xuyên qua, hoặc dựng thế giới bằng code (núi, đồi, ruộng bậc thang, cồn cát, thung lũng, biển mây, đồng lau, trời sao, trại lửa). Thêm lửa, khói, sét, tuyết, lá rơi, đom đóm, kéo nét gần xa, khắc bia, hạt tụ hình, và chuyển cảnh lấy từ gl-transitions. Dùng khi cần video 3D từ ảnh, bay xuyên cảnh, parallax, địa hình, hiệu ứng VFX, particle, chuyển cảnh, chữ khắc đá.
---

# Đồ hoạ 3D: three.js + VFX + ảnh

AI chỉ vẽ ảnh tĩnh. Chuyển động, ánh sáng, sương, lửa, máy quay do code vẽ, nên sửa được từng chi tiết và xuất lại ra đúng khung cũ. Skill này chỉ lo **hình**. Lời thơ, giọng và nhịp: skill `video-poem-3d`.

## Quy trình

`$D` là `python3 .claude/skills/graphics-3d/scripts/dung.py`.

1. **Chọn kiểu cho từng cảnh** theo mục dưới, bắt đầu từ bài thơ, không bắt đầu từ mẫu.
2. `$D tao DU_AN [examples/kiem-hoa-but.json]`, chép ảnh 9:16 vào `DU_AN/images/`. Ảnh lấy từ skill `graphics-image`.
3. Sửa `canh.json`. Mọi khoá: [references/canh-json.md](references/canh-json.md).
4. `$D xay DU_AN`. Lệnh báo chữ ra ngoài vùng an toàn và máy quay làm lộ mép ảnh. **Mở `assets/<ảnh>_lop.jpg` ra nhìn**: mỗi vật phải nằm trọn trong một lớp.
5. `$D xem DU_AN 0.5,2,4,...` rồi mở `xem.jpg`. Mỗi cảnh xem khung đầu, khung cuối và giữa lần chuyển cảnh. Rẻ, nên làm nhiều lần. **Chưa xem hết các cảnh thì chưa xuất.**
6. `$D xuat DU_AN phim.mp4`. Máy 2 nhân không GPU: cảnh `lop`, `bay` mất khoảng 25–45 giây máy cho mỗi giây phim; `dia-hinh` và kéo nét nặng gấp hai, 18 giây phim mất 25 phút. Giữ tiến trình sống tới khi xong. Máy có GPU thì đặt `CO_GPU=1`.

Cài đặt: [shared/README.md](../shared/README.md).

## Từ bài thơ ra cảnh

Trả lời ba câu, rồi mới mở `canh.json`:

1. **Có người hoặc việc cụ thể không?** Có thì `lop` với ảnh riêng. Không ai nhận ra một nhân vật dựng bằng code.
2. **Câu thơ nằm ở đâu, lúc nào?** Chỉ có nơi chốn, thời tiết thì `dia-hinh`: ghép `dat` + `gio` + một thứ phủ mặt đất (`co`, `nuoc`, `bien_may`) + tối đa hai loại vật.
3. **Câu nào là cao trào?** Dành cho nó một hiệu ứng lớn: `khac`, `hat`, `lua`, `set` hoặc kéo nét. Một thôi.

| Câu thơ nói tới | Ghép |
| --- | --- |
| Biên ải, non cao | `dat.dang: nui` + `bien_may` hoặc `tuyet` |
| Đồng quê, no ấm | `ruong` hoặc `dong-bang` + `co: lua` + tre, nhà |
| Bãi chiến trường, cờ lau | `doi` + `co: lau` + cờ, giáo |
| Đêm trước trận | `thung-lung` + `gio: dem` + lều, `lua`, `khoi` |
| Sông, bến | `thung-lung` + `nuoc` + thuyền trong `vat` |
| Đất khách, đường xa | `cat` + `hoang-hon` |
| Biển đảo, vịnh | `bay` với núi `dv1`–`dv8` |

**Đừng để hai cảnh liền nhau cùng một `dat.dang`,** và đừng dùng lại nguyên bối cảnh của phim trước. Đổi `dat.hat` là ra địa hình khác.

## Chọn kiểu cảnh

| `kieu` | Hợp với | Cần | Giới hạn |
| --- | --- | --- | --- |
| **`lop`** | Hầu hết mọi ảnh: người, thuyền, trận đánh | Một ảnh phẳng | Người không đổi tư thế; máy quay đi quá xa thì thấy phần vẽ tiếp |
| **`dia-hinh`** | Nơi chốn, thời tiết, khoảng rộng | Không cần ảnh. Có sẵn vật `vat-*`; ảnh cây, nhà riêng từ ChatGPT thì đẹp hơn | Vật là tấm phẳng quay theo máy; đừng bay sát hoặc bay vòng quanh |
| **`bay`** | Vịnh đảo, đoàn thuyền, cảnh có mặt nước phản chiếu | Vật rời nền trong suốt, hoặc núi đá vôi vẽ sẵn `dv1`–`dv8` | Nhìn từ trên xuống (ngẩng dưới −15°) lộ là tấm bìa |
| **`khac`** | Câu đắt nhất của bài | Ảnh có mặt phẳng trống. Có sẵn `bia` | Khắc quét theo chữ, chưa theo từng nét bút |
| **`hat`** (phủ lên cảnh khác) | Một khoảnh khắc cao trào | Chữ, hoặc hình sáng trên nền đen. Có sẵn `kiem`, `but` | Dùng một lần mỗi phim |

Người phải *hành động* (đi, rút gươm, ngựa phi) thì không kiểu nào đủ: dùng model ảnh-thành-video cho riêng cảnh đó.

## Làm cho đẹp

- **Một cảnh, một chuyển động.** Tiến vào, hoặc lướt ngang. Không vừa tiến vừa lướt vừa xoay.
- **Cảnh `lop`: độ tiến từ 0,3 trở lên thì mới lướt ngang được.** Lướt ngang trong khoảng ±0,15 là vừa. Lệnh `xay` báo khi lộ mép.
- **Ba lớp là mặc định.** Tăng lên 4 khi vật ở gần (cọc, giáo) bị kéo dính vào nền. Giảm khi một vật bị cắt đôi.
- **Màu:** thêm `"bang_mau": "bang-mau.json"` (từ `graphics-image`) để sương, nước, chữ khắc cùng màu với ảnh.
- **Trên nền giấy sáng, nhấn bằng một mảng đỏ** (mặt trời, vải), đừng dùng `tia` hay `quang` cao: giấy sẽ cháy trắng.
- **Chuyển cảnh theo nghĩa:** mất mát thì `PaperTear`, `BurnThrough`; đổi thời gian thì `muc`, `InkBleed`; vẽ ra một nơi mới thì `BrushWipe`, `WatercolorDissolve`; lên cao thì `CloudDive`. Mỗi phim hai kiểu là đủ, còn lại `cat` theo tiếng trống.
- **Lửa, khói trên ảnh vẽ:** đặt nhỏ, đúng chỗ ảnh đã có lửa. Màu mặc định đã hạ cho hợp nét mực; tăng nữa là lạc phong cách.
- **Kéo nét** (`net` và `mo`) hợp với ảnh có người gần và cảnh xa kể thêm chuyện. Kết thúc ở chỗ câu thơ nói tới.
- **Núi của `dia-hinh` khô hơn núi vẽ tay.** Cần chất tranh mực thì dùng `dv1`–`dv8` trong `rai`, hoặc ảnh ChatGPT.
- `rung` và `loe` chỉ ở một hai cú trống lớn.

Kỹ thuật bên trong, cách thêm kiểu cảnh mới và lỗi đã gặp: [references/ky-thuat.md](references/ky-thuat.md). Rút từ repo nào, giấy phép, luật khi rút thêm: [references/nguon-repo.md](references/nguon-repo.md).

## Ảnh rời cho cảnh bay

`tach_anh.py tach bang-thuyen.png DU_AN/images/thuyen` cắt một bảng nhiều vật trên nền trong suốt thành `thuyen0.png`, `thuyen1.png`... Xin ChatGPT cả bảng một lần rẻ hơn xin từng vật.

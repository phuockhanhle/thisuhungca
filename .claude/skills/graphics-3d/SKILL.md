---
name: graphics-3d
description: Dựng cảnh 3D chuyển động bằng three.js và VFX cho mọi bối cảnh, chỉ cần một file canh.json. Cách chính là tách ảnh ChatGPT thành nhiều lớp cho máy quay đi xuyên qua. Cách phụ, chỉ cho phim không dùng tranh, là dựng thế giới bằng code (núi, đồi, ruộng bậc thang, cồn cát, thung lũng, biển mây, đồng lau, trời sao, trại lửa). Thêm lửa, khói, sét, tuyết, lá rơi, đom đóm, kéo nét gần xa, khắc bia, hạt tụ hình, và chuyển cảnh lấy từ gl-transitions. Dùng khi cần video 3D từ ảnh, bay xuyên cảnh, parallax, địa hình, hiệu ứng VFX, particle, chuyển cảnh, chữ khắc đá.
---

# Đồ hoạ 3D: three.js + VFX + ảnh

AI chỉ vẽ ảnh tĩnh. Chuyển động, ánh sáng, sương, lửa, máy quay do code vẽ, nên sửa được từng chi tiết và xuất lại ra đúng khung cũ. Skill này chỉ lo **hình**. Lời thơ, giọng và nhịp: skill `video-poem-3d`.

## Luật số một: một phim, một chất liệu

Phim có dù chỉ một cảnh tranh thì **mọi cảnh đều là tranh** (`lop`, `khac`). Nơi chốn, thời tiết, biển, đêm trại cũng xin ảnh. Code chỉ thêm thứ chuyển động lên trên: máy quay, sương, mưa, sét, lửa, khói, lá, kéo nét, hạt, chuyển cảnh.

`dia-hinh` và `bay` chỉ dùng khi **cả phim** dựng bằng code, hoặc khi người dùng xem khung thử rồi chịu. Muốn thử tính năng cũng không phải lý do.

Vì sao: tập 4 Bình Ngô đại cáo có 9 cảnh tranh và 3 cảnh code. Người xem thấy lạc ngay cả ba. Ép đúng màu rồi vẫn lạc, vì cảnh code không có nét cọ, mảng mực và chất giấy.

## Quy trình

`$D` là `python3 .claude/skills/graphics-3d/scripts/dung.py`.

1. **Chọn chất liệu cho cả phim** theo luật số một, rồi chọn kiểu cho từng cảnh theo mục dưới. Bắt đầu từ bài thơ, không bắt đầu từ mẫu. Phim tranh: đếm đủ ảnh cho **mọi** cảnh trước khi dựng, thiếu ảnh nào thì xin ảnh đó.
2. `$D tao DU_AN [examples/kiem-hoa-but.json]`, chép ảnh 9:16 vào `DU_AN/images/`. Ảnh lấy từ skill `graphics-image`.
3. Sửa `canh.json`, đặt `"bang_mau": "bang-mau.json"` ngay từ đầu. Mọi khoá: [references/canh-json.md](references/canh-json.md).
4. `$D xay DU_AN`. Lệnh báo chữ ra ngoài vùng an toàn và máy quay làm lộ mép ảnh. **Mở `assets/<ảnh>_lop.jpg` ra nhìn**: mỗi vật phải nằm trọn trong một lớp.
5. `$D xem DU_AN 0.5,2,4,...` rồi mở `xem.jpg`. Mỗi cảnh xem khung đầu, khung cuối và giữa lần chuyển cảnh. Rẻ, nên làm nhiều lần. **Chưa xem hết các cảnh thì chưa xuất.**
6. `$D so DU_AN` rồi mở `so.jpg`: mọi cảnh xếp cạnh nhau, đo màu và độ đậm theo bảng màu của kênh. Cảnh viền đỏ là lệch. **Còn cảnh lệch thì `xuat` không chạy.** Số đo không thấy được nét vẽ: cảnh nào kéo mắt lại vì khác nét, khác chất giấy thì cũng là lệch, dù viền xanh.
7. `$D xuat DU_AN phim.mp4`. Máy 2 nhân không GPU: cảnh `lop`, `bay` mất khoảng 25–45 giây máy cho mỗi giây phim; `dia-hinh` và kéo nét nặng gấp hai, 18 giây phim mất 25 phút. Giữ tiến trình sống tới khi xong. Máy có GPU thì đặt `CO_GPU=1`.

Cài đặt: [shared/README.md](../shared/README.md).

## Từ bài thơ ra cảnh

Trả lời ba câu, rồi mới mở `canh.json`:

1. **Ai, ở đâu, lúc nào?** Phim tranh: ghi thành một ảnh cho `graphics-image`, kể cả khi câu chỉ có nơi chốn.
2. **Cái gì đang động trong câu ấy?** Đó là phần của code, theo bảng dưới.
3. **Câu nào là cao trào?** Dành cho nó một hiệu ứng lớn: `khac`, `hat`, `lua`, `set` hoặc kéo nét. Một thôi.

**Phim tranh** (mặc định): ảnh nền `lop`, code phủ lên.

| Câu thơ nói tới | Ảnh xin ChatGPT | Code phủ lên |
| --- | --- | --- |
| Biển, bão | Mặt biển đêm, mây nặng, chỗ trời trống cho tia sét | `mua`, `set`, `rung` |
| Trại quân, đêm trước trận | Lều, đống lửa **nhỏ** vẽ sẵn, đồng tối | `lua` và `khoi` đặt đúng chỗ lửa đã vẽ, `tan_lua` |
| Rừng, núi | Ba lớp xa gần, sương ở giữa | máy tiến, `suong`, `roi` lá |
| Bãi chiến trường | Cờ, giáo gãy, cỏ lau | `khoi`, `roi` tro, kéo nét |
| Đồng quê | Ruộng, tre, nhà rạ | nắng (`tia` thấp), `roi`, máy lướt ngang |

Prompt phải dặn: **đừng vẽ** mưa, tia sét, khói lớn. Code vẽ những thứ đó, vẽ hai lần là lộ.

**Phim dựng hoàn toàn bằng code:** ghép `dat` + `gio` + một thứ phủ mặt đất (`co`, `nuoc`, `bien_may`) + tối đa hai loại vật.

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
| **`lop`** | Mặc định. Người, thuyền, trận đánh, và cả nơi chốn, thời tiết | Một ảnh phẳng | Người không đổi tư thế; máy quay đi quá xa thì thấy phần vẽ tiếp |
| **`dia-hinh`** | Chỉ phim không có tranh nào: nơi chốn, khoảng rộng | Có sẵn vật `vat-*`; ảnh cây, nhà riêng từ ChatGPT thì đẹp hơn | Trông như đồ hoạ máy tính, đặt cạnh tranh là lạc. Vật là tấm phẳng quay theo máy; đừng bay sát hoặc bay vòng quanh |
| **`bay`** | Phim không có tranh, hoặc mọi vật đều cắt từ tranh cùng bộ: vịnh đảo, đoàn thuyền, cảnh có mặt nước phản chiếu | Vật rời nền trong suốt, hoặc núi đá vôi vẽ sẵn `dv1`–`dv8` | Nhìn từ trên xuống (ngẩng dưới −15°) lộ là tấm bìa |
| **`khac`** | Câu đắt nhất của bài | Ảnh có mặt phẳng trống. Có sẵn `bia` | Khắc quét theo chữ, chưa theo từng nét bút |
| **`hat`** (phủ lên cảnh khác) | Một khoảnh khắc cao trào | Chữ, hoặc hình sáng trên nền đen. Có sẵn `kiem`, `but` | Dùng một lần mỗi phim |

Người phải *hành động* (đi, rút gươm, ngựa phi) thì không kiểu nào đủ: dùng model ảnh-thành-video cho riêng cảnh đó.

## Làm cho đẹp

- **Một cảnh, một chuyển động.** Tiến vào, hoặc lướt ngang. Không vừa tiến vừa lướt vừa xoay.
- **Cảnh `lop`: độ tiến từ 0,3 trở lên thì mới lướt ngang được.** Lướt ngang trong khoảng ±0,15 là vừa. Lệnh `xay` báo khi lộ mép.
- **Ba lớp là mặc định.** Tăng lên 4 khi vật ở gần (cọc, giáo) bị kéo dính vào nền. Giảm khi một vật bị cắt đôi.
- **Màu:** `"bang_mau": "bang-mau.json"` (từ `graphics-image`) làm sương, nước, chữ khắc cùng màu với ảnh, và tô lại cả cảnh `dia-hinh` theo thang mực tới giấy của kênh, chỉ giữ màu nhấn. Không có nó thì `dia-hinh` dùng màu đặt sẵn: đêm xanh, hoàng hôn cam tím.
- **Trên nền giấy sáng, nhấn bằng một mảng đỏ** (mặt trời, vải), đừng dùng `tia` hay `quang` cao: giấy sẽ cháy trắng.
- **Chuyển cảnh theo nghĩa:** mất mát thì `PaperTear`, `BurnThrough`; đổi thời gian thì `muc`, `InkBleed`; vẽ ra một nơi mới thì `BrushWipe`, `WatercolorDissolve`; lên cao thì `CloudDive` (mây trắng xanh, lạc với tranh giấy nâu: chỉ dùng khi phim có tông lạnh). Mỗi phim hai kiểu là đủ, còn lại `cat` theo tiếng trống.
- **Lửa, khói trên ảnh vẽ:** đặt nhỏ, đúng chỗ ảnh đã có lửa. Màu mặc định đã hạ cho hợp nét mực; tăng nữa là lạc phong cách.
- **Kéo nét** (`net` và `mo`) hợp với ảnh có người gần và cảnh xa kể thêm chuyện. Kết thúc ở chỗ câu thơ nói tới.
- **Núi của `dia-hinh` khô hơn núi vẽ tay.** Cần chất tranh mực thì dùng ảnh ChatGPT.
- `rung` và `loe` chỉ ở một hai cú trống lớn.
- **Cảnh đêm có lửa, trăng:** dùng `den_khoi` thay cho `den_sang`. Ánh sáng bám theo mặt người và vách núi, đẹp hơn hẳn.
- **Hình ảnh riêng của tập** (con ngựa, thanh gươm, con thuyền): `hat_khoi`. **Bị vây, hành quân đêm:** `duoc`. **Nước mắt, mưa, sông:** chuyển cảnh `GiotNuoc`.

Kỹ thuật bên trong, cách thêm kiểu cảnh mới và lỗi đã gặp: [references/ky-thuat.md](references/ky-thuat.md). Rút từ repo nào, giấy phép, luật khi rút thêm: [references/nguon-repo.md](references/nguon-repo.md).

## Ảnh rời cho cảnh bay

`tach_anh.py tach bang-thuyen.png DU_AN/images/thuyen` cắt một bảng nhiều vật trên nền trong suốt thành `thuyen0.png`, `thuyen1.png`... Xin ChatGPT cả bảng một lần rẻ hơn xin từng vật.

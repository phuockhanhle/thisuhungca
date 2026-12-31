# Kỹ thuật bên trong

Bộ máy: `template/lib/may3d.js` (cảnh ảnh, bay, khắc, hạt, chuyển cảnh, hậu kỳ), `dia-hinh.js` (thế giới dựng bằng code), `hieu-ung.js` (lửa, khói, thứ rơi, sét). Tách lớp: `scripts/tach_lop.py`. Vật dựng: `scripts/ve_vat.py`.

## Luật không được phá

**Khung hình chỉ phụ thuộc vào `t`.** Không đồng hồ thật, không `Math.random()`, không mô phỏng tuần tự từng khung. Vi phạm là phim nhấp nháy. Số ngẫu nhiên lấy từ `rnd()` có hạt giống, và chỉ lấy lúc tải. Ảnh, phông phải tải xong trước khi báo sẵn sàng qua `window.__hf.buildReady`.

## Ảnh phẳng thành 3D (`tach_lop.py`)

1. Model độ sâu cho biết điểm nào gần, điểm nào xa.
2. **Gọt mép:** độ sâu bị nhoè quanh vật. Mỗi điểm trong dải nhoè được trả về phía gần hoặc phía xa tuỳ màu nó giống bên nào.
3. **Chọn chỗ cắt** ở mức độ sâu đi theo mép vật nhiều nhất và cắt ngang thân vật ít nhất.
4. **Mỗi điểm ảnh thuộc đúng một lớp, giữ màu gốc.** Nhờ vậy máy quay đứng yên thì ghép lại ra đúng ảnh gốc; chỉ khi máy quay đi mới lộ phần vẽ thêm. Sửa `tach_lop.py` thì giữ luật này: bản trước bỏ bớt điểm ở mép, làm đứt cán giáo và nhoè mái nhà.
5. **Vẽ tiếp phần bị che** bằng cách chép mảng có thật trong ảnh (sóng, đất, mây), trong một dải sát mép. Cần `opencv-contrib-python-headless`; thiếu thì chỗ đó bệt hơn. Mất khoảng 15 giây một ảnh, chỉ chạy lại khi ảnh đổi.
6. Mỗi lớp là một lưới điểm đặt đúng độ sâu, nên trong một lớp vẫn có khối chứ không phẳng như bìa.

Đổi số lớp của ảnh đã tách: xoá `assets/<ảnh>_*` rồi `xay` lại.

## Cảnh bay

- Mặt nước phản chiếu thật: vẽ thế giới thêm một lượt vào bộ đệm nhỏ từ máy quay đối xứng, lật dọc, làm méo bằng nhiễu.
- Mỗi tấm xoay theo góc ngang của máy, tan vào màu sương theo khoảng cách, chân tấm có sương thấp.
- Đường bay nối bằng Hermite đơn điệu (`track`) để không vọt quá mốc.

## Khối và lửa (`lib/khoi.js`, `scripts/khoi.py`)

- `khoi.py anh` rút hướng mặt (R, G) và độ sâu (B) từ ảnh, thêm nét cọ thành gờ nổi nhẹ. Đèn tính Lambert trên hướng mặt, rồi dò 8 bước về phía đèn để có bóng.
- `khoi.py noi` thổi phồng hình nét thành khối theo khoảng cách tới viền. Hai phần ba hạt nằm mặt trước, một phần ba mặt sau, nên xoay không thấy bẹt.
- Số ngẫu nhiên lấy từ `gieo()`. Cảnh không dùng khoá mới thì mã shader không đổi một chữ, phim cũ vẽ lại giống hệt.
- Làm tối phía sau hạt bằng phép **nhân**, không trộn màu đen: trộn làm lõi lửa hoá xám xanh.

## Thế giới `dia-hinh`

- Mặt đất là lưới độ cao 384×384 trên 2 km. Núi dùng nhiễu sống núi bẻ cong, rồi thả 90.000 giọt nước cho xói thành khe. Tính một lần lúc tải, khoảng nửa giây.
- Ruộng bậc thang: lưới giữ độ cao trơn, bờ ruộng vẽ trong shader nên sắc nét ở mọi khoảng cách.
- Cỏ quấn vòng quanh máy quay: lá nào lọt ra sau lưng thì hiện lại ở xa phía trước. Vị trí vẫn cố định theo thế giới nên tua tới đâu cũng đúng.
- Số ngẫu nhiên dùng `gieo()` riêng, **không gọi `rnd()`**: gọi `rnd()` là làm lệch cách rải của phim cũ.
- Thêm một dạng đất: thêm nhánh trong `matDat()`, thêm màu mặc định, thêm tên vào phần kiểm ở `dung.py`. Thử trên cả bốn `gio`.

## Thêm một kiểu cảnh

Viết hàm `canhMoi(c)` trả về `{async tai(), ve(t, rt)}`, thêm vào `KIEU`, rồi thêm phần kiểm và chép ảnh trong `xay()` của `dung.py`. `ve` phải vẽ vào `rt` và không giữ trạng thái giữa hai lần gọi.

## Lỗi đã gặp

| Hiện tượng | Nguyên nhân và cách sửa |
| --- | --- |
| Khung đen, chữ vẫn hiện | Lỗi JavaScript hoặc shader. Mở `index.html` qua một máy chủ web cục bộ và xem bảng lỗi của trình duyệt |
| Mây thành tinh thể nhọn | Dời đỉnh lưới bằng nhiễu gấp khúc. Chỉ dời bằng nhiễu mượt, chi tiết để cho phần tô sáng |
| Cỏ mất ở gần máy | Đất thấp hơn mức nước nên bị bỏ cỏ. Chỉ đặt `nuoc` khi cảnh có nước |
| Nền giấy cháy trắng | `quang`, `tia` hoặc `suong` quá cao trên nền sáng |
| Vật thể có viền ma | Ảnh có quầng sáng quanh vật. Vẽ lại ảnh với vật tách bạch khỏi nền |
| Đất quanh cọc, giáo bị kéo thành vệt | Vật gần và đất nằm chung một lớp. Tăng `lop` lên 4 |
| Mép trái phải có hình soi gương | Máy quay ra khỏi ảnh. Tăng độ tiến hoặc giảm lướt ngang |
| Xuất phim tự huỷ sau khoảng 1 phút | Chạy bằng `&` rồi shell thoát. Giữ tiến trình cha sống |
| `hyperframes` cảnh báo `requestAnimationFrame` hoặc `performance.now` | Báo nhầm: nằm trong thư viện three.js, cảnh không gọi tới. Lỗi ở tệp của mình thì phải sửa |
| Hạt trông như biểu tượng đồ hoạ | Hình nguồn quá đều. Cho nét đậm nhạt khác nhau |
| Chữ Hán ra ô vuông | Phông Ma Shan Zheng thiếu chữ phồn thể đó. Thay phông trong `template/index.html` |

Bản mẫu cũ, gắn cứng với một bài: `examples/truyen-dang/`. Ở đó còn lửa hiệu có khói, dòng sông bằng hạt và hoa đăng, chưa chuyển sang bộ máy này.

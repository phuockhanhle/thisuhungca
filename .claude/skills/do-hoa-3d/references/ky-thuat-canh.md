# Kỹ thuật cảnh

Tên hàm và biến dưới đây nằm trong `vi-du/truyen-dang/lib/scene.js`.

## Chọn cách dựng

| Cách | Hợp với | Cần | Giới hạn |
|---|---|---|---|
| **A. Ảnh nổi 2.5D** | Một nhân vật, một khung cảnh | Ảnh + ảnh chiều sâu | Dịch quá khoảng 2% bề ngang là viền kéo giãn |
| **B. Cử động từng phần** | Chân dung có áo bay, tua mũ, mặt nước | Như A, thêm mặt nạ theo toạ độ và chiều sâu | Người không đổi tư thế được |
| **C. Bay xuyên cảnh** | Biển đảo, chiến trường, đoàn quân | 6–9 tấm cắt rời, 1 ảnh trời | Từng người vẫn tĩnh; nhìn từ trên lộ bìa |
| **D. Hạt tạo hình** | Một khoảnh khắc cao trào | Hình sáng trên nền đen | Một lần mỗi phim |
| **E. Chữ khắc đá** | Câu Hán văn đắt nhất | Ảnh vách đá, phông chữ Hán | Đang quét từ trên xuống, chưa theo nét bút |

Người phải *hành động* (đi, rút gươm, ngựa phi) thì A–E đều không đủ: dùng mô hình ảnh-thành-video cho đúng cảnh đó, hoặc nhân vật 3D có xương.

## A + B. Chân dung (`veVua`)

- Dịch điểm ảnh theo `(chiều sâu − 0,35) × độ lệch máy`. Độ lệch đi từ −0,02 đến 0,022 trong cả cảnh.
- Áo bay bằng tổng sóng sin mượt, mạnh dần về mép vạt. Không dùng nhiễu, viền sẽ răng cưa.
- Chuyển tâm trạng bằng ánh sáng: khởi đầu khử màu, tối góc; đến từ khoá thì kéo máy ra, trả màu, cho một vòng sáng lan từ nguồn sáng có sẵn trong ảnh. Giảm vòng sáng trên người 80% để không cháy mặt.
- Ảnh thiếu trời cho chữ: lấy đối xứng phần trời phía trên rồi pha về màu tối.
- Không để cận mặt quá tối và đứng yên hơn khoảng 2 giây.

## C. Bay xuyên cảnh (`world`, `veBien`)

- Đường bay là mốc `[giây, x, cao, z, xoay ngang, ngẩng]`, nối bằng Hermite đơn điệu (`track`) để không vọt quá mốc.
- Mỗi tấm xoay theo góc ngang của máy, màu tan vào màu sương theo khoảng cách, chân tấm có sương thấp.
- **Mặt nước phản chiếu thật:** vẽ thế giới thêm một lượt vào bộ đệm nhỏ từ máy quay đối xứng (đổi dấu độ cao và góc ngẩng), lật dọc, làm méo bằng nhiễu. Rẻ và tạo cảm giác sang nhất trong cả phim.
- **Một biến ngày đêm** (`D`, 0 → 1) điều khiển màu trời, sương, nước, đá cùng lúc.
- Mây vàng ban đêm: lấy ảnh trời trừ bản mờ của chính nó, chỉ giữ nét sáng.
- Hình vẽ trên mặt nước (bàn cờ, vòng sáng) tính trong shader mặt biển theo toạ độ thế giới, nên đúng phối cảnh.
- Hạm đội: mỗi thuyền có điểm xuất phát và điểm đích, trôi chậm dần vào vị trí, nhấp nhô lệch pha.

## D. Hạt tạo hình (`taoHat`, `veHat`)

- 26.000 điểm lấy mẫu theo độ sáng từ ba hình: chữ khắc → kiếm → bút. Sắp mỗi hình theo chiều dọc để dòng hạt chảy, không nổ rối.
- Vẽ hình bằng cairo (`hinh.py`): thân mờ, viền và gân sáng thì hạt mới ra nét.
- Kiếm cần đứng yên ít nhất 1 giây để người xem nhận ra. Vỡ đúng từ cao trào.
- Hạt quá đều trông như biểu tượng đồ hoạ. Cho cỡ và độ sáng lệch nhau nhiều hơn, thêm vài hạt rời quanh viền.

## E. Chữ khắc đá (`veVach`)

- Vẽ chữ lên canvas làm mặt nạ; canvas thứ hai ghi số thứ tự chữ và tiến độ trong ô.
- Chênh lệch mặt nạ hai phía cho ra mép khắc bắt sáng; tô nền tối rồi phủ vàng thếp; thêm mạt đá và rung máy rất nhẹ theo từng chữ.
- Mỗi chữ bắt đầu đúng mốc giọng của âm Hán Việt tương ứng.
- Nên nâng cấp: khắc theo thứ tự nét bằng dữ liệu nét chữ mở (ví dụ Make Me a Hanzi, kiểm tra giấy phép).

## Chuyển cảnh và hậu kỳ

- Chuyển cảnh kiểu lá vàng loang: ngưỡng nhiễu tăng dần, viền sáng vàng. Đẹp, nhưng dùng tối đa **một** lần mỗi phim; các chỗ khác cắt thẳng theo tiếng trống hoặc để máy bay nối cảnh.
- Hậu kỳ: loé sáng rộng hai tầng, dịu nền sau chữ, tối góc, hạt phim, vân sơn mài nhẹ.

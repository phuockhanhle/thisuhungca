# Âm thanh

Áp cho cả ba loại video. Cách gọi hàm của video bình thơ nằm trong `video-poem-commentary/references/tieng.md`.

## Cân bằng

- Giọng hơn nền **ít nhất 5 dB**, tốt nhất 7–12 dB. Người dùng từng chê nhạc lấn giọng.
- Cả phim −14 LUFS, đỉnh dưới −1 dB.
- Nền tự hạ khi có giọng. Không để chỗ câm hẳn: luôn có nền trầm, sóng hoặc tiếng bút.
- Trống chỉ ở 5–8 chữ quan trọng nhất. Chữ nào cũng trống thì không chữ nào nổi.
- Sau cao trào để một khoảng gần như im trước câu quan trọng nhất.
- Chỗ buồn nhất: một tiếng đàn là đủ.

## Nhạc của kênh: `assets/nhac.mp3` (46 giây)

| Giây trong file | Dùng cho |
| --- | --- |
| 0–10 | Mở, có trống |
| 19,9–29 | Vào thơ |
| 28,9–39 | Cao trào |
| 38–46 | Kết, lắng xuống |

Bài mới tạo bằng ElevenLabs nên cùng chất: đàn tranh, trống, không lời. Nhạc tạo ra thường không đúng độ dài yêu cầu: tìm các cú trống lớn rồi cắt và đặt chúng vào mốc hình.

## Tiếng động

Trống, chiêng, đục đá, gió, chuông, sóng, giọt nước đều tổng hợp bằng `nhac_cu.py`: khớp mốc tuyệt đối, không tốn credit, trộn lại ra đúng tiếng cũ. Thêm nhạc cụ mới vào đó, đừng viết riêng trong từng video.

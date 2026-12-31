# Âm thanh

Áp cho cả ba loại video. Cách gọi hàm của video bình thơ nằm trong `video-poem-commentary/references/tieng.md`.

## Cân bằng

- Giọng hơn nền **ít nhất 5 dB**, tốt nhất 7–12 dB. Người dùng từng chê nhạc lấn giọng.
- Cả phim −14 LUFS, đỉnh dưới −1 dB.
- Nền tự hạ khi có giọng. Không để chỗ câm hẳn: luôn có nền trầm, sóng hoặc tiếng bút.
- Trống chỉ ở 5–8 chữ quan trọng nhất. Chữ nào cũng trống thì không chữ nào nổi.
- Sau cao trào để một khoảng gần như im trước câu quan trọng nhất.
- Chỗ buồn nhất: một tiếng đàn là đủ.

## Nhạc phải đúng tình của đoạn

Trước khi đặt nhạc, ghi một chữ cho mỗi đoạn: thắng, uất, thương, chờ, kính. Nhạc trái chữ đó thì thay, dù đã có sẵn.

| Đoạn | Nhạc |
| --- | --- |
| Thắng trận, khải hoàn | Giọng **trưởng**, 100–115 nhịp mỗi phút, kèn đồng và trống dồn, sáng. Vào đúng lúc quân mình tràn ra, cú kết rơi vào chữ cuối |
| Tội ác, mất mát | Giọng thứ, chậm, một hai nhạc cụ |
| Chờ, rình | Nền thấp, nhịp thưa, gần như im |

- Prompt nhạc thắng trận: viết `triumphal anthem in C major`, `radiant brass`, `uplifting`, `every chord bright and major`. **Tránh** `minor`, `grave`, `solemn`, `cello`, `oboe`, `epic war`: model kéo về nhạc bi. Tập 8 bản 1 dùng đúng mấy chữ đó, người dùng chê "nhạc chiến thắng mà thê thảm".
- Đo trước khi dùng: `cong_cu.py nhac FILE.mp3`. Làm 2–4 bản rồi chọn; bốn prompt ghi rõ "major" thì ba bản vẫn ra giọng thứ.
- Nền trầm `drone`, đàn `dan`, `vuot`, chiêng của kênh đều ở giọng Rê. Có nhạc giọng khác thì tắt hẳn, không thì chỏi.
- Nhạc đã có trống thì bỏ trống theo từng câu.

## Nhạc của kênh: `assets/nhac.mp3` (46 giây)

| Giây trong file | Dùng cho |
| --- | --- |
| 0–10 | Mở, có trống |
| 19,9–29 | Vào thơ |
| 28,9–39 | Cao trào |
| 38–46 | Kết, lắng xuống |

Bài mới tạo bằng ElevenLabs nên cùng chất: đàn tranh, trống, không lời. Nhạc tạo ra thường không đúng độ dài yêu cầu: tìm các cú trống lớn rồi cắt và đặt chúng vào mốc hình.

## Tiếng động

**Không tạo tiếng dế, côn trùng, rè, xì bằng code**: ba vệt 3,9–4,75 kHz nhấp nháy ở tập 8 nghe như thu âm hỏng. Đêm vắng thì dùng gió nhẹ, tim đập, nền trầm.

**Một tiếng động chỉ đặt một lần trong một cảnh.** Chồng nhiều lần cùng file quân reo nghe như băng bị lặp.

Trống, chiêng, đục đá, gió, chuông, sóng, giọt nước đều tổng hợp bằng `nhac_cu.py`: khớp mốc tuyệt đối, không tốn credit, trộn lại ra đúng tiếng cũ. Thêm nhạc cụ mới vào đó, đừng viết riêng trong từng video.

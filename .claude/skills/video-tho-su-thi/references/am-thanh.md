# Giọng và tiếng

## Giọng (ElevenLabs, `eleven_v4`)

- Hỏi người dùng mã giọng, đừng tự chọn. `language_code: vi`, tạo 2 bản.
- Đọc cả bài **một lần** với **một** chỉ dẫn ở đầu, tả cách nói chứ không tả hành động. Đã dùng: `[deep voice, solemn and majestic, a king reciting his own poem before a calm sea, slow and unhurried]`.
- Mỗi câu một dòng, dấu phẩy ở chỗ ngắt nhịp, dòng trống giữa các cặp câu.
- Âm Hán Việt đọc được bằng chính giọng tiếng Việt.
- **Mốc từng chữ:** chép lời thẳng từ bản tạo giọng thì được mốc chính xác, nhưng phần chữ lấy lại từ lời nhập nên **không** dùng để kiểm phát âm. Muốn kiểm thì mã hoá lại âm thanh thành file mới rồi chép lời file đó.

## Dựng thời gian

Cắt giọng ở khoảng lặng giữa các câu, mỗi đoạn có độ lệch riêng: `giây phim = giây trong giọng + độ lệch`. Bảng `seg` trong `mix.py` và `off` trong `dung.py` phải khớp nhau. Cần thời gian cho hình thì tách ngay giữa câu ("Xếp võ," | lặng | "chấn hưng…").

## Trộn

- Nhạc tạo ra thường không đúng độ dài yêu cầu. Đo độ lớn mỗi nửa giây, tìm các cú trống lớn rồi cắt và đặt chúng vào mốc hình.
- Tự tổng hợp trống, chiêng, tiếng đục đá, sóng, tiếng lướt bằng numpy (`mix.py`): khớp mốc tuyệt đối và không tốn credit.
- Nền tự hạ khi có giọng. Giọng lớn hơn nền ít nhất 5 dB, cả bài −14 LUFS, đỉnh dưới −1 dB.
- Sau cao trào để khoảng lặng ngắn trước câu quan trọng nhất.

## Chi phí tham khảo (*Truyền Đăng*, 45,5 giây)

2 bản đọc 438 credit, 5 ảnh 2K 1.606, nhạc 330, chép lời kiểm tra 168. Tổng khoảng 2.540. Xuất phim mất khoảng 17 phút trên máy 2 nhân không GPU.

# Giọng đọc

Connector ElevenLabs, model `eleven_v4`. Mỗi bản đọc tốn khoảng 130–500 credit. Gói của kênh có 40.000 credit mỗi tháng, làm mới khoảng ngày 20. Xem số còn lại trước khi thu.

## Thu

1. `creative_create_flow` cho tập, hoặc dùng flow cũ ghi trong kịch bản.
2. `creative_generate_speech` với `flow_id`, `voice_id`, lời, 2 bản đọc. Thơ và bình tách riêng.
3. Chờ xong, gọi `creative_get_flow_run_status` với `_save_result_to_file: true`, rồi `dung.py giong FILE.json`. Lệnh tải mp3 và ghi mốc chữ.

**Không gọi lại lệnh thu để thử lại**: mỗi lần gọi là một lần trừ credit.

## Viết lời cho máy đọc

- Chỉ dẫn giọng để trong ngoặc vuông, tiếng Anh, trước câu: `[slow, solemn]`, `[quietly]`, `[with force]`, `[pause]`. `dung.py` tự bỏ phần này khỏi mốc chữ.
- Dấu phẩy, chấm là chỗ nghỉ. Muốn nghỉ dài: dấu chấm rồi xuống dòng.
- Số viết bằng chữ: "một nghìn bốn trăm mười lăm". Trên phụ đề đổi lại thành số bằng `phu_de`.
- Chữ chốt đứng thành một câu riêng: "Nhà Minh."
- Tên Hán hay bị đọc sai (Hàm Tử, Như Nguyệt). Nghe lại hai bản.

## Mốc từng chữ

- Lời ngắn: có sẵn trong `media[].words`.
- Lời dài: `words` rỗng. Gọi `creative_transcribe_audio` trên node đó (không tốn credit), lưu kết quả, chạy lại `dung.py giong`. Bản đang chọn thì dùng node gốc. Bản kia phải tạo node riêng bằng `creative_add_flow_asset_node` với generation id.

## Kiểm

`python3 $D nghe audio/tho.mp3 audio/binh.mp3` dùng một model khác, chạy trên máy, không biết trước lời. Sai một chữ then chốt thì đổi bản đọc hoặc thu lại riêng câu đó.

## Không có connector

Người dùng thu trên trang ElevenLabs hoặc tự đọc rồi gửi mp3. Lấy mốc chữ bằng Whisper (`whisperx`, `faster-whisper`, bật `word_timestamps`) rồi ghi thành `[{"text","start","end"}]`, sửa chữ cho đúng kịch bản.

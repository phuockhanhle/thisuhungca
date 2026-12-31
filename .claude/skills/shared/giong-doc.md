# Giọng đọc

`$C` là `.claude/skills/shared/scripts/cong_cu.py`.

Connector ElevenLabs, model `eleven_v4`, `language_code: vi`. Mỗi bản đọc tốn khoảng 130–500 credit. Gói của kênh có 40.000 credit mỗi tháng, làm mới khoảng ngày 20. Xem số còn lại trước khi thu.

| Vai | Mã giọng |
| --- | --- |
| Đọc, xướng thơ | `3vgkUMzfIXcZwpDAF4z5` (`giong-ke-chuyen-hao-hung`, giọng nhân bản, chỉ có trong tài khoản của kênh) |
| Bình | `KJmTHSk3TjHp87WObL98` (Bá Lực, tìm "Ba Luc" trong thư viện chung) |

Nếu chạy qua OpenMontage, [profile của bridge](../../../integrations/openmontage/profile.json) chứa cấu hình mới cho vai bình theo yêu cầu người dùng. Hiện mã bình mới trùng mã xướng trong bảng trên; xác nhận nếu muốn hai giọng khác nhau. Không sửa giọng các tập đã thu. Dùng biến môi trường `ELEVENLABS_API_KEY`, không commit API key.

## Thu

1. `creative_create_flow` cho tập, hoặc dùng flow cũ ghi trong kịch bản.
2. `creative_generate_speech` với `flow_id`, `voice_id`, lời, 2 bản đọc. Thơ và bình tách riêng.
3. Chờ xong, gọi `creative_get_flow_run_status` với `_save_result_to_file: true`, rồi `python3 $C giong FILE.json` ngay trong thư mục của tập. Lệnh tải mp3 và ghi mốc chữ vào `audio/`.
4. Người dùng chọn bản đọc **bằng tai**. Ghi generation id vào kịch bản: repo không chứa mp3 giọng, sau này lấy lại bằng id này.

**Không gọi lại lệnh thu để thử lại**: mỗi lần gọi là một lần trừ credit.

## Viết lời cho máy đọc

- Chỉ dẫn giọng để trong ngoặc vuông, tiếng Anh, tả **cách nói** chứ không tả hành động: `[slow, solemn]`, `[quietly]`, `[with force]`, `[pause]`. Công cụ tự bỏ phần này khỏi mốc chữ.
- Video chỉ đọc thơ: cả bài đọc **một lần**, **một** chỉ dẫn ở đầu, không ghép nhiều lần đọc. Mẫu đã dùng tốt: `[deep voice, solemn and majestic, a king reciting his own poem before a calm sea, slow and unhurried]`.
- Mỗi câu một dòng, dấu phẩy ở chỗ ngắt nhịp, dòng trống giữa các cặp câu.
- Số viết bằng chữ: "một nghìn bốn trăm mười lăm".
- Chữ chốt đứng thành một câu riêng: "Nhà Minh."
- Tên Hán hay bị đọc sai (Hàm Tử, Như Nguyệt). Âm Hán Việt đọc được bằng chính giọng tiếng Việt.

## Mốc từng chữ

- Lời ngắn: có sẵn trong `media[].words`.
- Lời dài: `words` rỗng. Gọi `creative_transcribe_audio` trên node đó, lưu kết quả, chạy lại `$C giong`. Bản đang chọn thì dùng node gốc. Bản kia phải tạo node riêng bằng `creative_add_flow_asset_node` với generation id.
- Người dùng tự thu: `python3 $C khop giong.mp3 "toàn bộ lời" --ra audio/tho.json` (cần `pip install faster-whisper`). Chữ có dấu `*` là mốc phải đoán, nghe lại chữ đó.

Cần thêm thời gian cho hình thì chèn lặng **giữa** câu, đừng kéo giãn giọng.

## Kiểm

`python3 $C nghe audio/tho.mp3` dùng một model khác, chạy trên máy, không biết trước lời. **Đừng tin bản chép của ElevenLabs**: nó lấy lại chữ mình gửi lên, nên đọc sai vẫn hiện đúng. Sai một chữ then chốt thì đổi bản đọc hoặc thu lại riêng câu đó.

Máy chỉ bắt được sai chữ, không bắt được sai sắc thái. Luôn nhờ người dùng nghe.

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
2. `creative_generate_speech` với `flow_id`, `voice_id`, lời, 2 bản đọc, `model_parameters: {"language_code": "vi", "voice_settings": {"stability": 0.8}}`. Thơ một lần đọc, **toàn bộ lời kể một lần đọc**, dù dài 2 phút. Không chia lời kể thành nhiều khối.
3. Chờ xong, gọi `creative_get_flow_run_status` với `_save_result_to_file: true`, rồi `python3 $C giong FILE.json` ngay trong thư mục của tập. Lệnh tải mp3 và ghi mốc chữ vào `audio/`.
4. `python3 $C deu audio/<bản>.mp3`: báo KHÔNG ĐỀU thì không dùng, kể cả khi nghe đúng chữ.
5. Người dùng chọn bản đọc **bằng tai**. Ghi generation id vào kịch bản: repo không chứa mp3 giọng, sau này lấy lại bằng id này.

**Không gọi lại lệnh thu để thử lại**: mỗi lần gọi là một lần trừ credit.

## Viết lời cho máy đọc

- **Một** chỉ dẫn duy nhất, đặt ở đầu, trong ngoặc vuông, tiếng Anh, tả **cách nói** chứ không tả hành động. Lời kể: `[calm storyteller, steady and warm, telling a true battle story]`. **Cấm** đổi chỉ dẫn giữa bài và cấm `[whispering]`, `[urgent]`, `[with great force]`, `[quietly]`: giọng nhảy thành người khác. Cao trào để nhạc, tiếng động và hình lo. Công cụ tự bỏ phần này khỏi mốc chữ.
- Video chỉ đọc thơ: cả bài đọc **một lần**, **một** chỉ dẫn ở đầu, không ghép nhiều lần đọc. Mẫu đã dùng tốt: `[deep voice, solemn and majestic, a king reciting his own poem before a calm sea, slow and unhurried]`.
- Mỗi câu một dòng, dấu phẩy ở chỗ ngắt nhịp, dòng trống giữa các cặp câu.
- Số viết bằng chữ: "một nghìn bốn trăm mười lăm".
- **Viết câu liền mạch, có chủ có vị.** Không chẻ câu thành mẩu hai, ba chữ, không đặt dấu phẩy giữa chủ ngữ và vị ngữ.

| Nghe giật | Nghe liền |
| --- | --- |
| Tốt Động! Chúc Động! Bốn phía, phục binh đứng dậy! | Từ Tốt Động tới Chúc Động, bốn phía phục binh tràn ra đánh giặc. |
| Kẻ bị vây, là giặc. | Kẻ bị vây là giặc. |
| Ông gọi hắn, là con mọt. | Ông gọi hắn là con mọt. |
| Trời mưa. Đường lầy. | Trời mưa, đường lầy, người ngựa lún trong bùn. |

- Chữ chốt đứng riêng một câu ("Nhà Minh.") chỉ dùng một lần mỗi tập, cho câu trả lời của hook.
- Tên Hán hay bị đọc sai (Hàm Tử, Như Nguyệt). Âm Hán Việt đọc được bằng chính giọng tiếng Việt.

## Mốc từng chữ

- Lời ngắn: có sẵn trong `media[].words`.
- Lời dài: `words` rỗng. Gọi `creative_transcribe_audio` trên node đó, lưu kết quả, chạy lại `$C giong`. Bản đang chọn thì dùng node gốc. Bản kia phải tạo node riêng bằng `creative_add_flow_asset_node` với generation id.
- Người dùng tự thu: `python3 $C khop giong.mp3 "toàn bộ lời" --ra audio/tho.json` (cần `pip install faster-whisper`). Chữ có dấu `*` là mốc phải đoán, nghe lại chữ đó.

Cần thêm thời gian cho hình thì chèn lặng **giữa hai câu trọn vẹn**, sau dấu chấm. Không bao giờ chèn vào trong câu, kể cả ở dấu phẩy, và không kéo giãn giọng. Dùng `dat_cau()` trong `moc.py`: mỗi câu là một khối, tự tìm chỗ im nhất để cắt. Hình phải theo nhịp câu, không bẻ câu theo hình.

## Kiểm

`python3 $C nghe audio/tho.mp3` dùng một model khác, chạy trên máy, không biết trước lời. **Đừng tin bản chép của ElevenLabs**: nó lấy lại chữ mình gửi lên, nên đọc sai vẫn hiện đúng. Sai một chữ then chốt thì đổi bản đọc hoặc thu lại riêng câu đó.

`nghe` bắt sai chữ. `deu` bắt câu lệch giọng, thì thầm, nhỏ hẳn, ngắt giữa câu. Không lệnh nào biết giọng có hay không: luôn nhờ người dùng nghe.

**Vì sao có các luật này:** tập 8 bản 1 thu ba khối với chín chỉ dẫn khác nhau. Khối giữa cao gần gấp đôi cả bài, có câu thì thầm nhỏ hơn 13 dB. Lặng được chèn vào giữa câu. Người dùng nghe ra ngay: "đổi hẳn giọng", "giựt giựt". Bản 2 thu một lần, một chỉ dẫn, hết lỗi.

# OpenMontage × Thi Sử Hùng Ca

OpenMontage quản lý sản xuất, checkpoint, chi phí và Backlot. Các skill và engine của kênh vẫn là nguồn chuẩn cho lời, hình, giọng, nhịp và xuất phim. Không đưa mã AGPL của OpenMontage vào repo công khai này.

## Cài đặt (macOS/Linux, Python 3.12+, Node, FFmpeg)

Từ gốc `thisuhungca`:

```bash
python3 integrations/openmontage/bridge.py setup --install
```

Lệnh giữ OpenMontage ở `../OpenMontage`, ghim đúng commit trong `profile.json`, tạo liên kết 7 thư mục skill vào `.agents/skills/` để dùng luôn bản mới nhất của chúng trong thisuhungca. Không ghi đè skill có sẵn. Nếu Git không tải được vì lỗi môi trường nhưng HTTPS hoạt động, dùng archive nguồn ghim đúng commit (không tắt SSL):

```bash
python3 integrations/openmontage/bridge.py setup --archive --install
```

Dùng thư mục khác: đặt `--openmontage /path/to/OpenMontage` **trước** subcommand. Archive là bản nguồn cố định, không phải Git checkout. Nếu đã có checkout khác phiên bản, dùng thư mục riêng thay vì reset.

## ElevenLabs

Tạo API key mới, thêm vào biến môi trường (OpenMontage cũng có `.env` được ignore). Không ghi key vào `profile.json`, kịch bản, lệnh commit, hoặc chat. Chỉ cần thiết lập qua terminal riêng:

```bash
read -rs ELEVENLABS_API_KEY
export ELEVENLABS_API_KEY
```

Sau đó chạy từ cùng shell:

```bash
python3 integrations/openmontage/bridge.py doctor --preflight
```

Profile dùng `elevenlabs_tts`, `eleven_v4`, `vi`, `with_timestamps: true`, MP3. Mã giọng bình theo yêu cầu mới; giọng xướng vẫn theo mã trong `shared/giong-doc.md` (hiện trùng mã bình, cần xác nhận nếu muốn hai giọng riêng). Không đổi file đã thu ở các tập cũ. Không chuyển sang provider/model khác khi chưa có đồng ý. Chỉ thu khi lời, lựa chọn giọng và chi phí/credit được duyệt; không tự gọi lại khi lỗi.

## Khởi tạo một tập

Chốt `kich-ban.md` trước, rồi in brief khởi động dựa trên đúng thư mục tập. Ví dụ:

```bash
python3 integrations/openmontage/bridge.py brief binh-ngo-dai-cao/ep-06-bitter-gall
```

Mở OpenMontage trong agent, đưa brief này. Agent đọc pipeline `cinematic`, làm preflight và đề xuất runtime `hyperframes` + mode `atelier` cho video dọc. Giữ engine `video-poem-commentary`; OpenMontage quản lý các stage và artifact. Bảo toàn cổng duyệt giọng, tranh, cảnh nháp, phim nháp, phim cuối; không tự đăng.

## Nối audio OpenMontage vào timeline sẵn có

OpenMontage `elevenlabs_tts` xuất `voice.mp3` và `voice.mp3.alignment.json`, trong đó mỗi mốc có `word`, `start`, `end`. Import chuyển thành list `text`, `type`, `start`, `end` mà `shared/scripts/moc.py` đọc được, kiểm tra mốc so với độ dài MP3, lưu vào `audio/candidates/` (gitignore). Không gọi API và không trừ credit khi import/select.

```bash
python3 integrations/openmontage/bridge.py import-voice binh-ngo-dai-cao/ep-06-bitter-gall \
  --role binh --variant a --mp3 ../OpenMontage/projects/ep-06/assets/audio/binh-a.mp3

# Sau khi nghe và người dùng chọn bản A
python3 integrations/openmontage/bridge.py select-voice binh-ngo-dai-cao/ep-06-bitter-gall \
  --role binh --variant a
```

Làm tương tự với `--role tho`, `--variant b`. Nếu có giọng gốc của kênh, không cần thu lại. `select-voice` không tự ghi đè giọng đã chọn; `--replace` chỉ dùng khi đã có chấp thuận. Sau đó `dung.py moc`, `soi`, `soat`, `nghe`, `xuat` theo skill hiện hành. Giữ ID request/generation và quyết định lựa chọn trong `kich-ban.md` hoặc artifact của OpenMontage; không commit dữ liệu bí mật hay MP3.

## Kiểm thử cục bộ

```bash
python3 -m unittest discover -s integrations/openmontage -p 'test_*.py' -v
```

Các test không gọi ElevenLabs hoặc trừ credit. Luôn chạy preflight trên máy thật, rồi nghe thử giọng với API key an toàn trước khi sản xuất. Không xem việc tải và liên kết skill là chứng nhận đã dựng thành công một tập.

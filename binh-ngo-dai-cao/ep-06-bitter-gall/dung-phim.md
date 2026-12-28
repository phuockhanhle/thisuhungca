# Tiến độ dựng tập 6 — 28/12/2026

**Đã xuất bản dựng 1 đầy đủ, chờ người dùng duyệt giọng và hình.** Bản xem thử lời bình trước đó dài 18,23 giây; bản mới gồm toàn bộ 10 câu xướng và toàn bộ lời bình.

## Giọng đã nhận (ElevenLabs, người dùng tự thu)

| Đoạn | Tệp nguồn | Thời lượng |
| --- | --- | ---: |
| Hook | ElevenLabs_2026-12-28T22_24_44_giong-ke-chuyen-hao-hung_ivc_s50_sim75_v4.mp3 | 7,236 s |
| Bình | ElevenLabs_2026-12-28T22_25_07_giong-ke-chuyen-hao-hung_ivc_s50_sim75_v4.mp3 | 32,209 s |
| Chốt và móc | ElevenLabs_2026-12-28T22_26_09_giong-ke-chuyen-hao-hung_ivc_s50_sim75_v4.mp3 | 24,189 s |
| Xướng | bndc-3.mp3 (cắt ở 36,65 s, sau “đồ hồi”) | 36,650 s |

- Đã căn 178 âm tiết lời bình thật, giữ khoảng ngắt trong bản thu.
- Tệp `bndc-voice-2.mp3` là đoạn khác (mở đầu "Vừa rồi, nhân họ Hồ"), không dùng thay bản xướng.
- Bản xướng mới chứa đủ đoạn cần dùng và thêm câu tiếp theo sau khoảng lặng 36,22–37,32 s. Đã cắt ở 36,65 s, giữ nguyên tốc độ. Dùng ASR độc lập (Whisper tách cụm và Sherpa) cùng các khoảng ngừng để chỉnh mốc 82 âm tiết. Vài âm tiết không chắc là nội suy; chữ “trời”, “chốc đà”, “sách lược thao” cần nghe lại bằng tai. Giữ lời phụ đề đúng kịch bản.
- ASR có vài chữ chưa chắc, ghi trong `audio/parts.json`; cần nghe lại tên Câu Tiễn, Cối Kê, Nguyễn Trãi và chữ Ngô. ASR không phải bằng chứng giọng đọc sai.

## Dựng

- `prepare_audio.py`: chuyển bản thu, căn từ bằng faster-whisper, đối chiếu kịch bản.
- `tl.py`: timeline từ bản thu, tự tính lại thời lượng khi có xướng.
- `canh.py`: chuyển động 2.5D, phụ đề, tiêu đề, điểm nhấn; bảy depth map trong `../images` tạo từ tranh đã duyệt.
- `am.py`: phối giọng, nhạc nền và hiệu ứng theo engine của kênh. OpenMontage bridge đã setup/preflight; render bằng engine 2.5D hiện có, không đổi phong cách.
- Cấm xuất bản đầy đủ khi thiếu xướng; chế độ THISU_PREVIEW chỉ để soát hình, THISU_SAMPLE chỉ xuất khoảng có lời bình thật không cắt qua xướng chưa thu.
- Timeline thật: 105,91 s (8,0 s mở; 8,0–44,65 s xướng; 45,31 s bắt đầu bình; 78,07 s vào chốt; 96,17 s vào móc; 102,81 s chữ ký). Dài hơn chuẩn 85–95 s vì giữ đầy đủ đoạn thơ dài đã chọn và nguyên tốc độ bản thu.
- Sửa title khung người viết thành “Lam Sơn”, tránh nhầm tranh người viết với chân dung Lê Lợi.

## Soát

- Đã soát frame và sửa các vị trí chữ khó đọc; kiểm thử tự động không báo cảnh báo.
- Đoạn xem thử: −14,0 LUFS, true peak −4,3 dBFS; không lỗi giải mã khung hình. Chưa phải bản duyệt cuối.
- Bản đủ xướng: đã xem 25 khung đại diện, máy soát lại không báo cảnh báo. Giọng cao hơn nền 16,1 dB (hook), 14,2 dB (xướng), 18 dB (bình). Cần duyệt bằng tai các chỗ ASR chưa chắc; chưa xác nhận bản dịch từ bản in.

### Kết quả MP4

- Tên file giao: `Thi-Su-Hung-Ca-Tap-6-Nem-Mat-Nam-Gai.mp4`, 105,91 s, 1080×1920, 30 fps, 3177 khung, H.264 + AAC, 54.021.685 byte.
- −14,0 LUFS, đỉnh thật −2,0 dBFS, không báo khung đen; ffmpeg giải mã đủ không lỗi. Mốc biến đổi hình là các lần cắt cảnh đã định; đã xem ảnh ghép của bản MP4 thật.
- Nhận dạng độc lập trên MP4 xác nhận đủ phần mở, xướng, bình, chốt và câu móc “hai chữ gì”; không có câu thơ tiếp theo thừa sau “đồ hồi”. Vẫn cần người dùng nghe chính tả/phát âm và cảm xúc. Lưu ý phụ đề giữ lời kịch bản trong các âm tiết chưa chắc.
- File MP4 riêng tư đã giao qua thư viện, không đưa audio hoặc video lên repo.

## Tiếp tục từ thư mục này

Đảm bảo đã cài phụ thuộc engine của kênh, ffmpeg, faster-whisper. Các MP3/WAV nguồn và video xuất không lưu vào git.

```bash
python prepare_audio.py --hook /path/hook.mp3 --binh /path/binh.mp3 --chot /path/chot.mp3 --tho /path/bndc-3.mp3 --reuse-tho-timing
D=../../.claude/skills/video-poem-commentary/scripts/dung.py
python "$D" moc
python "$D" soat
python "$D" tieng
python "$D" xuat Binh-Ngo-dai-cao-tap-6.mp4
```

Nếu đã có `audio/binh.wav`, không cần chạy lại ba bản bình: chỉ `python prepare_audio.py --tho /path/bndc-3.mp3 --reuse-tho-timing`. Cờ này giữ mốc đã soát và tự cắt file thu gốc ở 36,65 giây. Nếu dùng một bản đọc khác thì bỏ cờ, căn lại và soát lại trước khi xuất. Có thể chỉ định model ASR cục bộ với `--model`.

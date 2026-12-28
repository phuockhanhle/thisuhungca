# Tiến độ dựng tập 6 — 28/12/2026

**Chưa xuất bản đầy đủ: còn thiếu bản xướng.** Đã làm đoạn xem thử 18,23 giây từ lời bình thật (Câu Tiễn, Cối Kê, Sử ký, túi mật), 540×960, H.264/AAC.

## Giọng đã nhận (ElevenLabs, người dùng tự thu)

| Đoạn | Tệp nguồn | Thời lượng |
| --- | --- | ---: |
| Hook | ElevenLabs_2026-12-28T22_24_44_giong-ke-chuyen-hao-hung_ivc_s50_sim75_v4.mp3 | 7,236 s |
| Bình | ElevenLabs_2026-12-28T22_25_07_giong-ke-chuyen-hao-hung_ivc_s50_sim75_v4.mp3 | 32,209 s |
| Chốt và móc | ElevenLabs_2026-12-28T22_26_09_giong-ke-chuyen-hao-hung_ivc_s50_sim75_v4.mp3 | 24,189 s |

- Đã căn 178 âm tiết lời bình thật, giữ khoảng ngắt trong bản thu.
- Tệp `bndc-voice-2.mp3` là đoạn khác (mở đầu "Vừa rồi, nhân họ Hồ"), không dùng thay bản xướng.
- Cần một MP3 xướng từ "Ta đây: Núi Lam Sơn dấy nghĩa" đến "Chỉ băn khoăn một nỗi đồ hồi", đúng kịch bản. Không đọc lại bằng giọng bình.
- ASR có vài chữ chưa chắc, ghi trong `audio/parts.json`; cần nghe lại tên Câu Tiễn, Cối Kê, Nguyễn Trãi và chữ Ngô. ASR không phải bằng chứng giọng đọc sai.

## Dựng

- `prepare_audio.py`: chuyển bản thu, căn từ bằng faster-whisper, đối chiếu kịch bản.
- `tl.py`: timeline từ bản thu, tự tính lại thời lượng khi có xướng.
- `canh.py`: chuyển động 2.5D, phụ đề, tiêu đề, điểm nhấn; bảy depth map trong `../images` tạo từ tranh đã duyệt.
- `am.py`: phối giọng, nhạc nền và hiệu ứng theo engine của kênh. OpenMontage bridge đã setup/preflight; render bằng engine 2.5D hiện có, không đổi phong cách.
- Cấm xuất bản đầy đủ khi thiếu xướng; chế độ THISU_PREVIEW chỉ để soát hình, THISU_SAMPLE chỉ xuất khoảng có lời bình thật không cắt qua xướng chưa thu.
- Tổng thời lượng ước tính với mốc xướng minh họa: 107,62 giây. Sẽ tính lại theo bản thu, không tua nhanh.

## Soát

- Đã soát frame và sửa các vị trí chữ khó đọc; kiểm thử tự động không báo cảnh báo.
- Đoạn xem thử: −14,0 LUFS, true peak −4,3 dBFS; không lỗi giải mã khung hình. Chưa phải bản duyệt cuối.
- Cần nghe thủ công bản thu, soát hình/phụ đề toàn tập và cân lại nhạc theo giọng xướng thật.

## Tiếp tục từ thư mục này

Đảm bảo đã cài phụ thuộc engine của kênh, ffmpeg, faster-whisper. Các MP3/WAV nguồn và video xuất không lưu vào git.

```bash
python prepare_audio.py --hook /path/hook.mp3 --binh /path/binh.mp3 --chot /path/chot.mp3 --tho /path/xuong.mp3
D=../../.claude/skills/video-poem-commentary/scripts/dung.py
python "$D" moc
python "$D" soat
python "$D" tieng
python "$D" xuat Binh-Ngo-dai-cao-tap-6.mp4
```

Nếu đã có `audio/binh.wav`, không cần chạy lại ba bản bình: chỉ `python prepare_audio.py --tho /path/xuong.mp3`. Có thể chỉ định model ASR cục bộ với `--model`.

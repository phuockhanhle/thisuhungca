# Dựng tập 7

Hình là cảnh 3D (`graphics-3d`), chữ phủ bằng engine bình thơ. Quy trình chung: `video-poem-commentary/references/ve-canh.md`, mục "Hình là cảnh 3D".

```bash
S=../../.claude/skills; export PYTHONPATH=$PWD/$S/shared/scripts:$PWD/$S/video-poem-commentary/scripts
D=$S/video-poem-commentary/scripts/dung.py; V=$S/video-poem-commentary/scripts/ve3d.py; G=$S/graphics-3d/scripts/dung.py
# audio/A.mp3, B.mp3, C.mp3 lấy lại từ ElevenLabs theo mã ghi trong kich-ban.md, mục Giọng
python3 chuan_bi.py audio/A.mp3 audio/B.mp3 audio/C.mp3      # cần faster-whisper; mốc đã soát có sẵn trong audio/*.json
python3 canh3d.py && python3 $G xay out/3d && python3 $G so out/3d
python3 $V chup 1,7,38,62 && python3 $D soi 1,7,38,62
python3 $V het                             # máy 2 nhân: khoảng 1 giờ rưỡi
python3 $D soat; python3 $D tieng; python3 $D xuat Binh-Ngo-dai-cao-tap-7.mp4; python3 $D nghe out/Binh-Ngo-dai-cao-tap-7.mp4
```

Chưa có giọng thì `python3 chuan_bi.py nhap` tạo mốc ước tính để soát hình. Lệnh `xuat` bị chặn khi còn mốc ước tính hoặc thiếu ảnh.

- **Đổi giọng là đổi mốc:** chạy lại từ đầu, xoá `out/3d/khung` trước khi `het`.
- **Khoảng lặng cố ý:** `cho_nghi` trong `tl.py` chèn lặng giữa các câu thơ và sau "đánh kẹp hai đầu", "rơi nước mắt", "rễ rau, và măng", "bốn con voi", "con ngựa của mình", "Chia cho quân sĩ". Không kéo giãn giọng.
- **Con ngựa bằng tàn lửa** hiện hai lần: hook và cao trào. Không dùng ở chỗ khác.
- Vị trí đống lửa, trại, than hồng trong `canh3d.py` đo trên ảnh; thay ảnh thì đo lại.

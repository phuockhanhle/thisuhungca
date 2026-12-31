# Dựng tập 6

**Bản 2 (29/12/2026):** cả phim là cảnh 3D three.js (skill `graphics-3d`), chữ và phụ đề phủ lên bằng engine bình thơ. Bản 1 (28/12) dùng 2.5D và lặp ảnh ở phần xướng.

## Bốn file

| File | Việc |
| --- | --- |
| `tl.py` | Dòng thời gian theo giọng. 24 khung mỗi giây |
| `canh3d.py` | Danh sách 28 cảnh, máy quay, sét, lửa, mưa, hạt, chữ khắc. Mọi mốc gọi `cue("lời đọc")`, không gõ số giây. Sinh `out/3d/canh.json` |
| `ve3d.py`, `ve3d.sh` | Vẽ khung 3D ra `out/3d/khung`, từng đoạn 8 giây. Hỏng giữa chừng thì chạy lại, đoạn xong được bỏ qua |
| `canh.py` | Đọc khung 3D, phủ câu thơ, tiêu đề, phụ đề, logo |

## Chạy lại từ đầu

```bash
S=../../.claude/skills
export PYTHONPATH=$PWD/$S/shared/scripts:$PWD/$S/video-poem-commentary/scripts
python3 canh3d.py
python3 $S/graphics-3d/scripts/dung.py xay out/3d
python3 $S/graphics-3d/scripts/dung.py so out/3d        # mọi cảnh phải ĐẠT
bash ve3d.sh                                            # máy 2 nhân không GPU: khoảng 1 giờ
D=$S/video-poem-commentary/scripts/dung.py
python3 $D soi 1,9,15.5,62,89.3,94
python3 $D tieng && python3 $D xuat Binh-Ngo-dai-cao-tap-6-ban-2.mp4
```

Xem thử vài khung cho nhanh: `python3 ve3d.py chup 9,15.5,40`, rồi `soi` cùng các giây đó. Sửa một cảnh thì xoá khung của đoạn 8 giây chứa cảnh đó trong `out/3d/khung` rồi chạy lại `ve3d.sh`.

## Giọng (người dùng tự thu bằng ElevenLabs)

| Đoạn | Tệp nguồn | Dài |
| --- | --- | ---: |
| Hook | ElevenLabs_2026-12-28T22_24_44_… | 7,236 s |
| Bình | ElevenLabs_2026-12-28T22_25_07_… | 32,209 s |
| Chốt | ElevenLabs_2026-12-28T22_26_09_…, chỉ dùng tới hết "Bình Ngô đại cáo." (`CHOT_HET` trong `tl.py`) | 17,055 s |
| Móc | `audio/ket.mp3`, ElevenLabs `eleven_v4`, giọng giong-ke-chuyen-hao-hung, bản `kQfMBLfAAlvkYu5BJmRg` (bản kia: `FCItDSettaM5ffEZIdQ7`), flow `g1uFg0XfArxILfhP9aia` | 8,64 s |
| Xướng | bndc-3.mp3, cắt ở 36,65 s sau chữ "đồ hồi" | 36,650 s |

Mốc từng chữ đã soát nằm trong `audio/*.json`, không cần căn lại. Ghép lại `binh.wav` và `tho.wav`:

```bash
python3 prepare_audio.py --hook HOOK.mp3 --binh BINH.mp3 --chot CHOT.mp3 --tho bndc-3.mp3 --reuse-tho-timing
```

Vài chữ máy nhận dạng không chắc (ghi trong `audio/parts.json`): "trời", "chốc đà", "sách lược thao". Phải nghe bằng tai.

## Điều học được

- `van_giay` để 0,05. Đặt 0,5 là tranh lốm đốm.
- Độ tiến của cảnh `lop` quá 1,1 thì vật ở gần rách khỏi nền. Muốn cận hơn thì cắt ảnh trước, như `tui-mat-gan`.
- `den_sang` trên 0,5 làm ảnh đêm ngả cam, `so` sẽ báo lệch.
- Câu thơ dài thì lật trang: vế đầu hiện trước, vế sau thay vào. Chữ to gần gấp rưỡi so với nhồi hai vế một lúc.
- Chữ hạt (`hat`) cần nền tối phía sau bằng khoá `nen`, đừng phủ dải tối ở `canh.py` lên trên nó.

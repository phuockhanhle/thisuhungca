# thisuhungca

Kịch bản và tư liệu cho các video về lịch sử và thần thoại Việt Nam.

## Nội dung

- [Backlog kênh](BACKLOG.md) (ý tưởng xếp theo ưu tiên, lịch đề xuất, việc cần nghiên cứu)
- [Bình Ngô đại cáo: mỗi tập một cách kể](binh-ngo-dai-cao/BACKLOG.md) (backlog riêng cho cả bài cáo, sáu dạng tập; tập 1–5 đã xong, tập 6 chờ thu giọng)
- [Lĩnh Nam chích quái: 22 kịch bản video](linh-nam-chich-quai/22-kich-ban.md) (dàn ý, phần sử liệu chưa kiểm chứng)
- [Lĩnh Nam chích quái: 22 kịch bản TikTok](linh-nam-chich-quai/22-kich-ban-tiktok.md) (lời dẫn, chữ trên màn hình và hình cho từng cảnh)

## Ra phim

Đủ ảnh, giọng, cảnh rồi thì một lệnh:

```
python3 render.py binh-ngo-dai-cao/ep-08-tot-dong           # phim thật
python3 render.py binh-ngo-dai-cao/ep-08-tot-dong --nhap    # phim nháp, nhanh hơn nhiều
```

Máy cần Node 22, ffmpeg và các gói Python ở `.claude/skills/shared/README.md`. Có GPU thì tự dùng. Bị ngắt thì chạy lại, khung 3D đã vẽ xong được giữ. Thiếu thành phần nào thì lệnh dừng và báo.

## Skill

Mở repo bằng Claude Code rồi nói điều mình muốn; Claude tự chọn skill.

**Đồ hoạ: chỉ làm hình**

| Skill | Làm gì | Nói thử |
| --- | --- | --- |
| [graphics-image](.claude/skills/graphics-image/SKILL.md) | Prompt ChatGPT bám màu một ảnh reference, soát và cân màu ảnh trả về | "Viết prompt ảnh cho tập 3, lấy màu từ haokiet.jpg" |
| [graphics-3d](.claude/skills/graphics-3d/SKILL.md) | three.js + VFX: ảnh phẳng thành 3D; thế giới dựng bằng code (núi, đồi, ruộng, cát, sông, biển mây, trại đêm); lửa, khói, sét, tuyết; 16 kiểu chuyển cảnh | "Biến ảnh bach-dang thành cảnh 3D 5 giây, có mưa" |
| [graphics-ink-wash](.claude/skills/graphics-ink-wash/SKILL.md) | Tranh thuỷ mặc, mực loang, núi đá vôi Việt Nam | "Cho tranh làng quê này loang ra từ nét mực" |

**Video: lo lời, giọng, nhịp, xuất phim**

| Skill | Loại video | Nói thử |
| --- | --- | --- |
| [video-poem-commentary](.claude/skills/video-poem-commentary/SKILL.md) | Bình luận thơ, từ kịch bản tới mp4 | "Làm tập tiếp theo của Bình Ngô đại cáo" |
| [video-poem-ink-wash](.claude/skills/video-poem-ink-wash/SKILL.md) | Đọc thơ trên tranh thuỷ mặc | "Làm video đọc Cáo tật thị chúng kiểu tranh mực" |
| [video-poem-3d](.claude/skills/video-poem-3d/SKILL.md) | Đọc thơ trên cảnh 3D, VFX | "Làm video đọc Nam quốc sơn hà, hoành tráng" |

Giọng, âm thanh, vùng an toàn, logo, cài đặt: [shared](.claude/skills/shared/README.md).

Gắn logo kênh lên clip bất kỳ: `python3 .claude/skills/shared/scripts/cong_cu.py logo CLIP.mp4 RA.mp4`

## OpenMontage

[Bridge OpenMontage](integrations/openmontage/README.md): cài bản ghim riêng ngoài repo, liên kết các skill, dùng pipeline cinematic với HyperFrames/atelier và nhập timestamp ElevenLabs về đúng định dạng giọng của kênh. Không lưu API key, MP3 hay code OpenMontage trong repo.

## Bản mẫu cũ

[Đề vách núi Truyền Đăng](examples/truyen-dang/README.md): bản nháp 1 viết riêng cho một bài, kèm danh sách điểm cần sửa. Làm phim mới thì dùng `graphics-3d`.

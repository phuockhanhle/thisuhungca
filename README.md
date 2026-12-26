# thisuhungca

Kịch bản và tư liệu cho các video về lịch sử và thần thoại Việt Nam.

## Nội dung

- [Backlog kênh](BACKLOG.md) (ý tưởng xếp theo ưu tiên, lịch đề xuất, việc cần nghiên cứu)
- [Bình Ngô đại cáo: mỗi tập một chữ](binh-ngo-dai-cao/BACKLOG.md) (backlog riêng cho cả bài cáo; tập 1 và 2 đã dựng, tập 3 có kịch bản và prompt ảnh)
- [Lĩnh Nam chích quái: 22 kịch bản video](linh-nam-chich-quai/22-kich-ban.md) (dàn ý, phần sử liệu chưa kiểm chứng)
- [Lĩnh Nam chích quái: 22 kịch bản TikTok](linh-nam-chich-quai/22-kich-ban-tiktok.md) (lời dẫn, chữ trên màn hình và hình cho từng cảnh)

## Skill

Mở repo bằng Claude Code rồi nói điều mình muốn; Claude tự chọn skill.

**Đồ hoạ: chỉ làm hình**

| Skill | Làm gì | Nói thử |
| --- | --- | --- |
| [do-hoa-anh](.claude/skills/do-hoa-anh/SKILL.md) | Prompt ChatGPT bám màu một ảnh reference, soát và cân màu ảnh trả về | "Viết prompt ảnh cho tập 3, lấy màu từ haokiet.jpg" |
| [do-hoa-3d](.claude/skills/do-hoa-3d/SKILL.md) | three.js + VFX: ảnh phẳng thành 3D, bay xuyên cảnh, khắc bia, hạt | "Biến ảnh bach-dang thành cảnh 3D 5 giây, có mưa" |
| [do-hoa-thuy-mac](.claude/skills/do-hoa-thuy-mac/SKILL.md) | Tranh thuỷ mặc, mực loang, núi đá vôi Việt Nam | "Cho tranh làng quê này loang ra từ nét mực" |

**Video: lo lời, giọng, nhịp, xuất phim**

| Skill | Loại video | Nói thử |
| --- | --- | --- |
| [video-binh-tho](.claude/skills/video-binh-tho/SKILL.md) | Bình luận thơ, từ kịch bản tới mp4 | "Làm tập tiếp theo của Bình Ngô đại cáo" |
| [video-doc-tho-thuy-mac](.claude/skills/video-doc-tho-thuy-mac/SKILL.md) | Đọc thơ trên tranh thuỷ mặc | "Làm video đọc Cáo tật thị chúng kiểu tranh mực" |
| [video-doc-tho-do-hoa](.claude/skills/video-doc-tho-do-hoa/SKILL.md) | Đọc thơ trên cảnh 3D, VFX | "Làm video đọc Nam quốc sơn hà, hoành tráng" |

Giọng, âm thanh, vùng an toàn, logo, cài đặt: [chung](.claude/skills/chung/README.md).

Gắn logo kênh lên clip bất kỳ: `python3 .claude/skills/chung/scripts/cong_cu.py logo CLIP.mp4 RA.mp4`

## Bản mẫu cũ

[Đề vách núi Truyền Đăng](vi-du/truyen-dang/README.md): bản nháp 1 viết riêng cho một bài, kèm danh sách điểm cần sửa. Làm phim mới thì dùng `do-hoa-3d`.

# thisuhungca

Kịch bản và tư liệu cho các video về lịch sử và thần thoại Việt Nam.

## Nội dung

- [Skill video thuỷ mặc loang mực](.claude/skills/thuy-mac-loang-muc/SKILL.md) (quy trình và script dựng video thơ kiểu tranh mực, mỗi bài chỉ cần một file mô tả cảnh)
- [Backlog kênh](BACKLOG.md) (ý tưởng xếp theo ưu tiên, lịch đề xuất, việc cần nghiên cứu)
- [Bình Ngô đại cáo: mỗi tập một chữ](binh-ngo-dai-cao/BACKLOG.md) (backlog riêng cho cả bài cáo; tập 1 và 2 đã dựng, tập 3 có kịch bản và prompt ảnh)
- [Lĩnh Nam chích quái: 22 kịch bản video](linh-nam-chich-quai/22-kich-ban.md) (dàn ý, phần sử liệu chưa kiểm chứng)
- [Lĩnh Nam chích quái: 22 kịch bản TikTok](linh-nam-chich-quai/22-kich-ban-tiktok.md) (lời dẫn, chữ trên màn hình và hình cho từng cảnh)

## Làm tập bình thơ tiếp theo

Mở repo bằng Claude Code rồi nói: **"Đọc skill dung-binh-tho và BACKLOG Bình Ngô đại cáo, làm tập tiếp theo."** Bốn skill đi theo thứ tự:

1. [Viết kịch bản](.claude/skills/binh-tho-tiktok/SKILL.md)
2. [Viết prompt ảnh](.claude/skills/viet-prompt-anh/SKILL.md)
3. [Dựng phim](.claude/skills/dung-binh-tho/SKILL.md): giọng, mốc chữ, cảnh, trộn tiếng, xuất, logo
4. Đăng, bật nhãn nội dung AI

Gắn logo kênh lên clip bất kỳ: `python3 .claude/skills/dung-binh-tho/scripts/dung.py logo CLIP.mp4 RA.mp4`

## Cách làm video khác

- [Skill dựng video thơ sử thi](.claude/skills/video-tho-su-thi/SKILL.md) (quy trình, kỹ thuật cảnh, âm thanh, lỗi cần tránh, cách nối với OpenMontage). Claude Code tự nhận khi mở repo này.
- [Mã nguồn mẫu: Đề vách núi Truyền Đăng](vi-du/truyen-dang/README.md) (bản nháp 1, kèm danh sách điểm cần sửa)

# Khung hình, chữ và kiểm trước khi đăng

Khổ 1080×1920.

## Vùng an toàn

| Vùng | x | y |
| --- | --- | --- |
| **Chữ quan trọng** (TikTok, Reels, Shorts) | 120–880 | 300–1240 |
| Logo góc của kênh | 56–440 | 120–250 |
| Phụ đề video bình thơ | 120–880 | khoảng 1205 |

Bên phải và phía dưới là nút và chú thích của nền tảng. Đo lại khi nền tảng đổi giao diện. Ba bộ dựng đều in cảnh báo khi chữ ra ngoài vùng này.

## Chữ

- Tối đa 2 dòng chính, 1 dòng phụ. Dòng chính 80–100 px, dòng phụ từ 38 px.
- Cả dòng hiện mờ rồi **từng chữ sáng dần** theo giọng, không cho từng chữ nhảy ra: dòng canh giữa sẽ trông lệch.
- Chữ đứng yên ít nhất nửa giây sau khi chữ cuối hiện đủ. Chữ không theo giọng: giữ 0,5 giây cộng 0,3 giây mỗi từ.
- Phông phải đủ dấu tiếng Việt. Đã thử tốt: Bona Nova SC (dáng khắc đá), Cormorant Garamond (tranh mực), Be Vietnam Pro (phụ đề). Chữ Hán: Ma Shan Zheng (thư pháp, không đủ mọi chữ phồn thể), LXGW WenKai TC (đủ phồn thể).
- Mặt người không để chữ đè.
- Kiểm lại chính tả bằng mắt trên ảnh chụp thử, nhất là dấu.

## Logo và chữ ký

```
python3 .claude/skills/shared/scripts/cong_cu.py logo CLIP.mp4 RA.mp4          # phim nền tối
python3 .claude/skills/shared/scripts/cong_cu.py logo CLIP.mp4 RA.mp4 --sang   # phim nền giấy sáng
```

Gắn logo góc và nối chữ ký 3 giây, nhận mọi khổ hình. Video bình thơ đã có sẵn trong bộ dựng, không chạy thêm. Dùng CapCut thì lấy `assets/logo-goc-1080x1920.png` (đặt lớp trên) và `assets/chu-ky-cuoi.mp4` (nối vào cuối).

## Trước khi giao

- [ ] `cong_cu.py kiem PHIM.mp4`, rồi **mở ảnh ghép ra nhìn**: không khung đen, chữ không bị cắt, không đè mặt người
- [ ] Giây có hình nhảy đột ngột chỉ trùng chỗ cắt cảnh hoặc cú loé cố ý
- [ ] Âm lượng quanh −14 LUFS, đỉnh dưới −1 dBFS
- [ ] Đúng tác giả, người dịch; có ghi dị bản, giai thoại; chi tiết phỏng dựng được nói rõ
- [ ] Nhắc người dùng nghe bằng tai (Claude không nghe được, đừng nói là đã nghe) và bật nhãn nội dung AI khi đăng
- [ ] Không commit mp3 giọng, wav, mp4 và `out/`: repo công khai

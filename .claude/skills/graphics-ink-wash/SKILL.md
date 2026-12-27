---
name: graphics-ink-wash
description: Vẽ tranh thuỷ mặc chuyển động với vết mực loang, có giọt mực rơi, một nét bút chạy qua sông núi, cảnh thấm ra từ nét. Có núi đá vôi Việt Nam vẽ bằng code, và bóc được nét mực của tranh ChatGPT để tranh đó tự loang ra giấy. Dùng khi cần tranh thuỷ mặc, tranh mực, mực loang, vết mực, ink wash, sumi-e, ink bleed, cho phim hoặc làm ảnh nền.
---

# Tranh thuỷ mặc và mực loang

Một nét bút không đứt chạy suốt bức tranh cuộn khổ ngang. Máy quay bám ngòi bút, núi sông thấm ra từ nét. Mỗi cảnh chỉ cần một file `canh.json`, không phải sửa code. Skill này chỉ lo **hình**. Lời thơ, giọng, xuất phim có tiếng: skill `video-poem-ink-wash`.

Hợp với bài tĩnh, có phong cảnh. Không hợp với trận đánh hay cận mặt: dùng `graphics-3d`.

## Quy trình

`$S` là `.claude/skills/graphics-ink-wash`. Cài đặt: [shared/README.md](../shared/README.md).

1. **Tạo dự án:** `bash $S/scripts/moi.sh <dự-án> [$S/examples/de-truyen-dang.json]`
2. **Sửa `canh.json`**, rồi `python3 $S/scripts/dung_tranh.py <dự-án>`. Mở `cuon.jpg` để xem cả bức cuộn, có vạch toạ độ và giây tại từng điểm của nét.
3. **Chụp thử:** `bash $S/scripts/xem.sh <dự-án> 0.4,1.5,3,5,8,11`, rồi mở `xem.jpg`. Sửa tới khi ổn. Chưa xuất cả phim.
4. **Xuất:** theo skill `video-poem-ink-wash`. Cần một tấm ảnh tĩnh thì chụp giây cuối:

   ```
   npx --yes hyperframes@0.10.71 snapshot <dự-án> --at 14.5 --no-browser-gpu -o <thư-mục-ra>
   ```

## canh.json

Toạ độ tính bằng pixel trên bức cuộn: x sang phải, y xuống dưới, cao 1920. Ba mẫu trong `examples/`: `cao-tat-thi-chung.json` (cành và hoa mai), `qua-deo-ngang.json` (tối giản), `de-truyen-dang.json` (vịnh núi đá vôi Việt Nam).

| Khoá | Ý nghĩa |
|---|---|
| `thoi_luong` | Độ dài, giây |
| `dich_y` | Đẩy cả bức tranh xuống bấy nhiêu điểm ảnh, chữ giữ nguyên. Dùng khi núi chạm vào thơ (các mẫu dùng 90–125) |
| `duong` | Các điểm nét bút đi qua: `[x, y]` hoặc `[x, y, giây]`. Điểm đầu là chỗ giọt mực rơi. Điểm đầu và điểm cuối bắt buộc có giây, các điểm giữa có giây khi cần khớp giọng |
| `nui` | Núi gần: `tranh`, `x` (tâm), `chan` (y chân núi), `co` (tỉ lệ), `dam` (0–1), `lat` (lật ngang). Liệt kê từ sau ra trước |
| `nui_xa` | Núi xa mờ, trôi chậm bằng nửa. `x` tính trên lớp riêng: điểm ở mép trái màn hình là nửa vị trí máy quay |
| `doi` | Các đoạn `[x0, x1]` mà nét bút là sườn đồi. Bên dưới được tô nhạt và thêm nét khô |
| `nuoc` | `tu`, `den`, `y` mặt nước. Tạo gợn sóng và bóng núi. Bỏ khoá này nếu không có nước |
| `thuyen`, `chim` | `x`, `y`, `giay` (tuỳ chọn). Chim thêm `so` |
| `canh` | Cành mọc từ nét: `[vị trí 0–1 dọc nét, góc rad, dài, dày]`. Góc âm là hướng lên |
| `hoa` | Một bông: `vi_tri`, `co` (tối đa 98), `giay` nở. `nu: false` để bỏ nụ |
| `chu` | Mỗi đoạn: `dong` (1–2 dòng) và `vao` (giây hiện từng chữ), hoặc `tu` và `den` để chia đều. `ra` là giây tắt. Tuỳ chọn `x`, `y`, `co` |
| `ten_bai`, `trien` | `chu`, `giay`. Mặc định tên bài nằm ngay dưới đoạn thơ cuối, dấu triện đi liền sau. Đổi chỗ bằng `x`, `y` |
| `but` | Tuỳ chọn. `rong` và `kho` dọc nét, dạng `[[vị trí 0–1, giá trị], ...]`. Khô càng cao, vết lông bút càng rõ |
| `toc_do_loang` | Mặc định 1. Tăng thì mực thấm nhanh hơn |
| `hat_giong` | Đổi số này để có dáng cành, gợn nước khác |

Chữ mặc định bắt đầu ở x 120, y 300, cỡ 90. Dòng dài quá vùng an toàn tự thu nhỏ.

## Ba nguồn tranh

| Nguồn | Tên trong `tranh` | Hợp với |
| --- | --- | --- |
| **Núi đá vôi Việt Nam**, vẽ bằng code | `dv1`–`dv8`, xem `examples/kho-da-voi.jpg` | Hạ Long, Ninh Bình, Cao Bằng, Phong Nha |
| Núi thuỷ mặc có sẵn | `s1p0`–`s2p7`, xem `examples/kho-nui.jpg` | Thơ thiền, núi cao chung chung. Mang dáng tranh Trung Hoa |
| **Tranh riêng của bạn** (ChatGPT vẽ) | Tên file trong `<dự-án>/paintings/` | Bài gắn với một nơi cụ thể: đèo, làng, chùa, cánh đồng |

Muốn thêm dáng núi đá vôi khác: `python3 $S/scripts/nui_da_voi.py <dự-án>/paintings --so 8 --hat 5`. Đổi `--hat` là ra bộ núi mới.

**Đưa tranh ChatGPT vào loang mực:** tranh phải là nét mực trên giấy trơn.

```
python3 $S/scripts/tach_muc.py images/lang.png <dự-án>/paintings/lang.png [--vung 0,0.1,1,0.6] [--rong 1180]
```

Lệnh bóc nét mực khỏi nền giấy, làm mép tan không đều như mực thấm hết giấy. Rồi đặt vào `nui` như một ngọn núi: `{"tranh": "lang", "x": 1900, "chan": 1520}`. Nền giấy còn dính thì tăng `--nguong`, mất nét nhạt thì giảm.

## Dàn cảnh

- **Nét bút dẫn nghĩa bài thơ.** Quyết định nét hoá thành gì ở câu cuối (cành mai, mái chùa, con đường) rồi mới xếp núi.
- **Khớp nhịp bằng mốc giây trên `duong`.** Cảnh hiện ở nơi ngòi bút đi qua, nên muốn núi hiện đúng câu nào thì cho nét tới x đó ngay trước câu ấy.
- **Tốc độ 400–700 px/giây.** Script in ra tốc độ nhanh nhất. Bài dài thì đi chậm lại: bức cuộn rộng tối đa 8192 px.
- **Chừa phần trên cho chữ.** Hai dòng thơ và tên bài nằm từ y 300 đến 590, nên đỉnh núi gần nên thấp hơn y 620. Sửa nhanh bằng `dich_y`.
- **Khung cuối phải thoáng.** Tên bài và dấu triện hiện ở đây. Script cảnh báo khi chữ ra ngoài vùng an toàn hoặc đè lên thuyền, gợn nước.
- **Một màu nhấn duy nhất,** đỏ son, dành cho câu cuối và dấu triện.
- **Mỗi đoạn chữ đứng yên ít nhất nửa giây** sau khi chữ cuối hiện đủ.

## Cách hoạt động

`dung_tranh.py` vẽ tranh, rồi tính trước "bản đồ thời gian": mực chạm tới từng điểm ảnh vào giây nào, lan ra từ nét bút, nhanh ở chỗ tranh đậm và chậm ở chỗ giấy trống (`loan.c`). `lib/scene.js` so bản đồ này với giây hiện tại. Điểm vừa thấm thì đậm và nhoè, rồi nét dần như mực khô.

Vì mọi khung hình chỉ phụ thuộc vào giây, video xuất ra không nhấp nháy và đổi nhịp không phải vẽ lại. Khi sửa `scene.js`, giữ nguyên tắc đó: không dùng đồng hồ thật, `Math.random()` hay mô phỏng chạy tuần tự từng khung.

`index.html`, `lib/data.js` và phần lớn `assets/` là file sinh ra. Sửa `canh.json`, không sửa trực tiếp.

## Bản quyền

- Tranh núi `s1p0`–`s2p7` do AI vẽ, nên bật nhãn nội dung AI khi đăng. Núi `dv` vẽ hoàn toàn bằng code.
- Tranh núi, giọt mực, vết toé: [OpenShanshui](https://github.com/flowith-ai/OpenShanshui), MIT, © 2026 Flowith. `moi.sh` tải đúng một phiên bản đã ghim. Không dùng nhạc và logo của repo đó vì chúng không theo MIT.
- Phông Cormorant Garamond và Be Vietnam Pro: OFL. three.js: MIT. GSAP: giấy phép riêng của GSAP.

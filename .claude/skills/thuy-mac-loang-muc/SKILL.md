---
name: thuy-mac-loang-muc
description: Làm video dọc 1080×1920 kiểu tranh thuỷ mặc loang mực cho kênh Thi Sử Hùng Ca, trong đó giọt mực rơi, một nét bút chạy qua sông núi, cảnh thấm ra từ nét và thơ hiện theo giọng đọc. Dùng khi người dùng muốn làm video thơ hoặc phong cảnh kiểu thuỷ mặc, tranh mực, loang mực, ink wash, sumi-e, hoặc nói "cách E".
---

# Video thuỷ mặc loang mực

Một nét bút không đứt chạy suốt bức tranh cuộn khổ ngang. Máy quay bám ngòi bút, núi sông thấm ra từ nét, chữ hiện theo giọng đọc. Mỗi bài thơ chỉ cần một file `canh.json`. Không phải sửa code.

Hợp với bài ngắn, tĩnh, có phong cảnh: thơ thiền, thơ thu, thơ đề núi. Không hợp với cảnh trận đánh hay cận mặt nhân vật.

## Quy trình

Trong các lệnh dưới, `$S` là thư mục chứa file này.

1. **Chốt lời thơ.** Đối chiếu nguyên văn với nguồn, ghi đúng tác giả và người dịch. Đổi lời về sau là phải khớp lại chữ và xuất lại.
2. **Có giọng đọc và mốc từng chữ.**
   - Đọc cả bài một lần liền mạch, một sắc thái. Không ghép nhiều lần đọc. Chỉ đọc thơ, không thêm lời dẫn, trừ khi người dùng muốn.
   - Giọng ElevenLabs: lấy trường `words` nó trả về, bỏ các mục thuộc chỉ dẫn trong ngoặc vuông.
   - Người dùng tự thu: `python3 $S/scripts/moc_chu.py giong.mp3 "toàn bộ lời" --luc 3.0`. `--luc` là giây đặt giọng vào video.
3. **Tạo dự án:** `bash $S/scripts/moi.sh <dự-án> [$S/vi-du/qua-deo-ngang.json]`
4. **Sửa `canh.json`**, rồi `python3 $S/scripts/dung_tranh.py <dự-án>`. Mở `cuon.jpg` để xem cả bức cuộn, có vạch toạ độ và giây tại từng điểm của nét.
5. **Chụp thử:** `bash $S/scripts/xem.sh <dự-án> 0.4,1.5,3,5,8,11`, rồi mở `xem.jpg`. Sửa tới khi ổn. Chưa xuất cả video.
6. **Tiếng:** `python3 $S/scripts/tieng.py <dự-án> [--giong giong.mp3 --luc 3.0]`, sau đó chạy lại `dung_tranh.py` một lần để trang nhận file tiếng.
7. **Xuất và nén:**

   ```
   cd <dự-án>
   npx --yes hyperframes@0.10.65 render . --fps 24 -o goc.mp4 --no-browser-gpu
   ffmpeg -i goc.mp4 -c:v libx264 -crf 19 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart dang-tiktok.mp4
   ```

   Trên máy 2 nhân không có GPU, 16 giây mất khoảng 7 phút. Chạy nền với giới hạn thời gian dài. Máy có GPU thì bỏ `--no-browser-gpu`.
8. **Kiểm tra video đã nén:** xem lại một dải khung hình, và nhờ người dùng nghe bằng tai. Claude không nghe được, đừng nói là đã nghe.

Cần có: Node.js 22.19+, Python 3 với `numpy` và `opencv-python-headless`, `gcc`, `ffmpeg`, `git`.

## canh.json

Toạ độ tính bằng pixel trên bức cuộn: x sang phải, y xuống dưới, cao 1920. Xem hai mẫu trong `vi-du/`: `cao-tat-thi-chung.json` (đủ cành và hoa) và `qua-deo-ngang.json` (tối giản).

| Khoá | Ý nghĩa |
|---|---|
| `thoi_luong` | Độ dài video, giây |
| `duong` | Các điểm nét bút đi qua: `[x, y]` hoặc `[x, y, giây]`. Điểm đầu là chỗ giọt mực rơi. Điểm đầu và điểm cuối bắt buộc có giây, các điểm giữa có giây khi cần khớp giọng |
| `nui` | Núi gần: `tranh`, `x` (tâm), `chan` (y chân núi), `co` (tỉ lệ), `dam` (0–1), `lat` (lật ngang). Liệt kê từ sau ra trước |
| `nui_xa` | Núi xa mờ, trôi chậm bằng nửa. `x` tính trên lớp riêng: điểm ở mép trái màn hình là nửa vị trí máy quay |
| `doi` | Các đoạn `[x0, x1]` mà nét bút là sườn đồi. Bên dưới được tô nhạt và thêm nét khô |
| `nuoc` | `tu`, `den`, `y` mặt nước. Tạo gợn sóng và bóng núi. Bỏ khoá này nếu không có nước |
| `thuyen`, `chim` | `x`, `y`, `giay` (tuỳ chọn). Chim thêm `so` |
| `canh` | Cành mọc từ nét: `[vị trí 0–1 dọc nét, góc rad, dài, dày]`. Góc âm là hướng lên |
| `hoa` | Một bông: `vi_tri`, `co` (tối đa 98), `giay` nở. `nu: false` để bỏ nụ |
| `chu` | Mỗi đoạn: `dong` (1–2 dòng) và `vao` (giây hiện từng chữ), hoặc `tu` và `den` để chia đều. `ra` là giây tắt. Tuỳ chọn `x`, `y`, `co` |
| `ten_bai`, `trien` | `chu`, `giay`, `y` |
| `but` | Tuỳ chọn. `rong` và `kho` dọc nét, dạng `[[vị trí 0–1, giá trị], ...]`. Khô càng cao, vết lông bút càng rõ |
| `toc_do_loang` | Mặc định 1. Tăng thì mực thấm nhanh hơn |
| `hat_giong` | Đổi số này để có dáng cành, gợn nước khác |

Mười sáu ngọn núi có sẵn nằm trong `vi-du/kho-nui.jpg`. Muốn dùng núi riêng, đặt PNG nền trong suốt vào `<dự-án>/tranh/ten.png` rồi ghi `"tranh": "ten"`. Ảnh nên rộng ít nhất 600 px.

## Nguyên tắc dàn cảnh

- **Nét bút dẫn nghĩa bài thơ.** Quyết định nét hoá thành gì ở câu cuối (cành mai, mái chùa, con đường) rồi mới xếp núi.
- **Khớp giọng bằng mốc giây trên `duong`.** Cảnh hiện ở nơi ngòi bút đi qua, nên muốn núi hiện đúng câu nào thì cho nét tới x đó ngay trước câu ấy.
- **Tốc độ 400–700 px/giây.** Script in ra tốc độ nhanh nhất. Bài dài thì đi chậm lại: bức cuộn rộng tối đa 8192 px.
- **Chừa phần trên cho chữ.** Hai dòng chữ mặc định nằm từ y 190 đến 425, nên đỉnh núi gần nên thấp hơn y 500.
- **Khung cuối phải thoáng.** Dừng `nuoc` và thuyền trước khung cuối để tên bài và dấu triện không đè lên. Script cảnh báo khi bị đè. Tránh đặt chữ quan trọng dưới y 1550 vì giao diện TikTok che.
- **Một màu nhấn duy nhất,** đỏ son, dành cho câu cuối và dấu triện.
- **Mỗi đoạn chữ đứng yên ít nhất nửa giây** sau khi chữ cuối hiện đủ.

## Cách hoạt động

`dung_tranh.py` vẽ tranh, rồi tính trước "bản đồ thời gian": mực chạm tới từng điểm ảnh vào giây nào, lan ra từ nét bút, nhanh ở chỗ tranh đậm và chậm ở chỗ giấy trống (`loan.c`). `lib/scene.js` so bản đồ này với giây hiện tại. Điểm vừa thấm thì đậm và nhoè, rồi nét dần như mực khô.

Vì mọi khung hình chỉ phụ thuộc vào giây, video xuất ra không nhấp nháy và đổi nhịp không phải vẽ lại. Khi sửa `scene.js`, giữ nguyên tắc đó: không dùng đồng hồ thật, `Math.random()` hay mô phỏng chạy tuần tự từng khung.

`index.html`, `lib/data.js` và phần lớn `assets/` là file sinh ra. Sửa `canh.json`, không sửa trực tiếp.

## Lưu ý khi đăng

- Tranh núi có sẵn do AI vẽ, nên bật nhãn nội dung AI.
- Núi trong kho mang dáng tranh Trung Hoa. Bài gắn với địa danh Việt Nam cụ thể nên dùng tranh núi riêng.
- Tranh núi, giọt mực, vết toé: [OpenShanshui](https://github.com/flowith-ai/OpenShanshui), MIT, © 2026 Flowith. `moi.sh` tải đúng một phiên bản đã ghim. Không dùng nhạc và logo của repo đó vì chúng không theo MIT.
- Phông Cormorant Garamond và Be Vietnam Pro: OFL. three.js: MIT. GSAP: giấy phép riêng của GSAP.

---
name: dung-binh-tho
description: Dựng trọn một video bình thơ dọc 9:16 cho kênh Thi Sử Hùng Ca, từ kịch bản ra file mp4 đăng TikTok, theo đúng kiểu series Bình Ngô đại cáo (ảnh mực trên giấy cổ, máy quay 2.5D, chữ hiện theo giọng, logo góc, chữ ký cuối). Dùng khi người dùng nói làm tập tiếp theo, dựng video, sửa một tập đã có, đổi đoạn kết, hoặc gắn logo kênh lên một clip bất kỳ.
---

# Dựng video bình thơ

Mỗi tập là một thư mục, có ba file Python ngắn. Bộ máy chung nằm trong `scripts/`, không phải viết lại.

| File của tập | Chứa gì |
| --- | --- |
| `kich-ban.md` | Lời, bảng cảnh, nguồn. **Đọc trước tiên** |
| `prompt-anh.md` | Prompt để người dùng dán vào ChatGPT |
| `tl.py` | Dòng thời gian: cắt giọng, đặt vào phim |
| `canh.py` | Hình: mỗi cảnh một hàm |
| `am.py` | Tiếng: nhạc, trống, đàn, gió |
| `audio/*.json` | Mốc từng chữ. File mp3 giọng không có trong repo |
| `img/` | Ảnh riêng của tập. Không thấy thì máy tự tìm ở `../anh/` |

Lệnh chung, chạy **trong thư mục của tập**:

```
D=<gốc repo>/.claude/skills/dung-binh-tho/scripts/dung.py
python3 $D            # in danh sách lệnh
```

## Người dùng bảo "làm tiếp" thì làm gì

1. Đọc `binh-ngo-dai-cao/BACKLOG.md`, bảng mùa 1. Tập tiếp theo là tập đầu tiên chưa ghi "Đã dựng xong".
2. Đọc `kich-ban.md` của tập đó. Người dùng có thể đã sửa: **bản trong file là bản đúng**.
3. Hỏi đúng một lần: lời đã chốt chưa. Đổi lời sau khi thu giọng là phải khớp lại gần hết.
4. Xem ảnh đã có chưa. Chưa có thì đưa khối prompt trong `prompt-anh.md`, rồi **làm giọng trong lúc chờ ảnh**.
5. Đi tiếp theo quy trình dưới.

## Cài đặt một lần

```
python3 -m venv ~/.venv-thisu && source ~/.venv-thisu/bin/activate
pip install -r .claude/skills/dung-binh-tho/requirements.txt
```

Cần thêm `ffmpeg` (Mac: `brew install ffmpeg`). Trong môi trường của Claude trên web thì `pip install --break-system-packages`. Hai model (độ sâu 99 MB, nghe tiếng Việt 60 MB) tự tải lần đầu vào `~/.cache/thi-su`.

## Quy trình

### 1. Tạo tập

`python3 $D tao binh-ngo-dai-cao/tap-04-ten-chu` chép ba file mẫu và tạo `audio/`, `img/`. Thư mục đã có kịch bản vẫn chạy được, kịch bản giữ nguyên.

### 2. Giọng

Dùng connector ElevenLabs, model `eleven_v4`. Chi tiết và lỗi hay gặp: [references/giong-doc.md](references/giong-doc.md).

- Xướng thơ: `3vgkUMzfIXcZwpDAF4z5` (giọng của kênh, clone).
- Bình: `KJmTHSk3TjHp87WObL98` (Ba Lúc).
- Thơ một file, bình một file. Mỗi file 2 bản đọc, chọn một, đổi tên thành `tho.mp3/json` và `binh.mp3/json`.
- `dung.py nghe` để bắt lỗi đọc. **Đừng tin bản chép của ElevenLabs**: nó lấy lại chữ mình gửi lên, nên đọc sai vẫn hiện đúng.

### 3. Dòng thời gian

Đặt `HOOK` (số chữ phần hook trong file bình) trong `tl.py`, rồi `python3 $D moc`. Lệnh này in số thứ tự và giây của từng chữ. **Mọi thời gian trong `canh.py` lấy từ đây, không ước lượng.**

Cả phim 85–95 giây. Dài quá thì cắt lời, đừng tua nhanh giọng.

### 4. Ảnh

`python3 $D nhan THU_MUC_ANH` cắt 9:16, phóng nét, tính độ sâu, lưu vào `img/`. Rồi **mở từng ảnh ra nhìn**, soát theo tiêu chí trong `prompt-anh.md` (cách soát: skill `viet-prompt-anh`).

Ảnh chưa về vẫn dựng được: dùng tạm ảnh trong `../anh/`.

### 5. Hình

Viết `canh.py`. Bộ hàm, công thức cảnh và vùng an toàn: [references/ve-canh.md](references/ve-canh.md). Tập mẫu để bắt chước: `binh-ngo-dai-cao/tap-02-bang-chung/canh.py`.

Vẽ thử nhiều lần, vì rẻ: `python3 $D soi 0.5,3,8,12.4,...` rồi nhìn `out/soi.jpg`. Mỗi cảnh xem ít nhất một khung lúc nhiều chữ nhất. **Chưa soi hết các cảnh thì chưa xuất phim.**

### 6. Tiếng

Viết `am.py`, chạy `python3 $D tieng`. Lệnh in độ chênh giữa giọng và nền ở ba phần. Dưới 5 dB thì hạ `nen`. Chi tiết: [references/am-thanh.md](references/am-thanh.md).

### 7. Xuất và kiểm

`python3 $D xuat binh-tho-tap-3-xich-tu.mp4`. Một phim 90 giây mất chừng 4–5 phút trên máy 2 nhân, nhanh hơn nhiều trên Mac nhiều nhân.

Trước khi giao:

- [ ] Nhìn ảnh ghép `out/*.soat.jpg`: không khung đen, chữ không đè mặt người, chữ không bị cắt.
- [ ] Âm lượng quanh −14 LUFS, đỉnh dưới −1 dBFS.
- [ ] `dung.py nghe` trên file phim: câu móc tập sau nghe đúng.
- [ ] Móc cuối phim **đúng với tập kế tiếp trong BACKLOG**. Từng sai chỗ này, phải làm lại đoạn kết.
- [ ] Logo góc có suốt phim, tắt trước chữ ký. Chữ ký 3 giây.
- [ ] Nói với người dùng điều chưa kiểm được: chưa ai nghe bằng tai.

### 8. Lưu lại

Chuyển ảnh dùng chung được sang `../anh/`. Cập nhật BACKLOG và ghi generation id của giọng vào `kich-ban.md`. Commit lên nhánh, mở PR. **Không commit mp3 giọng, không commit `out/`**: repo công khai.

## Khuôn một tập

| Phần | Giây | Hình | Tiếng |
| --- | --- | --- | --- |
| Hook | 0–8 | Khung đầu đã có chữ to và chuyển động. Không logo lớn, không mở từ đen | Trống ngay giây 0 |
| Xướng thơ | 20–25 | Chỉ thơ và cảnh. Chữ sáng dần theo giọng. Không giảng | Nhạc lên, đàn tranh |
| Bình | 40–50 | Đổi hình mỗi 2,5–6 giây. Chữ chốt đập xuống đúng lúc đọc | Nhạc lùi, trống ở chữ chốt |
| Móc tập sau | 5–6 | "Tập N" và tên tập | Nền trầm dâng |
| Chữ ký | 3 | `chu_ky(t, KET)` | Một tiếng trống, tắt dần |

## Sửa một tập đã xong

- **Đổi đoạn kết:** thu riêng câu mới thành `audio/ket.mp3`, thêm `SK` trong `tl.py` (xem `tap-01-chu-de/tl.py`), sửa cảnh cuối, xuất lại.
- **Dựng lại tập cũ trên máy mới:** giọng không có trong repo. Lấy lại từ ElevenLabs bằng generation id ghi ở `kich-ban.md`, lưu thành `audio/tho.mp3`, `binh.mp3`, `ket.mp3`. Mốc chữ thì có sẵn.

## Gắn logo lên clip khác

```
python3 $D logo CLIP.mp4 RA.mp4
```

Gắn logo góc và nối chữ ký 3 giây. Nhận mọi khổ hình, có tiếng hay không. Dùng CapCut thì lấy hai file trong `tai-san/`: `logo-goc-1080x1920.png` (đặt lớp trên, kéo hết clip) và `chu-ky-cuoi.mp4` (nối vào cuối).

## Điều người dùng đã chốt

- Tập kể **mình đã làm gì để có quyền nói câu đó**, không chấm đúng sai cho Nguyễn Trãi.
- Mỗi tập một chữ. Kết tập này dẫn đúng sang tập sau.
- Logo ở góc suốt phim và chữ ký ở cuối, mọi tập.
- Bình bằng lời kể cho bạn nghe, không văn mẫu.

---
name: video-poem-commentary
description: Làm trọn video dọc bình luận thơ, hịch, cáo cho kênh Thi Sử Hùng Ca, từ chọn đoạn, viết hook và lời bình tới file mp4 đăng TikTok (xướng thơ, rồi lời bình có phụ đề, ảnh mực 2.5D, logo và chữ ký). Dùng khi người dùng muốn bình thơ, giải nghĩa một câu thơ, viết hoặc sửa kịch bản bình, viết hook, làm tập tiếp theo của Bình Ngô đại cáo hay series bình khác, sửa một tập đã có, hoặc gửi một video bình thơ nhờ review. Không dùng cho video chỉ đọc thơ.
---

# Video bình thơ

Mỗi tập là một thư mục, có ba file Python ngắn. Bộ máy chung nằm trong `scripts/`, không phải viết lại.

| File của tập | Chứa gì |
| --- | --- |
| `kich-ban.md` | Lời, bảng cảnh, nguồn. **Đọc trước tiên** |
| `prompt-anh.md`, `bang-mau.json` | Prompt để người dùng dán vào ChatGPT, bảng màu của reference |
| `tl.py` | Tên bài và tác giả (`BAI`), lời thơ chia dòng (`THO`), dòng thời gian |
| `canh.py` | Hình: mỗi cảnh một hàm |
| `am.py` | Tiếng: nhạc, trống, đàn, gió |
| `audio/*.json` | Mốc từng chữ. File mp3 giọng không có trong repo |
| `img/` | Ảnh riêng của tập. Không thấy thì máy tự tìm ở `../images/` |

Lệnh chung, chạy **trong thư mục của tập**:

```
D=<gốc repo>/.claude/skills/video-poem-commentary/scripts/dung.py
python3 $D            # in danh sách lệnh
```

## Việc nào đọc file nào

| Người dùng muốn | Đọc |
| --- | --- |
| Chọn đoạn, viết hook, viết lời bình, sửa kịch bản | [references/kich-ban.md](references/kich-ban.md) |
| Prompt ảnh, soát ảnh | skill `graphics-image` |
| Thu giọng, mốc chữ | [shared/giong-doc.md](../shared/giong-doc.md) |
| Vẽ cảnh | [references/ve-canh.md](references/ve-canh.md) |
| Trộn tiếng | [references/tieng.md](references/tieng.md) |
| Review một phim, soát trước khi xuất | [references/tu-xem-lai.md](references/tu-xem-lai.md) |

**Bảo "làm tập tiếp theo":**

1. Đọc BACKLOG của series (Bình Ngô đại cáo: `binh-ngo-dai-cao/BACKLOG.md`). Tập tiếp theo là tập đầu tiên chưa ghi "Đã dựng xong".
2. Đọc `kich-ban.md` của tập đó. Người dùng có thể đã sửa: **bản trong file là bản đúng**. Chưa có thì viết theo `references/kich-ban.md`.
3. Hỏi đúng một lần: lời đã chốt chưa. Đổi lời sau khi thu giọng là phải khớp lại gần hết.
4. Xem ảnh đã có chưa. Chưa có thì đưa khối prompt trong `prompt-anh.md`, rồi **làm giọng trong lúc chờ ảnh**.
5. Đi tiếp theo quy trình dưới.

Cài đặt: [shared/README.md](../shared/README.md).

## Quy trình

### 1. Tạo tập

`python3 $D tao <series>/ep-04-name` chép ba file mẫu và tạo `audio/`, `img/`. Thư mục đã có kịch bản vẫn chạy được, kịch bản giữ nguyên.

Mở `tl.py`, **điền `BAI` trước tiên**: tên bài, tác giả, bản dịch. Hai chỗ trên phim lấy từ đây: dòng đầu phần thơ và chữ ký cuối. Rồi chép lời thơ vào `THO`, mỗi dòng là một cảnh, dấu `|` là chỗ xuống dòng, đặt giữa hai cụm nghĩa và không quá 3 dòng; máy so từng chữ với giọng đọc và báo chỗ lệch.

### 2. Giọng

Thơ một file, **toàn bộ lời bình một file, một lần đọc, một chỉ dẫn giọng**, mỗi file 2 bản đọc. Chạy `python3 $D deu audio/binh.mp3`, KHÔNG ĐỀU thì thu lại chứ không ghép. Chọn một, đổi tên thành `audio/tho.mp3`, `tho.json`, `binh.mp3`, `binh.json`. Số đọc thành chữ, trên phụ đề đổi lại thành số bằng `phu_de`.

### 3. Dòng thời gian

Đặt `HOOK` (số **câu** phần hook trong file bình) trong `tl.py`, rồi `python3 $D moc`. Lệnh này in số thứ tự và giây của từng chữ. **Mọi thời gian trong `canh.py` lấy từ đây, không ước lượng.**

Cần chờ hình thì dùng `dat_cau` (lặng nằm giữa hai câu), không cắt trong câu.

Cần chờ hình thì dùng `dat_cau` (lặng nằm giữa hai câu), không cắt trong câu.

Cả phim 85–95 giây. Dài quá thì cắt lời, đừng tua nhanh giọng.

### 4. Ảnh

`python3 $D nhan THU_MUC_ANH` cắt 9:16, phóng nét, tính độ sâu, lưu vào `img/`. Rồi **mở từng ảnh ra nhìn**, soát theo skill `graphics-image`, kể cả phép đo màu.

Ảnh chưa về vẫn dựng được: ảnh thiếu được vẽ thử trên giấy trống, chỉ khi `xuat` mới báo lỗi. Ảnh tìm theo thứ tự `img/`, `../images/`, kho chung (có sẵn `bia`).

### 5. Hình

Viết `canh.py`. Bộ hàm, công thức cảnh và vùng an toàn: [references/ve-canh.md](references/ve-canh.md). Tập mẫu để bắt chước: `binh-ngo-dai-cao/ep-02-evidence/canh.py`.

Vẽ thử nhiều lần, vì rẻ: `python3 $D soi 0.5,3,8,12.4,...` rồi nhìn `out/soi.jpg`. Mỗi cảnh xem ít nhất một khung lúc nhiều chữ nhất. 

Rồi `python3 $D soat`: máy đi qua cả phim, báo chữ khó đọc, chữ đè nhau, cảnh tối, ảnh lặp. Sửa xong thì tự nhìn theo [references/tu-xem-lai.md](references/tu-xem-lai.md). **Chưa soi hết các cảnh thì chưa xuất phim.**

### 6. Tiếng

Viết `am.py`, chạy `python3 $D tieng`. Lệnh in độ chênh giữa giọng và nền ở ba phần. Dưới 5 dB thì hạ `nen`. Chi tiết: [references/tieng.md](references/tieng.md).

### 7. Xuất và kiểm

Đủ thành phần thì chỉ cần `python3 <gốc repo>/render.py .` (thêm `--nhap` để xem nháp): tự vẽ khung 3D, trộn tiếng, xuất. Làm từng bước thì `python3 $D xuat binh-tho-tap-3-xich-tu.mp4`. Một phim 90 giây mất chừng 4–5 phút trên máy 2 nhân, nhanh hơn nhiều trên Mac nhiều nhân.

Kiểm theo [shared/khung-hinh.md](../shared/khung-hinh.md), thêm ba điều riêng của loại này:

- [ ] Móc cuối phim **đúng với tập kế tiếp trong BACKLOG**. Từng sai chỗ này, phải làm lại đoạn kết.
- [ ] `dung.py nghe` trên file phim: câu móc tập sau nghe đúng.
- [ ] Tên bài, tác giả, người dịch ở chữ ký là của bài này.

### 8. Lưu lại

Chuyển ảnh dùng chung được sang `../images/`. Cập nhật BACKLOG và ghi generation id của giọng vào `kich-ban.md`. Commit lên nhánh, mở PR. **Không commit mp3 giọng, không commit `out/`**: repo công khai.

## Khuôn một tập

| Phần | Giây | Hình | Tiếng |
| --- | --- | --- | --- |
| Hook | 0–8 | Khung đầu đã có chữ to và chuyển động. Không logo lớn, không mở từ đen | Trống ngay giây 0 |
| Xướng thơ | 20–25 | Chỉ thơ và cảnh. Chữ sáng dần theo giọng. Không giảng | Nhạc lên, đàn tranh |
| Bình | 40–50 | Đổi hình mỗi 2,5–6 giây. Chữ chốt đập xuống đúng lúc đọc | Nhạc lùi, trống ở chữ chốt |
| Móc tập sau | 5–6 | "Tập N" và tên tập | Nền trầm dâng |
| Chữ ký | 3 | `chu_ky(t, KET)` | Một tiếng trống, tắt dần |

## Sửa một tập đã xong

- **Đổi đoạn kết:** thu riêng câu mới thành `audio/ket.mp3`, thêm `SK` trong `tl.py` (xem `ep-01-emperor/tl.py`), sửa cảnh cuối, xuất lại.
- **Dựng lại tập cũ trên máy mới:** giọng không có trong repo. Lấy lại từ ElevenLabs bằng generation id ghi ở `kich-ban.md`, lưu thành `audio/tho.mp3`, `binh.mp3`, `ket.mp3`. Mốc chữ thì có sẵn.

## Điều người dùng đã chốt

- **Một giọng từ đầu tới cuối, câu liền mạch.** Không thì thầm, không hét, không chẻ câu ngắn cho kịch tính.
- Nhạc đúng tình của đoạn: thắng trận thì nhạc khải hoàn, không dùng lại nhạc bi ([am-thanh.md](../shared/am-thanh.md)).
- Logo ở góc suốt phim và chữ ký ở cuối, mọi tập.
- Bình bằng lời kể cho bạn nghe, không văn mẫu.
- Riêng series Bình Ngô đại cáo: **không phải tập nào cũng giải một chữ**. Sáu dạng tập (Trận, Kẻ thù, Đạo nghĩa, Người, Chữ, Xướng) ở đầu `binh-ngo-dai-cao/BACKLOG.md`; chỉ giải chữ khi chữ là điển, và hai tập liền nhau phải khác dạng. Kết tập này dẫn đúng sang tập sau, và kể **mình đã làm gì để có quyền nói câu đó** chứ không chấm đúng sai cho Nguyễn Trãi.

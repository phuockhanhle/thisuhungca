---
name: viet-prompt-anh
description: Viết prompt tạo bộ ảnh cho một tập video của kênh Thi Sử Hùng Ca, dựa trên kế hoạch hoặc kịch bản của tập, để dán thẳng vào ChatGPT hoặc Codex. Prompt có mục tiêu và tiêu chí đạt cho từng ảnh, bắt model tự soát rồi vẽ lại ảnh chưa đạt. Dùng khi người dùng muốn có ảnh cho một tập, muốn prompt ảnh từ plan, hoặc gửi ảnh về để soát và viết prompt sửa.
---

# Viết prompt ảnh từ kế hoạch

Đầu ra là **một khối văn bản duy nhất**. Người dùng chép, dán vào ChatGPT, không phải sửa gì. Tên file ảnh trong prompt trùng tên dùng khi dựng phim.

## Quy trình

### 1. Đọc kế hoạch, rút ra bộ ảnh

Lấy bảng cảnh trong kịch bản của tập. Chưa có bảng cảnh thì dừng và làm bảng đó trước; prompt không cứu được kế hoạch mơ hồ.

- Gộp cảnh: một ảnh dùng được cho 2–3 cảnh nếu đổi khung và chuyển động. Mỗi tập 5–8 ảnh.
- Xem ảnh đã có trong `binh-ngo-dai-cao/anh/` trước khi đặt ảnh mới. Mở ảnh ra nhìn, đừng đoán theo tên. Ghi rõ ảnh nào dùng lại.
- Chữ, bản đồ có tên, cán cân, mũi tên, chữ Hán: **để code vẽ**, không nhờ ảnh AI.

### 2. Viết cho mỗi ảnh bốn thứ

| Mục | Câu hỏi phải trả lời |
| --- | --- |
| **Mục tiêu** | Tắt tiếng, che chữ, nhìn một giây: người xem phải hiểu hoặc cảm thấy gì? Một câu |
| **Mô tả** | Ai, ở đâu, đang làm gì, ánh sáng từ đâu. Viết tiếng Anh, 50–90 từ |
| **Bố cục** | Chủ thể nằm ở phần nào của khung, chỗ nào để trống cho chữ, ba lớp gần, giữa, xa |
| **Tiêu chí đạt** | 3–5 câu trả lời được bằng CÓ hoặc KHÔNG chỉ bằng cách nhìn ảnh |

Tiêu chí tốt là thứ đếm được hoặc chỉ tay vào được.

| Yếu | Mạnh |
| --- | --- |
| Hùng tráng, có hồn | Nhìn từ dưới lên; ngựa và người chiếm hơn nửa chiều cao khung |
| Đúng thời Lê sơ | Tóc búi hoặc đội khăn; không ai để tóc đuôi sam |
| Bố cục đẹp | Từ mép trên xuống 1/3 khung chỉ có trời hoặc sương |
| Nhiều cảm xúc | Mắt nhìn xuống tờ giấy, tay cầm bút, ngòi bút chưa chạm giấy |

### 3. Áp quy tắc bố cục cho phim

Rút ra từ tập 1; vi phạm là phải cắt lại khung hoặc chữ đè lên mặt người.

- Khổ dọc 9:16. Chữ thơ đặt trong vùng y 15–35% hoặc 48–62% chiều cao khung. Mỗi ảnh nói rõ vùng nào để trống.
- Đầu người không cao hơn mốc 35% nếu vùng trên dành cho chữ.
- Mặt phẳng để khắc chữ (bia, giấy, ván) phải trống trơn, nhìn thẳng, rộng khoảng nửa bề ngang trở lên.
- Ba lớp xa gần tách bạch, có sương ở giữa, để làm chuyển động chiều sâu.
- Chủ thể cách mép khung ít nhất 8%, vì máy quay sẽ phóng vào.
- Vật có thể bay hoặc rung (cờ, áo choàng, lửa) dùng màu đỏ gạch: script tìm vùng đỏ để làm gợn sóng.

### 4. Tra trước khi tả

Trang phục, vũ khí, kiến trúc đúng thời, ghi nguồn vào kế hoạch. Chưa tra được thì tả trung tính và ghi "phỏng dựng".

Model hay lái sang Trung Hoa hoặc Nhật Bản. Tả bằng vật cụ thể (nón rộng vành, nhà mái rạ, cau, trâu, thuyền nan), đừng chỉ viết "Vietnamese".

Ảnh từ ChatGPT hay mềm hơn ảnh tập 1, có vân li ti đều khắp. Phần phong cách chung trong mẫu đã có câu chống lỗi này, giữ nguyên câu đó.

Không tả máu me cận cảnh. Không vẽ chân dung người có thật ở thời có ảnh chụp.

### 5. Ghép vào mẫu

Dùng `mau/prompt-chatgpt.md`, thay hết chỗ trong ngoặc nhọn. Dùng Codex thì thêm phần cuối của file mẫu.

Lưu kết quả vào thư mục của tập, tên `prompt-anh.md`, rồi đưa khối prompt cho người dùng ngay trong câu trả lời.

Khi đưa, nhắc ba điều:

- Chọn chế độ **Thinking**. Theo OpenAI, chế độ này tạo được nhiều ảnh từ một prompt và tự kiểm lại ảnh.
- Đính kèm 1–2 ảnh mẫu phong cách từ tập trước, nếu có.
- ChatGPT dừng giữa chừng thì gõ **tiếp**.

### 6. Soát ảnh khi người dùng gửi về

```
python .claude/skills/viet-prompt-anh/scripts/kiem_anh.py THU_MUC_ANH --prompt prompt-anh.md
```

Script kiểm tên, khổ, cỡ, viền và độ trống của vùng chữ, rồi ghép `soat-anh.jpg`. Sau đó **tự nhìn từng ảnh** theo tiêu chí. Đừng tin bảng tự chấm của ChatGPT: model chấm bài của chính nó thường dễ dãi.

Ảnh chưa đạt thì viết prompt sửa ngắn, chỉ cho ảnh đó:

```
Sửa ảnh <ten.png>, giữ nguyên mọi thứ khác.
Đang sai: <thấy gì, ở đâu>.
Phải thành: <thấy gì, ở đâu>.
Vẽ xong, nhìn lại và trả lời CÓ hoặc KHÔNG: <tiêu chí>. KHÔNG thì sửa tiếp, tối đa 3 lần.
```

Lỗi nhỏ (chữ lạ, tay thừa ngón) thì sửa. Sai bố cục hoặc sai mục tiêu thì vẽ lại từ đầu, vì sửa dần thường làm ảnh bệt đi.

## Tự kiểm prompt trước khi giao

- [ ] Còn ngoặc nhọn nào chưa thay không?
- [ ] Người chưa đọc kịch bản có hiểu từng ảnh để làm gì không?
- [ ] Mọi tiêu chí có trả lời được bằng mắt không? Xoá tiêu chí cần kiến thức ngoài ảnh.
- [ ] Mô tả và tiêu chí có mâu thuẫn không (ví dụ "trời trống" mà lại có cờ ở phần trên)?
- [ ] Trong khối prompt không có dấu ba nháy ngược, để chép một lần là hết.
- [ ] Có câu cho trường hợp chỉ vẽ được một ảnh mỗi lượt không?

Ảnh đạt thì chuyển sang skill `dung-binh-tho`: `dung.py nhan THU_MUC_ANH`.

Ví dụ hoàn chỉnh: `binh-ngo-dai-cao/tap-03-xich-tu/`; bộ đã vẽ xong và lên phim: `binh-ngo-dai-cao/phu-toa-do-o-ma/`.

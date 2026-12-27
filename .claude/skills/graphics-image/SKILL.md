---
name: graphics-image
description: Tạo ảnh cho video của kênh Thi Sử Hùng Ca bằng ChatGPT. Viết prompt dán thẳng vào ChatGPT hoặc Codex, lấy bảng màu từ một ảnh reference rồi bắt cả bộ ảnh theo đúng màu đó, soát ảnh trả về, viết prompt sửa hoặc kéo màu lại bằng code. Dùng khi cần ảnh cho một tập, cần prompt ảnh từ kịch bản, muốn ảnh mới cùng màu với một ảnh có sẵn, hoặc khi người dùng gửi ảnh về để soát.
---

# Ảnh từ ChatGPT, bám màu reference

Đầu ra là **một khối văn bản duy nhất**. Người dùng chép, dán vào ChatGPT, không phải sửa gì. Tên file ảnh trong prompt trùng tên dùng khi dựng phim.

## Quy trình

### 1. Đọc kế hoạch, rút ra bộ ảnh

Lấy bảng cảnh trong kịch bản của tập. Chưa có bảng cảnh thì dừng và làm bảng đó trước; prompt không cứu được kế hoạch mơ hồ.

- **Mọi cảnh đều phải có ảnh,** kể cả cảnh chỉ có biển, rừng, đêm trại. Đừng để trống cho code dựng: cảnh code đứng cạnh tranh là lạc.
- Gộp cảnh: một ảnh dùng được cho 2–3 cảnh nếu đổi khung và chuyển động. Mỗi tập 5–8 ảnh.
- Mưa, tia sét, khói lớn, tàn lửa do code phủ lên, prompt phải dặn **đừng vẽ**. Lửa thì vẽ nhỏ, để code đặt lửa động đúng chỗ đó.
- Xem ảnh đã có trong kho của series (ví dụ `binh-ngo-dai-cao/images/`) trước khi đặt ảnh mới. Mở ảnh ra nhìn, đừng đoán theo tên. Ghi rõ ảnh nào dùng lại.
- Chữ, bản đồ có tên, cán cân, mũi tên, chữ Hán: **để code vẽ**, không nhờ ảnh AI.

### 2. Rút bảng màu từ ảnh reference

Hỏi người dùng ảnh nào là chuẩn màu. Không có thì dùng 1–2 ảnh đã đăng của series.

```
S=.claude/skills/graphics-image/scripts
python3 $S/bang_mau.py rut REF.jpg [REF2.jpg] --ra <tập>/bang-mau.json
```

Lệnh in một đoạn tiếng Anh có tên màu, mã hex, tỉ lệ và màu nhấn. Chép nguyên đoạn vào mục BẢNG MÀU của prompt. Lệnh cũng vẽ `bang-mau.jpg`, một dải ô màu.

- **Nhìn `bang-mau.jpg` trước khi dùng.** Màu nhấn phải đúng thứ người dùng thích ở ảnh đó. Sai thì sửa thẳng trong đoạn chép.
- Bộ ảnh có cả cảnh ngày và cảnh đêm thì đưa **hai** reference, một sáng một tối. Lệnh in **hai bảng riêng**. Đừng tự trộn: từng trộn hai ảnh lấy trung bình ở tập 3, màu giấy ra cam và tối, ChatGPT vẽ đúng theo màu sai đó.
- **Đặt ô "paper" cạnh ảnh reference.** Màu giấy chiếm nhiều diện tích nhất, sai một chút là cả bộ lệch.
- Reference chỉ để lấy màu và chất liệu. Prompt đã có câu cấm chép bố cục, giữ nguyên.
- Ảnh reference của người khác: chỉ lấy màu, không nhắc tên hoạ sĩ còn sống hay tên tác phẩm trong prompt.

### 3. Khoá cả độ đậm và nét, không chỉ màu

Đúng màu vẫn có thể lạc. Ảnh thẻ tre bản đầu của tập 4 đo màu ĐẠT, nhưng lên phim nhạt và sạch như tranh minh hoạ sách. Ba câu bắt buộc trong prompt:

- Dòng `TONE BALANCE` mà lệnh `rut` in ra: bao nhiêu phần trăm mực đậm.
- **Vật lớn không được mang màu giấy.** Vật vốn nhạt (thẻ tre, vải trắng, tuyết, cát) thì tả trong bóng, ngược sáng, ẩm, cũ, để nó xuống màu trung bình.
- Nét cọ khô, mảng mực đọng. Cấm nét viền mảnh đều và gạch bóng kiểu khắc in.

### 4. Viết cho mỗi ảnh bốn thứ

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

### 5. Áp quy tắc bố cục cho phim

Rút ra từ tập 1; vi phạm là phải cắt lại khung hoặc chữ đè lên mặt người.

- Khổ dọc 9:16. Chữ thơ đặt trong vùng y 15–35% hoặc 48–62% chiều cao khung. Mỗi ảnh nói rõ vùng nào để trống.
- Đầu người không cao hơn mốc 35% nếu vùng trên dành cho chữ.
- Mặt phẳng để khắc chữ (bia, giấy, ván) phải trống trơn, nhìn thẳng, rộng khoảng nửa bề ngang trở lên.
- Ba lớp xa gần tách bạch, có sương ở giữa: `graphics-3d` sẽ cắt ảnh theo các lớp này. Vật ở gần không dính liền với vật ở xa.
- Chủ thể cách mép khung ít nhất 8%, vì máy quay sẽ phóng vào.
- Vật có thể bay hoặc rung (cờ, áo choàng, lửa) dùng màu đỏ gạch: script tìm vùng đỏ để làm gợn sóng.

### 6. Tra trước khi tả

Trang phục, vũ khí, kiến trúc đúng thời, ghi nguồn vào kế hoạch. Chưa tra được thì tả trung tính và ghi "phỏng dựng".

Model hay lái sang Trung Hoa hoặc Nhật Bản. Tả bằng vật cụ thể (nón rộng vành, nhà mái rạ, cau, trâu, thuyền nan), đừng chỉ viết "Vietnamese".

Ảnh từ ChatGPT hay mềm hơn ảnh tập 1, có vân li ti đều khắp. Phần phong cách chung trong mẫu đã có câu chống lỗi này, giữ nguyên câu đó.

Không tả máu, xác, người đang bị giết, nhất là trẻ em: vẽ cái còn lại sau đó (nôi trống, mảnh vải, khói, dấu chân). Bộ ảnh phải có ảnh riêng cho **câu chốt**, cho thấy đúng điều câu đó nói. Cả tập một kiểu vẽ: mọi nhân vật đều đi qua ChatGPT cùng một reference, đừng vẽ người bằng code rồi đặt cạnh tranh. Thẻ tre, sách, bia thì yêu cầu để trống, chữ thêm sau bằng code. Không vẽ chân dung người có thật ở thời có ảnh chụp.

### 7. Ghép vào mẫu

Dùng `template/prompt-chatgpt.md`, thay hết chỗ trong ngoặc nhọn. Dùng Codex thì thêm phần cuối của file mẫu.

Lưu kết quả vào thư mục của tập, tên `prompt-anh.md`, rồi đưa khối prompt cho người dùng ngay trong câu trả lời.

Khi đưa, nhắc ba điều:

- Chọn chế độ **Thinking**. Theo OpenAI, chế độ này tạo được nhiều ảnh từ một prompt và tự kiểm lại ảnh.
- Đính kèm đúng ảnh reference đã rút màu, kèm `bang-mau.jpg`.
- ChatGPT dừng giữa chừng thì gõ **tiếp**.

### 8. Soát ảnh khi người dùng gửi về

```
python3 $S/kiem_anh.py THU_MUC_ANH --prompt prompt-anh.md     # tên, khổ, viền, vùng trống cho chữ
python3 $S/bang_mau.py do THU_MUC_ANH --theo bang-mau.json     # lệch màu, thiếu mực đậm
```

Script không biết ảnh vẽ đúng nội dung hay không. **Tự nhìn từng ảnh** theo tiêu chí. Đừng tin bảng tự chấm của ChatGPT: model chấm bài của chính nó thường dễ dãi.

| Kết quả đo màu | Làm gì |
| --- | --- |
| ĐẠT (sắc lệch tới 3,5) | Dùng luôn |
| CÂN (3,5–9, hoặc giấy tối hơn 4 bậc) | `bang_mau.py can THU_MUC_ANH --theo bang-mau.json --ra corrected`, rồi mở ảnh ra nhìn |
| NHẠT (phần tranh sáng hơn reference trên 23 bậc) | `can` không cứu được. Gửi prompt sửa độ đậm, hoặc vẽ lại |
| LỆCH (trên 9) | Thử `can` trước. Màu nhấn bị mất hoặc ảnh bệt đi thì gửi prompt sửa màu |

`can` kéo sắc giấy và mực về reference, làm sáng giấy ở cảnh ngày, và gần như không đụng tới vải đỏ, lửa. Lệch màu đều cả ảnh thì dùng nó, không cần vẽ lại. Nó không cứu được ảnh thiếu hẳn màu nhấn.

**Con số không thay được mắt.** Luôn ghép ảnh mới cạnh ảnh reference thành một hàng rồi nhìn. Bản đo đầu tiên từng báo 0% lệch cho một bộ ảnh mà nhìn cạnh nhau là thấy cam hơn hẳn.

Đã thử với 7 ảnh ChatGPT của tập 3: 2 ảnh đạt ngay, 5 ảnh phải cân, sau khi cân sắc lệch còn 0,8–1,1. Kênh đổi hẳn phong cách thì chỉnh lại ngưỡng ở đầu file.

Soát thêm hai điều ChatGPT hay tự chấm ĐẠT mà vẫn sai: **màu nhấn rò sang nhân vật khác** (lính địch đeo thắt lưng đỏ), và mây trời đỏ tranh chỗ với vật nối.

Ảnh chưa đạt thì viết prompt sửa ngắn, chỉ cho ảnh đó:

```
Sửa ảnh <ten.png>, giữ nguyên mọi thứ khác.
Đang sai: <thấy gì, ở đâu>.
Phải thành: <thấy gì, ở đâu>.
Vẽ xong, nhìn lại và trả lời CÓ hoặc KHÔNG: <tiêu chí>. KHÔNG thì sửa tiếp, tối đa 3 lần.
```

Prompt sửa độ đậm:

```
Giữ nguyên bố cục của <ten.png>. Tranh đang nhạt và sạch, trông như hình minh hoạ.
Phải thành: tranh mực đậm. Dưới phần trời, khoảng <số trong TONE BALANCE>% diện tích là mực gần đen đọng thành mảng; vật lớn ở màu trung bình hoặc tối; màu giấy chỉ còn ở trời, sương và vệt sáng mảnh. Bỏ nét viền mảnh đều, thay bằng nét cọ khô to nhỏ khác nhau.
Vẽ xong, đặt cạnh ảnh reference và trả lời CÓ hoặc KHÔNG: hai ảnh có đậm ngang nhau không? KHÔNG thì sửa tiếp, tối đa 3 lần.
```

Prompt sửa màu:

```
Giữ nguyên hình vẽ, nét cọ và bố cục của <ten.png>. Chỉ sửa màu.
Đang sai: <chép lời của lệnh đo: ngả xanh lạnh, màu rực quá...>.
Phải thành: đúng bảng màu đã cho, cùng màu giấy với ảnh reference đính kèm.
```

Lỗi nhỏ (chữ lạ, tay thừa ngón) thì sửa. Sai bố cục hoặc sai mục tiêu thì vẽ lại từ đầu, vì sửa dần thường làm ảnh bệt đi.

## Tự kiểm prompt trước khi giao

- [ ] Còn ngoặc nhọn nào chưa thay không?
- [ ] Người chưa đọc kịch bản có hiểu từng ảnh để làm gì không?
- [ ] Mọi tiêu chí có trả lời được bằng mắt không? Xoá tiêu chí cần kiến thức ngoài ảnh.
- [ ] Mô tả và tiêu chí có mâu thuẫn không (ví dụ "trời trống" mà lại có cờ ở phần trên)?
- [ ] Đoạn BẢNG MÀU đã thay bằng đoạn của lệnh `rut`, và không mô tả ảnh nào dùng màu ngoài bảng?
- [ ] Trong khối prompt không có dấu ba nháy ngược, để chép một lần là hết.
- [ ] Có câu cho trường hợp chỉ vẽ được một ảnh mỗi lượt không?

## Ảnh đạt rồi thì đi đâu

| Làm video | Lệnh |
| --- | --- |
| Bình thơ | `dung.py nhan THU_MUC_ANH` (skill `video-poem-commentary`) |
| Đọc thơ, cảnh 3D | Chép vào `<dự-án>/images/` (skill `graphics-3d`) |
| Đọc thơ, thuỷ mặc | `tach_muc.py` bóc nét mực khỏi giấy (skill `graphics-ink-wash`) |

Cần vật rời trên nền trong suốt (thuyền, đảo, lính) cho cảnh bay 3D: xin ChatGPT một bảng nhiều vật, nền trong suốt, cùng hướng sáng, rồi tách bằng `graphics-3d/scripts/tach_anh.py`.

Ví dụ hoàn chỉnh: `binh-ngo-dai-cao/ep-03-newborn/`; bộ đã vẽ xong và lên phim: `binh-ngo-dai-cao/extra-toa-do-o-ma/`.

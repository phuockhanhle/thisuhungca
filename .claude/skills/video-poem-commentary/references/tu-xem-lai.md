# Tự xem lại phim

Dùng ở hai lúc: trước khi `xuat` một tập đang dựng, và khi người dùng gửi một mp4 nhờ review.

## Phần máy làm

**Tập đang dựng:** `python3 $D soat` đi qua cả phim (chừng 20–30 giây) và báo:

| Báo | Sửa |
| --- | --- |
| Chữ khó đọc | Đổi màu chữ, hoặc thêm `band` / `mix` sau chữ. Đỏ không đi với lửa, với nền xanh đen |
| Thơ dài 4 dòng trở lên | Tách thành hai cảnh. Tối đa 3 dòng một lúc |
| Chữ đè chữ, ra ngoài vùng an toàn | Dời `y`, giảm cỡ |
| Cảnh gần như đen | Bớt `mix`. Tối thì vẫn phải thấy hình |
| Cảnh dài quá 9 giây | Đổi khung hoặc cắt cảnh |
| Ảnh quay lại quá 2 lần | Thay ảnh, hoặc xin thêm ảnh |

Lệnh này chỉ **báo**, không sửa và không chặn xuất. Lỗi nào cố ý (chữ Hán chồng lên nghĩa chẳng hạn) thì bỏ qua.

**mp4 có sẵn:** `python3 $D kiem PHIM.mp4` (độ dài, âm lượng, khung đen, ảnh ghép), `python3 $D nghe PHIM.mp4` (lời đọc), rồi xem mỗi giây một khung:

```
ffmpeg -v error -i PHIM.mp4 -vf "fps=1,scale=216:-1,tile=8x4" soat-%02d.jpg
```

## Phần phải tự nhìn

Máy không thấy những điều này. Mở từng cảnh, tắt tiếng, trả lời từng câu.

**Hình có kể đúng lời không**
- [ ] Ở câu chốt, hình cho thấy **đúng điều câu đó nói**. Câu nói đứa bé lớn lên cầm giáo thì khung đó phải có người lính trẻ, không phải vẫn là em bé hay một lá cờ.
- [ ] Vật nối của tập (mảnh vải đỏ, chữ, tờ giấy) quay lại ở khung chốt.
- [ ] Bỏ hết chữ đi, xem riêng dãy hình: có thấy chuyện đi từ đâu tới đâu không?

**Chữ**
- [ ] Chỗ xuống dòng rơi vào giữa hai cụm, không cắt đôi một cụm: "Nướng dân đen | trên ngọn lửa hung tàn", không phải "Nướng dân | đen trên".
- [ ] Không đè lên mặt, tóc, tay nhân vật. Phụ đề không đè lên vật đang được nói tới.
- [ ] Chữ chưa đọc tới vẫn đọc được lờ mờ. Không thấy thì tăng `dim`.

**Ảnh**
- [ ] Cả tập một kiểu vẽ. Tranh mực nhiều nét đi cạnh nhân vật vẽ phẳng thì lộ ngay. Vật vẽ bằng code phải có giấy, vết xước, cùng bảng màu.
- [ ] Nhân vật không có màu ngoài bảng màu, tay chân đúng số và đúng chỗ.
- [ ] Không có chữ giả do AI vẽ (thẻ tre, bia, sách).
- [ ] Không gắn tên một cuốn sách có thật lên chữ Hán bịa. Chưa có ảnh chụp trang thật thì để tờ giấy trống hoặc chỉ ghi tên sách.

**Cảnh tàn bạo**
- [ ] Không máu, không xác, không người đang bị giết, nhất là trẻ em. Vừa trái giọng kênh, vừa có nguy cơ bị nền tảng hạn chế. Cho thấy **cái còn lại**: chiếc nôi trống, mảnh vải, khói, bàn chân đi, dấu giày trên tro.

**Lời**
- [ ] Lời thơ trên phim khớp `kich-ban.md` từng chữ. Bài có dị bản thì cả tập theo **một** bản, và con số trong lời bình không cãi với bản đó.
- [ ] Độ dài đúng dự kiến trong kịch bản, lệch không quá 5 giây.

**Tiếng** (người xem nghe ra trước khi thấy lỗi hình)
- [ ] `python3 $D deu` trên file lời bình báo ĐỀU.
- [ ] Không câu nào bị chèn lặng ở giữa. Nghe riêng câu chốt và câu móc.
- [ ] Nhạc mỗi đoạn đúng tình của đoạn. Phần xướng thắng trận nghe phải vui, sáng.
- [ ] Không có vệt cao đều (dế, rè) dưới lời; không tiếng động nào lặp hai lần trong một cảnh.

## Viết review cho người dùng

Nói theo thứ tự ảnh hưởng tới người xem, không theo thứ tự giây. Mỗi lỗi: ở giây nào, người xem thấy gì, sửa thế nào. Nêu trước ba lỗi đáng sửa nhất. Điều gì máy không đánh giá được (giọng có cảm xúc không, nhạc có hợp không) thì nói rõ là chưa đánh giá.

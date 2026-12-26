# Đề vách núi Truyền Đăng (bản nháp 1)

Bài thơ Lê Thánh Tông khắc trên núi Bài Thơ, 1468. Dài 45,5 giây, 1080×1920, 24 khung/giây. Đây là **bản mẫu kỹ thuật, chưa phải bản đăng**. Phim mới thì dùng skill [do-hoa-3d](../../.claude/skills/do-hoa-3d/SKILL.md) và [video-doc-tho-do-hoa](../../.claude/skills/video-doc-tho-do-hoa/SKILL.md): các kỹ thuật chính ở đây đã được viết lại thành bộ máy dùng chung.

## Chạy lại

Repo chỉ chứa mã. Ảnh, giọng và nhạc (khoảng 50 MB) nằm trong `Du-an-Truyen-Dang.zip` đã gửi riêng: chép `src/` và `assets/` từ đó vào đây. Cần Node.js 22.19+, FFmpeg, Python với `numpy scipy opencv-python cairocffi fonttools brotli`.

```
npm install
npm run chuan-bi      # chép three.js, GSAP, phông; vẽ kiếm và bút; tạo index.html
npm run tieng         # trộn lại assets/mix.wav
npx hyperframes snapshot . --at 5,15,30
npx hyperframes render . --fps 24 --crf 15 -o phim.mp4
```

| Tệp | Việc |
|---|---|
| `dung.py` | Lời, phông, mốc từng chữ → `index.html` |
| `mix.py` | Giọng, nhạc, tiếng động → `assets/mix.wav` |
| `lib/scene.js` | Toàn bộ cảnh three.js |
| `hinh.py`, `fonts.py` | Hình cho hạt; phông |

## Cần sửa ở bản 2

1. **Chữ nằm ngoài vùng an toàn.** Dòng trên cùng ở y 196, phiên âm vách đá xuống tới 1560; cần đưa vào y 300–1240. "Thuở trước, chí hùng" còn tràn hai bên.
2. **Câu mở màn quá nhanh:** 1,6 giây cho 8 từ, cần khoảng 2,9 giây.
3. **Trăm sông** trông như lưới dây chụm một điểm, chưa ra dòng nước chảy ra biển.
4. **Núi như quân cờ** nhìn từ trên lộ là tấm bìa. Cần đảo 3D thật hoặc hạ góc máy.
5. **Cận mặt vua** quá tối và gần như đứng yên hơn 3 giây.
6. **Hạm đội** nhìn ngang như giấy dán, thiếu lớp gần xa và chuyển động của người.
7. **Chữ khắc** quét từ trên xuống, chưa theo nét bút.
8. **Cây bút** giống biểu tượng đồ hoạ hơn là hạt.
9. Bốn lần chuyển cảnh dùng cùng một hiệu ứng.
10. Chưa đối chiếu đủ tám câu với bản khắc và các dị bản (việc NC4 trong [backlog](../../BACKLOG.md)). Trang phục và kiểu thuyền cũng cần nguồn chắc hơn.

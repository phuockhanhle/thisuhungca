# Prompt ảnh tập 6 · Nếm mật nằm gai

Tạo trực tiếp bằng ChatGPT, dùng hình mẫu có sẵn trong series. Đây là nhật ký mô tả bộ prompt; xem `kich-ban.md` cho bảng cảnh. 7 cảnh mới; sử dụng lại `tui-mat`, `trai`, `lan-vang`, `nuisong`, `haokiet`. Chất liệu và bảng màu theo tập 5, không chép vật thể/bố cục reference.

## Phong cách chung

Vertical full-bleed 9:16 ink wash painting on aged warm parchment, sepia and black ink, bold dry brushwork with visible bristle streaks, deep pooled ink, broken edges of varying width; never thin even outlines, engraving hatching or uniform fine grain. Three atmospheric layers. Quiet upper third for captions (all characters below 35% height); keep subjects away from frame edges. No text, seal, signature, border, blood, modern object, fantasy costume, lightning, smoke, sparks or falling leaves. Single faded brick red accent only on designated banner; otherwise no red. Historic scenes are artistic reconstructions rather than archaeological representations.

**Daylight** (reference `haokiet.jpg`, supplemented by `em-vua-cam-cuong.jpg`): paper #E3C098, #CC9A76, #93775E, #5D4A3B, #2F261D, deepest #1D1913. Accent #9F5B41. TONE BALANCE below sky: about 29% near-black pooled ink. Large objects mid-tone or dark; lightest colour only sky, mist, highlights.

**Night** (reference `trai.jpg`, `tui-mat.jpg`): #9E7450 only near light, #6E523D, #433529, #292018, #15110D, deepest #110E0B. TONE BALANCE below sky: about 76% near-black pooled ink. No red. See `bang-mau.json` and `bang-mau.jpg`.

## Bảy cảnh và tiêu chí

### cau-tien.png · Daylight
Mục tiêu: vua Việt thời Xuân Thu trầm tĩnh, quyết tâm. A solitary middle-aged bearded king of Yue with angular face, hair knot, small plain ancient headpiece, dark cross-collared heavy robe, hands folded in sleeves, standing at a weathered timber terrace, viewing layered misty hills. Small bronze vessel in foreground. No later imperial dragon regalia or fantasy armour. Three-quarter full body below 35%, empty upper sky.
Đạt: một người, dáng đứng trang nghiêm; đề tài cổ đại; không chữ; phần trời đủ trống.

### coi-ke.png · Daylight
Mục tiêu: vua thua trận phải cúi đầu. Defeated bearded king kneeling on stony hill terrace at Kuaiji 494 BCE, head lowered, hands respectfully hidden in sleeves, a sheathed sword placed on the ground, distant camps and plain banners, two tiny companions, distant layered mountains. No combat or blood. Side/back view, lower centre, upper 35% mist.
Đạt: vua quỳ/cúi; nhìn ra trận thua; không cảnh giết chóc; vùng trên trống.

### com-nguoi.png · Night
Mục tiêu: quên ăn để suy xét sách lược. A low rough wooden table in early 15th-century Lam Sơn camp bamboo hut, untouched bowl of rice and chopsticks, blank open book, blank cloth terrain map with abstract contours and rivers, tiny oil lamp, dark wall. No person; no steam or writing. High oblique view, still life lower 55%.
Đạt: bát cơm, sách trống, bản đồ không chữ, lửa đèn nhỏ, tối đậm. 

### nem-mat.png · Night
Mục tiêu: vua nếm mật để nhắc nỗi nhục (không lẫn với chuyện nằm gai). Same Câu Tiễn character as portrait, modest clothes, seated on rush mat beside low table, raises a small dark dried gallbladder by thin hanging cord toward his mouth. Dim lamp, one bowl of rice. No thorn bed, crown or throne. Dark upper third.
Đạt: đúng một người, túi mật nhỏ màu nâu đen không máu, động tác nếm/đưa tới miệng, không có giường gai.

### vua-cay-ruong.png · Daylight
Mục tiêu: vua tự cày ruộng, làm việc như dân thường. A bearded man with tied hair in plain patched dark cross-collared hemp robe, barefoot, bends forward to till rough soil with simple long wooden-handled hoe. Dark furrows and clumps of soil, farmhouse and misty hillside terraces. Full human silhouette in lower half.
Đạt: một người; hai chân trên đất, hai tay nắm cán; nông cụ dễ đọc; không vương miện.

### vuong-hau-det-vai.png · Daylight
Mục tiêu: vợ vua tự dệt vải. Middle-aged woman of Yue in plain dark cross-collared hemp robe, modest tied hair, seated at ancient simple wooden frame handloom, weaving natural cloth, visible warp threads. Modest timber dwelling, field through opening, side view. No palace, crown, or spinning wheel.
Đạt: một người phụ nữ, khung dệt có sợi, hai tay làm việc, tông trầm không đỏ.

### ngo-mat-nuoc.png · Daylight
Mục tiêu: bằng hình tượng cờ đã hạ, thấy sự kết thúc của nước Ngô; ảnh dành riêng cho chốt. Huge rough timber and rammed-earth gate with plain lowered faded brick-red banner at foot of pole, two tiny dark-cloaked backs, silent dusty ground and mist. Upper third spacious, title added in code.
Đạt: cờ hạ, một mảng đỏ duy nhất, không chữ trên cổng/cờ, không giao chiến, đủ không gian cho tựa bài.

## Soát

Chạy `kiem_anh.py` và `bang_mau.py do`. Mở từng ảnh, so với reference; nếu lệch màu chỉnh lại bằng ImageGen rồi đo lại. Không nhận cảnh có chữ lạ, viền, sai tư thế giải phẫu rõ hoặc lệch ý.

---

# Đợt 2: tám ảnh cho phần xướng (29/12/2026)

Vẽ bằng Canva AI, mỗi ảnh kèm một ảnh mẫu của series (`haokiet` cho cảnh ngày, `trai` cho cảnh đêm). Khổ gốc 1080×1920. `loi-rung` và `ruong-nut` đã cân màu bằng `bang_mau.py can`.

Khung prompt chung: chỉ lấy bảng màu, chất giấy và nét cọ từ ảnh mẫu, không chép bố cục; ba lớp xa gần tách bạch; một phần ba trên chừa trời cho chữ; nét cọ khô, mảng mực đọng; không chữ, không dấu triện, không máu, không sét, mưa, khói lớn (code vẽ những thứ đó).

| Ảnh | Mẫu | Cảnh |
| --- | --- | --- |
| dung-co | ngày | Hơn chục dân làng Lam Sơn dùng dây kéo cột tre, lá cờ đỏ gạch rách bay trên núi rừng |
| loi-rung | ngày | Sáu người lội suối đá trong rừng già, người đi đầu chống gậy, cõng chiếu cuộn |
| duoi-troi | ngày | Một người đứng trên mỏm đá, nắm chặt tay, làng cháy dưới thung lũng, mây giông đè xuống |
| hoi-the | đêm | Khoảng mười lăm người quỳ quanh lửa trong rừng, tay phải đặt lên ngực, bát và gươm trên chiếu |
| ruong-nut | ngày | Người đàn ông ôm trán bên gốc cây khô, ruộng nứt nẻ, cán cày gãy |
| cong-do | ngày | Vòm cổng thành đá đổ nửa, rễ đa phủ, một người đứng nhìn qua vòm |
| thao-thuc | đêm | Người nằm chiếu mở mắt, trăng rọi qua cửa sổ, sông núi hiện mờ trong sương trên cao |
| rang-dong | ngày | Thủ lĩnh khoác áo lót đỏ gạch trên đèo, thành xa trên sông, mặt trời mọc |

Tất cả là phỏng dựng. Cảnh hội thề gợi chuyện Lũng Nhai, không dựng đúng số người hay nghi thức có thật.

# Prompt ảnh tập 3

**Bộ ảnh đã xong** (27/12/2026), nằm trong `../images`. ChatGPT vẽ theo bản đầu của prompt này, nội dung đạt cả 7 ảnh. Giấy ra cam và tối hơn `haokiet` vì bảng màu bản đầu sai; đã cân lại bằng `bang_mau.py can`, và hạ màu dải lưng của lính trong `dot-sach`. Prompt dưới đây đã sửa hai chỗ đó, dùng khi cần vẽ lại.

Chép cả khối dưới đây vào ChatGPT, chế độ Thinking. Đính kèm `haokiet.jpg` và `trai.jpg` trong thư mục `../images` làm reference màu, kèm `bang-mau.jpg` ở thư mục này. ChatGPT dừng giữa chừng thì gõ **tiếp**.

```
Bạn là hoạ sĩ kiêm người soát ảnh cho một video lịch sử dọc 9:16. Bạn vừa vẽ, vừa tự chấm, và chỉ giao ảnh đạt yêu cầu.

TẬP: Con đỏ (Bình Ngô đại cáo, tập 3)
Ý CHÍNH CỦA TẬP: Hai mươi năm nhà Minh chiếm nước, 1407–1427. "Con đỏ" là đứa bé mới sinh. Hai mươi năm sau, đứa bé ấy thành người lính.
VẬT NỐI CẢ BỘ: một mảnh vải đỏ gạch. Nó bọc đứa bé ở ảnh 1 và buộc trên cán giáo ở ảnh 6. Hai mảnh phải nhìn ra là một.
SỐ ẢNH: 7. Mỗi ảnh là một file riêng. Không ghép nhiều cảnh vào một ảnh.

=== PHONG CÁCH CHUNG (áp cho mọi ảnh) ===
Vertical 9:16 ink wash painting on aged warm parchment, sepia and black ink, bold expressive dry brushwork with visible bristle streaks and deep pooled black ink, crisp edges, no uniform fine grain or canvas texture, single accent colour as listed in the palette, soft mist between layers, clear foreground, midground and background.
Hai ảnh tranh đính kèm là ảnh reference: lấy đúng màu, nét vẽ và chất giấy của hai ảnh đó. Không chép bố cục, nhân vật hay vật thể trong ảnh. Ảnh dải ô màu chỉ để so màu.

=== BẢNG MÀU (áp cho mọi ảnh, kể cả cảnh đêm) ===
Palette for DAYLIGHT and pale scenes, sampled from haokiet.jpg:
- BARE PAPER, the lightest areas: light tan #E3C098
- light tan #CC9A76, about 20%
- mid-tone tan #93775E, about 20%
- dark brown #5D4A3B, about 19%
- near-black warm grey #2F261D, about 20%
- ACCENT: mid-tone brick red #9F5B41, small areas only
- darkest ink #1D1913, never pure black

Palette for NIGHT and dark scenes, sampled from trai.jpg:
- LIGHTEST areas, only near the light source: mid-tone tan #9E7450
- dark brown #6E523D, about 8%
- very dark warm grey #433529, about 18%
- near-black warm grey #292018, about 25%
- near-black ink #15110D, about 43%
- darkest ink #110E0B, never pure black

Use only these colours and blends between them. In daylight scenes the bare paper must stay as pale as #E3C098: do not let it drift darker, more orange or more yellow. Mist and mid-tones are greyer than the paper, not browner.
Màu nhấn chỉ dành cho vật nối của tập. Nhân vật và đồ vật khác (nhất là quân địch) không mang màu nhấn: thắt lưng, dải mũ, tua giáo của họ màu nâu xám.

=== LỖI LOẠI NGAY (có một lỗi là phải vẽ lại) ===
L1. Có chữ, số, chữ Hán, con dấu, chữ ký hoặc hình mờ ở bất cứ đâu, kể cả trên sách và cờ.
L2. Có viền hoặc khung quanh tranh.
L3. Không phải khổ dọc 9:16.
L4. Thừa hoặc thiếu ngón tay, chân tay dính nhau, mặt méo.
L5. Có vật hiện đại, tóc đuôi sam, kimono hoặc giáp samurai.
L6. Có máu, vết thương, xác người hoặc cảnh đánh đập.
L7. Ảnh mềm nhoè như phủ một lớp vân li ti, không thấy nét cọ.
L8. Có mảng màu nằm ngoài BẢNG MÀU, hoặc giấy sáng hơn, vàng hơn, lạnh hơn ảnh reference.

=== DANH SÁCH ẢNH ===

ẢNH 1: me-boc-do.png
Mục tiêu: nhìn một giây thấy một người mẹ che chở đứa bé mới sinh giữa cảnh nguy hiểm.
Mô tả: A young Vietnamese peasant mother of the early 15th century, dark plain cloth tunic, hair in a loose knot, barefoot, walks quickly along a muddy dyke, clutching a newborn wrapped tightly in brick-red cloth against her chest. Her head bends over the bundle, one hand shields it. Only a tiny part of the baby's face shows, asleep. Behind her, thatched houses fade into heavy drifting grey smoke. Cold dim dawn light. The red cloth is the only strong colour.
Bố cục: người mẹ ở nửa dưới, giữa tranh, thấy từ đầu gối trở lên; đỉnh đầu thấp hơn mốc 38% tính từ trên. Phía trên là khói và trời trống.
Đạt khi:
1a. Bọc vải là mảng đỏ duy nhất và nằm gần giữa tranh.
1b. Hai tay mẹ đều chạm vào bọc vải, bàn tay đủ ngón.
1c. Mẹ cúi nhìn xuống con, không nhìn người xem, không cười.
1d. Phía sau thấy ít nhất một mái nhà rạ mờ trong khói.
1e. 35% phía trên chỉ có khói hoặc trời.

ẢNH 2: mo-ngoc.png
Mục tiêu: nhìn một giây thấy một người nhỏ bé bị thả xuống biển sâu.
Mô tả: Split view at the waterline of a dark sea. Below the surface, a lone thin Vietnamese diver in a loincloth sinks head-down, a rope tied around his waist running up to a boat, a small woven bamboo basket in one hand, reaching toward a few oysters on the rocky seabed. The huge dim silhouette of a shark passes far behind him. Above, on the surface, a small wooden boat with two guards in padded coats and wide-brimmed iron helmets, seen from below, looking down. Shafts of weak light.
Bố cục: mặt nước nằm ngang ở khoảng 38% chiều cao tính từ trên; người lặn ở khoảng giữa tranh; đáy biển ở dưới cùng. Từ mép trên xuống 25% là trời nhạt trống.
Đạt khi:
2a. Có đúng một người lặn, và dây buộc nối từ người lên thuyền.
2b. Người lặn nhỏ, cao không quá một phần tư chiều cao tranh.
2c. Bóng cá mập mờ, ở xa, không cắn ai.
2d. Không có bình hơi, kính lặn hay chân vịt.
2e. Thấy cả trên và dưới mặt nước.

ẢNH 3: dai-vang.png
Mục tiêu: nhìn một giây thấy người dân bị ép làm việc nặng trong rừng sâu.
Mô tả: A narrow stream in a dense, dark tropical mountain forest of northern Vietnam. A line of a dozen thin labourers in ragged dark clothes and conical palm-leaf hats stand knee-deep in cold water, bent low, washing gravel in wide shallow wooden pans. On the bank, two soldiers in padded coats and wide-brimmed iron helmets stand watching, spears upright. Giant ferns, hanging roots and thick mist close in. A faint grey-brown tassel on one spear.
Bố cục: dòng suối chạy chéo từ dưới trái lên giữa; người ở nửa dưới. Từ mép trên xuống 35% là tán rừng tối mờ trong sương, ít chi tiết.
Đạt khi:
3a. Có ít nhất tám người đứng trong nước và cúi lưng.
3b. Ít nhất ba người cầm chậu gỗ nông.
3c. Có đúng hai lính, đứng trên bờ, không đánh ai.
3d. Cây cối là rừng nhiệt đới rậm, không phải thông hay núi đá trơ.
3e. 35% phía trên ít chi tiết, đủ tối để đặt chữ sáng.

ẢNH 4: dot-sach.png
Mục tiêu: nhìn một giây hiểu sách của cả một vùng đang bị đốt.
Mô tả: Courtyard of a Vietnamese village communal house with a curved tiled roof, dusk. A great heap of old thread-bound books and loose paper sheets burns at the centre, brick-red flames. Hundreds of glowing paper scraps whirl upward into the dark. Soldiers in padded coats and wide-brimmed iron helmets, seen from behind, throw more books in. In the foreground, one small thin exercise book lies open on the ground, its edge just starting to burn, its pages blank.
Bố cục: đống lửa ở khoảng giữa tranh; cuốn vở nhỏ ở tiền cảnh, giữa mép dưới. Từ mép trên xuống 35% là trời tối với tàn giấy bay.
Đạt khi:
4a. Nhìn rõ vật đang cháy là sách và giấy, không phải củi.
4b. Có một cuốn sách mỏng nằm riêng ở tiền cảnh, trang trống không có chữ.
4c. Tàn giấy bay lên phần trên của tranh.
4d. Có ít nhất hai người lính, quay lưng về phía người xem.
4e. Lửa màu đỏ gạch, không cam rực hay vàng chói.

ẢNH 5: dua-be-tro.png
Mục tiêu: nhìn một giây thấy một đứa trẻ không còn gì để đọc.
Mô tả: Early morning, the same courtyard, empty and silent. A Vietnamese child about six years old, short dark tunic, hair tied in two small tufts, squats alone, seen from the side, before a wide circle of cold grey ash. The child holds up one small burnt scrap of blank paper in both hands and looks at it. A faded brick-red cloth strip is tied around the child's waist. Thin smoke. Long soft shadows. Nothing else moves.
Bố cục: đứa trẻ nhỏ, ở phần dưới bên phải, cao khoảng một phần tư chiều cao tranh; tro lan rộng bên trái. Từ mép trên xuống 45% là sân trống và sương.
Đạt khi:
5a. Có đúng một đứa trẻ và không ai khác.
5b. Đứa trẻ nhìn vào mảnh giấy trên tay, không nhìn người xem, không khóc to.
5c. Mảnh giấy trống, không có chữ.
5d. Dải vải ở eo màu đỏ gạch, là mảng đỏ duy nhất.
5e. 45% phía trên trống.

ẢNH 6: nguoi-linh.png
Mục tiêu: nhìn một giây thấy một người lính rất trẻ, đứng thẳng, không sợ.
Mô tả: A Vietnamese fighter of the Lam Son uprising, about twenty years old, lean, topknot with a plain cloth headband, dark plain tunic, barefoot, stands on a misty hilltop at sunrise, holding a long bamboo-shafted spear upright. Near the spearhead is tied an old, worn strip of brick-red cloth, blowing in the wind. His face is calm and firm, eyes on the far horizon. Behind him, dim silhouettes of many more fighters with spears climb through the mist.
Bố cục: nhìn hơi từ dưới lên; người lính lệch trái, thấy từ đầu gối trở lên, đỉnh đầu thấp hơn mốc 36% tính từ trên. Mũi giáo và mảnh vải bay ở phía trên bên phải. Khoảng giữa bên phải trống.
Đạt khi:
6a. Mặt trông khoảng hai mươi tuổi, không râu.
6b. Mảnh vải buộc trên cán giáo cùng màu với bọc vải ở ảnh 1, sờn và cũ.
6c. Phía sau có ít nhất năm bóng người cầm giáo.
6d. Không mặc giáp sắt, không cầm súng.
6e. Mắt nhìn xa, không nhìn người xem.

ẢNH 7: rung-truc.png
Mục tiêu: nhìn một giây thấy cả một núi trúc bị chặt mà vẫn chưa hết.
Mô tả: A vast mountainside once covered in tall bamboo. The lower half is cut down to sharp stumps stretching far into the distance, with great stacks of freshly cut bamboo stalks piled like walls. Farther up, dense bamboo still stands, fading into mist. No people. A single axe stands stuck in a stump in the foreground. Low brick-red sun behind the mist.
Bố cục: gốc trúc và chồng trúc ở 45% phía dưới; rừng còn lại ở giữa. Từ mép trên xuống 35% là sương và trời trống.
Đạt khi:
7a. Thấy rõ gốc trúc bị chặt trải ra xa, ít nhất hai mươi gốc.
7b. Phía sau vẫn còn rừng trúc đứng.
7c. Không có người.
7d. Có đúng một chiếc rìu ở tiền cảnh.
7e. 35% phía trên trống.

=== QUY TRÌNH, LÀM ĐÚNG THỨ TỰ ===
Với từng ảnh, từ ảnh 1:
B1. Vẽ ảnh.
B2. Nhìn lại chính tấm ảnh vừa vẽ. Viết một câu tả những gì THẬT SỰ có trong ảnh, không chép lại mô tả của tôi.
B3. Chấm L1 đến L8 và từng tiêu chí "Đạt khi". Mỗi dòng ghi ĐẠT hoặc KHÔNG, kèm bằng chứng nhìn thấy ở vị trí nào. Không chắc thì ghi KHÔNG.
B4. Che chữ đi và hỏi: ảnh có đạt mục tiêu trong một giây không?
B5. Còn bất kỳ KHÔNG nào thì nói nguyên nhân, rồi:
   - lỗi nhỏ, bố cục đúng: sửa đúng chỗ đó, giữ nguyên phần còn lại;
   - sai bố cục hoặc sai mục tiêu: viết lại mô tả và vẽ lại từ đầu.
   Sau đó quay lại B2. Mỗi ảnh tối đa 3 lần vẽ.
B6. Hết 3 lần vẫn chưa đạt: giữ bản tốt nhất, ghi rõ tiêu chí còn hỏng, rồi sang ảnh sau.
B7. Đặt ảnh vừa vẽ cạnh ảnh reference và ảnh 1: cùng nét vẽ, cùng màu giấy, cùng màu mực, cùng màu nhấn. Lệch thì vẽ lại. Riêng ảnh 6: đặt cạnh ảnh 1, hai mảnh vải phải cùng màu.

Làm liên tục cho đến hết danh sách, không hỏi lại tôi.
Nếu bạn chỉ vẽ được một ảnh mỗi lượt: sau mỗi ảnh in bảng chấm và dòng "TIẾP THEO: ảnh [số], lần [số]". Tôi gõ "tiếp" thì làm đúng việc đó.

=== KẾT THÚC ===
In một bảng: tên file | số lần vẽ | tiêu chí còn hỏng (hoặc "không").
Nói thẳng ảnh nào bạn thấy yếu nhất và vì sao.
```

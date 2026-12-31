# canh.json của cảnh 3D

Ba mẫu chạy được ngay với ảnh trong repo: `examples/sau-boi-canh.json` (bảng thử tính năng, **không phải mẫu phim**: cố ý trộn cảnh code với tranh; đồng lau, ruộng bậc thang, biển mây, trại đêm, lửa trong ảnh, kéo nét), `examples/bay-va-lop.json` (bay, tách lớp, khắc bia) và `examples/kiem-hoa-but.json` (mưa, đèn, hạt).

## Khoá chung

| Khoá | Ý nghĩa |
| --- | --- |
| `thoi_luong`, `fps` | Độ dài (giây), khung mỗi giây (mặc định 24) |
| `kho_anh` | Thư mục ảnh khác, tính từ gốc repo. Máy tìm ở `DU_AN/images` trước, rồi kho này, rồi kho chung |
| `bang_mau` | File `bang-mau.json` của skill `graphics-image`, tính từ thư mục dự án. **Luôn đặt khi phim có tranh.** Có nó thì cảnh `dia-hinh`, tia sét, lửa và khói cũng theo màu của kênh, và `so` đo theo nó |
| `mau` | Sửa từng màu: `giay`, `suong`, `troi`, `nuoc`, `muc`, `sang` (mã hex) |
| `hat_giong` | Đổi số để có cách rải núi, bụi khác |
| `canh` | Danh sách cảnh. Mỗi cảnh có `kieu`, `den` (giây kết thúc), `vao`. `"chap_nhan": true`: người dùng đã xem và chịu cảnh lệch này, `so` không chặn nữa |
| `vao` | Cách chuyển vào cảnh: `{"kieu": ..., "dai": 0.8}`. Nằm vắt qua mốc, nửa trước nửa sau. `kieu` là `mo`, `muc`, `vang`, `cat`, hoặc tên một file trong `template/transitions/` |

**Giờ trong `may` tính từ đầu cảnh. Mọi giờ khác tính theo phim.**

## Chuyển cảnh từ gl-transitions

Có sẵn: `BrushWipe` cọ quét, `InkBleed` mực nở, `WatercolorDissolve` màu nước, `PaperTear` xé giấy, `PaperFold` gấp giấy, `BookFlip` lật trang, `BurnThrough` cháy thủng, `FilmBurn` phim cháy sáng, `FlameWipe` tường lửa, `SmokeDissolve` khói, `SandDrift` cát, `PetalGust` cánh hoa, `CloudDive` lao qua mây, `SkyLanterns` đèn trời, `SplatterWipe` mực bắn, `Woodcut` khắc gỗ. Của kênh: `GiotNuoc` giọt nước rơi rồi gợn sóng mở cảnh mới (`center`, `top` tính từ góc **dưới** trái; `dai` 2,2–2,8).

Tham số ghi ngay trong `vao`, tên lấy ở đầu file `.glsl`: `{"kieu": "BrushWipe", "dai": 1.2, "strokes": 5, "angle": 12}`. Màu viết mã hex. Muốn kiểu khác: chép file từ [gl-transitions](https://github.com/gl-transitions/gl-transitions) vào `DU_AN/transitions/`. Loại này cần `dai` từ 1,0 trở lên mới kịp nhìn.

`WatercolorDissolve` và `PaperTear` mặc định dùng giấy trắng lạnh, `BurnThrough` cháy màu cam gắt. Phim tranh giấy cũ thì đặt `"paper": "#CDB190"` và `"burnColor": "#B4602C"`.

## `dia-hinh`: thế giới dựng bằng code

Chỉ dùng cho phim không có tranh. Xem luật số một trong SKILL.md.

| Khoá | Ý nghĩa |
| --- | --- |
| `dat` | `dang`: `nui`, `doi`, `ruong` (bậc thang), `cat`, `dong-bang`, `thung-lung`. Tuỳ chọn: `hat` (đổi địa hình), `cao`, `co` (cỡ của một ngọn), `loi_di` (lối trống giữa cho máy quay), `bac` (cao mỗi bậc ruộng), `tuyet` 0–1, `xoi` (số giọt nước xói mòn), `mau: [thấp, sườn, đỉnh]`, `anh` (ảnh độ cao đen trắng) |
| `gio` | `binh-minh`, `trua`, `hoang-hon`, `dem`. Đặt sẵn màu trời, nắng, sương, độ sáng |
| `troi` | `mau: [chân trời, đỉnh]`, `mat_troi: [góc ngang, góc cao, cỡ]`, `trang: [ngang, cao, cỡ]` (0 để tắt), `sao` 0–1, `may` 0–1, `mau_nang`, `mau_may` |
| `may` | `[[giây, x, cao, z, xoay ngang, ngẩng], ...]`. `cao` **tính từ mặt đất**. Đi tới là z giảm. `nhin: [x, cao, z]` để máy luôn hướng về một chỗ |
| `co` | `kieu`: `co`, `lau`, `lua`. Tuỳ chọn `cao`, `so`, `gio` (mức gió), `mau: [gốc, ngọn]`, `xa`, `trong` (chừa lối) |
| `nuoc` | Độ cao mặt nước, hoặc `true`. `mau_nuoc` |
| `bien_may` | Độ cao mặt mây; `day_may` độ cuộn (mặc định 70) |
| `vat` | Từng vật: `tranh`, `x`, `z`, `cao`, tuỳ chọn `lat`, `sang`, `y`, `gio` (đung đưa, 0,02–0,08), `di: [x, z mỗi giây]`. Tự đứng trên mặt đất |
| `rai` | Rải: `tranh`, `so`, `z: [từ, tới]`, `trong`, `rong`, `cao: [thấp, cao]`, `gio`, `doc` (chỉ rải nơi dốc dưới mức này) |
| `lua`, `khoi` | `[{x, z, cao, rong, tu, het, mau, gio, dam}]`. Tối đa 6 đống lửa đầu hắt sáng ra đất, cỏ, vật |
| `suong`, `suong_thap` | Sương theo khoảng cách (0,0007–0,003); sương đọng thấp 0–1 |
| `net` | Mức nét mực trên sườn núi, 0–1 (mặc định 0,6) |
| `sang`, `mau_suong`, `goc` | Độ sáng chung, màu sương, góc máy |
| `mau_rieng` | `true` để cảnh này giữ màu đặt sẵn của `gio` dù có `bang_mau` |

Vật vẽ sẵn: `vat-thong`, `vat-tre`, `vat-cau`, `vat-cay`, `vat-cay-kho`, `vat-giao`, `vat-co`, `vat-leu`, `vat-nha`. Xem hết: `python3 scripts/ve_vat.py THU_MUC`.

Độ cao máy nên dùng: đồng cỏ 3–5, trại 8–12, ruộng bậc thang 40–50, núi 120–250. Biển mây: đặt máy cao hơn mặt mây ít nhất 100.

## `lop`: tách lớp một ảnh

| Khoá | Ý nghĩa |
| --- | --- |
| `anh`, `lop` | Tên ảnh, số lớp tối đa (mặc định 3) |
| `may` | `[[giây, ngang, dọc, tiến, xoay ngang, ngẩng], ...]`. Ngang: + sang phải. Tiến: 0 là đúng ảnh gốc, 1 là vào rất gần. Hai số cuối bỏ được |
| `bam` | 1: máy quay luôn hướng về chủ thể (mặc định). 0: nhìn thẳng |
| `tieu` | Độ sâu của chủ thể mà máy quay hướng về, 0 xa tới 1 gần (mặc định 0,6) |
| `suong`, `toi` | Sương giữa các lớp (0,1–0,5); làm tối cả cảnh (0–1) |
| `vai` | Mức gợn của vải đỏ (mặc định 1, tắt bằng 0) |
| `den_sang` | Đèn lập loè, tối đa 4: `[[x, y, bán kính, mức], ...]`, x y từ 0 tới 1 tính từ góc trên trái của **ảnh** |

| `net`, `mo` | Kéo nét: `net` là độ sâu đang rõ, 0 xa tới 1 gần, một số hoặc `[[giây, độ sâu], ...]`; `mo` là mức nhoè phần còn lại (2–4) |
| `lua`, `khoi` | Đặt vào ảnh: `[{x, y, co, sau, rong, tu, het}]`. x y là **chân** lửa, 0–1 từ góc trên trái; `co` là cao so với khung; `sau` độ sâu |

### Đèn chiếu theo khối, đuốc (cảnh `lop`)

| Khoá | Ý nghĩa |
| --- | --- |
| `den_khoi` | Đèn thật, tối đa 3: chiếu theo chiều sâu của ảnh, có bóng đổ. `[{x, y, sau, muc, tam, mau, nhay, bong}]`. x y 0–1 từ góc trên trái; `sau` độ sâu của ngọn đèn (0,5–1,1), đặt **trước** vật cần sáng một chút; `muc` 0,7–1,6; `tam` tầm sáng 0,2–0,5; `nhay` mức chập chờn (0 để tắt, dùng cho trăng); `bong` độ đậm bóng đổ. `di: [[giây phim, x, y, sau, muc, tam], ...]` để đèn di chuyển |
| `nen_toi` | Độ sáng nền trước khi có đèn: một số hoặc `[[giây phim, mức], ...]`. Đêm có lửa 0,7–0,9; đêm trăng 0,4–0,6; đêm đen 0,3 |
| `duoc` | Đoàn đuốc đi trên mặt tranh: `[{so, duong: [[x, y], ...], tu, den, trai, rong, co, vo, het}]`. Đầu đoàn đi hết `duong` lúc `den`; `trai` là phần đường còn đuốc khi dừng (0,55); `vo: [giây, x, y]` đẩy đuốc dạt ra từ một điểm rồi tắt |

`mo` cũng nhận mốc `[[giây trong cảnh, mức], ...]`.

## `bay`: bay xuyên cảnh

| Khoá | Ý nghĩa |
| --- | --- |
| `may` | `[[giây, x, cao, z, xoay ngang, ngẩng], ...]`. Bay về phía trước là z **giảm**. Độ cao 10–35 |
| `tam` | Từng vật: `tranh`, `x`, `z`, `cao`, tuỳ chọn `lat`, `sang`, `y`, `di: [tốc độ]` (thuyền trôi và nhấp nhô) |
| `rai` | Rải ngẫu nhiên hai bên: `tranh` (danh sách), `so`, `z: [từ, tới]`, `trong` (lối đi ở giữa), `rong`, `cao: [thấp, cao]` |
| `mat` | `nuoc` phản chiếu (mặc định) hoặc `suong` |
| `mat_troi`, `mau_mat_troi`, `nang` | `[góc ngang, góc cao, cỡ]` độ; mã hex; mức ánh nắng |
| `troi`, `mau_troi`, `mau_suong`, `mau_nuoc` | Ảnh trời hoặc mã hex |
| `suong` | Độ dày sương, 0,0015–0,004. Nền sáng dùng số nhỏ |
| `song` | Mức sóng (mặc định 1) |

## `khac`: chữ khắc

`anh`, `may: [[giây, phóng, x, y], ...]`, `mau_chu`, `toi`, và `chu: [{"c", "x", "y", "co", "luc", "dai", "phong"}, ...]`. `x`, `y` là tâm chữ, 0–1. Cả một cụm quốc ngữ khắc từ trái sang; mỗi chữ Hán một mục, khắc từ trên xuống. Tối đa 48 mục. `phong` là `SC` hoặc `Han`, để trống thì tự chọn.

## `hat`: hạt tạo hình, phủ lên cảnh bất kỳ

`tu`, `den`, `hinh` (danh sách `{"chu"}` hoặc `{"anh"}`, kèm `co`, `x`, `y` theo điểm ảnh), `moc` (giây bắt đầu đổi sang hình kế tiếp), `doi` (một lần đổi mất mấy giây), `vo` (giây vỡ tan), `mau`, `nen` (làm tối phía sau).

Hình phải đứng yên ít nhất 1 giây để người xem nhận ra. Ảnh cho hạt: nét sáng trên nền đen, có viền và gân thì mới ra nét.

## `hat_khoi`: hình nổi bằng tàn lửa

Hạt bay lên từ đống lửa, tụ thành hình có chiều sâu, xoay được, rồi tan theo gió. Một phim một hình, dùng làm hình ảnh riêng của tập. Danh sách, mỗi mục: `tu`, `den`, `anh` (nét sáng trên nền đen), `co` (cao, điểm ảnh), `x`, `y` (tâm), `nguon` (nơi tàn lửa bốc lên), `tu_lai` (mấy giây thì tụ xong), `quay: [[giây, độ], ...]` (trong ±35°), `vo` (giây tan), `gio`, `so` (mặc định 60000), `day` (độ dày), `nen` (làm tối phía sau).

Ảnh nguồn: vật rời hẳn khỏi nền, viền sáng liền, không có mặt đất. Vệt đất dưới chân sẽ thành một vạch hạt thẳng.

## `vfx`

Mỗi mức là một số, hoặc các mốc `[[giây, mức], ...]`.

| Khoá | Ý nghĩa |
| --- | --- |
| `bui`, `tan_lua`, `mua` | Bụi vàng, tàn lửa bay lên, mưa |
| `roi` | Thứ rơi và bay: `[{"kieu": "tuyet" hoặc "la" hoặc "hoa" hoặc "tro" hoặc "dom_dom", "muc": ..., "mau", "co", "day", "nhanh", "gio"}]` |
| `set` | `[[giây, mức, x, dài], ...]`, x và dài 0–1. Mỗi cú chớp ba nhịp. Không quá 3 cú trong một giây |
| `tong` | Chỉnh màu cả phim: `{"tuong_phan": 1.1, "bao_hoa": .9, "sang": 1, "mau_toi": "#707A88", "mau_sang": "#8A8070"}`. `#808080` là không đổi |
| `tia`, `nguon_tia` | Tia nắng, `[x, y]` từ góc trên trái. Chỉ hợp cảnh tối có một nguồn sáng |
| `loe`, `rung` | `[[giây, mức], ...]` cú loé sáng, cú rung máy |
| `quang`, `nguong_sang` | Quầng quanh chỗ sáng và ngưỡng bắt đầu có quầng |
| `toi_goc`, `van_giay` | Tối bốn góc, vân giấy |
| `mo_tu_den`, `tat_ve_den` | `true` để mở và kết bằng màn đen |

## `chu`

`dong` (1–2 dòng), `vao` (giây từng chữ) hoặc `tu` và `den` để chia đều, `ra`, `y`, `co`, `mau` (`sang` hoặc `muc`), `nen: true` để có dải nền phía sau, `phu` (dòng phiên âm nhỏ).

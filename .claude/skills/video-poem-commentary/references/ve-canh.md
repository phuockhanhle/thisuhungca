# Vẽ cảnh

`canh.py` mở đầu bằng `from may import *`. Mỗi cảnh là một hàm nhận `t` (giây phim), trả về khung 1080×1920. Cuối file là bốn biến và một dòng chạy:

```python
SH_ = [(0, c0), (3.4, c1), ..., (KET, lambda t: chu_ky(t, KET)), (DUR, None)]
LOANG = {8.1: .3}          # chỗ này chuyển bằng mực loang, .3 giây mỗi bên. Không ghi thì cắt thẳng
PHU = [(0, 8), (30, 90)]   # khoảng có phụ đề. Lúc xướng thơ thì không
LOGO_HET = KET
if __name__ == "__main__": chay(globals())
```

Tuỳ chọn: `def ycap(t)` dời phụ đề khi nó che mặt người; `def caption(o,t,y)` thay kiểu phụ đề.

## Thứ tự trong một cảnh

`cam` → `fog` / `mix` → `dust` → `band` → chữ → `cap` → `shift(shake)`. Hạt bụi vẽ sau chữ thì chữ bị bẩn.

```python
def c14(t):
    u = t - 41.5                                          # giây tính từ đầu cảnh
    o, d = cam('bach-dang', t, 1.06 + .022*u, (.5,.66), .05*u, (-10*u,0), flut=5)
    o = fog(o, d, t, .5, v=50); o = dust(o, t, 50)
    o = band(o, 520, 400, .66)                            # nền tối cho chữ
    b = bw('thua', 45)                                    # giây đọc chữ "thua", tìm từ giây 45
    hien(o, 'thua ở Bạch Đằng', 590, 104, DO, t, b, 1.25) # chữ đập xuống
    return shift(cap(o), shake(t, b, 14))
```

## Bộ hàm

| Hàm | Làm gì |
| --- | --- |
| `cam(anh, t, z, tâm, k, lệch, flut=, src=)` | Máy quay 2.5D. `z` phóng, `tâm` (0–1), `k` độ sâu, `lệch` trượt ngang và dọc theo chiều sâu, `flut` gợn các vùng đỏ (cờ, áo). Trả về khung và độ sâu |
| `fog(o,d,t,mức,màu,v=,far=)` | Sương trôi, dày ở phía xa |
| `dust(o,t,n,màu,sp=)` | Hạt lửa bay lên |
| `mix(o,màu,a)` | Phủ một màu, để làm tối |
| `band(o,y,h,a,màu)` | Dải tối hoặc sáng ngang sau chữ |
| `text(o,chữ,x,y,phông,cỡ,màu,alpha,phóng)` | Một dòng chữ. `y` là mép trên |
| `hien(o,chữ,y,cỡ,màu,t,t0,big)` | Chữ hiện ở `t0`; `big` 1,2–1,45 thì đập xuống. Tự co cho vừa ngang |
| `lines(o,t,[tw(0,5),tw(5,7)],y,cỡ,màu,t0,t1)` | Dòng thơ, chữ sáng dần theo giọng. `tw(a,b)` lấy theo chỉ số chữ |
| `to_mau([tw(0,5),...],'dân đen')` | Tô đỏ một cụm trong dòng thơ, đưa thẳng vào `lines`. Báo lỗi nếu cụm bị ngắt đôi. **Đừng tự vẽ rời chữ đỏ**, khoảng trắng sẽ lệch |
| `head(o,t,a,b)` | Tên bài, tác giả lấy từ `BAI`, hiện ở dòng thơ đầu |
| `bw(chữ, từ giây)` | Giây đọc một chữ trong lời bình |
| `cap(o)` | Dải tối sau phụ đề. Gọi ở mọi cảnh có phụ đề |
| `phu_de("Dòng,\|dòng...", {39:(2,9,'1428,')})` | Ngắt phụ đề theo ý, báo lỗi nếu lệch lời. Phần sau đổi số đọc thành số viết |
| `shake`, `shift` | Rung khi có trống. Biên độ 8–24 |
| `strike(o,x,y,p)` | Nét bút đỏ gạch qua |
| `trien(o,x,y,cỡ,alpha,ch='帝')` | Dấu triện đỏ |
| `stone_text(ảnh, [(sh(m),màu,a),(m,màu,1)])`, `tm(chữ,phông,cỡ,y)` | Khắc chữ lên bia; bọc bằng `S('tên', hàm)` để chỉ tính một lần |
| `nen_da(t,u,z,tối)` | Nền bia đá tối, dùng khi chỉ cần chữ |
| `flick(o,t)` | Ánh đèn lập loè |
| `xoay(...)` | Chữ xoay nghiêng |
| `loang(a,b,p)` | Mực loang từ khung a sang b |
| `sm(a,b,t)`, `eo(a,b,t)` | Đi từ 0 tới 1 trong khoảng a–b: êm, và nhanh rồi chậm |

Màu: `KEM` chữ trên nền tối, `MUC` chữ trên giấy, `SON` và `DO` đỏ, `VANG` phụ. Kiểu bóng: `**D` cho nền tối, `**L` cho nền giấy. Phông: `SC` tiêu đề và thơ, `VN` phụ đề, `HAN` chữ Hán.

## Chỗ đặt chữ

Theo [shared/khung-hinh.md](../../shared/khung-hinh.md): x 120–880, y 300–1240, tránh logo góc y 130–245. Riêng loại này: phụ đề ở y 1205, che mặt hoặc chủ thể thì dời bằng `ycap`; đặt chữ vào vùng trống mà prompt ảnh đã yêu cầu.

Muốn một cảnh 3D sâu hơn (máy quay đi xuyên qua các lớp, bay qua vịnh): dựng cảnh đó bằng `graphics-3d`, xuất ra clip riêng rồi ghép vào.

## Công thức hay dùng

- **Hook:** `cam` lao tới, ba dòng chữ to có sẵn từ khung đầu, `shake` ở chữ chốt.
- **Liệt kê:** nền đá, mỗi mục hiện đúng lúc đọc, cuối cùng gạch cả loạt bằng `strike`.
- **Kể tội, mất mát:** ảnh bỏ màu, chỉ giữ màu đỏ (hàm `xam()` trong tập 2), sương xám, nhịp chậm.
- **Dùng lại ảnh:** tối đa hai lần trong một phim, lần sau đổi `tâm` và `z` để thành khung khác hẳn.
- **Nứt vỡ:** ở chữ như "nát", vết nứt chạy từ chữ ra đất, kèm `shake`.
- **Cháy, mất:** tờ giấy hoặc chữ cháy từ mép vào đúng lúc đọc tới, còn lại khoảng trống.
- **Đếm năm:** số năm chạy phải đi cùng hình đổi theo (em bé, đứa trẻ, người lính), không chạy trên một hình đứng yên. Đặt số ở vùng trống, không đè đầu nhân vật.

## Lỗi đã gặp

| Thấy | Vì sao | Sửa |
| --- | --- | --- |
| Mép ảnh méo, kéo sợi | `k` hoặc `lệch` quá tay | Giữ `k` cuối cảnh dưới 0,3 và `lệch` dưới 40 |
| Phụ đề ngắt giữa cụm | Để máy tự ngắt | Dùng `phu_de` |
| Cảnh đau thương mà ảnh có người cười | Dùng lại ảnh, không nhìn kỹ | Mở ảnh gốc ra xem trước khi dùng lại |
| Hai chữ "cho nên" gặp hai lần, lấy nhầm mốc | `bw` lấy lần gặp đầu tiên | Đưa giây bắt đầu tìm sát hơn |
| Chữ đỏ chìm vào lửa hoặc nền xanh đen | Chọn màu theo nghĩa, không nhìn nền | `soat` báo; dùng `KEM`, chỉ tô đỏ chữ nhấn, thêm `band` |
| Câu thơ vỡ thành 4 dòng, cắt giữa cụm | Chữ quá to so với bề ngang | Ngắt theo cụm bằng dấu gạch đứng trong `THO`, để `lines` tự co chữ |
| Chữ Hán hiện ô vuông | Phông Việt không có chữ Hán | Dùng phông `HAN` |

## Hình là cảnh 3D (từ tập 6)

Cả phim vẽ bằng `graphics-3d`, engine này chỉ phủ chữ. Mẫu: `binh-ngo-dai-cao/ep-06-bitter-gall/` (`canh3d.py`, `canh.py`).

1. `canh3d.py` của tập sinh `out/3d/canh.json`, mọi mốc lấy bằng `cue("lời đọc")`.
2. `graphics-3d/scripts/dung.py xay out/3d`, rồi `so out/3d`.
3. `scripts/ve3d.py chup 1,2,3` để xem thử, `ve3d.py het` để vẽ cả phim (đứt thì chạy lại, đoạn xong được giữ), `ve3d.py xoa A B` để vẽ lại một đoạn.
4. `canh.py` đọc `out/3d/khung/%05d.jpg` bằng hàm `p3(t)`, phủ thơ, phụ đề, logo.

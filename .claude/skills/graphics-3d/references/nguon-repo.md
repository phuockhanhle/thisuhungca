# Rút từ repo nào, và bỏ gì

Đọc mã ngày 27/12/2026. Mã trong `template/lib/` là viết lại; riêng `template/transitions/*.glsl` là chép nguyên, kèm giấy phép.

| Repo | Giấy phép | Lấy gì | Bỏ gì, vì sao |
| --- | --- | --- | --- |
| [gl-transitions](https://github.com/gl-transitions/gl-transitions) | MIT | 16 kiểu chuyển cảnh chép nguyên. Khung hình chỉ phụ thuộc `progress`, hợp hẳn với cách xuất phim. Còn hơn 480 kiểu nữa, chép file `.glsl` là dùng được | Kiểu lưới ô vuông, lỗi tivi: lạc phong cách |
| [mattatz/THREE.Fire](https://github.com/mattatz/THREE.Fire) | MIT | Cách làm lửa: dải màu theo chiều cao, nhiễu đẩy lên theo căn bậc hai của độ cao | Dò tia 20 bước mỗi điểm: máy không GPU xuất quá chậm. Thay bằng tấm phẳng quay theo máy |
| [CK42BB/procedural-landscapes](https://github.com/CK42BB/procedural-landscapes-threejs) | MIT | Nhiễu sống núi, bẻ cong nhiễu, chia bậc, xói mòn bằng giọt nước, tô theo độ dốc | WebGPU, đường WebGL cộng dồn theo thời gian |
| [CK42BB/procedural-grass](https://github.com/CK42BB/procedural-grass-threejs) | MIT | Gió bốn lớp, lá cong, sáng xuyên lá, gốc tối | Phân mức chi tiết theo khung; thay bằng cỏ quấn vòng quanh máy quay |
| [CK42BB/procedural-weather](https://github.com/CK42BB/procedural-weather-threejs), [-stars](https://github.com/CK42BB/procedural-stars-threejs), [-clouds](https://github.com/CK42BB/procedural-clouds-threejs) | MIT | Danh mục hiện tượng, sao, dải Ngân Hà, trăng có vết | `Math.random()` và `update(dt)`: tua tới lui ra khung khác nhau |
| [cbevss/claude-electrical-energy-effects](https://github.com/cbevss/claude-electrical-energy-effects) | MIT | Luật vẽ sét: lệch giảm dần, nhánh nhỏ và mờ hơn thân, nhịp chớp không đều, tô màu quầng chứ không tô lõi | Script Python/Blender |
| [cbevss/claude-procedural-vfx](https://github.com/cbevss/claude-procedural-vfx), [-particle-simulation](https://github.com/cbevss/claude-particle-simulation), [-volumetric-effects](https://github.com/cbevss/claude-volumetric-effects) | MIT | Luật tay nghề: hạt nhỏ nhất 1,5 điểm ảnh, ba cỡ hạt, một hiệu ứng chính mỗi nhịp, không quá 3 cú loé lớn mỗi giây | Mô phỏng từng bước |
| [THREE.Terrain](https://github.com/IceCreamYou/THREE.Terrain) | MIT | Ý rải vật theo độ dốc | Thư viện quá rộng so với nhu cầu |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 | Đang dùng để xuất phim | |

**Xem rồi không lấy:**

- [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills): dạy API three.js chung, không có công thức cảnh.
- [three.quarks](https://github.com/Alchemist0823/three.quarks), [wawa-vfx](https://github.com/wass08/wawa-vfx): hạt chạy theo đồng hồ, dành cho trò chơi. Muốn đúng khung khi tua thì phải mô phỏng lại từ đầu.
- [lygia](https://github.com/patriciogonzalezvivo/lygia): giấy phép Prosperity, chỉ miễn phí cho việc phi thương mại. **Không chép.**
- [DepthFlow](https://github.com/BrokenSource/DepthFlow): ảnh thành 3D một lớp, giấy phép AGPL. **Không chép.**

## Luật khi rút thêm

1. Đọc giấy phép trước. MIT, BSD, Apache thì được, giữ dòng bản quyền.
2. Tìm `Math.random`, `clock`, `dt`, `+=` theo khung. Có thì phải viết lại thành hàm của `t`.
3. Thử trên **ít nhất ba bối cảnh khác nhau** trước khi gọi là khối dùng chung.

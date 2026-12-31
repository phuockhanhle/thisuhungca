# Xuất phim bằng GitHub

Dùng khi máy đang làm không có GPU (phiên Claude trên web, iPad). Một phim 66 giây ở 1080×1920 mất 3–6 giờ trên máy 2 nhân; GitHub chia thành 20 đoạn, dựng cùng lúc. Lần chạy thật đầu tiên (tập 4, 66,5 giây, 30 hình/giây) hết 27 phút, trong đó 13 phút là một máy tải trình duyệt chậm; nay đã lưu sẵn. Đoạn có kéo nét chậm nhất, khoảng 10 phút.

Có Mac hay PC với GPU ngay cạnh thì `CO_GPU=1 dung.py xuat` đơn giản hơn.

## Điều kiện

- Phim nháp đã được duyệt, `dung.py so` không còn cảnh lệch. Workflow **không** đi qua cửa kiểm của `dung.py xuat`.
- `canh.json` và mọi ảnh phim dùng đã commit. Ảnh sẽ công khai cùng repo.
- **Giọng đọc không commit.** Workflow chỉ dựng hình câm, tiếng ghép ở máy mình.

## Chạy

Tạo nhánh `xuat/<tên>` từ nhánh có phim, thêm một file rồi đẩy lên:

```
git switch -c xuat/tap-4
echo '{"du_an": "binh-ngo-dai-cao/ep-04-bamboo", "fps": 30}' > .github/xuat.json
git add .github/xuat.json && git commit -m "Xuất tập 4" && git push -u origin xuat/tap-4
```

Thêm `"het": 3` để chỉ thử 3 giây đầu. Nhánh `xuat/…` chỉ để bấm nút, **không merge**.

Khi workflow đã nằm trên `main` thì có thể bấm tay: tab **Actions → Xuất phim 3D → Run workflow**, được cả trên iPad.

## Lấy phim về

Artifact `hinh` là **phim câm đã có logo và chữ ký**, giữ 7 ngày. Workflow tự đếm khung từng đoạn, thiếu một khung là dừng.

Trên iPad: tab **Actions**, mở lần chạy, cuộn xuống **Artifacts**, bấm `hinh` (phải đăng nhập GitHub). Giải nén trong app Files rồi gửi `hinh.mp4` vào phiên Claude. Phiên Claude trên web thường **không tự tải được** artifact, vì mạng của nó chặn kho lưu của GitHub (`*.blob.core.windows.net`); người dùng có thể cho phép địa chỉ này trong cài đặt claude.ai, mục Capabilities. Đừng tìm cách đi vòng.

Máy tải được thì:

```
R=phuockhanhle/thisuhungca
gh api "repos/$R/actions/runs?branch=xuat/tap-4" --jq '.workflow_runs[0]|[.id,.status,.conclusion]'
gh api repos/$R/actions/runs/<id>/artifacts --jq '.artifacts[]|[.id,.name,.size_in_bytes]|@tsv'
gh api repos/$R/actions/artifacts/<id artifact hinh>/zip > hinh.zip && unzip hinh.zip
```

Ghép tiếng, không nén lại hình:

```
python3 .claude/skills/graphics-3d/scripts/github.py ghep hinh.mp4 DU_AN/assets/tieng.wav dang.mp4
```

Nên xuất ở 30 hình/giây vì chữ ký của kênh là 30.

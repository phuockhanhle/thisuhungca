# Nối với OpenMontage

Đối chiếu với [OpenMontage](https://github.com/calesthio/OpenMontage) bản `cdf36a0` (24/12/2026). Mới đọc mã và tài liệu, chưa chạy thử cả hai cùng nhau.

**Chia việc:** OpenMontage lo sản xuất (kịch bản, bảng cảnh, cổng duyệt, chi phí, soát lỗi). Skill này lo ngôn ngữ hình của kênh và các cảnh three.js.

## Cài

Chép ba thư mục `video-doc-tho-do-hoa`, `do-hoa-3d` và `chung` vào `.agents/skills/` của bản OpenMontage trên máy, giữ nguyên tên vì chúng gọi nhau bằng đường dẫn tương đối. Trong yêu cầu, bảo agent đọc `.agents/skills/video-doc-tho-do-hoa/SKILL.md` trước khi viết đề xuất.

## Những thứ phải khoá ngay ở đề xuất

| Mục | Giá trị | Vì sao |
|---|---|---|
| Pipeline | `cinematic` | Dừng chờ duyệt ở đề xuất, kịch bản, bảng cảnh, tài nguyên và đăng bài |
| `render_runtime` | `hyperframes` | Chạy được three.js. Pipeline này thường ngả về `remotion` nếu không nói |
| `composition_mode` | `atelier` | Tự viết cảnh, không dùng mẫu có sẵn |
| Giọng | `elevenlabs_tts`, `model_id: eleven_v4`, `language_code: vi`, `with_timestamps: true` | Mặc định là `eleven_multilingual_v2`, không hiểu chỉ dẫn trong ngoặc vuông |
| Cảnh 3D có góc nhìn từ trên | `blender_world`, hoặc `threejs_world` với tài nguyên GLB | Tấm tranh phẳng lộ là bìa |

`edit` và `compose` không dừng chờ duyệt. Hãy yêu cầu rõ: cho xem phim nháp và từng cảnh trước khi xuất bản cuối.

## Mẫu yêu cầu

> Đọc `.agents/skills/video-doc-tho-do-hoa/SKILL.md`. Làm tập [tên bài] theo pipeline cinematic, runtime hyperframes, chế độ atelier. Giọng ElevenLabs [mã giọng], eleven_v4, tiếng Việt, có mốc từng chữ. Dừng cho tôi duyệt: bảng cảnh, giọng, phim nháp 540×960, rồi từng cảnh. Không xuất bản cuối khi tôi chưa duyệt từng cảnh.

OpenMontage dùng giấy phép AGPL-3.0. Giữ mã của họ ở repo riêng, đừng chép vào repo này.

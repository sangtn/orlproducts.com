# ORIENTPRO — Brand kit + tính năng/nhãn quyền (tổng hợp 19/11/2026)

## Brand kit
- Logo: `assets/images/favicon.png` (638x636, nền trong suốt), `assets/images/ORL_Logo.svg` (SVG bọc ảnh PNG).
- Màu thương hiệu (lấy từ logo): Cam #F47C04 · Vàng #FED800 · Đỏ #EB050E · nền trắng #FFFFFF.
- Dùng: thẻ kết video "More apps by ORIENTPRO · orlproducts.com" với logo + màu cam; app nào vẫn giữ màu riêng của app.

## Nhãn quyền riêng tư (theo tài liệu App Store Connect trong ~/Desktop/2026)
| App | Nhãn | Nguồn |
|---|---|---|
| Somavue | Data Not Collected | 3DAnatomy/ASC_Metadata_v1.0.md §6 |
| Auroline | Data Not Collected ("No, we do not collect data") | AuroraForecast/ASC_METADATA.md §8 |
| Origami Learn | Data Not Collected | OrigamiLearn/ASC-METADATA.md §5 |
| SpeedGunner AI | Data Not Collected | SpeedCamera/ASC/AppStoreConnect.md |
| Bumpline | Data Not Collected | TurbulenceForecast/ASC/METADATA.md §7 |
| Video Upscale | Data Not Collected | VideoUpscaler/Docs/AppStoreConnect.md §7 |
| VizMath | Data Not Collected (iOS, macOS, visionOS) | VizMath/release/AppStore/ASC_Submission.md §3 |
| Randonauting | KHÔNG có dự án trong Desktop/2026 → không dùng câu này | — |
Bản Android: không dùng câu này. Nên kiểm tra lại trên trang App Store trước khi đăng lần đầu.

## Điểm nổi bật được phép nói (trích mô tả ASC)
- Somavue: Find-It / Name-It / Relate-It trên mô hình 3D; ôn tập FSRS; thanh bóc lớp liên tục da→cơ nông→cơ sâu→xương→nội tạng; mặt cắt axial/coronal/sagittal; 256 cấu trúc, có nguồn StatPearls + OpenStax; Syllabus Mode; tìm theo Latin/đồng nghĩa.
- Auroline: một chữ GO / MAYBE / WAIT / SLEEP từ oval cực quang + mây + trăng + bóng tối; quả địa cầu tua 24h (12h quan sát, 12h dự báo NOAA); cảnh báo theo điểm tổng hợp; màn Alert Health; cài đặt máy ảnh; 1 địa điểm + 1 ngưỡng cảnh báo miễn phí.
- Origami Learn: mô phỏng gấp giấy thật (959 bước), kéo nếp gấp giữ nửa chừng, lật giấy; 148 mẫu (122 miễn phí); 9 chương; ký hiệu sách origami; trang trí 36 sticker, GIF động cho 20 mẫu; điều khiển bằng giọng "next/back".
- SpeedGunner AI: Street/Sport/Vehicle/Lab; ban đêm; đo từ video có sẵn; báo cáo, xuất PDF/CSV. LUÔN ghi "Camera estimate, not a certified device".
- Bumpline: thêm chuyến bay bằng quét boarding pass / ảnh chụp / chọn 2 sân bay (thông tin cá nhân bị bỏ ngay); một dải cho cả chuyến; chạm để biết nguyên nhân; SIGMET, jet core, CAT; Pilot Maps; dùng offline trên máy bay.
- Video Upscale: khử interlace thật, dot crawl, màu phai/lem, dải rách VHS, nhiễu/blotch, chống rung, giữ tỉ lệ 4:3; giữ nguyên âm thanh; nói thật khi 4K không giúp; không upload, không tài khoản.
- VizMath: gõ phương trình → đồ thị 2D/3D, kéo slider; giải bài từ camera/scan/ảnh có các bước; 102 template; AI chạy trên máy; iPhone, iPad, Mac, Vision Pro, Watch; có bản Android.

## Video thật của app đã có sẵn
- VizMath: release/AppStore/Videos/VizMath-AppPreview-iPhone-6.9.mp4 (886x1920, 25s), long-cuts/VizMath-iPhone-EN.mp4 (1320x2868, 117s); Raw_ScreenRecordings/VizMath/VizMath_sliders_gallery_01.mp4
- Origami Learn: Raw_ScreenRecordings/OrigamiLearn/OrigamiLearn_papercup_fold_face_01.mp4
- Các app còn lại: chưa có quay màn hình.

## Quy tắc icon app (Sangtn yêu cầu 11/12/2026)
Thẻ kết và mọi ảnh/video marketing phải dùng đúng icon THẬT của app (icon đang hiển thị trên App Store/Google Play) — bản trên web: `orlproducts.com/assets/icons/<app>.png`. Không lấy `AppIcon.appiconset` trong dự án Xcode vì có thể là bản cũ (ví dụ Bumpline: Xcode là sóng xanh, icon thật là máy bay + dải màu nhiễu động). Khi nghi ngờ, đối chiếu với artwork trên App Store (itunes.apple.com/lookup?id=<id>).

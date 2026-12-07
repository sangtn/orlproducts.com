# PitchScore: nguồn và giấy phép (04/12/2026, bản 3: cập nhật 07/12/2026)

- **Hình app:** chụp và quay từ chính app PitchScore (ORIENTPRO) trên iOS Simulator (iPhone 17 Pro Max, iPad Pro 13", iPhone Duo, Apple Watch 46 mm).
  - Dữ liệu là dữ liệu mẫu do app sinh ra.
  - Tên vận động viên (Jake Miller, Mia Torres, Ava Chen) là tên hư cấu.
- **Icon:** `PitchScore_Appicon.png` của dự án.
- **Font:** GTW (Bold / Regular) trong `_work/`, font chiến dịch ORIENTPRO đang dùng.
- **Âm thanh:** track AAC im lặng (ffmpeg `anullsrc`). Không có nhạc, không có giọng đọc.
- **Cảnh quay thật trong trình xem lại (từ 07/12/2026):** Pexels video 5182782, tác giả Tima Miroshnichenko.
  - Trang: https://www.pexels.com/video/5182782/
  - Giấy phép: Pexels License (https://www.pexels.com/license/). Được dùng thương mại miễn phí, không bắt buộc ghi nguồn.
  - Dùng ở: L01 và L03 (0–9,6 s / 0–9,4 s), ảnh App Store số 04 (iPhone, iPad), màn iPhone trong video header A (0–4,8 s).
  - Đã xử lý: cắt khung hình 170–310, khử rung (bù phần lia máy), thu về 1920×1080, 25 fps.
  - Clip quay chậm, sau lưng người ném, có người đánh bóng. Không thấy logo đội hay thương hiệu. Không ngụ ý người trong clip đang dùng app.
  - **Vệt đường bóng là kết quả đo trên chính clip này:** bóng được dò từng khung hình (khung 243–283), khớp mô hình bay đạn đạo chiếu qua camera (sai số trung bình 2,4 px trên khung 4K), rồi app tự vẽ vệt bằng trình vẽ của nó. Không vẽ tay.
- **Stock video khác:** Mixkit, theo Mixkit Free License (https://mixkit.co/license/#videoFree). Được dùng thương mại miễn phí, không bắt buộc ghi nguồn.

  | Mixkit ID | File gốc | Dùng ở |
  |---|---|---|
  | 856 | https://assets.mixkit.co/videos/856/856-1080.mp4 | Người ném bóng, góc thấp. Còn dùng ở: Readiness check (B), nền mờ của video và ảnh header/search/universal (không có vệt bóng) |
  | 881 | https://assets.mixkit.co/videos/881/881-1080.mp4 | Người ném bóng quay mặt vào camera. Còn dùng ở camera Live (B) |
  | 858 | https://assets.mixkit.co/videos/858/858-1080.mp4 | Đã tải nhưng không dùng trong bản cuối |

  - Chỉ dùng cảnh không thấy logo đội hay thương hiệu. Không có cảnh nào ngụ ý người trong clip đang dùng hay giới thiệu app.
  - Ở bản B (L02, L04, header B, bản dự phòng), vệt đường bóng vẫn là đồ hoạ vẽ đè, không phải kết quả đo. Bản A không còn cảnh Mixkit có vệt bóng.
  - Bản cũ (vệt vẽ tay) của L01, L03, header A và hai ảnh số 04 được giữ trong `_Ban_cu_ve_tay/`.
- **Bố cục Creative Assets:** lấy theo script dựng header của PaddlePilot (dự án ORIENTPRO).
- **Công cụ:** Pillow, ffmpeg, xcrun simctl. LumReels (MIT) chỉ dùng để chạy app và chụp màn hình.

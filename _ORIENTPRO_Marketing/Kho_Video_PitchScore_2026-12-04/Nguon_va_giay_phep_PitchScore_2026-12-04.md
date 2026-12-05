# PitchScore: nguồn và giấy phép (04/12/2026, bản 2)

- **Hình app:** chụp và quay từ chính app PitchScore (ORIENTPRO) trên iOS Simulator (iPhone 17 Pro Max, iPad Pro 13", iPhone Duo, Apple Watch 46 mm).
  - Dữ liệu là dữ liệu mẫu do app sinh ra.
  - Tên vận động viên (Jake Miller, Mia Torres, Ava Chen) là tên hư cấu.
- **Icon:** `PitchScore_Appicon.png` của dự án.
- **Font:** GTW (Bold / Regular) trong `_work/`, font chiến dịch ORIENTPRO đang dùng.
- **Âm thanh:** track AAC im lặng (ffmpeg `anullsrc`). Không có nhạc, không có giọng đọc.
- **Stock video:** Mixkit, theo Mixkit Free License (https://mixkit.co/license/#videoFree). Được dùng thương mại miễn phí, không bắt buộc ghi nguồn.

  | Mixkit ID | File gốc | Dùng ở |
  |---|---|---|
  | 856 | https://assets.mixkit.co/videos/856/856-1080.mp4 | Người ném bóng, góc thấp. Dùng trong trình xem lại (A), Readiness check (B), ảnh App Store số 04 (iPhone, iPad), nền video và ảnh header |
  | 881 | https://assets.mixkit.co/videos/881/881-1080.mp4 | Người ném bóng quay mặt vào camera. Dùng trong trình xem lại (A, góc 2) và camera Live (B) |
  | 858 | https://assets.mixkit.co/videos/858/858-1080.mp4 | Đã tải nhưng không dùng trong bản cuối |

  - Chỉ dùng cảnh không thấy logo đội hay thương hiệu. Không có cảnh nào ngụ ý người trong clip đang dùng hay giới thiệu app.
  - Vệt đường bóng là đồ hoạ minh hoạ vẽ đè theo phong cách của app, không phải kết quả đo của app trên clip đó.
- **Bố cục Creative Assets:** lấy theo script dựng header của PaddlePilot (dự án ORIENTPRO).
- **Công cụ:** Pillow, ffmpeg, xcrun simctl. LumReels (MIT) chỉ dùng để chạy app và chụp màn hình.

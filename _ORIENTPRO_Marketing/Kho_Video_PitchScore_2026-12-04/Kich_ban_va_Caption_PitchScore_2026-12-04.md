# PitchScore: kịch bản và chữ marketing (Giai đoạn 5, bản 3: cập nhật 07/12/2026)

> Ngày 04/12/2026 · Tiếng Anh Mỹ · App **chưa phát hành**, CTA là "Coming soon to the App Store".
> Phong cách: nền đen, chữ trắng, một cụm nhấn màu xanh của app (#1E9BFF), khung máy, hình chụp và quay từ app thật.
> Cấu trúc video theo App Preview của PitchLab: mở bằng **người ném bóng thật và đường bay của bóng**, sau đó mới đến các màn phân tích chỉ số.
> **Cập nhật 07/12/2026:** phần mở đầu của L01, L03, header A và ảnh số 04 dùng **footage thật (Pexels 5182782)**, quay trực tiếp từ app trên Simulator. App phát clip và tự vẽ vệt bóng từ đường bay đo được trên clip, không ghép, không vẽ tay.
> **Anh đã chọn phương án A (05/12/2026).** Bản B giữ trong `Final/` để dự phòng.
> Mỗi video có **hai phương án**:
> - **A (ReviewPlayer):** cảnh quay thật phát trong trình xem lại pitch của app, có vệt đường bóng.
> - **B (CameraStart):** bấm Start session, camera mở và quay người ném bóng thật, vệt bóng hiện ngay khi quay.

## 1. Bảng file

Mọi ảnh và video nằm trong thư mục `Final/`; đường dẫn dưới đây tính từ `Final/`.

| File | Kích thước | Ghi chú |
|---|---|---|
| `L01_PitchScore_AppPreview_iPhone69_A_ReviewPlayer.mp4` | 886×1920, 30 fps, 28,8 s | App Preview iPhone 6.9", phương án A |
| `L02_PitchScore_AppPreview_iPhone69_B_CameraStart.mp4` | 886×1920, 30 fps, 26,1 s | App Preview iPhone 6.9", phương án B |
| `L03_PitchScore_AppPreview_iPad13_A_ReviewPlayer.mp4` | 1200×1600, 30 fps, 29,7 s | App Preview iPad 13", phương án A |
| `L04_PitchScore_AppPreview_iPad13_B_CameraStart.mp4` | 1200×1600, 30 fps, 27,3 s | App Preview iPad 13", phương án B |
| `AppStore_CreativeAssets/Header_21x9_3840x1646_A_ReviewPlayer.mp4` | 3840×1646, 30 fps, 18 s, chạy vòng | Video header của trang sản phẩm, A |
| `AppStore_CreativeAssets/Header_21x9_3840x1646_B_CameraStart.mp4` | 3840×1646, 30 fps, 18 s, chạy vòng | Video header của trang sản phẩm, B |
| `AppStore_CreativeAssets/Header_21x9_3840x1646.png` | 3840×1646 | Ảnh header tĩnh |
| `AppStore_CreativeAssets/Search_3x2_3840x2560.png` | 3840×2560 | Ảnh trong kết quả tìm kiếm |
| `AppStore_CreativeAssets/Universal_16x9_5244x2950.png` | 5244×2950 | Dùng được cho cả hai vị trí |
| `AppStore_iPhone69/iPhone69_01…07.png` | 1320×2868 | 7 ảnh, ảnh 04 có cảnh quay thật trong trình xem lại |
| `AppStore_iPad13/iPad13_01…05.png` | 2064×2752 | 5 ảnh, ảnh 04 có cảnh quay thật trong trình xem lại |
| `AppStore_Duo/Duo_01…03.png` | 2853×2007 | Màn trong của iPhone Duo, chụp lại với dữ liệu mẫu mới |
| `AppStore_Watch46/Watch46_01…04.png` | 416×496 | Ảnh trần, giờ đổi về 9:41 |

Mọi video đều là H.264 kèm track AAC stereo im lặng: không nhạc, không lời đọc. Ảnh số 04 đổi tên thành `*_04_pitch_video.png`.

## 2. Kịch bản App Preview iPhone 6.9"

**A: ReviewPlayer (28,8 s)**

| Thời gian | Hình | Chữ trên đầu |
|---|---|---|
| 0:00–0:04.5 | Bản quay màn hình app thật: Pitch 3 (FF 93.5 mph), clip Pexels phát 1/2× trong trình xem lại. Người ném vào thế ném. | Film the pitch. **Get the numbers.** |
| 0:04.5–0:09.6 | Bóng rời tay; vệt đỏ của app bám theo quả bóng thật, cong đúng đường bay, tới gậy người đánh ở khoảng 0:07.7 | Every pitch, **traced on video** |
| 0:09.6–0:17.6 | Màn Live: demo ném liên tục, vận tốc, IVB, HB, spin và axis đổi theo từng pitch (tua 1,5×) | Velocity, movement & spin. **Live.** |
| 0:17.6–0:22.6 | Summary: bảng trung bình theo loại pitch, biểu đồ Movement | Every pitch type, **averaged** |
| 0:22.6–0:26.8 | Velocity by pitch và Pitch location (strike zone) | Velocity trend & **strike zone** |
| 0:26.8–0:28.8 | Thẻ kết: icon, "PitchScore", "Baseball & softball pitch tracking" | |

**B: CameraStart (26,1 s)**

| Thời gian | Hình | Chữ trên đầu |
|---|---|---|
| 0:00–0:02.6 | Readiness check: camera thấy người ném bóng thật, khung vàng "Release" quanh vùng thả bóng, vòng chạm vào **Start session** | Frame the **release** |
| 0:02.6–0:07.0 | Màn Live sau khi bấm Start: camera quay người ném, bóng rời tay kèm vệt xanh lá bay về phía camera | Film the pitch. **Get the numbers.** |
| 0:07.0–0:24.1 | Giống A từ màn Live trở đi (Live → Summary → Strike zone) | như A |
| 0:24.1–0:26.1 | Thẻ kết | |

## 3. Kịch bản App Preview iPad 13"

Cùng mạch với iPhone, quay trên iPad Pro 13" dọc. Màn iPad cho thấy danh sách pitch và chi tiết đặt cạnh nhau.

- **A (29,7 s):**
  1. Bản quay màn hình iPad thật: Pitch 3 phát clip Pexels 1/2×, vệt bóng đo được hiện khi bóng rời tay ở 4,4 s (0–9,4 s). Chữ: "Film the pitch. **Get the numbers.**", rồi "Every pitch, **traced on video**".
  2. Màn Live trên iPad, demo ném liên tục, danh sách pitch tăng dần bên phải (8 s).
  3. Summary (5 s).
  4. Velocity và Strike zone (5,3 s).
  5. Thẻ kết.
- **B (27,3 s):**
  1. Readiness check có cảnh thật, bấm Start session (2,6 s).
  2. Camera Live quay người ném, có vệt bóng; số liệu hiện sau khi bóng rời tay (4,4 s).
  3. Phần còn lại như A.

Chữ trên đầu giống bản iPhone.

## 4. Video Header & Search (Creative Assets, bố cục như PaddlePilot)

- **Thông số:** 21:9, 3840×1646, 18 giây, chạy vòng liền mạch (nền trôi theo một vòng elip).
- **Bố cục** (chép từ script dựng của PaddlePilot):
  - iPad ngang rộng 1500 px đặt giữa.
  - iPhone rộng 510 px bên trái.
  - Watch rộng 375 px bên phải.
- **Tiêu đề:** "Film the pitch. **Get the numbers.**" cỡ 120 px, nằm trên mép trên của iPad, có dải nền tối mờ cho dễ đọc. Chữ hạ thấp để không bị Dynamic Island của iPhone che khi App Store hiện header.
- **iPhone** chạy chuỗi A hoặc B (cảnh quay trong app, rồi Live, rồi Summary). Ở bản A, 0–4,8 s là bản quay app thật với clip Pexels và vệt bóng đo được.
- **iPad** đổi lần lượt 3 màn, mỗi màn 6 giây, chuyển mờ dần: Session summary, Team, Progress.
- **Watch:** màn Live (94.5 mph four-seam).
- **Nền:** khung hình mờ tối của người ném bóng (Mixkit 856).
- **Search 3:2:** "Velocity, movement & spin **from your iPhone**".
- **Universal 16:9:** dùng tiêu đề của header. Nội dung chính nằm trong vùng giữa, nên crop 21:9 hay 3:2 đều không mất chữ.

## 5. Chữ trên ảnh App Store

**iPhone 6.9"**

| # | Màn | Tiêu đề (từ **đậm** = màu xanh) | Dòng phụ |
|---|---|---|---|
| 1 | Live | Velocity, movement & spin. **Live.** | Just your iPhone camera. |
| 2 | Summary | Know every pitch **by type** | Averages for velo, IVB, HB, spin and axis. |
| 3 | Velocity + Location | Velocity trend & **strike zone** | See command, not just speed. |
| 4 | Pitch detail (footage thật, vệt bóng đo được) | Every pitch, **traced on video** | The real ball flight, frame by frame. |
| 5 | List | Every pitch, **one list** | Sort and filter by pitch type. |
| 6 | Team | Built for **coaches** & teams | Roster, programs and Remote Watcher. |
| 7 | Home | Start free with **25 pitches** a month | Baseball and softball. |

**iPad 13":**
1. Your whole session **at a glance**
2. A **coach dashboard** for your roster
3. Track **progress** week to week
4. Every pitch, **traced on video** (The real ball flight, frame by frame.)
5. Start free with **25 pitches** a month

**Duo:**
1. Unfold for the **full picture**
2. A **coach dashboard** in your pocket
3. Track **progress** week to week

## 6. Chữ cho App Store Connect (đề xuất, cần anh duyệt)

- **Subtitle (≤ 30 ký tự):** `Pitch tracking from your phone` (30)
- **Promotional text (≤ 170):** `Velocity, movement and spin for every pitch, measured with just your iPhone camera. Baseball and softball. Start free with 25 analyzed pitches a month.`

## 7. Caption mạng xã hội (dùng khi app đã lên store)

- **TikTok/Reels:** `PitchScore | Film the pitch, get the numbers: velocity, movement and spin from just your iPhone. What's your best fastball this season? #pitching #baseballtraining #softballpitching #pitchingcoach #bullpen #PitchScore`
- **YouTube Shorts:** `PitchScore: film the pitch, get velocity, movement & spin on your iPhone`
- **Facebook/Instagram:** `PitchScore | Track every bullpen: velocity, IVB, horizontal break, spin and a strike-zone map, all on your iPhone. Coaches get a team dashboard with workload alerts. Search "PitchScore" on the App Store. #pitching #baseballtraining #softballpitching #pitchingcoach #bullpen #PitchScore`

Chưa xếp vào lịch đăng tuần vì app chưa phát hành và chưa có link store.

## 8. Lưu ý trước khi nộp

- **Luật App Preview của Apple (2.3.4):** App Preview phải là hình quay từ app. Bản A (L01, L03) giờ là bản quay màn hình app thật trên Simulator: app phát clip và tự vẽ vệt bóng, nên đạt luật này. Bản B vẫn ghép cảnh stock vào khung camera, nên chỉ để dự phòng.
- **Số liệu trên màn Pitch 3 (93.5 mph…) là dữ liệu mẫu,** không đo từ clip. Clip là cảnh quay chậm stock. Chỉ đường bay (vệt bóng) là đo thật trên clip.
- **Không nêu con số độ chính xác.** Chưa có bài test ngoài sân. Không có số người dùng, điểm đánh giá hay "#1".
- **Số liệu là dữ liệu mẫu** (SampleData) có biến thiên tự nhiên: tốc độ dao động, mệt dần cuối buổi, strike zone phân tán. Tên vận động viên là tên hư cấu. Cờ `-marketing` (chỉ có ở bản Debug) ẩn nhãn "Sample".
- **Giờ trên Watch** được vẽ lại thành 9:41, vì Simulator Watch không cho chỉnh thanh trạng thái.

## 9. Cách dựng lại

- **Đường bay bóng** (sửa 05/12/2026): đo từ khung hình thật, toạ độ theo khung 1920×1080 của clip gốc.
  - Mixkit 856 (quay ngang, thấp): bóng rời tay ở t=9.535 s, gần (620, 330); bóng thật ở (265, 150) lúc t=9.58; ra mép trái lúc khoảng t=9.61. Đường gần thẳng, chếch lên trái.
  - Mixkit 881 (người ném quay mặt vào camera đặt thấp): bóng rời tay ở t=3.63 s trước mặt, gần (965, 300); bóng lao về camera nên to dần và bay lên mép trên, lệch phải theo hướng vung tay. Vệt mờ dần sau khi bóng ra khỏi khung.

- **Footage thật (07/12/2026):** cờ Debug mới `-marketingClip <thư mục>` (trong `DebugLaunch.swift`) gắn `pitch.mp4` + `track.json` vào pitch FF đầu tiên của buổi mới nhất của VĐV bóng chày đầu tiên. Thư mục phải nằm trong container của app (chép vào `<data>/tmp/mclip/`). Bản gốc: `~/Movies/LumReels/media/pitchscore/marketing_clip/`.
  - `track.json`: bóng dò từng khung (đối chiếu với trung vị các khung lân cận sau khi bù lia máy), khớp mô hình gia tốc không đổi chiếu qua camera (đa thức hữu tỉ bậc 2 chung mẫu số), có tính khung bị nhân đôi của clip (bước thời gian 2 ở mỗi bước thứ 5). Sai số trung bình 2,4 px, lớn nhất 10 px trên khung 4K.
- **Ảnh thô:** chạy app Debug với `-seedSamples -marketing -lang en -appearance dark -AppleLocale en_US -pref.speed mph -pref.length inches -tab <home|sessions|progress|team>`; thêm `-capture` để vào luồng quay. Watch chạy với `-demoLive`. Trong zsh, phải truyền các tham số này bằng mảng, nếu không app sẽ hiện km/h và nhãn "Sample".
- **Script** (trong scratchpad của phiên; em có thể chép vào `PitchScore/tools/marketing/` nếu anh muốn):
  - `inapp.py`, `mk_iph.py`, `mk_ipad.py`: ghép cảnh stock vào khung camera và trình xem lại, vẽ vệt bóng.
  - `build.py`, `ipad_segs.py`: dựng App Preview.
  - `header.py`: Creative Assets theo bố cục PaddlePilot.
  - `compose.py`: ảnh App Store.

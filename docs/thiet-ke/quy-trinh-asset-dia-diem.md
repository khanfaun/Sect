# Quy trình tạo asset địa điểm & sự kiện (bàn giao cho phiên mới, 2026-11-29)

Tài liệu này ghi **cách đang làm** để phiên sau làm tiếp mà không phải dò lại. Đọc hết trước khi vẽ.

## 0. Hiện trạng

- **Game (main) vẫn dùng bản đồ đã vẽ thẳng** (`ban-do-lon.webp`, mọi nơi vẽ vào ảnh). Hình rời mới **chưa đưa vào game**.
- Hướng đang thử, người dùng đang duyệt: **mỗi địa điểm là một hình rời** (vẽ riêng trên nền xanh, tách nền), **dán lên bản đồ ĐÃ MỞ gốc** `src/assets-goc/ban-do/Hidden-map - Backup.webp` (bản chưa có công trình). **Không dùng bản đồ chưa mở** (`Hidden-map.webp`) để ghép nữa.
- Đã làm thử **quận 5** (17 nơi), bản 2: `src/assets-goc/dia-diem-roi/ghep-q5-ban2.webp`, bộ hình `bo-hinh-q5-ban2.webp`.
- Tông môn: mọi bản đã vẽ lưu ở `src/assets-goc/dia-diem-roi/tong/` (mục 6). Người dùng **chưa chọn** biến thể tông môn.
- Bố trí lại cả bản đồ (giảm thành trấn, 429 → 320 nơi) đã tính xong nhưng **chưa áp vào game**: `src/assets-goc/dia-diem-roi/bo-tri-xem.webp`.
- **Đã bỏ** (đều đã thử, người dùng không chọn; công cụ còn trong `tools/quan-co.py`, `tools/ban-do-mot-luot.py` để tham khảo):
  - ghép ô lưới thành lục giác lớn;
  - khối đất lục giác;
  - quân cờ có bệ;
  - bóng đổ sau hình;
  - vẽ cả bản đồ một lượt.

## 1. Yêu cầu của người dùng (bắt buộc giữ)

1. **Nền và tách nền:** mỗi hình vẽ **trên nền xanh lá đặc** (#00FF00), rồi **tách nền TRƯỚC, khử xanh SAU**; không đảo thứ tự.
2. **Không xanh lá, không trắng toát:** trong hình không có màu xanh lá, xanh lá chỉ là nền. Màu sáng nhất là màu giấy `#e0c198`.
3. **Bảng màu:** chỉ dùng bảng màu trích từ bản đồ (mục 4).
4. **Góc máy cố định cho mọi hình:**
   - xiên 45° từ trên xuống;
   - không nhìn thẳng từ trên, không nhìn chính diện;
   - **mặt chính, cổng chính quay về người xem**, không xoay.
5. **Nét vẽ đồng bộ bản đồ:** cho Qwen nhiều ảnh mẫu cắt từ bản đồ đã vẽ.
6. **Tông môn hoành tráng:**
   - núi chính có điện các và bậc thang;
   - núi nhỏ hoặc lầu các lơ lửng;
   - **mây vắt ngang vẽ bằng nét cuộn viền mực, lòng màu kem** (như `mau/may-nguoi-dung.webp`), **không phải sương khói cọ mềm**.
7. **Không bóng đổ** sau hình khi ghép.
8. **Hình sự kiện:** không còn đốm trắng, không thêm đồ vật lạ. Đừng liệt kê "giỏ, đòn gánh…" trong câu nền xanh, Qwen sẽ vẽ thêm vào mọi hình.
9. **Đặt nơi hợp lý** (mục 5):
   - nhà dân, thôn, trấn, thành không ở sườn núi, không đè cây;
   - hang động, bí cảnh, di tích… được ở sườn núi;
   - tông môn trên đỉnh núi lớn;
   - thành trấn với nhau, tông môn với nhau không quá gần.
10. **Làm thử nhỏ trước** (một hình hoặc một quận), cho người dùng xem rồi mới chạy hàng loạt. Báo ngay nếu GPU ≥ 80°C.

## 2. Công cụ & tệp

| Việc | Lệnh | Ghi chú |
|---|---|---|
| Tách nền xanh (dùng chung) | `tools/hinh-roi.py` (`tach_nen` → `khu_xanh`, `tach_xanh`, `cat_sat`) | Tách lại không vẽ: `python tools/hinh-roi.py tach <ảnh xanh> <ra.png>` |
| Hình địa điểm (bản 2) | `python tools/dia-diem-roi.py ve <quận>` | Ra `work/dia-diem-roi/q<quận>/<id>.png` (+ `<id>-xanh.png`). `VE_LAI=1` vẽ lại, `SEED=` đổi hạt |
| Tông môn theo ảnh mẫu | `python tools/dia-diem-roi.py tong2 <quận>` | 3 biến thể `TONG2`. Tự thêm `mau/tong-ref-1/2` (.webp/.png) làm ảnh mẫu |
| Ghép lên bản đồ đã mở | `python tools/dia-diem-roi.py ghep <quận>` | Ra `work/dia-diem-roi/q<quận>/ghep-mo.jpg`. Không bóng đổ, tông môn ×1.35 |
| Chỗ đặt trong một quận | `python tools/quan-co.py dat <quận>` | Ra `work/quan-co/q<quận>/dat.json` (x, y = chân hình; w = bề ngang, đơn vị thế giới) |
| Bố trí lại cả bản đồ | `python tools/bo-tri.py` | Ra `work/bo-tri/plan.json`, `xem.jpg`, `bao-cao.txt` |
| Mặt nạ trắng đen (núi, cây) | `TT=1 python tools/do-sau.py 1536` rồi `python tools/tien-canh.py mat tt` | Trắng = vật nhô lên. Đã lưu sẵn, không cần vẽ lại |
| Hình sự kiện | `python tools/su-kien-xanh.py [nhóm…]` | Ra `src/assets/ui/map-ev-<nhóm>.webp` (256px) |

**Dữ liệu đã lưu trong git.** Thư mục `work/` không lưu git; nếu `work/` trống, công cụ tự lấy từ đây:

- `src/assets-goc/dia-diem-roi/mau/`: ảnh mẫu cho Qwen.
  - `may-nguoi-dung.webp`: mây nét, người dùng gửi.
  - `tong-0.webp`, `tong-2.webp`, `thanh-0.webp`, `tutran-3.webp`, `tran-5.webp`: cắt từ bản đồ đã vẽ.
  - `ref-phong.webp`: mẫu phong cách cho hình sự kiện.
- `src/assets-goc/dia-diem-roi/du-lieu/`:
  - `mask-tt.webp`: mặt nạ trắng đen 4128×2304;
  - `tt-qwen.webp`: bản Qwen vẽ ra;
  - `dat-q5.json`: chỗ đặt quận 5;
  - `bo-tri-plan.json`: bố trí lại cả bản đồ;
  - `bo-tri-luoi.json`: ô lưới và nơi hiện tại, xuất từ game.

  Muốn xuất lại `luoi.json` thì dùng `node tools/run.js` với `G.meta={world:genWorld(1)}`, ghi mỗi ô (x, y, khu, quận, loại đất) và mỗi nơi (id, loại, khu, quận, x, y).

**Máy vẽ:**
- ComfyUI chạy ở `127.0.0.1:8000`.
- Mô hình là **Qwen Image 2.1 bản đầy đủ** (`qwen-image-2.1-UC-int8_convrot.safetensors`), 25 bước, cfg 1.
- Quy trình dựng sẵn ở `tools/quan-ve.py` `wf()` (nhận ảnh 1 và ảnh 2). Gửi lên máy bằng `tools/quan-ve-lo.py` (`up`, `chay`).
- Thêm ảnh mẫu 3–6: gắn nút `LoadImage` vào `images.image_<n>` của nút `8` (xem `dia-diem-roi.py`).

## 3. Quy trình một hình địa điểm (bản 2, đang dùng)

1. **Ảnh vào:** ảnh 1 là nền xanh trơn 1024×1024. Ảnh 2–6 là `may-nguoi-dung.webp`, `tong-0`, `tong-2`, `thanh-0`, `tutran-3`. Đặt `res=1024`.
2. **Lời tả:** khung ở mục 4, gồm:
   - mô tả theo loại (`MO`; tông môn dùng `TONG`);
   - câu cỡ (`QUY`);
   - `CAM`, `NET`, `MAUSAC`, `THEM`.
3. **Tách:** `hr.cat_sat(hr.tach_xanh(ảnh))`.
   - `tach_nen`: chỉ tính độ trong, từ khoảng cách màu tới nền (màu nền ước từ viền ảnh); bỏ đốm lẻ, gọt một điểm ảnh rìa. Không đụng tới màu.
   - `khu_xanh`: chỉ chạy trên phần còn lại. Điểm đặc: kênh xanh ≤ max(đỏ, lam). Điểm ở mép hoặc nửa trong: **lấy màu của điểm đặc gần nhất bên trong**. Không hạ riêng kênh xanh, vì làm vậy sinh viền hồng tím.
4. **Nắn màu** (`nan_mau`):
   - kênh xanh ≤ 0.96 × kênh đỏ;
   - độ sáng không vượt `#e0c198`;
   - điểm gần trắng, ít sắc thì pha về màu giấy.
5. **Ghép:** theo `dat.json` (chân hình tại x, y; rộng w × 2.5 điểm ảnh mỗi đơn vị). Nơi xa vẽ trước, gần vẽ sau. **Không bóng đổ.**
6. **Soát:** xem bộ hình ở độ phân giải gốc, không chấm qua ảnh nhỏ. Kiểm: đúng loại, trọn hình, không xanh lá, không trắng, góc máy đồng đều.
   - Lỗi đã gặp: am cư ra hình gò đất có cửa (cần sửa mô tả `ancu`); vài thôn còn hơi ngả màu rêu.

## 4. Lời tả Qwen (chép nguyên văn từ mã)

### Đoạn chung (dán vào mọi lời tả địa điểm)

**CAM**

```
CAMERA (identical for every asset): seen from above at a fixed 45-degree oblique angle looking down — NOT a top-down view and NOT a flat front elevation; the main facade and the main gate face the viewer, toward the bottom of the image; the place is not rotated sideways and not seen from a corner.
```

**NET**

```
LINE STYLE: exactly the drawing style of the sample images 2 to 6 (crops of the same map): confident brown-black ink outlines, fine ink hatching, light sepia wash; every asset drawn with the same line weight and the same level of detail.
```

**MAUSAC**

```
COLORS: use ONLY this palette taken from the map: #3d2c1d, #56422c, #6c5439, #816747, #977955, #ad8c60, #c09c6b, #cda979, #d7b587, #e0c198, with only tiny accents of muted grey-blue #8e9a9b and dull olive-brown #7d7550. The lightest color allowed is #e0c198 (aged paper cream): NO pure white anywhere — water, waterfalls, clouds, walls and highlights are cream #e0c198 or darker sepia. NO green anywhere on the asset: trees and foliage are dark brown-olive #56422c / #6c5439. Pure green is used ONLY for the flat background.
```

**Nền xanh (THEM, cuối lời tả)**

```
. Every gap inside and around the subject shows the same flat green background; there is NO white paper and NO white area anywhere
```

**Khung lời tả một nơi** (`<mô tả>` theo loại, `<cỡ>` theo QUY):

```
Image 1 is a blank flat green canvas. Images 2 to 6 are samples cut from an antique hand-painted Chinese fantasy world map (style references only). On the green canvas paint ONE single isolated asset for that map: <mô tả>. <cỡ>. <CAM> <NET> <MAUSAC> Centered, complete, nothing cut off, no ground plane, no scenery around it, no text, no frame<THEM>.
```

### Mô tả từng loại nơi (MO)

| Loại | Mô tả |
|---|---|
| `thanh` | a walled ancient Chinese city: crenellated stone walls with a gate tower, corner towers, a palace hall and a pagoda inside, many tiled roofs |
| `tuthanh` | an immortal cultivators' city: walls with a tall gate, multi-storey pagoda halls, a floating pavilion above, a few pines |
| `tran` | a small village: five or six tiled-roof houses around a lane, a memorial gateway, a few trees |
| `tutran` | a cultivators' market town: a two-storey hall with a spirit banner, a few houses and stalls, a stone gateway |
| `cho` | a market square with cloth-awning stalls and lanterns |
| `tong` | a grand immortal sect on a steep mountain peak: tiers of palace halls and a pagoda up the slope, a long stone stairway from a gateway at the foot, a waterfall |
| `ancu` | a hermit's thatched hut with a small garden under a leaning pine |
| `khoang` | a spirit-stone mine: a timber-framed mine entrance in a rock face, rail cart, piles of glowing ore crystals |
| `dong` | a cave mouth in a rocky outcrop with twisted pines |
| `dongthien` | a cave grotto with a glowing entrance and a tiny shrine |
| `phe` | the ruins of a small abandoned village: roofless walls and broken beams |
| `ditich` | ancient ruins: broken stone pillars and a toppled archway |
| `bicanh` | a secret realm gate: a round stone moon-gate with a swirling misty vortex inside, standing stones around it |
| `como` | an ancient tomb: a grass mound with a stone stele and stone guardian statues |
| `yeusao` | a demon beast den: a dark thorny lair among bones and jagged rocks |
| `ma` | a demonic cult hall: dark spiky roofs, skull banners, red lanterns |
| `sao` | a beast lair cave with claw-marked rocks and bones |
| `linhdia` | a spirit spring: a small glowing pond with lotus and a stone lantern |
| `duoc` | a medicinal herb garden: neat herb terraces and a drying shed |
| `dam` | a marsh hamlet: stilt houses among reeds by a small pool |
| `ai` | a fortified mountain pass gate between two cliffs |
| `thien` | a floating sky island with a pavilion |
| `nui` | a small steep rocky mountain peak with pines |
| `rung` | a dense grove of pine and broadleaf trees |
| `hoang` | a barren wasteland patch with dead trees and scattered rocks |

**Tông môn (TONG, thay cho MO["tong"])**

```
a grand, majestic immortal cultivation sect: a large steep main mountain with tiers of palace halls, pagodas and a long stone stairway rising from a gateway at its foot, PLUS several small floating rock islands drifting in the air around it, each carrying a pavilion or a small pagoda, some joined to the main peak by hanging chains or slender bridges; long horizontal bands of clouds cross the scene at different heights, drawn as crisp ink LINE-ART scroll clouds with curly outlined edges and flat cream fill exactly like the clouds in image 2 — NOT soft smoky mist, NOT airbrushed fog
```

**Tông môn theo ảnh mẫu người dùng (TONG2, 3 biến thể)**

1. ```a grand immortal sect: one large steep mountain whose whole upper half is densely covered by tiers of palace halls, pagodas and terraces like a city climbing the peak, a long central stone stairway from a gateway at the foot to the great hall at the summit; behind and above it four small FLOATING rock islands with jagged hanging roots, each crowned by a pagoda or palace, thin waterfalls pouring down from the islands' edges; a few pines on the slopes```

2. ```a grand immortal sect on a steep peak: the great hall and a tall pagoda on top, many halls on stepped terraces down the slopes with stairways between them; ONE large floating rock island above the peak carrying a palace, tied to the mountain by two long iron chains; curly ink LINE-ART scroll clouds wrapping around the island and the summit (outlined curls with cream fill, not soft mist)```

3. ```a grand immortal sect: a cluster of three steep peaks joined by bridges, palace halls and pagodas on every summit, a stairway up the middle peak, two small floating islands with pavilions drifting beside the peaks with waterfalls falling from them, bands of line-art scroll clouds between the peaks```

### Cỡ theo loại (QUY)

| Loại | Câu cỡ | Tỉ lệ |
|---|---|---|
| `tong` | SIZE: the LARGEST piece of all — a whole sect mountain with 8 to 12 halls and pagodas, filling its entire cell | 1.0 |
| `thanh` | SIZE: LARGE — a walled city with about 12 to 20 roofs inside the walls, filling most of its cell | 0.9 |
| `tuthanh` | SIZE: LARGE — a walled immortal city with about 10 to 15 buildings, filling most of its cell | 0.9 |
| `tutran` | SIZE: MEDIUM — 5 to 7 buildings, about two thirds of its cell | 0.7 |
| `ma` | SIZE: MEDIUM — 4 to 6 buildings, about two thirds of its cell | 0.7 |
| `ai` | SIZE: MEDIUM, about two thirds of its cell | 0.7 |
| `tran` | SIZE: SMALL — only 4 to 6 small houses, about half of its cell | 0.55 |
| `cho` | SIZE: SMALL — 4 or 5 stalls, about half of its cell | 0.5 |
| `dam` | SIZE: SMALL — 3 or 4 stilt houses, about half of its cell | 0.5 |
| (còn lại) | SIZE: TINY — a single small feature, about one third of its cell | 0.38 |

### Bảng màu (BANG, trích k-means 10 màu từ Hidden-map - Backup)

`#3d2c1d`, `#56422c`, `#6c5439`, `#816747`, `#977955`, `#ad8c60`, `#c09c6b`, `#cda979`, `#d7b587`, `#e0c198`; màu phụ hiếm: `#8e9a9b`, `#7d7550`. Sáng nhất cho phép `#e0c198`.

### Hình sự kiện (tools/su-kien-xanh.py → hinh-roi.py `ve`)

```
Image 1 is a sample of an antique hand-painted Chinese fantasy world map. Paint ONE single small isolated illustration in exactly the same style: bold confident brown-black ink outlines, dark ink wash shading, warm sepia tones, like the buildings on that map. Subject: <mô tả sự kiện>. Seen from the front and slightly above. Centered, complete, nothing cut off, on a perfectly flat solid pure chroma-key green background (#00FF00) filling the whole image edge to edge. NO background scenery, NO ground, NO grass, NO shadow on the ground, NO mist, NO clouds, NO frame, NO text: only the subject floating on flat green.
```


Các nhóm sự kiện (`NHOM` trong `tools/su-kien-xanh.py`): nguoi (ông lão), thu (thư), yeu (yêu lang), ruong (rương), cuop (đạo tặc), mo (mộ), di (dị tượng), buon (thương nhân). Câu cuối chung là `THEM` ở trên, không liệt kê đồ vật.


## 5. Luật đặt nơi

**Trong một quận** (`quan-co.py dat`): dò quanh vùng đất cũ của nơi (±50 đơn vị), chọn chỗ có tổng phạt nhỏ nhất:

| Tình huống | Hệ số phạt |
|---|---|
| Chân hình dính núi hoặc cây (vùng trắng) | ×6 (tông môn, núi, ải: ×0.8) |
| Chân hình trên nước | ×8 |
| Phía trước chân có núi che | ×3 |
| Chồng lên quân khác | ×6 |
| Xa chỗ cũ | ×0.6 |

**Cả bản đồ** (`bo-tri.py`):

- **Nhóm DAN** (thành, thành tu sĩ, trấn, trấn tu sĩ, chợ, am cư, dược cốc): vùng đứng ≤4% trắng, không có nước.
- **Nhóm SUON** (động, động thiên, bí cảnh, di tích, mỏ, mộ cổ, yêu sào, sào huyệt, linh địa, ma, phế tích): ưu tiên chỗ khoảng 50% trắng, tức sườn núi hoặc mép rừng.
- **Tông môn:** ít nhất 60% vùng đứng nằm trong 45% phía trên của một khối trắng lớn (> 9000 điểm ảnh), tức trên đỉnh núi.
- **Nơi thiên nhiên** (núi, rừng, hoang, sông, biển, đầm, thiên): giữ chỗ cũ.
- **Trong khung bản đồ:** phải nằm trong khung, và trong vòng ~150 đơn vị quanh đó phải có cây hoặc núi, để không rơi ra giấy trống ngoài mép.
- **Giảm số lượng** (giữ tỉ lệ theo đại khu vực):

  | Loại | Trước | Sau |
  |---|---|---|
  | thành | 38 | 20 |
  | thành tu sĩ | 30 | 16 |
  | trấn | 93 | 48 |
  | trấn tu sĩ | 47 | 26 |
  | chợ | 10 | 8 |
- **Khoảng cách tối thiểu** (đơn vị thế giới; bản đồ 3556×2000):

  | Cặp | Tối thiểu |
  |---|---|
  | tông môn – tông môn | 280 |
  | thành – thành | 260 |
  | thành – thành tu sĩ, thành tu sĩ – thành tu sĩ | 220 |
  | thành / thành tu sĩ – trấn | 120–130 |
  | trấn – trấn | 110–120 |
  | chợ – chợ | 150 |
  | các cặp khác | 60 |
- **Kết quả lần chạy cuối:** 320 nơi, 0 vi phạm. Thiếu chỗ:
  - tông môn khu 2: 1/7;
  - tông môn khu 3: 5/6;
  - trấn khu 3: 8/9;
  - trấn khu 4: 7/8.

## 6. Ảnh tông môn đã lưu (`src/assets-goc/dia-diem-roi/tong/`)

| Tệp | Là gì |
|---|---|
| `ban2-q5-17.webp` (+ `-xanh`) | Bản 2 đang dùng: bảng màu bản đồ, đảo lơ lửng nối xích, mây nét cuộn |
| `theo-mau-1.webp` (+ `-xanh`) | Biến thể theo mô tả 2 ảnh mẫu người dùng (`TONG2`): một núi phủ kín điện các, 4 đảo có thác |
| `theo-mau-2.webp` (+ `-xanh`) | Biến thể `TONG2`: đảo lớn trên đỉnh nối xích, mây nét |
| `theo-mau-3.webp` (+ `-xanh`) | Biến thể `TONG2`: ba đỉnh nối cầu, có đảo |
| `ban1-kieu-su-kien.webp` | Bản 1 (làm như hình sự kiện, chưa ràng màu) |
| `thu-nen-xanh.webp` | Thử tách nền xanh, cách 1 |
| `thu-ve-lai-mep.webp` | Thử tách nền xanh, cách 2 (giữ hình, chỉ vẽ lại mép) |
| `quan-co-*.png`, `luc-giac-*.png` | Các hướng đã bỏ (quân cờ có bệ, khối lục giác) |

Hai ảnh mẫu tông môn của người dùng: `mau/tong-ref-1.webp`, `mau/tong-ref-2.webp` (nhận cả .png/.jpg). Lệnh `tong2` tự đổi sang png và dùng làm ảnh mẫu đầu tiên.

## 7. Việc tiếp theo (chờ người dùng quyết)

1. Chọn biến thể tông môn, hoặc vẽ lại theo đúng ảnh mẫu gốc.
2. Duyệt bố trí lại (`bo-tri-xem.webp`), rồi:
   - đưa bố trí mới vào game: `DD_BOCUC` / `core2/03e`, ô đất, tên, các bài kiểm tra `dat_thanh_tran` và `ten_noi_da_ve`;
   - vẽ hình rời cho khoảng 320 nơi. Mỗi hình mất khoảng 40–60 giây, tổng khoảng 4–5 giờ máy; chạy nền và theo dõi nhiệt GPU.
3. Đưa hình rời vào game: vẽ hình lên canvas bản đồ thay cho phần tranh trong `ban-do-lon` (khi đó ảnh nền là `Hidden-map - Backup`), giữ dấu tròn và tên.

## 8. Đang dở (2026-11-29 16:26, tắt máy)
- Đã vào game (main 9091829): core2/93 đặt nơi ngẫu nhiên (CHO_DAT từ tools/cho-dat.py), gộp thành/trấn tu sĩ (n.goc, n.tuSi), quận ≤2 thành ≥2 trấn; hình rời map-dd-* (tools/dd-xuat.py); ui/41 thử giả 3D/tilt-shift.
- Vẽ: 263/317 hình ở work/dia-diem-roi/het (khung 512, lớn 1024). Vẽ tiếp: `python tools/dia-diem-roi.py het` (bỏ qua hình đã có), rồi `python tools/dd-xuat.py`, `npm run build`.
- Còn 24 bài luật hỏng (am_dat, am_hoi, am_npc_doi, loi_ct… — phần lớn tìm thành/trấn tu sĩ theo loại cũ hoặc isTuT(n.type)); xem lại danh sách bằng cách chạy lại các bài đó.
- **Lỗi ảnh (người dùng báo 2026-11-29):** trấn "Đào Diệp Linh Trấn" (trấn có quầy tu sĩ, hình map-dd-tutran-*) hiện thành một ô vuông cả phong cảnh núi + giấy, không tách nền. Nghi Qwen vẽ cả cảnh lên khung thay vì nền xanh, nên tach_xanh không cắt được. Việc cần làm: quét mọi hình trong work/dia-diem-roi/het, loại hình có độ trong suốt ở viền quá ít (viền gần như đặc) hoặc phủ kín khung, vẽ lại bằng `VE_LAI=1`/`SEED=`; nên thêm bước tự kiểm này vào dd-xuat.py (bỏ qua hình hỏng).

# Bàn giao tiến trình Phù Sinh (cập nhật 2026-12-01)

**Phiên mới đọc tệp này trước**, rồi mở tài liệu chi tiết của phần định làm:

| Phần | Tài liệu |
|---|---|
| Cảnh trong địa điểm, tông môn, truyền tống trận | [thiet-ke/canh-dia-diem.md](thiet-ke/canh-dia-diem.md) (yêu cầu gốc nguyên văn, 10 ảnh mẫu, cách vẽ lại) |
| Hình rời trên bản đồ | [thiet-ke/quy-trinh-asset-dia-diem.md](thiet-ke/quy-trinh-asset-dia-diem.md) (có đoạn viết trước khi hình vào game; hiện trạng xem mục 1 và 3 dưới đây) |
| Quy tắc chung, cách kiểm tra | [../CLAUDE.md](../CLAUDE.md) |

## 1. Hiện trạng

Phần game mới nhất đã lên `main` (commit `c2f8c73`). Lúc viết tệp này, hàng đợi ComfyUI trống, **không có ảnh nào đang vẽ**.

**Bản đồ (xong phần chính):**
- Một ảnh nền kèm 317 hình rời. Vị trí ngẫu nhiên ở đời đầu, cố định từ đời sau.
- Gộp thành với thành tu sĩ, trấn với trấn tu sĩ (`n.goc`, `n.tuSi`). Mỗi quận tối đa 2 thành, ít nhất 2 trấn.
- Đã bỏ giả 3D. Tilt-shift bật khi phóng to gần hết mức. Không có hiệu ứng khi rê chuột, bấm thì hình nảy và sáng.

**Cảnh trong thành, trấn, tông môn (đã vào game):**
- 111 công trình: 5 vùng × 17, chính đạo 13, ma đạo 13. 12 nền.
- Công trình không lấn 15% phía trên cảnh (chỗ dành cho danh sách NPC).
- Nơi đóng cửa thì tối đi. Việc không có công trình riêng nằm ở hàng nút dưới cảnh. Điện thoại vuốt ngang để xem.
- **Theo yêu cầu mới nhất:**
  - Tên công trình trong tông môn xếp từng chữ cái **đứng thẳng** thành một cột, viết hoa (S Ơ N M Ô N). Có khe nhỏ giữa các từ, tên dài tự thu nhỏ. Mã: `chuCai` trong `CanhNoi.jsx`, `.cn-ct.doc .cn-ten` trong `giao-dien.css`.
  - **Bỏ bóng** sau công trình. Viền sáng vàng khi rê chuột vẫn giữ.
- Người dùng đã xem bản thử 4, bộ Đông Hoang (bản trước khi vẽ lại 2 hình) và 5 hình chính đạo. **Chưa xem đủ 123 ảnh.**

**Truyền tống trận và 15 công trình tông môn:** dùng được, có hộp riêng cho từng công trình tông môn. Hai đặc tính chưa có tác dụng (mục 3).

**Ảnh:** mọi ảnh lưu git đều là `.webp`. `phu-sinh.html` tăng từ khoảng 26 lên khoảng 34 MB.

## 2. Đang tạm dừng: vẽ lại ảnh vật phẩm, trang bị, công pháp, kỹ năng

Người dùng mới nhờ **tính thời gian**, sau đó bảo "thôi khoan tính cái này". **Chưa chốt phương án, chưa vẽ ảnh nào. Không tự làm tiếp khi chưa được yêu cầu.** Số liệu giữ lại để khỏi tính lại:

- **Tốc độ đo được** (hình rời bản đồ): 512px khoảng 14 giây/ảnh (255 ảnh), 1024px khoảng 64 giây/ảnh. Thời gian theo tổng số điểm ảnh, nên ghép nhiều món chỉ nhanh hơn khi mỗi món nhỏ đi.
- **Giả định, chưa đo:** hỏng 15% khi vẽ lẻ, 25% khi ghép 9, 40% khi ghép 16. Hình hỏng vẽ lại riêng ở 512px. Các giờ dưới đây là giờ máy vẽ, chưa tính viết lời tả, soát ảnh, gắn vào game.

| Nhóm | Mỗi món một ảnh | Gộp tối đa | Thêm biến thể | Cách gộp |
|---|---|---|---|---|
| Trang bị, pháp bảo | ~950 | 354 | 354 | Loại + hệ (308), 35 hình chung cho đồ ngẫu nhiên, 11 món độc nhất |
| Đan dược | 217 | 39 | 39 | Cùng mô tả công dụng (`PILL.d`, bỏ số) |
| Nguyên liệu | 210 | 73 | 73 | 3 đoạn đầu của mã; khác hệ thì đổi màu bằng mã |
| Vật phẩm nhiệm vụ | 116 | 116 | 116 | Không gộp |
| Công pháp, thân pháp | 329 | 22 | 66 | `type` + hệ; bản biến thể 3 ảnh mỗi nhóm |
| Kỹ năng | 330 | 69 | 138 | Hệ + kiểu chiêu; bản biến thể 2 ảnh mỗi nhóm |
| **Tổng** | **~2.150** | **~670** | **~790** | |

| Cách vẽ | Mỗi món một ảnh | Gộp tối đa | Thêm biến thể |
|---|---|---|---|
| Vẽ lẻ 512px | ~9,6 giờ | ~3 giờ | ~3,5 giờ |
| Ghép 9; công pháp và kỹ năng vẽ lẻ | ~7,3 giờ | ~2,1 giờ | ~2,6 giờ |

- Nếu mỗi món một ảnh và ghép tất cả: ghép 4 khoảng 10,8 giờ, ghép 9 khoảng 6,3 giờ, ghép 16 khoảng 5,7 giờ.
- Đã trừ áo choàng (`bao`). ~950 = 763 món trong danh mục + 11 món độc nhất + 177 dáng gốc cho đồ ngẫu nhiên. Số gộp là cách nhóm gần đúng, cần lập bảng ghép cho từng món trước khi vẽ.
- Dung lượng ước tính ở 256px: khoảng 25 MB (mỗi món một ảnh) hoặc 9–10 MB (~790 ảnh). Nên để thành tệp riêng như `anh-nv/`, không nhúng vào trang.
- **Tôi đề xuất, người dùng chưa đồng ý:** ~790 ảnh vẽ lẻ 512px. Phân biệt cảnh giới bằng màu khung, hào quang và hoa văn góc do game vẽ. Vẽ thử khoảng 20 ảnh trước.
- Cách gắn ảnh hiện nay: `src/react/giao-dien/anh.js` (`ITEM`, `MAT_TT`, `pillOf`, `SK_EL`, `CP`). Dữ liệu: `content/catalog/*.json`, `PILL`, `SK`, `RELIC_K`.

## 3. Việc còn lại

**Phần cảnh địa điểm (yêu cầu gốc):**
1. Giao diện riêng khi bấm từng công trình **thành trấn**, theo ảnh mẫu 5 và 6. Hiện vẫn theo cách cũ, trừ truyền tống trận.
2. Cảnh mới cho nơi **thế lực** (`type: 'ma'`). Hiện vẫn là màn cũ, nhưng đã có truyền tống trận.
3. Đặc tính tông môn `tt` (Tu Luyện Thất tốt hơn) và `tt0` (miễn phí truyền tống cho phái trận) mới chỉ có lời mô tả trong `TM_DT` (core2/95).
4. Danh sách NPC ở khoảng trống phía trên. Người dùng nói **làm sau**, đừng tự làm.
5. Nền ma đạo: nửa trên còn sáng, mây và thác nhạt. Đã hỏi, người dùng chưa yêu cầu đổi.

**Phần bản đồ:**
1. **Chưa gom bản đồ vẽ liền cũ vào backup**, dù đây là yêu cầu của người dùng. Trước đây tôi đánh dấu xong là sai. `ban-do-lon.webp` vẫn được dùng cho thế giới không có hình rời, nên phải xem chỗ dùng trước khi dời.
2. Nơi dưới nước chưa có hình riêng.
3. Chưa soát từng hình trong 317 hình rời ở cỡ gốc.
4. Bản lưu cũ (`giuSo`) chưa được kiểm tra và không nhận đủ luật mới.

**Kiểm tra:**
- Đạt ở bản mới nhất: bài giao diện `canh_noi`, `giao_dien_moi`, `bam_congmon`, `content`, `dai_mong`, `dat_dai`, `muusinh`, `tlfx`, `truy_na`. Bài `vodao` lỗi ở lượt đó vì còn tìm loại thành cũ, sửa xong chạy riêng thì đạt.
- Đạt **trước** khi đổi chữ dọc và bỏ bóng, chưa chạy lại: bài giao diện `quet_viec`, `hop_dia_diem`, `loi_ke_su_kien`, `may_tinh`, `bam_ngoai`, `do_chu`, `vao_game`; bài luật `content`, `truyen_tong`, `tong_mon_ct`.
- **Chưa chạy lại toàn bộ** bài luật và bài giao diện. Một số bài bản đồ đã bị nới lỏng, cần viết lại (danh sách ở mục 4 của `canh-dia-diem.md`).
- Bài kiểm tra đặt thẳng `G.run.at` thì phải đặt cả `G.run.region`. Tên vùng ở đầu màn địa điểm lấy từ `r.region`, thiếu bước này sẽ hiện tên vùng cũ và dễ tưởng nhầm là game dùng sai bộ hình.

## 4. Quy tắc người dùng đã đặt

- Trả lời tiếng Việt, ngắn, ít thuật ngữ. Kiểm tra đạt thì đẩy lên `main`. **Không đẩy khi có bài lỗi**, và đừng nối lệnh đẩy sau bài kiểm tra mà không dừng khi lỗi.
- **Chỉ dùng bot khi người dùng yêu cầu** (bài `smoke` cũng gọi bot).
- Người dùng chỉ hỏi hoặc báo thông tin thì **không tự vẽ**. Cách vẽ mới thì thử ít ảnh, cho xem rồi mới vẽ hàng loạt.
- Card tới **80°C** thì báo ngay. Khi vẽ phải canh nhiệt độ suốt buổi, kể cả các đợt vẽ lại. Công cụ Monitor dừng sau 30 phút, nên dùng lệnh chạy nền tự kết thúc theo dòng `XONG-HET` hoặc `DUNG-` (lọc `^` đầu dòng; lọc chữ "hong" sẽ khớp nhầm "danphong").
- Cứ 3 lần vẽ thì dọn bộ nhớ ComfyUI (`quan-ve-lo.py` tự làm). ComfyUI sập thì nhờ người dùng bật lại, không tự mở thêm bản khác.
- Soát ảnh ở cỡ lớn, không chấm qua ảnh thu nhỏ. Ảnh đưa vào dự án là `.webp`.
- Màu và nét công trình, nền cảnh: xem "Yêu cầu của người dùng" trong `canh-dia-diem.md`.
- Ảnh mẫu chỉ để tham khảo bố cục và chức năng. Không chép hình, tên hay phong cách của trò chơi trong ảnh.

## 5. Tệp chỉ có trên máy người dùng

- `work/` không lưu git. Trong `work/canh-dd/` có bản png, ảnh nền xanh và các hình đã loại (`cu`, `cu3`, `loai1`, `loai2`). Bản webp cỡ lớn của 123 ảnh đang dùng đã có ở `src/assets-goc/canh-dd/goc/`. Máy khác muốn vẽ lại thì làm theo mục 2 của `canh-dia-diem.md`.
- **Cẩn thận khi xuất:** `canh-dd.py xuat` xuất mọi `ct-*.png` và `nen-*.png` nằm ngay trong `work/canh-dd/`, nên đừng để ảnh thử ở đó.
- `src/assets-goc/luc-giac/` (274 MB) chưa lưu git và chưa đổi sang webp. `src/assets-goc/dia-diem/` (557 MB) không lưu git. Muốn xoá hoặc đổi phải hỏi người dùng, vì không có bản khác trên git.

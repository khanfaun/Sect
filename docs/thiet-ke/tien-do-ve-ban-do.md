# Tiến độ vẽ địa điểm vào bản đồ

Cập nhật: 2026-11-28, 20h50. **Đã vẽ xong toàn bản đồ:** 386/386 nơi (30 quận, 0–29) nằm trong ô ảnh và trong `O_ANH.ve`.

Cách vẽ, quy trình và bẫy: xem skill `.claude/skills/ve-dia-diem-ban-do` và `docs/thiet-ke/ve-dia-diem-ban-do.md`.

## Còn lại

- **Động thiên 466 (quận 27):** đã dời trong `DD_BOCUC`, từ ô 1468 sang ô 520 (chỗ trống gần nhất cùng quận, vùng tranh không chồng nơi khác). Đường đi đã nối lại tới 2 nơi gần nhất, rồi vẽ. Lưu ý: chạy lại `node tools/dd-luu.js` sẽ mất bản sửa tay này.
- **Tên nơi:** nơi đã vẽ vào ảnh được tính là đã thấy (hiện tên) khi bất kỳ ô nào trong vùng tranh, hoặc một vòng quanh cụm ô, lọt tầm nhìn. Ô đã mở từ trước cũng tính (`thayVe` ở core2/33). Trước đây chỉ tính ô gốc, nên thấy nhà trong ảnh mà không có tên. Bài luật: `ten_noi_da_ve`.
- **Hơi yếu nhưng chấp nhận được:**
  - Tông môn 214 (quận 17) và 318 (quận 19): thưa.
  - Yêu sào 436 (quận 29): ra một sân có tường bao.
  - Thành 236 (quận 13): sát mép nước.
  - Di tích 177 (quận 10): thưa.

## Rà soát toàn bộ (người dùng yêu cầu 2026-11-28)

Tiêu chí logic người dùng đặt ra:
- Công trình không được bám lơ lửng trên vách đá dựng đứng.
- Công trình không được chỉ vẽ một nửa (bị tiền cảnh che hoặc bị cắt).

Ngoài ra loại các nơi: trống, chỉ ra cây hoặc cổng, nằm trên mặt nước, vẽ sai loại.

- **Cách vẽ mới (mặc định từ quận 21):**
  - Không cho tiền cảnh che: công trình luôn vẽ trọn.
  - Nơi dốc hoặc vách (`do_doc` > 0,3) thì phác thêm nền đá kè phẳng (`nen_ke`).
  - Đầm nằm trên vách thì đổi thành am cư.
  - Lời tả thêm ý "vẽ trọn, đứng trên đất bằng hoặc nền kè".
  - Bật lại cách cũ bằng `CHE=1`. Nơi vẽ bằng cách mới có cờ `ra/moi-<k>`.
- **Đợt 1:** vẽ lại 101 nơi, gồm:
  - Mọi nơi vẽ bằng cách cũ ở quận 5–20 có `do_doc` > 0,3 (`tools/tim-vach.py`), trừ tông môn.
  - Các nơi hỏng ghi lại trong lúc soát từng quận.
- **Đợt 2:** vẽ lại 18 nơi còn hỏng sau khi soát lại cả 30 quận bằng `tools/soat-luoi.py` (lưới ảnh kết quả có ghi số khung, loại, id).
- **Đã sửa:** `O_ANH.ve` trước đây bỏ sót các loại đầm, động, yêu sào, ma, thiên (đã vẽ mà game vẫn chồng ảnh rời lên). Giờ danh sách lấy từ các cờ `ra/done-<k>` (`da_ve` trong quan-ve.py).

## Kinh nghiệm

- Tông môn, thành trên đất bằng hoặc đất trống ở 90% hay bị xoá trắng: hạ xuống 70–80% (`DN=0.7`).
- Nơi nhỏ chỉ ra cây, cổng hoặc trống: vẽ lại với hạt giống khác ở 60–75%.
- Công cụ:
  - `tools/chay-lo.sh` chạy nhiều quận, dừng theo hạn giờ `HAN`.
  - `tools/xoa.py` xoá vùng về nền.
  - `tools/soat-luoi.py` tạo lưới ảnh soát.
  - `tools/tim-vach.py` đo độ dốc nơi đã vẽ.
  - `tools/bocuc-q5.sh` cập nhật bài kiểm tra.
- Vẽ lại hàng loạt: đặt `XUAT=0` để không xuất ô ảnh sau mỗi nơi, cuối đợt chạy `xuat_ve(q)` cho từng quận.
- Nơi có vùng vẽ trống (lọt trong vùng nơi khác) được bỏ qua và ghi vào `work/quan-<q>/bo-qua.txt`.

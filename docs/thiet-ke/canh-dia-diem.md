# Cảnh bên trong địa điểm + tông môn + truyền tống trận (bàn giao 2026-11-30)

Đọc hết trước khi làm tiếp. Phần MÃ đã xong và đã lên main; phần ẢNH đang làm dở (đã duyệt hướng, chưa vẽ hàng loạt).

## 1. Đã xong, đã lên main

**Cảnh bên trong địa điểm:**
- Gồm nền tranh 16:9 và công trình đứng trên các bệ cố định. Mã ở `src/react/canh/CanhNoi.jsx`, gắn vào `canh/DiaDiem.jsx`, áp cho thành, trấn và tông môn.
- Chỗ đặt công trình là `CN_SLOT`, khớp với `SLOT` trong `tools/canh-dd.py`.
  - Tông môn đặt theo bảng `TONG_CHO`.
  - Thành trấn: truyền tống trận được ưu tiên có chỗ; việc không có công trình riêng hiện thành hàng nút nhỏ `.cn-le`.
- Dải trên cùng `.cn-npc` để trống, chờ làm danh sách NPC có mặt.
- Tên công trình trong tông môn viết dọc.
- Điện thoại: cảnh giữ tỉ lệ 16:9 theo chiều cao, vuốt ngang để xem.
- Ảnh lấy ở `src/assets/ui/cn-nen-<bộ>-<bố cục>.webp` và `cn-<bộ>-<khoá>.webp`. Chưa có ảnh thì dùng ảnh cũ thay tạm (hiện vẫn đang như vậy).

**Truyền tống trận:**
- Có ở thành, tông môn, thế lực (`ma`); trấn không có.
- Luật ở `core2/94-truyen-tong.js` (`ttPhi`, `ttGio`, `ttDi`), nút ở `ui/42`, hộp ở `hop-thoai/TruyenTong.jsx`.
- Bản đồ nhỏ dùng ảnh `map-nho.webp`.
- Phí linh thạch hạ phẩm tính theo khoảng cách. Người ngoài dùng trận của tông môn trả ×1,5, đồng môn trả ×0,5.
- Thời gian bằng 2 giờ cộng 4% thời gian đi bộ.

**Tông môn:**
- Luật ở `core2/95-tong-mon-cong-trinh.js`, nút ở `ui/43`, hộp từng công trình ở `hop-thoai/CongTrinhTong.jsx`.
- Chức vị theo `TM_CV`, lên chức theo tổng cống hiến từng kiếm (`r.tmon.tich`) và cảnh giới.
- Bổng lộc hằng tháng, dồn tối đa 12 tháng.
- Công trình (`TM_CT`):
  - Sơn Môn, Nghị Sự Điện (tôn chỉ, môn quy, đặc tính `TM_DT` có tác dụng thật), Nhiệm Vụ Đường, Tàng Kinh Các (5 tầng theo chức vị);
  - Tụ Bảo Lâu, Đan Phòng, Luyện Khí Đường, Liệu Thương Viện, Tu Luyện Thất, Diễn Võ Trường;
  - Linh Điền và Linh Thú Phong (chính đạo), Huyết Trì và Luyện Hồn Điện (ma đạo), Truyền Tống Trận.
- Người ngoài chỉ thấy Sơn Môn, Nghị Sự Điện và Truyền Tống Trận.

**Bài kiểm tra:**
- Luật: `truyen_tong`, `tong_mon_ct`.
- Giao diện: `canh_noi`.

## 2. Đang làm dở: ảnh cảnh và công trình

**Yêu cầu của người dùng (bắt buộc giữ):**
- Tông vàng be làm chủ đạo, đúng bảng màu bản đồ. Không trắng, không xám trắng.
- Vẽ 2D phẳng bằng nét mực như bản đồ, không 3D bóng bẩy, không sương cọ mềm.
- Nhà phải nguyên vẹn, gọn gàng, chạm trổ tinh xảo; không cũ kỹ, rách nát.
- Mọi hình nhìn chính diện. Công trình không có đế, bệ đã nằm sẵn trong nền.
- Mỗi công trình một dáng riêng, nhìn là biết công dụng.
- Công trình của tu sĩ, tông môn, thế lực phải phi vật lý như phim hoạt hình 3D tiên hiệp: phần lơ lửng, đảo bay, vòng phù văn, thác chảy ngược… Chất huyền ảo vẽ bằng nét, không dùng ánh sáng 3D.
- Công trình của phàm nhân thì bình thường.
- Nền tông môn: KHÔNG đặt trên nền gạch đất. Công trình đứng trên đỉnh đảo đá lơ lửng hoặc ngọn núi cột cao, có biển mây và mây nét cuộn, nhiều đỉnh núi xa.

**Cách làm đã duyệt:**
1. **Bản phác:** `python tools/phac-ct.py [khoá…]` ra `work/canh-dd/phac/<khoá>.png` và bảng xem `soat.jpg`.
   - Đây là hình khối tôi tự dựng bằng mã, trên nền xanh.
   - Đã có phác cho: inn, tea, tuu, board, shop, doilt, truyen, nghisu, tangkinh, danphong, luyenhon.
   - **Còn phải phác:** taphoa, laibuon, tram, camdo, vay, quanphu, ghost, amhoi, loidai, thuongcac, sonmon, nhiemvu, tubao, luyenkhi, lieuthuong, tinhthat, dienvo, linhdien, linhthu, huyettri.
2. **Vẽ lại từ phác:** `python tools/canh-dd.py ct <bộ> <khoá…>`.
   - Có phác thì dùng phác làm ảnh 1, lời tả giữ nguyên bố cục.
   - Lời tả từng công trình nằm ở `CT`; câu chung nằm ở `NET_CT`, `HUYEN` (chỉ cho các khoá trong `TU`), `MAU_CT`.
   - Sau khi vẽ: `tach_xanh` → `nan_mau` → `be_hoa` (nắn trắng, xám về vàng be).
   - **Lời tả trong `CT` phải khớp bản phác.** Lời tả trái với phác thì Qwen theo lời tả; ví dụ cũ: ghi "thềm ngọc trắng" thì đảo bay bị mất.
3. **Nền:** `python tools/canh-dd.py nen <bộ> <tran|thanh|tong>`, vẽ theo phác `phac()` cùng 3 mẫu cắt từ bản đồ (`mau/canh-mau-*.png`).
   - Nền tông môn có phác riêng (đảo lơ lửng, biển mây), **chưa vẽ thử**.
   - Lưu ý: ComfyUI từng sập (Fatal Python error: Aborted, ở attn) khi vẽ nền `chinh tong` ở khổ 1536. Hãy thử `RES=1280 SO_MAU=2`.
4. **Xuất vào game:** `python tools/canh-dd.py xuat` ra `src/assets/ui/cn-*.webp`; sau đó `npm run build`, chạy `canh_noi`, rồi đẩy lên main.
5. **Vẽ hàng loạt:** `work/canh-dd/lo2.sh` (vẽ công trình trước, 2 nền tông môn sau cùng, cuối cùng xuất).

**Kết quả đã có** (lưu ở `src/assets-goc/canh-dd/`; `work/` không lưu git):
- `thu/nen-*.jpg`: 10 nền thành, trấn của 5 khu vực, đúng màu bản đồ, đã duyệt.
  - Giữ nguyên, trừ khi người dùng đòi sửa.
  - Chép lại vào `work/canh-dd/nen-<bộ>-<bố cục>.png` rồi mới chạy `xuat`.
- `thu/ct-*.png` và `soat-ct-ban3.jpg`: bản thử 3, người dùng tạm duyệt ("sẽ chỉnh sửa sau").
  - Còn sót: khói lò đan và khối linh thạch hơi trắng, vòng cờ hồn của Luyện Hồn Điện còn thưa, thác chưa chảy ngược.
- `phac/*.png`: các bản phác đã có.

**Máy vẽ:**
- ComfyUI Desktop chạy ở cổng 8000.
- `tools/quan-ve-lo.py` cứ 3 lần vẽ thì dọn bộ nhớ một lần (người dùng yêu cầu). Bộ đếm lưu ở `work/.dem-ve`.
- `chay()` tự chờ ComfyUI tới 20 phút nếu ComfyUI tắt.
- ComfyUI sập thì nhờ người dùng bấm khởi động lại. Đừng tự mở thêm một bản ComfyUI.

## 3. Việc tiếp theo

1. Vẽ phác cho 20 công trình còn lại (danh sách ở mục 2), đúng các yêu cầu trên. Gửi bảng `soat.jpg` cho người dùng xem trước.
2. Vẽ thử nền tông môn `chinh` và `ma` theo phác đảo lơ lửng, cho người dùng xem.
3. Vẽ hàng loạt 5 bộ thành trấn và 2 bộ tông môn, soát từng hình (vẽ lại hình lệch), rồi `xuat`, build, chạy kiểm tra và đẩy lên main.
4. Sau đó: danh sách NPC có mặt ở dải trên cùng cảnh, và giao diện riêng cho từng công trình thành trấn (khung nhà, người đứng quầy), giống hộp công trình tông môn.

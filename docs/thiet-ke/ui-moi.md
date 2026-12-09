# Bốn bản giao diện mới (thử, 2026-12-09)

Thư mục `ui-moi/` — đứng riêng, **chưa nối vào game**, không dùng lại thiết kế cũ (chỉ dùng lại ảnh có sẵn ở bản C, D). Mở `ui-moi/index.html` để chọn bản.

| Bản | Kiểu | Điện thoại | Máy tính bảng (ngang) | Máy tính |
|---|---|---|---|---|
| A · Mặc Sơn | thuỷ mặc sáng, dấu son | thanh trạng thái + 5 thẻ dưới, chi tiết là tấm kéo | cột thẻ trái + cột thông tin phải | thanh trên + cột mục có phím tắt, mục mở thành cuộn giấy nổi |
| B · Huyền Ngọc | đêm ngọc bích, dày chữ | vòng tu vi quanh chân dung, nút Tu luyện nổi giữa, dải Biên niên | cột hồ sơ trái + thẻ ngang | ba cột: hồ sơ, nội dung, Biên niên |
| C · Bích Ngọc Lâu | ngọc viền vàng, ảnh thật | HUD bốn góc trên bản đồ giấy, cột nút ảnh phải, mục là trang toàn màn | hàng nút ảnh dưới, cửa sổ có thẻ dọc | thanh nút ảnh có số phím, cửa sổ có thẻ dọc |
| D · Tứ Quý | kính mờ, bản đồ theo mùa (ngày/đêm) | đảo trạng thái + đế nổi, tấm kéo hai nấc | danh sách – chi tiết | ô tiện ích quanh bản đồ + ngăn kéo phải |

## Cách chạy
- `ban-x.html` tự chọn bố cục MỘT LẦN theo thiết bị (cảm ứng + cỡ màn); `?d=mobile|tablet|desktop` để ép, khi đó vẽ trong khung máy giả.
- Mỗi bố cục vẽ ở cỡ chuẩn (đt 390 rộng, bảng 1180×820, máy 1600×900) rồi phóng cả khối như game. Điện thoại khớp bề ngang, chiều cao nới theo máy. Cầm sai chiều thì nhắc xoay.
- Tệp: `chung/khung.js` (chọn máy, phóng, chồng hộp, phím, mọi việc mua/đeo/bế quan/đánh), `chung/du-lieu.js` (dữ liệu mẫu + bảng ảnh), `chung/ban-do.js`, `chung/bieu-tuong.js` (biểu tượng SVG vẽ tay), `chung/noi-dung-anh.js` (nội dung có ảnh, dùng cho C và D). Mỗi bản: `x/x.js` (vẽ) + `x/x.css`.
- Kiểm tra: `node ui-moi/kiem-tra.js [a b c d] [--shot thư_mục]` — 4 bản × 3 máy: bấm thật qua mọi màn, không lỗi chạy, hộp mở thì con trỏ bàn phím ở trong và lớp dưới bị khoá, Esc đóng, nút cảm ứng ≥ 40px thật, chữ không tràn, ảnh không vỡ, cỡ chữ 130% không vỡ.

## Quy tắc đã theo (tra từ bộ quy chuẩn giao diện game, tài liệu trợ năng Xbox, bộ thiết kế Unity UI Toolkit)
- Bố cục bám góc / hàng / cột, không đặt toạ độ cứng; một cách phóng cho cả giao diện; vùng an toàn (tai thỏ).
- Màn là một chồng: chỉ hộp trên cùng nhận thao tác, lớp dưới `inert`, đóng hộp thì con trỏ trở về chỗ cũ.
- Nút chạm ≥ 44px (đt), chữ máy tính ≥ 15px ở 1600 rộng (≈18px ở 1080p); đt chữ 12px như game điện thoại.
- Không dùng màu làm tín hiệu duy nhất: phẩm đồ có chữ / chấm, an nguy có chữ + biểu tượng, vạch có số.
- Có tuỳ chọn cỡ chữ (85–130%), tắt chuyển động (và theo cài đặt hệ thống), rung khi chạm.
- Việc không làm lại được (bán, bỏ chạy, đi nơi rất nguy) phải xác nhận; nút bị khoá ghi rõ lý do.
- Biểu tượng SVG, không dùng emoji; số căn cột (`tabular-nums`).
- Google Hình ảnh chặn máy tự động (bắt xác minh), nên không lấy được ảnh mẫu từ đó.

## Việc tiếp theo (chờ người dùng chọn bản)
Chọn một bản (hoặc ghép ý), rồi chuyển sang React trong `src/react/` thay giao diện cũ, nối với luật chơi thật (`G.run`, `ACT` của game).

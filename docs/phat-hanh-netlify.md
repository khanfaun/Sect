# Đưa game lên web (Netlify)

Bản xem thử vẫn là `phu-sinh.html` (một tệp, `npm run build`).
Bản web là thư mục `dist-web/` (`npm run build:web`): ảnh để tệp rời, chỉ tải khi cần, trình duyệt giữ lại cho lần sau.
Lần đầu vào game tải khoảng 7–8MB thay vì 35MB. Cài đặt cho Netlify nằm ở `netlify.toml`.

## Làm một lần trên Netlify
1. Vào app.netlify.com, đăng nhập bằng GitHub.
2. Bấm **Add new site** → **Import an existing project** → **GitHub**.
3. Chọn kho `khanfaun/sect`, nhánh `main`.
4. Các ô lệnh đóng gói để nguyên (Netlify tự đọc netlify.toml: lệnh `npm run build:web`, thư mục `dist-web`).
5. Bấm **Deploy**. Chờ vài phút là có đường dẫn trang game.

Từ đó mỗi lần đẩy lên `main`, Netlify tự đóng gói và cập nhật trang.

## Kiểm bản web trên máy
`npm run build:web`, mở máy chủ tĩnh trong `dist-web` (vd `python3 -m http.server 8765`),
rồi `PS_TEST_URL=http://127.0.0.1:8765/index.html node tools/test-ui.js <bài>`.

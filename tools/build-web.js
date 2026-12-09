// Ráp BẢN WEB cho Netlify: thư mục dist-web/ (ảnh để tệp rời, chỉ tải khi cần, trình duyệt giữ lại cho lần sau).
// Dùng: npm run build:web   (Netlify tự chạy lệnh này, xem netlify.toml). Bản xem thử một tệp vẫn là npm run build.
const fs = require('fs'), path = require('path'), crypto = require('crypto'), { execSync } = require('child_process');
const root = path.join(__dirname, '..'), out = path.join(root, 'dist-web');
require('./content-build').buildContent();
execSync('npx vite build --logLevel warn', { cwd: root, stdio: 'inherit', env: { ...process.env, PS_WEB: '1' } });
const hash = s => crypto.createHash('sha1').update(s).digest('hex').slice(0, 10);
// mã game (vài MB) và kiểu chữ đang nằm thẳng trong trang: tách ra tệp riêng có mã băm để trình duyệt giữ lại
let h = fs.readFileSync(path.join(out, 'index.html'), 'utf8');
h = h.replace(/<script>\n?([\s\S]*?)<\/script>/, (m, js) => { const f = 'h/game-' + hash(js) + '.js'; fs.writeFileSync(path.join(out, f), js); return `<script src="${f}"></script>`; });
h = h.replace(/<style>\n?([\s\S]*?)<\/style>/, (m, css) => { const f = 'h/kieu-' + hash(css) + '.css'; fs.writeFileSync(path.join(out, f), css); return `<link rel="stylesheet" href="${f}">`; });
fs.writeFileSync(path.join(out, 'index.html'), h.replace(/^[ \t]+$/gm, ''));
// ảnh không đi qua Vite: chép nguyên thư mục
function chep(a, b) { a = path.join(root, a); b = path.join(out, b); fs.mkdirSync(b, { recursive: true }); let n = 0;
  for (const f of fs.readdirSync(a)) { const p = path.join(a, f); if (fs.statSync(p).isFile() && /\.webp$/.test(f)) { fs.copyFileSync(p, path.join(b, f)); n++; } } return n; }
console.log('anh-nv/', chep('src/assets/nv', 'anh-nv'), 'ảnh');
console.log('bản đồ:', chep('src/assets/ban-do', 'assets/ban-do') + chep('src/assets-goc/ban-do', 'assets-goc/ban-do'), 'ảnh');
// bốn bản giao diện thử (ui-moi/): chép nguyên để xem trên mạng ở /ui-moi/
(function chepUi(a, b) { fs.mkdirSync(b, { recursive: true });
  for (const f of fs.readdirSync(a)) { const p = path.join(a, f);
    if (fs.statSync(p).isDirectory()) chepUi(p, path.join(b, f)); else if (/\.(html|js|css|webp)$/.test(f) && f !== 'kiem-tra.js') fs.copyFileSync(p, path.join(b, f)); } })(path.join(root, 'ui-moi'), path.join(out, 'ui-moi'));
console.log('ui-moi/ đã chép');
const kb = f => Math.round(fs.statSync(f).size / 1024);
let tong = 0; const di = d => { for (const f of fs.readdirSync(d)) { const p = path.join(d, f); fs.statSync(p).isDirectory() ? di(p) : tong += fs.statSync(p).size; } }; di(out);
console.log('dist-web/index.html', kb(path.join(out, 'index.html')) + ' KB; cả thư mục', Math.round(tong / 1048576) + ' MB');

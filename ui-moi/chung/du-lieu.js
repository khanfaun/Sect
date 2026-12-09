// Dữ liệu mẫu dùng chung cho hai bản giao diện thử. Không nối với luật chơi thật.
window.DL = {
  nv: {
    ten: 'Lâm Thanh Vân', tuoi: 23, tho: 120, canhGioi: 'Luyện Khí', tang: 7, tangMax: 9,
    tuVi: 640, tuViMax: 1000, kh: 182, khMax: 240, ll: 96, llMax: 150,
    tamCanh: 'Bình ổn', thuong: 'Vết thương nhẹ',
    linhThach: 1280, vang: 5, bac: 32,
    linhCan: 'Mộc – Thủy song linh căn',
    chiSo: [
      ['Căn cốt', 42, 'Ảnh hưởng khí huyết và sức bền.'],
      ['Ngộ tính', 68, 'Học công pháp, đột phá nhanh hơn.'],
      ['Thần thức', 35, 'Nhìn thấu ẩn nấp, điều khiển pháp bảo.'],
      ['Thân pháp', 51, 'Ra đòn trước, né đòn.'],
      ['Phúc duyên', 27, 'Gặp kỳ ngộ, nhặt được đồ tốt.'],
      ['Đạo tâm', 44, 'Chống tâm ma khi đột phá.'],
    ],
    chien: [['Công', 86], ['Thủ', 54], ['Tốc', 61], ['Chí mạng', '8%']],
  },
  ngay: { nam: 3, thang: 4, mua: 'Xuân', buoi: 'Sáng', noi: 'Thanh Khê Trấn', khu: 'Trung Châu' },
  // ô trang bị: khoá → [tên ô, vật đang đeo]
  trangBi: {
    vu: ['Vũ khí', 'kiem1'], giap: ['Áo', 'ao1'], dau: ['Mũ', null], tay: ['Hộ thủ', null],
    giay: ['Giày', 'giay1'], nhan: ['Nhẫn', null], boi: ['Ngọc bội', 'boi1'], tui: ['Túi trữ vật', 'tui1'],
  },
  // phẩm: 0 thường, 1 tốt, 2 hiếm, 3 quý, 4 thần
  vat: {
    kiem1: { ten: 'Thanh Phong Kiếm', loai: 'trang', o: 'vu', pham: 2, hinh: 'kiem', mo: 'Kiếm gỗ đào tẩm linh dịch, nhẹ mà bén.', fx: [['Công', '+18'], ['Tốc', '+4']] },
    kiem2: { ten: 'Huyền Thiết Đao', loai: 'trang', o: 'vu', pham: 1, hinh: 'kiem', mo: 'Đao rèn bằng huyền thiết, nặng tay.', fx: [['Công', '+24'], ['Tốc', '−3']] },
    ao1: { ten: 'Vân Văn Đạo Bào', loai: 'trang', o: 'giap', pham: 1, hinh: 'ao', mo: 'Đạo bào thêu vân mây, giữ ấm linh lực.', fx: [['Thủ', '+12'], ['Linh lực', '+10']] },
    giay1: { ten: 'Đạp Vân Hài', loai: 'trang', o: 'giay', pham: 2, hinh: 'giay', mo: 'Đi đường núi nhẹ như bước trên mây.', fx: [['Tốc', '+9']] },
    boi1: { ten: 'Ngọc Bội Hộ Tâm', loai: 'trang', o: 'boi', pham: 3, hinh: 'ngoc', mo: 'Giữ tâm bình khi bị mê hoặc.', fx: [['Đạo tâm', '+6']] },
    tui1: { ten: 'Túi Càn Khôn nhỏ', loai: 'trang', o: 'tui', pham: 1, hinh: 'tui', mo: 'Mở thêm 6 ô chứa đồ.', fx: [['Ô chứa', '+6']] },
    mu1: { ten: 'Trúc Lạp', loai: 'trang', o: 'dau', pham: 0, hinh: 'mu', mo: 'Nón tre che mưa nắng.', fx: [['Thủ', '+2']] },
    dan1: { ten: 'Hồi Xuân Đan', loai: 'dan', pham: 1, hinh: 'dan', sl: 6, mo: 'Hồi 60 khí huyết.', dung: 'Dùng' },
    dan2: { ten: 'Tụ Khí Đan', loai: 'dan', pham: 2, hinh: 'dan', sl: 3, mo: 'Tăng 80 tu vi, uống nhiều sinh đan độc.', dung: 'Dùng' },
    dan3: { ten: 'Trúc Cơ Đan', loai: 'dan', pham: 3, hinh: 'dan', sl: 1, mo: 'Tăng ba phần mười cơ hội đột phá Trúc Cơ.', dung: 'Giữ lại' },
    lieu1: { ten: 'Linh Thảo trăm năm', loai: 'lieu', pham: 1, hinh: 'thao', sl: 12, mo: 'Nguyên liệu luyện đan phổ biến.' },
    lieu2: { ten: 'Xích Viêm Thạch', loai: 'lieu', pham: 2, hinh: 'da', sl: 4, mo: 'Đá chứa hỏa khí, dùng rèn binh khí.' },
    lieu3: { ten: 'Lông Hạc Tuyết', loai: 'lieu', pham: 0, hinh: 'long', sl: 9, mo: 'Nhặt được ở Bắc Nhạc.' },
    sach1: { ten: 'Thanh Mộc Quyết', loai: 'sach', pham: 2, hinh: 'sach', mo: 'Công pháp hệ Mộc, tầng 3 trên 9.', dung: 'Đọc' },
    thu1: { ten: 'Thư của sư huynh', loai: 'nv', pham: 0, hinh: 'thu', mo: 'Mang tới Vân Hà Tông trước mùa thu.' },
  },
  tui: ['kiem2', 'mu1', 'dan1', 'dan2', 'dan3', 'lieu1', 'lieu2', 'lieu3', 'sach1', 'thu1'],
  tuiMax: 16,
  locTui: [['tat', 'Tất cả'], ['trang', 'Trang bị'], ['dan', 'Đan dược'], ['lieu', 'Nguyên liệu'], ['sach', 'Công pháp'], ['nv', 'Nhiệm vụ']],
  phamTen: ['Thường', 'Tốt', 'Hiếm', 'Quý', 'Thần'],
  // địa điểm trên bản đồ (toạ độ 0–1000 × 0–620)
  noi: [
    { id: 'thanhkhe', ten: 'Thanh Khê Trấn', loai: 'tran', x: 430, y: 330, nguy: 0, mo: 'Trấn nhỏ bên suối, chợ phiên mỗi tháng.' },
    { id: 'vanha', ten: 'Vân Hà Tông', loai: 'tong', x: 260, y: 170, nguy: 1, mo: 'Tông môn chính đạo, tuyển đệ tử mỗi ba năm.' },
    { id: 'lacthanh', ten: 'Lạc Dương Thành', loai: 'thanh', x: 640, y: 250, nguy: 0, mo: 'Thành lớn nhất Trung Châu.' },
    { id: 'hacphong', ten: 'Hắc Phong Lĩnh', loai: 'hoang', x: 760, y: 430, nguy: 2, mo: 'Núi có yêu thú, hay có người mất tích.' },
    { id: 'baclam', ten: 'Bách Lâm', loai: 'rung', x: 200, y: 430, nguy: 1, mo: 'Rừng cổ thụ, nhiều linh thảo.' },
    { id: 'huyetcoc', ten: 'Huyết Sát Cốc', loai: 'ma', x: 880, y: 150, nguy: 3, mo: 'Sào huyệt ma tu.' },
  ],
  nguyTen: ['An toàn', 'Hơi nguy', 'Nguy hiểm', 'Rất nguy'],
  diDuong: [[430, 330], [520, 300], [640, 250]],
  nhiemVu: [
    { ten: 'Đưa thư tới Vân Hà Tông', con: 'Còn 4 tháng', loai: 'chinh' },
    { ten: 'Diệt 3 sói xám ở Bách Lâm', con: '1 / 3', loai: 'phu' },
  ],
  // công trình trong trấn
  congTrinh: [
    { id: 'tiem', ten: 'Tiệm tạp hoá', hinh: 'shop', mo: 'Mua bán đồ thường ngày.', mo2: 'Mở cửa' },
    { id: 'tra', ten: 'Trà lâu', hinh: 'tra', mo: 'Nghe chuyện, tìm người, nhận việc vặt.', mo2: 'Mở cửa' },
    { id: 'y', ten: 'Y quán', hinh: 'dan', mo: 'Chữa thương, mua đan dược thường.', mo2: 'Mở cửa' },
    { id: 'bang', ten: 'Bảng treo thưởng', hinh: 'co', mo: 'Việc treo thưởng của dân trấn.', mo2: '3 việc mới' },
    { id: 'tro', ten: 'Nhà trọ', hinh: 'nha', mo: 'Nghỉ ngơi, hồi phục.', mo2: 'Mở cửa' },
    { id: 'ren', ten: 'Lò rèn', hinh: 'bua', mo: 'Sửa và rèn binh khí.', mo2: 'Đóng cửa tới chiều', dong: 1 },
  ],
  hang: [
    { id: 'dan1', gia: 40 }, { id: 'lieu1', gia: 15 }, { id: 'mu1', gia: 25 }, { id: 'dan2', gia: 160 },
  ],
  nguoiO: ['Chưởng quỹ Trần', 'Tiểu nhị', 'Lão đạo áo xám'],
  // trận đánh mẫu
  dich: { ten: 'Sói Xám Đầu Đàn', cap: 'Yêu thú cấp 2', kh: 210, khMax: 210, hinh: 'soi' },
  chieu: [
    { id: 'c1', ten: 'Thanh Phong Trảm', ll: 0, cd: 0, sat: [18, 26], mo: 'Chém thường.' },
    { id: 'c2', ten: 'Mộc Linh Thứ', ll: 20, cd: 0, sat: [34, 46], mo: 'Gai gỗ xuyên giáp.' },
    { id: 'c3', ten: 'Thủy Kính Hộ Thể', ll: 25, cd: 3, thu: 1, mo: 'Giảm một nửa sát thương 2 lượt.' },
    { id: 'c4', ten: 'Uống Hồi Xuân Đan', ll: 0, cd: 0, hoi: 60, mo: 'Hồi 60 khí huyết (còn 6 viên).' },
  ],
  // sự kiện mẫu
  suKien: {
    tieuDe: 'Bên đường gặp người bị thương',
    ke: 'Chiều tà, trên đường núi bạn thấy một thiếu nữ áo xanh ngồi tựa gốc thông, vai đẫm máu. Bên cạnh là xác một con báo đen bị chém đôi. Cô ngẩng lên, tay vẫn nắm chặt chuôi kiếm.',
    chon: [
      { t: 'Đưa Hồi Xuân Đan cho cô ấy', ghi: 'Mất 1 Hồi Xuân Đan', kq: 'Cô gật đầu cảm tạ, để lại một miếng ngọc bài có khắc chữ "Vân". Thiện cảm với Vân Hà Tông tăng.' },
      { t: 'Hỏi chuyện rồi đi tiếp', ghi: '', kq: 'Cô kể bị ma tu Huyết Sát Cốc phục kích. Bạn ghi nhớ tin này.' },
      { t: 'Lục soát xác báo', ghi: 'Cần Thần thức 40 (bạn có 35)', khoa: 1 },
    ],
  },
};
// Ảnh lấy từ game (bản C, D dùng): vật phẩm, công trình, chiêu, chân dung, kẻ địch, nền
DL.anh = {
  vat: { kiem1: 'it-kiem', kiem2: 'it-kiem', ao1: 'it-ao-lam', giay1: 'it-giay', boi1: 'it-ngoc-boi', tui1: 'it-dai', mu1: 'it-mu', dan1: 'it-dan-do', dan2: 'it-dan-lam', dan3: 'it-dan-vang', lieu1: 'it-linh-chi', lieu2: 'it-linh-thach', lieu3: 'it-long-vu', sach1: 'it-bi-kip', thu1: 'it-truc-thu' },
  ct: { tiem: 'cn-tc-taphoa', tra: 'cn-tc-tea', y: 'cn-tc-shop', bang: 'cn-tc-board', tro: 'cn-tc-inn', ren: 'cn-tc-thuongcac' },
  chieu: { c1: 'sk-sword', c2: 'sk-heal', c3: 'sk-shield', c4: 'it-dan-do' },
  mat: 'cd-nam', dich: 'foe-lang', tuLuyen: 'it-be-quan', nenTl: 'nen-tu-luyen', nenTran: 'nen-tran-rung', nenTran2: 'nen-tutran',
  linhThach: 'it-linh-thach', tien: 'it-dong-tien',
};
DL.img = (k, cls = '', alt = '') => `<img class="${cls}" src="anh/${k}.webp" alt="${alt}" draggable="false" decoding="async">`;

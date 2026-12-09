// BẢN C · BÍCH NGỌC LÂU — khung ngọc viền vàng, ảnh thật của game, bản đồ giấy cổ luôn nằm dưới cùng.
// Mọi thiết bị: bản đồ phủ kín màn, giao diện bám bốn góc như game điện thoại.
// Điện thoại: cột nút ảnh bên phải; mục mở thành TRANG toàn màn có băng tên + nút Lùi.
// Máy tính bảng / máy tính: hàng nút ảnh dưới đáy (máy tính có số phím); mục mở thành CỬA SỔ lớn có thẻ dọc bên trái.
window.UIV = (() => {
  const D = DL, A = DL.anh, img = DL.img, nut = (...a) => ND.nut(...a), vach = (...a) => ND.vach(...a);
  const esc = s => H.esc(s), so = n => H.so(n);
  const MUC = [['nhanvat', 'Nhân vật', 'it-ao-lam', '1'], ['tui', 'Túi đồ', 'it-ruong', '2'], ['tuluyen', 'Tu luyện', 'it-be-quan', '3'], ['noi', 'Trấn', 'cn-tc-inn', '4'], ['nvu', 'Nhiệm vụ', 'it-lenh-bai', '5'], ['caidat', 'Cài đặt', 'it-bua', '6']];
  const tenMuc = k => (MUC.find(m => m[0] === k) || [, 'Bản đồ'])[1];

  function hudTren(st, dev) {
    const n = st.nv;
    return `<header class="c-tren">
      <button class="c-mat" data-act="tab" data-a="nhanvat" data-k="c-mat" aria-label="Mở nhân vật">${img(A.mat, '', '')}<em>${n.tang}</em></button>
      <div class="c-ten"><p><b>${n.ten}</b><span>${n.canhGioi} tầng ${n.tang}</span></p>${vach('Khí huyết', n.kh, n.khMax, 'kh')}${vach('Linh lực', n.ll, n.llMax, 'll')}${dev !== 'mobile' ? vach('Tu vi', n.tuVi, n.tuViMax, 'tv') : ''}<p class="c-ngay">${IC('gio')}${H.ngayChu()} · <b>${esc(st.ngay.noi)}</b></p></div>
      <div class="c-tien"><span title="Linh thạch">${img(A.linhThach, '', '')}<b>${so(n.linhThach)}</b></span><span title="Tiền phàm">${img(A.tien, '', '')}<b>${n.vang}v ${n.bac}b</b></span></div>
    </header>`;
  }
  function nutMuc(st, dev) {
    const ds = dev === 'mobile' ? MUC.filter(m => m[0] !== 'nvu') : MUC;
    return `<nav class="c-muc" aria-label="Mục chính">${ds.map(([k, t, a, p]) => `<button data-act="${k === 'nvu' ? 'mo' : 'tab'}" data-a="${k}" data-k="dh-${k}" ${st.tab === k ? 'aria-current="page"' : ''}><span class="c-muc-a">${img(a, '', '')}</span><span class="c-muc-t">${t}</span>${dev === 'desktop' ? `<kbd>${p}</kbd>` : ''}</button>`).join('')}</nav>`;
  }
  const dauNoi = (n, dang) => `<circle class="dn-o" r="15"/><g transform="translate(-9 -9) scale(.75)" class="dn-ic">${IC({ tran: 'thanh', thanh: 'thanh', tong: 'tong', rung: 'rung', ma: 'ma', hoang: 'nui' }[n.loai]).replace(/<svg[^>]*>|<\/svg>/g, '')}</g>${dang ? '<circle class="dn-dang" r="22"/>' : ''}<g class="dn-bang"><rect x="-62" y="20" width="124" height="24" rx="5"/><text y="36">${n.ten}</text></g>`;

  function manMap(st, dev) {
    const n = st.chonNoi && H.noi(st.chonNoi);
    const di = st.di ? `<div class="c-di" role="status">${IC('dongho')}<span>Đang tới <b>${st.di.toi.ten}</b> · <span class="di-con">Còn 6 ngày</span></span>${nut('dung', 'Dừng lại', { cls: 'nguy nho' })}</div>` : '';
    const nv = dev !== 'mobile' ? `<section class="c-nvu" aria-label="Nhiệm vụ"><h3>Nhiệm vụ</h3>${ND.nhiemVu()}</section>` : '';
    const vao = !st.di && !(n && dev !== 'mobile') ? `<div class="c-vao">${nut('vao', 'Vào ' + esc(st.ngay.noi), { cls: 'vang', ic: 'thanh' })}</div>` : '';
    const tn = n && dev !== 'mobile' ? `<div class="c-tn" role="region" aria-labelledby="x-tn-t">${ND.theNoi(n, st)}</div>` : '';
    const thu = `<div class="c-thu">${dev === 'mobile' ? nut('mo', '', { a: 'nvu', anh: 'it-lenh-bai', cls: 'tron', nhan: 'Nhiệm vụ', k: 'c-nvu' }) : ''}${nut('tranMo', dev === 'mobile' ? '' : 'Thử trận', { ic: 'kiem', cls: dev === 'mobile' ? 'tron' : 'chinh nho', nhan: dev === 'mobile' ? 'Thử trận đánh' : '' })}${nut('skMo', dev === 'mobile' ? '' : 'Thử sự kiện', { ic: 'tin', cls: dev === 'mobile' ? 'tron' : 'chinh nho', nhan: dev === 'mobile' ? 'Thử sự kiện' : '' })}</div>`;
    return `<div class="bd-khung">${veBanDo(st, { dau: dauNoi, anh: 'ban-do' })}</div>${di}${tn}${vao}${nv}${thu}`;
  }
  const NOI = { nhanvat: (st, dev) => ND.nhanVat(st, dev), tui: (st, dev) => ND.tui(st, dev, { chia: dev !== 'mobile' }), tuluyen: (st, dev) => ND.tuLuyen(st, dev), noi: (st, dev) => ND.noi(st, dev), caidat: st => ND.caiDat(st) };

  function trang(st, dev) {
    return `<section class="c-trang c-tr-${st.tab}" aria-labelledby="c-tde"><header class="c-bang"><button class="c-lui" data-act="tab" data-a="map" data-k="c-lui" aria-label="Về bản đồ">${IC('lui')}</button><h2 id="c-tde">${st.tab === 'noi' ? esc(st.ngay.noi) : tenMuc(st.tab)}</h2><span class="c-bang-tien">${img(A.tien, '', '')}${st.nv.vang}v ${st.nv.bac}b</span></header>
      <div class="c-trang-nd">${NOI[st.tab](st, dev)}</div></section>`;
  }
  function cuaSo(st, dev) {
    const ds = MUC.filter(m => m[0] !== 'nvu');
    return `<div class="c-cua-nen"><section class="c-cua c-tr-${st.tab}" role="region" aria-labelledby="c-tde">
      <header class="c-bang"><h2 id="c-tde">${st.tab === 'noi' ? esc(st.ngay.noi) : tenMuc(st.tab)}</h2><button class="c-x" data-act="tab" data-a="map" data-k="c-x" aria-label="Đóng, về bản đồ" title="Đóng (Esc)">${IC('x')}</button></header>
      <div class="c-cua-than"><nav class="c-the" aria-label="Các mục">${ds.map(([k, t, a]) => `<button data-act="tab" data-a="${k}" data-k="the-${k}" ${st.tab === k ? 'aria-current="page"' : ''}>${img(a, '', '')}<span>${t}</span></button>`).join('')}</nav>
      <div class="c-cua-nd">${NOI[st.tab](st, dev)}</div></div></section></div>`;
  }
  function ve(st, dev) {
    if (st.tab === 'tran' && st.tran) return `<div class="c c-${dev}"><div class="c-tran-nen">${img(A.nenTran, 'c-nen-a', '')}</div><main class="c-tran">${ND.tran(st, dev)}</main></div>`;
    const moTrang = st.tab !== 'map' && NOI[st.tab];
    return `<div class="c c-${dev}"><main class="c-map">${manMap(st, dev)}</main>${hudTren(st, dev)}${nutMuc(st, dev)}${moTrang ? (dev === 'mobile' ? trang(st, dev) : cuaSo(st, dev)) : ''}</div>`;
  }
  function lop(m, st, dev) {
    let h = ND.hopNoiDung(m, st);
    if (m.k === 'nvu') h = { t: 'Nhiệm vụ', nd: ND.nhiemVu() + `<div class="x-hang">${nut('dong', 'Đóng', { cls: 'phu', dau: 1 })}</div>` };
    if (!h) return '';
    const tam = dev === 'mobile' && ['vat', 'noi', 'ct', 'nvu'].includes(m.k);
    return `<div class="nen" data-act="nen"><div class="c-hop${tam ? ' tam' : ''}${h.nho ? ' nho' : ''}" role="dialog" aria-modal="true" aria-labelledby="${h.nhanId || 'c-hop-t'}">
      ${h.t ? `<header class="c-bang">${h.anh ? img(h.anh, 'c-hop-anh', '') : ''}<h3 id="c-hop-t">${h.t}</h3></header>` : ''}
      ${h.khongX ? '' : `<button class="c-x" data-act="dong" data-k="x-${m.k}" aria-label="Đóng" title="Đóng (Esc)">${IC('x')}</button>`}
      <div class="c-hop-nd">${h.nd}</div></div></div>`;
  }
  addEventListener('keydown', e => { const st = window.KHUNG && KHUNG.st; if (!st || !st.tran || st.stack.length || st.dev !== 'desktop') return; const i = 'qwer'.indexOf(e.key.toLowerCase()); if (i >= 0) ACT.chieu(D.chieu[i].id); });
  return { ten: 'Bản C · Bích Ngọc Lâu', ve, lop, phim: { 1: 'nhanvat', 2: 'tui', 3: 'tuluyen', 4: 'noi', 5: 'nvu', 6: 'caidat', m: 'map' } };
})();

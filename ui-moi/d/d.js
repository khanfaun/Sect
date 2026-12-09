// BẢN D · TỨ QUÝ — kính mờ nổi trên bản đồ vẽ theo mùa (ngày / đêm). Gọn, hiện đại, bản đồ luôn thấy được.
// Điện thoại: đảo trạng thái nổi trên đầu + thanh đế nổi dưới; mọi mục mở trong TẤM KÉO hai nấc (nửa màn / gần kín) để vẫn thấy bản đồ.
// Máy tính bảng: cột danh sách mục bên trái (mỗi dòng có tóm tắt), nội dung hiện trong thẻ kính lớn bên phải — kiểu "danh sách – chi tiết".
// Máy tính: các ô tiện ích quanh bản đồ (nhân vật, nhiệm vụ, ngày giờ) + đế có phím tắt; mục mở thành NGĂN KÉO trượt từ phải.
window.UIV = (() => {
  const D = DL, A = DL.anh, img = DL.img, nut = (...a) => ND.nut(...a), vach = (...a) => ND.vach(...a);
  const esc = s => H.esc(s), so = n => H.so(n), pt = (a, b) => H.pt(a, b);
  const MUC = [['map', 'Bản đồ', 'map', '1'], ['nhanvat', 'Nhân vật', 'nguoi', '2'], ['tui', 'Túi đồ', 'tui', '3'], ['tuluyen', 'Tu luyện', 'sen', '4'], ['noi', 'Trấn', 'thanh', '5'], ['caidat', 'Cài đặt', 'cai', '6']];
  const ten = k => (MUC.find(m => m[0] === k) || [])[1];
  const tom = (k, st) => ({ map: esc(st.ngay.noi) + ' · ' + st.ngay.khu, nhanvat: `${st.nv.canhGioi} tầng ${st.nv.tang} · ${st.nv.tuoi} tuổi`, tui: `${st.tui.length}/${D.tuiMax} ô · ${H.tienChu()}`, tuluyen: `Tu vi ${pt(st.nv.tuVi, st.nv.tuViMax)}%` + (st.nv.tuVi >= st.nv.tuViMax ? ' · đủ đột phá' : ''), noi: `${D.congTrinh.length} công trình · ${D.nguoiO.length} người`, caidat: `Chữ ${st.cfg.co}% · chuyển động ${st.cfg.dong ? 'bật' : 'tắt'}` })[k];
  const NOI = { nhanvat: (st, dev) => ND.nhanVat(st, dev), tui: (st, dev) => ND.tui(st, dev, { chia: dev !== 'mobile' }), tuluyen: (st, dev) => ND.tuLuyen(st, dev), noi: (st, dev) => ND.noi(st, dev), caidat: st => ND.caiDat(st) };
  const mua = st => st.dDem ? 'autumn-night' : 'spring-day';
  const dauNoi = (n, dang) => `<circle class="dn-o" r="11"/><circle class="dn-c" r="4"/>${dang ? '<circle class="dn-dang" r="11"/>' : ''}<text class="dn-t" x="17" y="5">${n.ten}</text>`;

  function dao(st, dev) { // đảo trạng thái
    const n = st.nv;
    return `<header class="d-dao kinh">
      <button class="d-mat" data-act="tab" data-a="nhanvat" data-k="d-mat" aria-label="Mở nhân vật">${img(A.mat, '', '')}</button>
      <div class="d-dao-g"><p><b>${n.ten}</b><span>${n.canhGioi} ${n.tang}</span></p><div class="d-vong">${vach('KH', n.kh, n.khMax, 'kh')}${vach('LL', n.ll, n.llMax, 'll')}${dev !== 'mobile' ? vach('TV', n.tuVi, n.tuViMax, 'tv') : ''}</div></div>
      <div class="d-tien"><span>${img(A.linhThach, '', '')}${so(n.linhThach)}</span><span>${img(A.tien, '', '')}${n.vang}v ${n.bac}b</span></div>
    </header>`;
  }
  const ngay = st => `<button class="d-ngay kinh" data-act="dDem" data-k="d-ngay" aria-label="Đổi cảnh ngày đêm, hiện ${st.dDem ? 'đêm' : 'ngày'}">${IC(st.dDem ? 'sao' : 'gio')}<span>${H.ngayChu()}</span></button>`;
  function de(st, dev) { // thanh đế
    const ds = dev === 'mobile' ? MUC.filter(m => m[0] !== 'caidat') : MUC;
    return `<nav class="d-de kinh" aria-label="Mục chính">${ds.map(([k, t, ic, p]) => `<button data-act="tab" data-a="${k}" data-k="dh-${k}" ${st.tab === k ? 'aria-current="page"' : ''}>${IC(ic)}<span>${t}</span>${dev === 'desktop' ? `<kbd>${p}</kbd>` : ''}</button>`).join('')}${dev === 'mobile' ? `<button data-act="tab" data-a="caidat" data-k="dh-caidat" ${st.tab === 'caidat' ? 'aria-current="page"' : ''} aria-label="Cài đặt">${IC('cai')}<span>Cài đặt</span></button>` : ''}</nav>`;
  }
  function banDo(st, dev) {
    const n = st.chonNoi && H.noi(st.chonNoi);
    const di = st.di ? `<div class="d-di kinh" role="status">${IC('dongho')}<span>Tới <b>${st.di.toi.ten}</b> · <span class="di-con">Còn 6 ngày</span></span>${nut('dung', 'Dừng', { cls: 'nguy nho' })}</div>` : '';
    const tn = n && dev !== 'mobile' ? `<div class="d-tn kinh" role="region" aria-labelledby="x-tn-t">${ND.theNoi(n, st)}</div>` : '';
    const vao = !st.di && !n && st.tab === 'map' ? `<div class="d-vao">${nut('vao', 'Vào ' + esc(st.ngay.noi), { cls: 'chinh', ic: 'thanh' })}</div>` : '';
    return `<div class="bd-khung">${veBanDo(st, { dau: dauNoi, anh: mua(st) })}</div>${di}${tn}${vao}`;
  }
  const thu = () => `<div class="d-thu">${nut('tranMo', 'Thử trận', { ic: 'kiem', cls: 'kinh-n nho' })}${nut('skMo', 'Thử sự kiện', { ic: 'tin', cls: 'kinh-n nho' })}</div>`;

  function tam(st, dev) { // tấm kéo (đt)
    if (st.tab === 'map' || !NOI[st.tab]) return '';
    const cao = st.dCao ? 'day' : 'nua';
    return `<section class="d-tam ${cao}" aria-labelledby="d-tam-t"><button class="d-tay" data-act="dCao" data-k="d-tay" aria-label="${cao === 'nua' ? 'Mở rộng tấm' : 'Thu nhỏ tấm'}" aria-expanded="${cao === 'day'}"><i></i></button>
      <header class="d-tam-dau"><h2 id="d-tam-t">${st.tab === 'noi' ? esc(st.ngay.noi) : ten(st.tab)}</h2><button class="d-x" data-act="tab" data-a="map" data-k="d-x" aria-label="Đóng">${IC('x')}</button></header>
      <div class="d-tam-nd">${NOI[st.tab](st, dev)}</div></section>`;
  }
  function danhSach(st) { // cột trái (bảng)
    return `<nav class="d-ds kinh" aria-label="Mục chính">${dao(st, 'tablet').replace('d-dao kinh', 'd-dao')}${MUC.map(([k, t, ic]) => `<button data-act="tab" data-a="${k}" data-k="dh-${k}" ${st.tab === k ? 'aria-current="page"' : ''}><span class="d-ds-ic">${IC(ic)}</span><span class="d-ds-c"><b>${t}</b><small>${tom(k, st)}</small></span>${IC('toi')}</button>`).join('')}
      <div class="d-ds-nvu"><h3>Nhiệm vụ</h3>${ND.nhiemVu()}</div>${thu()}</nav>`;
  }
  function ve(st, dev) {
    if (st.tab === 'tran' && st.tran) return `<div class="d d-${dev} d-trn"><div class="d-tran-nen">${img(A.nenTran, '', '')}</div><main class="d-tran kinh">${ND.tran(st, dev)}</main></div>`;
    const map = `<main class="d-map">${banDo(st, dev)}</main>`;
    if (dev === 'mobile') return `<div class="d d-mobile${st.dDem ? ' dem' : ''}${st.tab !== 'map' ? ' co-tam' : ''}">${map}${dao(st, dev)}${ngay(st)}${st.tab === 'map' ? thu() : ''}${tam(st, dev)}${de(st, dev)}</div>`;
    if (dev === 'tablet') return `<div class="d d-tablet${st.dDem ? ' dem' : ''}">${map}${danhSach(st)}${ngay(st)}${NOI[st.tab] ? `<section class="d-chi kinh" aria-labelledby="d-chi-t"><header class="d-tam-dau"><h2 id="d-chi-t">${st.tab === 'noi' ? esc(st.ngay.noi) : ten(st.tab)}</h2><button class="d-x" data-act="tab" data-a="map" data-k="d-x" aria-label="Đóng">${IC('x')}</button></header><div class="d-tam-nd">${NOI[st.tab](st, dev)}</div></section>` : ''}</div>`;
    return `<div class="d d-desktop${st.dDem ? ' dem' : ''}">${map}${dao(st, dev)}${ngay(st)}<section class="d-wnv kinh" aria-label="Nhiệm vụ"><h3>Nhiệm vụ</h3>${ND.nhiemVu()}${thu()}</section>${de(st, dev)}
      ${NOI[st.tab] ? `<div class="d-ngan-nen" data-act="tab" data-a="map"></div><section class="d-ngan kinh d-n-${st.tab}" aria-labelledby="d-chi-t"><header class="d-tam-dau"><h2 id="d-chi-t">${st.tab === 'noi' ? esc(st.ngay.noi) : ten(st.tab)}</h2><button class="d-x" data-act="tab" data-a="map" data-k="d-x" aria-label="Đóng" title="Đóng (Esc)">${IC('x')}</button></header><div class="d-tam-nd">${NOI[st.tab](st, dev)}</div></section>` : ''}</div>`;
  }
  function lop(m, st, dev) {
    const h = ND.hopNoiDung(m, st); if (!h) return '';
    const tamK = dev === 'mobile' && ['vat', 'noi', 'ct'].includes(m.k);
    return `<div class="nen" data-act="nen"><div class="d-hop kinh${tamK ? ' tam' : ''}${h.nho ? ' nho' : ''}" role="dialog" aria-modal="true" aria-labelledby="${h.nhanId || 'd-hop-t'}">
      ${h.khongX ? '' : `<button class="d-x" data-act="dong" data-k="x-${m.k}" aria-label="Đóng" title="Đóng (Esc)">${IC('x')}</button>`}
      ${h.t ? `<header class="d-hop-dau">${h.anh ? img(h.anh, 'd-hop-anh', '') : ''}<h3 id="d-hop-t">${h.t}</h3></header>` : ''}${h.nd}</div></div>`;
  }
  // việc riêng của bản D: đổi ngày/đêm, nâng hạ tấm kéo
  const act = { dDem() { KHUNG.st.dDem = !KHUNG.st.dDem; KHUNG.ve(); }, dCao() { KHUNG.st.dCao = !KHUNG.st.dCao; KHUNG.ve(); } };
  addEventListener('keydown', e => { const st = window.KHUNG && KHUNG.st; if (!st || !st.tran || st.stack.length || st.dev !== 'desktop') return; const i = 'qwer'.indexOf(e.key.toLowerCase()); if (i >= 0) ACT.chieu(D.chieu[i].id); });
  return { ten: 'Bản D · Tứ Quý', ve, lop, act };
})();

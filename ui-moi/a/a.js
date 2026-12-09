// BẢN A · MẶC SƠN — giấy lụa sáng, mực đen, dấu son. Bố cục thoáng, chữ có chân.
// Điện thoại: thanh trạng thái trên + 5 thẻ dưới, chi tiết mở bằng tấm kéo từ đáy.
// Máy tính bảng: cột thẻ bên trái, nội dung giữa, cột thông tin bên phải.
// Máy tính: thanh trên + cột chỉ mục có phím tắt; mỗi mục mở thành một "cuộn giấy" nổi giữa bản đồ.
window.UIV = (() => {
  const esc = s => H.esc(s), so = n => H.so(n), pt = (a, b) => H.pt(a, b), D = DL;
  const TAB = [['map', 'Bản đồ', 'map', 'M'], ['nhanvat', 'Nhân vật', 'nguoi', 'C'], ['tui', 'Túi đồ', 'tui', 'I'], ['tuluyen', 'Tu luyện', 'sen', 'B'], ['noi', 'Nơi đang ở', 'thanh', '5'], ['caidat', 'Cài đặt', 'cai', '6']];
  const tenTab = t => (TAB.find(x => x[0] === t) || [, 'Trận đấu'])[1];

  // ---------- mảnh nhỏ
  const nut = (act, chu, o = {}) => `<button class="nut ${o.cls || ''}" data-act="${act}" ${o.a != null ? `data-a="${esc(o.a)}"` : ''} data-k="${o.k || act + (o.a || '')}" ${o.tat ? 'disabled' : ''} ${o.dau ? 'data-dau' : ''}>${o.ic ? IC(o.ic) : ''}<span>${chu}</span></button>`;
  const thanh = (ten, a, b, loai) => `<div class="th th-${loai}" role="meter" aria-label="${ten}" aria-valuenow="${a}" aria-valuemin="0" aria-valuemax="${b}"><div class="th-n"><span>${ten}</span><b>${so(a)} / ${so(b)}</b></div><div class="th-r"><i style="width:${pt(a, b)}%"></i></div></div>`;
  const dauSon = (chu, cls = '') => `<span class="son ${cls}" aria-hidden="true">${chu}</span>`;
  const tieuDe = (t, phu) => `<header class="td"><h2>${t}</h2>${phu ? `<p>${phu}</p>` : ''}</header>`;
  const oVat = (id, o = {}) => {
    const v = D.vat[id], sl = H.st.sl[id];
    return `<button class="ov p${v.pham}${o.chon ? ' chon' : ''}" data-act="vat" data-a="${id}" data-k="v-${id}" aria-label="${v.ten}, phẩm ${D.phamTen[v.pham]}${sl > 1 ? ', ' + sl + ' cái' : ''}">${IC(v.hinh)}${sl > 1 ? `<em>${sl}</em>` : ''}<span class="ov-t">${v.ten}</span></button>`;
  };
  const phamChu = p => `<span class="pham p${p}">${D.phamTen[p]}</span>`;

  // ---------- trạng thái
  function trangThai(st, dev) {
    const n = st.nv;
    if (dev === 'mobile') return `<header class="tt">
      <button class="tt-mat" data-act="tab" data-a="nhanvat" data-k="tt-mat" aria-label="Mở nhân vật">${dauSon('Vân')}</button>
      <div class="tt-giua"><div class="tt-ten"><b>${n.ten}</b><span>${n.canhGioi} · tầng ${n.tang}</span></div>
        ${thanh('Khí huyết', n.kh, n.khMax, 'kh')}${thanh('Linh lực', n.ll, n.llMax, 'll')}</div>
      <div class="tt-tien"><span>${IC('thach')}${so(n.linhThach)}</span><span>${IC('tien')}${n.vang}v ${n.bac}b</span></div>
    </header><div class="tt-ngay">${IC('gio')}${H.ngayChu()} · ${esc(st.ngay.noi)}</div>`;
    return `<header class="tt">
      <button class="tt-mat" data-act="tab" data-a="nhanvat" data-k="tt-mat" aria-label="Mở nhân vật">${dauSon('Vân')}</button>
      <div class="tt-ten"><b>${n.ten}</b><span>${n.canhGioi} tầng ${n.tang} · ${n.tuoi} tuổi</span></div>
      <div class="tt-thanh">${thanh('Khí huyết', n.kh, n.khMax, 'kh')}${thanh('Linh lực', n.ll, n.llMax, 'll')}${thanh('Tu vi', n.tuVi, n.tuViMax, 'tv')}</div>
      <div class="tt-ngay">${IC('gio')}<span>${H.ngayChu()}<br><b>${esc(st.ngay.noi)}</b>, ${st.ngay.khu}</span></div>
      <div class="tt-tien"><span title="Linh thạch">${IC('thach')}${so(n.linhThach)}</span><span title="Tiền phàm">${IC('tien')}${H.tienChu()}</span></div>
    </header>`;
  }

  // ---------- điều hướng
  function dieuHuong(st, dev) {
    if (dev === 'mobile') {
      const t5 = [['map', 'Bản đồ', 'map'], ['nhanvat', 'Nhân vật', 'nguoi'], ['tui', 'Túi', 'tui'], ['tuluyen', 'Tu luyện', 'sen'], ['them', 'Thêm', 'menu']];
      return `<nav class="dh" aria-label="Mục chính">${t5.map(([k, t, ic]) => {
        const on = k === 'them' ? ['noi', 'caidat'].includes(st.tab) : st.tab === k;
        return `<button data-act="${k === 'them' ? 'mo' : 'tab'}" data-a="${k}" data-k="dh-${k}" ${on ? 'aria-current="page"' : ''}>${IC(ic)}<span>${t}</span></button>`;
      }).join('')}</nav>`;
    }
    return `<nav class="dh" aria-label="Mục chính">${TAB.map(([k, t, ic, p]) => `<button data-act="tab" data-a="${k}" data-k="dh-${k}" ${st.tab === k ? 'aria-current="page"' : ''}>${IC(ic)}<span>${t}</span>${dev === 'desktop' ? `<kbd>${p}</kbd>` : ''}</button>`).join('')}
      <div class="dh-thu"><p>Bản thử</p>${nut('tranMo', 'Thử trận đánh', { ic: 'kiem', cls: 'nho' })}${nut('skMo', 'Thử sự kiện', { ic: 'cuon', cls: 'nho' })}</div></nav>`;
  }

  // ---------- màn
  const dauNoi = (n, dang, chon) => `<rect class="dn-o" x="-11" y="-11" width="22" height="22" rx="3"/><g transform="translate(-8 -8) scale(.666)" class="dn-ic">${IC(n.loai === 'tran' || n.loai === 'thanh' ? 'thanh' : n.loai === 'tong' ? 'tong' : n.loai === 'rung' ? 'rung' : n.loai === 'ma' ? 'ma' : 'nui').replace(/<svg[^>]*>|<\/svg>/g, '')}</g>${dang ? '<circle class="dn-dang" r="17"/>' : ''}<text class="dn-t" y="30">${n.ten}</text>`;
  function manMap(st, dev) {
    const n = st.chonNoi && H.noi(st.chonNoi);
    const dangO = st.ngay.noiId || 'thanhkhe';
    const theNoi = n && dev !== 'mobile' ? `<aside class="the-noi" aria-label="${n.ten}">${theNoiNoiDung(n, dangO)}</aside>` : '';
    const di = st.di ? `<div class="di-bang" role="status">${IC('dongho')}<span>Đang tới <b>${st.di.toi.ten}</b> · <span class="di-con">Còn 6 ngày</span></span>${nut('dung', 'Dừng lại', { cls: 'nho do' })}</div>` : '';
    const vao = !st.di && !n ? `<div class="bd-vao">${nut('vao', 'Vào ' + esc(st.ngay.noi), { ic: 'thanh', cls: 'chinh' })}</div>` : '';
    const nvu = dev !== 'tablet' ? `<section class="nvu" aria-label="Nhiệm vụ">${D.nhiemVu.map(v => `<p class="nv-${v.loai}">${IC(v.loai === 'chinh' ? 'cuon' : 'co')}<span>${v.ten}<em>${v.con}</em></span></p>`).join('')}</section>` : '';
    return `<section class="man man-map"><div class="bd-khung">${veBanDo(st, { dau: dauNoi, cat: 1 })}</div>${nvu}${theNoi}${di}${vao}</section>`;
  }
  function theNoiNoiDung(n, dangO) {
    const o = n.id === dangO;
    return `<div class="tn-dau"><div><h3>${n.ten}</h3><p class="ng ng${n.nguy}">${IC(n.nguy >= 2 ? 'set' : 'khien')}${D.nguyTen[n.nguy]}</p></div></div>
      <p class="tn-mo">${n.mo}</p>
      <dl class="tn-dl"><dt>Đường đi</dt><dd>${o ? 'Bạn đang ở đây' : '6 ngày đi bộ'}</dd><dt>Loại</dt><dd>${{ tran: 'Trấn', thanh: 'Thành', tong: 'Tông môn', hoang: 'Hoang dã', rung: 'Rừng', ma: 'Ma đạo' }[n.loai]}</dd></dl>
      <div class="hang-nut">${o ? nut('vao', 'Vào trong', { ic: 'thanh', cls: 'chinh', dau: 1 }) : nut('di', 'Đi tới', { a: n.id, ic: 'toi', cls: 'chinh', dau: 1 })}</div>`;
  }

  function manNhanVat(st, dev) {
    const n = st.nv;
    const o = Object.entries(st.tb).map(([k, [ten, id]]) => {
      const v = id && D.vat[id];
      return `<button class="otb${v ? ' p' + v.pham : ' trong'}" data-act="o" data-a="${k}" data-k="o-${k}" aria-label="${ten}: ${v ? v.ten : 'trống'}">${v ? IC(v.hinh) : IC('cong')}<span><small>${ten}</small>${v ? v.ten : 'Trống'}</span></button>`;
    }).join('');
    const chiSo = `<dl class="cs">${n.chiSo.map(([t, v, g]) => `<div><dt>${t}</dt><dd><b>${v}</b><i style="width:${v}%"></i></dd><p>${g}</p></div>`).join('')}</dl>`;
    const chien = `<ul class="chien">${n.chien.map(([t, v]) => `<li><span>${t}</span><b>${v}</b></li>`).join('')}</ul>`;
    const dau = `<div class="nv-dau">${dauSon('Vân', 'lon')}<div><h3>${n.ten}</h3><p>${n.canhGioi} tầng ${n.tang}/${n.tangMax} · ${n.tuoi}/${n.tho} tuổi</p><p>${n.linhCan}</p><p class="nv-tt"><span>${IC('tim')}${n.tamCanh}</span><span class="xau">${IC('giot')}${n.thuong}</span></p></div></div>`;
    if (dev === 'mobile') return `<section class="man cuon-doc">${tieuDe('Nhân vật')}${dau}${chien}<h4>Trang bị</h4><div class="luoi-tb">${o}</div><h4>Căn cơ</h4>${chiSo}</section>`;
    return `<section class="man hai-cot">${tieuDe('Nhân vật', 'Bấm vào ô trang bị để xem hoặc tháo.')}<div class="cot">${dau}${chien}<h4>Trang bị</h4><div class="luoi-tb">${o}</div></div><div class="cot"><h4>Căn cơ</h4>${chiSo}</div></section>`;
  }

  function chiTietVat(id, st, trongSheet) {
    if (!id) return `<div class="ct-vat trong"><p>${IC('tui')}Chọn một món để xem chi tiết.</p></div>`;
    const v = D.vat[id];
    const deo = H.dangDeo(id);
    let nutHang = '';
    if (v.loai === 'trang') nutHang = deo ? nut('thao', 'Tháo ra', { a: v.o, dau: 1 }) : nut('deo', 'Đeo', { a: id, cls: 'chinh', dau: 1 });
    else if (v.dung) nutHang = nut('dungVat', v.dung, { a: id, cls: 'chinh', dau: 1 });
    if (!deo && v.loai !== 'nv') nutHang += nut('ban', 'Bán', { a: id, cls: 'do' });
    const so2 = v.loai === 'trang' && !deo && st.tb[v.o][1] ? D.vat[st.tb[v.o][1]] : null;
    return `<div class="ct-vat${trongSheet ? ' sheet' : ''}">
      <div class="cv-dau"><span class="cv-hinh p${v.pham}">${IC(v.hinh)}</span><div><h3 id="vat-ten">${v.ten}</h3><p>${phamChu(v.pham)} · ${({ trang: 'Trang bị · ' + (v.o ? st.tb[v.o][0] : ''), dan: 'Đan dược', lieu: 'Nguyên liệu', sach: 'Công pháp', nv: 'Vật nhiệm vụ' })[v.loai]}${st.sl[id] > 1 ? ' · có ' + st.sl[id] : ''}</p></div></div>
      <p class="cv-mo">${v.mo}</p>
      ${v.fx ? `<ul class="cv-fx">${v.fx.map(([a, b]) => `<li><span>${a}</span><b class="${b[0] === '−' ? 'xau' : 'tot'}">${b}</b></li>`).join('')}</ul>` : ''}
      ${so2 ? `<p class="cv-so">Đang đeo: <b>${so2.ten}</b> (${so2.fx.map(f => f.join(' ')).join(', ')})</p>` : ''}
      ${deo ? `<p class="cv-so">${IC('dung')}Đang đeo</p>` : ''}
      <div class="hang-nut">${nutHang}</div></div>`;
  }
  function manTui(st, dev) {
    const ds = H.tuiLoc();
    const loc = `<div class="loc" role="tablist" aria-label="Lọc túi">${D.locTui.map(([k, t]) => `<button role="tab" aria-selected="${st.loc === k}" data-act="loc" data-a="${k}" data-k="loc-${k}">${t}</button>`).join('')}</div>`;
    const trong = Math.max(0, D.tuiMax - st.tui.length);
    const luoi = `<div class="luoi-vat">${ds.map(id => oVat(id, { chon: st.chonVat === id })).join('')}${st.loc === 'tat' ? '<span class="ov rong" aria-hidden="true"></span>'.repeat(trong) : ''}</div>
      ${!ds.length ? '<p class="rong-chu">Không có món nào thuộc loại này.</p>' : ''}`;
    const dem = `<p class="dem">${st.tui.length} / ${D.tuiMax} ô · ${H.tienChu()} · ${so(st.nv.linhThach)} linh thạch</p>`;
    if (dev === 'mobile') return `<section class="man cuon-doc">${tieuDe('Túi đồ')}${loc}${dem}${luoi}</section>`;
    return `<section class="man tui-chia">${tieuDe('Túi đồ', 'Bấm một món để xem, đeo, dùng hoặc bán.')}<div class="cot">${loc}${dem}${luoi}</div><div class="cot ct-cot">${chiTietVat(st.chonVat, st)}</div></section>`;
  }

  function manTuLuyen(st, dev) {
    const n = st.nv, du = n.tuVi >= n.tuViMax, bq = st.bq;
    return `<section class="man tl">
      ${tieuDe('Tu luyện', 'Bế quan để tích tu vi. Tu vi đầy thì có thể đột phá lên tầng sau.')}
      <div class="tl-vong" aria-hidden="true"><svg viewBox="0 0 200 200"><circle class="tl-nen" cx="100" cy="100" r="86"/><circle class="tl-day" cx="100" cy="100" r="86" style="stroke-dasharray:${pt(n.tuVi, n.tuViMax) * 5.4} 999"/></svg>
        <div class="tl-giua">${IC('sen')}<b>${pt(n.tuVi, n.tuViMax)}%</b><span>${n.canhGioi} tầng ${n.tang}</span></div></div>
      ${thanh('Tu vi', n.tuVi, n.tuViMax, 'tv')}
      <div class="tl-hop">
        <label for="bq-nam" class="tl-nhan">Bế quan <b class="bq-so">${bq.nam}</b> năm <small>(≈ +${bq.nam * 90} tu vi, tuổi ${n.tuoi} → ${n.tuoi + bq.nam})</small></label>
        <div class="tl-chinh">${nut('bqNam', '', { a: bq.nam - 1, ic: 'tru', cls: 'vuong', tat: bq.nam <= 1 || bq.chay, k: 'bq-tru' })}<input id="bq-nam" type="range" min="1" max="10" value="${bq.nam}" data-in="bq" data-k="bq-in" ${bq.chay ? 'disabled' : ''}>${nut('bqNam', '', { a: bq.nam + 1, ic: 'cong', cls: 'vuong', tat: bq.nam >= 10 || bq.chay, k: 'bq-cong' })}</div>
        ${bq.chay ? `<div class="bq-chay" role="progressbar" aria-label="Đang bế quan"><i style="width:${bq.tien * 100}%"></i></div><p class="tl-ghi">Đang bế quan…</p>` : nut('bqBatDau', 'Bắt đầu bế quan', { cls: 'chinh rong-het', ic: 'sen', tat: du })}
        ${du ? `<p class="tl-ghi">Tu vi đã đầy, bế quan thêm không tăng.</p>` : ''}
      </div>
      <div class="tl-hop">${nut('dotPha', du ? 'Đột phá tầng ' + (n.tang + 1) : 'Đột phá (chưa đủ tu vi)', { cls: du ? 'chinh son-nut rong-het' : 'rong-het', ic: 'set' })}
        <p class="tl-ghi">${du ? 'Tỉ lệ thành công ' + H.tyLe() + '%.' : 'Còn thiếu ' + so(n.tuViMax - n.tuVi) + ' tu vi.'}</p></div>
    </section>`;
  }

  function manNoi(st, dev) {
    const ten = st.ngay.noi;
    return `<section class="man noi">
      ${tieuDe(esc(ten), 'Trấn nhỏ · An toàn · Buổi ' + st.ngay.buoi.toLowerCase())}
      <div class="noi-luoi">${D.congTrinh.map(c => `<button class="ctr${c.dong ? ' dong' : ''}" data-act="ct" data-a="${c.id}" data-k="ct-${c.id}" ${c.dong ? 'aria-disabled="true"' : ''}><span class="ctr-ic">${IC(c.hinh)}</span><span class="ctr-c"><b>${c.ten}</b><small>${c.mo}</small><em class="${c.dong ? 'xau' : c.mo2 !== 'Mở cửa' ? 'moi' : ''}">${c.dong ? IC('khoa') : ''}${c.mo2}</em></span>${IC('toi', 'ctr-toi')}</button>`).join('')}</div>
      <h4>Người đang ở đây</h4><ul class="nguoi">${D.nguoiO.map(t => `<li>${dauSon(t[0], 'nho')}${t}</li>`).join('')}</ul>
      <div class="hang-nut">${nut('tab', 'Ra bản đồ', { a: 'map', ic: 'map' })}</div>
    </section>`;
  }

  function manTran(st, dev) {
    const T = st.tran; if (!T) return manMap(st, dev);
    const d = T.dich, n = st.nv;
    const ben = (ai, ten, phu, kh, khM, ic, cls) => `<div class="tr-ben ${cls}${T.danh === cls ? ' trung' : ''}"><span class="tr-hinh">${IC(ic)}</span><div><b>${ten}</b><small>${phu}</small>${thanh('Khí huyết', kh, khM, 'kh')}${ai === 'ta' ? thanh('Linh lực', n.ll, n.llMax, 'll') : ''}</div></div>`;
    const chieu = D.chieu.map(c => {
      const thieu = c.ll > n.ll, hoi = T.cd[c.id], het = c.hoi && st.sl.dan1 <= 0;
      return `<button class="chieu" data-act="chieu" data-a="${c.id}" data-k="ch-${c.id}" ${thieu || hoi || het || T.cho || T.xong ? 'disabled' : ''}><b>${c.ten}</b><small>${hoi ? 'Hồi ' + hoi + ' lượt' : thieu ? 'Thiếu linh lực' : het ? 'Hết đan' : c.mo}</small>${c.ll ? `<em>${IC('giot')}${c.ll}</em>` : ''}</button>`;
    }).join('');
    return `<section class="man tran">
      <header class="tr-dau"><h2>Trận đấu</h2><span>Lượt ${T.luot}${T.cho ? ' · đối thủ đang ra đòn' : ' · tới lượt bạn'}</span>${nut('chay', 'Bỏ chạy', { cls: 'nho', tat: T.xong })}</header>
      <div class="tr-san">${ben('dich', d.ten, d.cap, d.kh, d.khMax, d.hinh, 'dich')}<div class="tr-vs" aria-hidden="true">đối</div>${ben('ta', n.ten, n.canhGioi + ' tầng ' + n.tang, n.kh, n.khMax, 'nguoi', 'ta')}</div>
      <ol class="tr-log" aria-live="polite">${T.log.slice(0, dev === 'mobile' ? 3 : 7).map(l => `<li>${l}</li>`).join('')}</ol>
      <div class="tr-chieu">${chieu}</div>
    </section>`;
  }

  function manCaiDat(st) {
    const c = st.cfg;
    const truot = (k, t, min, max, buoc, donvi) => `<div class="cd-hang"><label for="cd-${k}">${t}</label><input id="cd-${k}" type="range" min="${min}" max="${max}" step="${buoc}" value="${c[k]}" data-in="${k}" data-k="cd-${k}"><output>${c[k]}${donvi}</output></div>`;
    const bat = (k, t, g) => `<div class="cd-hang"><span><b>${t}</b><small>${g}</small></span><button class="bat" role="switch" aria-checked="${!!c[k]}" data-act="cfg" data-a="${k}" data-k="cd-${k}"><i></i><span class="an">${t}</span></button></div>`;
    return `<section class="man cuon-doc cd">${tieuDe('Cài đặt', 'Lưu tự động trên máy này.')}
      <h4>Hiển thị</h4>${truot('co', 'Cỡ chữ', 85, 130, 5, '%')}${bat('dong', 'Chuyển động', 'Tắt nếu thấy chóng mặt; hoạt cảnh rút ngắn còn tức thì.')}
      <h4>Âm thanh</h4>${truot('nhac', 'Nhạc nền', 0, 100, 5, '%')}${truot('am', 'Tiếng động', 0, 100, 5, '%')}
      <h4>Điều khiển</h4>${bat('rung', 'Rung khi chạm', 'Chỉ trên điện thoại và máy tính bảng.')}
      <p class="cd-ghi">Máy tính: phím 1–6 chuyển mục, Esc đóng hộp, Tab đi giữa các nút.</p></section>`;
  }

  const MAN = { map: manMap, nhanvat: manNhanVat, tui: manTui, tuluyen: manTuLuyen, noi: manNoi, tran: manTran, caidat: manCaiDat };

  // ---------- cột phải (máy tính bảng)
  function cotPhai(st) {
    const n = st.chonNoi && H.noi(st.chonNoi);
    return `<aside class="cot-phai" aria-label="Thông tin">
      ${n ? `<section class="the-noi">${theNoiNoiDung(n, st.ngay.noiId || 'thanhkhe')}</section>` : ''}
      <section><h4>Nhiệm vụ</h4>${D.nhiemVu.map(v => `<p class="nv-${v.loai}">${IC(v.loai === 'chinh' ? 'cuon' : 'co')}<span>${v.ten}<em>${v.con}</em></span></p>`).join('')}</section>
      <section><h4>Tu vi</h4>${thanh('Tu vi', st.nv.tuVi, st.nv.tuViMax, 'tv')}</section>
      <section><h4>Thử</h4><div class="hang-nut doc">${nut('tranMo', 'Thử trận đánh', { ic: 'kiem' })}${nut('skMo', 'Thử sự kiện', { ic: 'cuon' })}</div></section>
    </aside>`;
  }

  // ---------- ghép khung theo thiết bị
  function ve(st, dev) {
    const man = (MAN[st.tab] || manMap)(st, dev);
    if (dev === 'mobile') return `<div class="kh-dt">${trangThai(st, dev)}<main class="noi-dung">${man}</main>${st.tab === 'tran' ? '' : dieuHuong(st, dev)}</div>`;
    if (dev === 'tablet') return `<div class="kh-bang">${dieuHuong(st, dev)}<div class="kb-giua">${trangThai(st, dev)}<main class="noi-dung">${man}</main></div>${st.tab === 'map' ? cotPhai(st) : ''}</div>`;
    // máy tính: bản đồ luôn ở nền; mục khác nổi thành cuộn giấy giữa màn
    const noi = st.tab !== 'map' && st.tab !== 'tran';
    return `<div class="kh-may">${trangThai(st, dev)}<div class="km-than">${dieuHuong(st, dev)}<main class="noi-dung">${st.tab === 'tran' ? manTran(st, dev) : manMap(st, dev)}
      ${noi ? `<div class="cuon-noi" role="region" aria-label="${tenTab(st.tab)}"><button class="dong-x" data-act="tab" data-a="map" data-k="cuon-x" aria-label="Đóng, về bản đồ" title="Đóng (Esc)">${IC('x')}</button>${man}</div>` : ''}</main></div></div>`;
  }

  // ---------- lớp nổi (hộp, tấm kéo)
  const hop = (m, noiDung, o = {}) => `<div class="nen" data-act="nen"><div class="hop ${o.cls || ''}" role="dialog" aria-modal="true" aria-labelledby="hop-t-${m.k}">${o.tat === 0 ? '' : `<button class="dong-x" data-act="dong" data-k="hop-x-${m.k}" aria-label="Đóng" title="Đóng (Esc)">${IC('x')}</button>`}${noiDung}</div></div>`;
  function lop(m, st, dev) {
    const sheet = dev === 'mobile' ? 'tam' : '';
    if (m.k === 'them') return hop(m, `<h3 id="hop-t-them">Thêm</h3><div class="ds-them">
      ${[['noi', 'Nơi đang ở: ' + esc(st.ngay.noi), 'thanh'], ['caidat', 'Cài đặt', 'cai']].map(([k, t, ic]) => `<button data-act="tab" data-a="${k}" data-k="them-${k}">${IC(ic)}<span>${t}</span>${IC('toi')}</button>`).join('')}
      <button data-act="tranMo" data-k="them-tran">${IC('kiem')}<span>Thử trận đánh</span>${IC('toi')}</button>
      <button data-act="skMo" data-k="them-sk">${IC('cuon')}<span>Thử sự kiện</span>${IC('toi')}</button></div>`, { cls: 'tam' });
    if (m.k === 'noi') { const n = H.noi(m.a); return hop(m, `<span id="hop-t-noi" class="an">${n.ten}</span>${theNoiNoiDung(n, st.ngay.noiId || 'thanhkhe')}`, { cls: 'tam' }); }
    if (m.k === 'vat') return hop(m, `<span id="hop-t-vat" class="an">${D.vat[m.a].ten}</span>${chiTietVat(m.a, st, 1)}`, { cls: sheet || 'vua' });
    if (m.k === 'ct') {
      const c = D.congTrinh.find(x => x.id === m.a);
      let ruot = `<p class="tn-mo">${c.mo}</p><p class="tn-mo">Chưởng quỹ ngẩng lên: "Khách quan cần gì?"</p>`;
      if (c.id === 'tiem' || c.id === 'y') ruot = `<p class="tn-mo">Bạn có ${H.tienChu()}.</p><ul class="hang-ban">${D.hang.map(h => { const v = D.vat[h.id]; return `<li><span class="cv-hinh nho p${v.pham}">${IC(v.hinh)}</span><span class="hb-t"><b>${v.ten}</b><small>${v.mo}</small></span><span class="gia">${IC('tien')}${h.gia} bạc</span>${nut('mua', 'Mua', { a: h.id, k: 'mua-' + h.id })}</li>`; }).join('')}</ul>`;
      if (c.id === 'tro') ruot = `<p class="tn-mo">Một đêm 5 bạc. Hồi đầy khí huyết và linh lực.</p><div class="hang-nut">${nut('nghi', 'Nghỉ một đêm', { cls: 'chinh', dau: 1 })}</div>`;
      if (c.id === 'tra') ruot += `<div class="hang-nut">${nut('skMo', 'Nghe chuyện bàn bên', { ic: 'tra', cls: 'chinh', dau: 1 })}</div>`;
      return hop(m, `<div class="ct-dau"><span class="ctr-ic">${IC(c.hinh)}</span><h3 id="hop-t-ct">${c.ten}</h3></div>${ruot}`, { cls: sheet || 'vua' });
    }
    if (m.k === 'xac') { const a = m.a; return hop(m, `<h3 id="hop-t-xac">${a.t}</h3><p class="tn-mo">${a.m}</p><div class="hang-nut">${nut('dong', 'Huỷ', { dau: 1, k: 'xac-huy' })}${nut(a.act, a.ok, { a: a.arg, cls: a.nguy ? 'chinh do' : 'chinh', k: 'xac-ok' })}</div>`, { cls: 'nho-hop', tat: 0 }); }
    if (m.k === 'dotpha') {
      const n = st.nv, du = n.tuVi >= n.tuViMax, dan = st.tui.includes('dan3');
      const dk = [[du, 'Tu vi đầy', so(n.tuVi) + ' / ' + so(n.tuViMax)], [true, 'Tâm cảnh ổn định', n.tamCanh], [dan, 'Có Trúc Cơ Đan (không bắt buộc)', dan ? '+30% tỉ lệ' : 'Không có']];
      return hop(m, `<h3 id="hop-t-dotpha">Đột phá tầng ${n.tang + 1}</h3><ul class="dk">${dk.map(([ok, t, g]) => `<li class="${ok ? 'tot' : 'xau'}">${IC(ok ? 'dung' : 'x')}<span>${t}</span><b>${g}</b></li>`).join('')}</ul>
        <p class="tl-ty">Tỉ lệ thành công <b>${H.tyLe()}%</b></p><p class="tn-mo">Thất bại sẽ mất một phần tu vi và bị thương nhẹ.</p>
        <div class="hang-nut">${nut('dong', 'Để sau', { k: 'dp-huy' })}${nut('dotPhaOk', 'Đột phá', { cls: 'chinh son-nut', tat: !du, dau: du, k: 'dp-ok' })}</div>`, { cls: 'vua' });
    }
    if (m.k === 'sk') {
      const s = D.suKien;
      if (m.a.buoc) return hop(m, `<h3 id="hop-t-sk">${s.tieuDe}</h3><p class="sk-ke">${m.a.kq}</p><div class="hang-nut">${nut('dong', 'Tiếp tục', { cls: 'chinh', dau: 1, k: 'sk-tiep' })}</div>`, { cls: 'vua sk', tat: 0 });
      return hop(m, `<h3 id="hop-t-sk">${s.tieuDe}</h3><p class="sk-ke">${s.ke}</p><div class="sk-chon">${s.chon.map((c, i) => `<button data-act="skChon" data-a="${i}" data-k="sk-${i}" ${c.khoa ? 'aria-disabled="true" class="khoa"' : ''} ${i === 0 ? 'data-dau' : ''}><span>${c.t}</span>${c.ghi ? `<small>${c.khoa ? IC('khoa') : ''}${c.ghi}</small>` : ''}</button>`).join('')}</div>`, { cls: 'vua sk', tat: 0 });
    }
    if (m.k === 'thang') return hop(m, `<h3 id="hop-t-thang">Thắng trận</h3><p class="tn-mo">Sói Xám Đầu Đàn đã bị hạ.</p><ul class="cv-fx"><li><span>Tu vi</span><b class="tot">+40</b></li><li><span>Lông Hạc Tuyết</span><b class="tot">×2</b></li></ul><div class="hang-nut">${nut('thangOk', 'Nhận và rời trận', { cls: 'chinh', dau: 1 })}</div>`, { cls: 'nho-hop', tat: 0 });
    return '';
  }
  return { ten: 'Bản A · Mặc Sơn', ve, lop };
})();

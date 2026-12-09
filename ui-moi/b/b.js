// BẢN B · HUYỀN NGỌC — đêm sâu, ngọc bích, vàng nhạt. Dày thông tin, chữ gọn (kiểu game tu tiên trên điện thoại).
// Điện thoại: đầu trang có chân dung + vòng tu vi, 5 ô dưới với nút Tu luyện nổi ở giữa; bản đồ có dải "Biên niên" dưới đáy.
// Máy tính bảng: cột nhân vật cố định bên trái, thẻ mục nằm ngang phía trên nội dung.
// Máy tính: ba cột cố định — hồ sơ nhân vật | nội dung (thẻ mục có phím tắt) | biên niên.
window.UIV = (() => {
  const esc = s => H.esc(s), so = n => H.so(n), pt = (a, b) => H.pt(a, b), D = DL;
  const TAB = [['map', 'Bản đồ', 'map', '1'], ['nhanvat', 'Nhân vật', 'nguoi', '2'], ['tui', 'Túi đồ', 'tui', '3'], ['tuluyen', 'Tu luyện', 'sen', '4'], ['noi', 'Trấn', 'thanh', '5'], ['caidat', 'Cài đặt', 'cai', '6']];

  const nut = (act, chu, o = {}) => `<button class="n ${o.cls || ''}" data-act="${act}" ${o.a != null ? `data-a="${esc(o.a)}"` : ''} data-k="${o.k || act + (o.a || '')}" ${o.tat ? 'disabled' : ''} ${o.dau ? 'data-dau' : ''} ${o.nhan ? `aria-label="${o.nhan}"` : ''}>${o.ic ? IC(o.ic) : ''}${chu ? `<span>${chu}</span>` : ''}</button>`;
  const vach = (ten, a, b, loai, ngan) => `<div class="v v-${loai}" role="meter" aria-label="${ten}" aria-valuenow="${a}" aria-valuemin="0" aria-valuemax="${b}"><span class="v-t">${ngan || ten}</span><div class="v-r"><i style="width:${pt(a, b)}%"></i><b>${so(a)}/${so(b)}</b></div></div>`;
  const chanDung = (st, co = 56) => { const r = co / 2 - 3, c = 2 * Math.PI * r; return `<span class="cd" style="width:${co}px;height:${co}px" aria-hidden="true"><svg viewBox="0 0 ${co} ${co}"><circle cx="${co / 2}" cy="${co / 2}" r="${r}" class="cd-nen"/><circle cx="${co / 2}" cy="${co / 2}" r="${r}" class="cd-vong" style="stroke-dasharray:${c * st.nv.tuVi / st.nv.tuViMax} ${c}"/></svg><b>${IC('nguoi')}</b><em>${st.nv.tang}</em></span>`; };
  const khung = (t, noiDung, o = {}) => `<section class="k ${o.cls || ''}" ${o.nhan ? `aria-label="${o.nhan}"` : ''}>${t ? `<h3 class="k-t">${t}${o.phu ? `<small>${o.phu}</small>` : ''}</h3>` : ''}${noiDung}</section>`;
  const oVat = (id, st) => { const v = D.vat[id], sl = st.sl[id]; return `<button class="o q${v.pham}${st.chonVat === id ? ' chon' : ''}" data-act="vat" data-a="${id}" data-k="v-${id}" aria-label="${v.ten}, phẩm ${D.phamTen[v.pham]}${sl > 1 ? ', ' + sl + ' cái' : ''}">${IC(v.hinh)}<i class="o-p" aria-hidden="true">${'◆'.repeat(v.pham + 1)}</i>${sl > 1 ? `<em>${sl}</em>` : ''}<span>${v.ten}</span></button>`; };

  // ---------- hồ sơ nhân vật (đầu trang đt / cột trái bảng & máy)
  function hoSo(st, dev) {
    const n = st.nv;
    const tien = `<div class="ts-tien"><span title="Linh thạch">${IC('thach')}<b>${so(n.linhThach)}</b></span><span title="Tiền phàm">${IC('tien')}<b>${n.vang}</b>v <b>${n.bac}</b>b</span></div>`;
    const tt = `<div class="ts-tt"><span class="chip">${IC('tim')}${n.tamCanh}</span><span class="chip xau">${IC('giot')}${n.thuong}</span></div>`;
    if (dev === 'mobile') return `<header class="ts">
      <button class="ts-cd" data-act="tab" data-a="nhanvat" data-k="ts-cd" aria-label="Mở nhân vật">${chanDung(st, 52)}</button>
      <div class="ts-g"><div class="ts-ten"><b>${n.ten}</b><span class="cg">${n.canhGioi} ${n.tang}</span></div>
        <div class="ts-v">${vach('Khí huyết', n.kh, n.khMax, 'kh', 'KH')}${vach('Linh lực', n.ll, n.llMax, 'll', 'LL')}${vach('Tu vi', n.tuVi, n.tuViMax, 'tv', 'TV')}</div></div>
      ${tien}</header>
      <div class="ts-duoi">${IC('gio')}<span>${H.ngayChu()}</span><span class="ts-noi">${IC('map')}${esc(st.ngay.noi)}</span></div>`;
    return `<aside class="hs" aria-label="Hồ sơ nhân vật">
      <div class="hs-dau">${chanDung(st, dev === 'desktop' ? 84 : 72)}<div><b class="hs-ten">${n.ten}</b><span class="cg">${n.canhGioi} tầng ${n.tang}</span><small>${n.tuoi} / ${n.tho} tuổi · ${n.linhCan}</small></div></div>
      ${tt}
      <div class="hs-v">${vach('Khí huyết', n.kh, n.khMax, 'kh')}${vach('Linh lực', n.ll, n.llMax, 'll')}${vach('Tu vi', n.tuVi, n.tuViMax, 'tv')}</div>
      ${tien}
      <div class="hs-ngay">${IC('gio')}<span>${H.ngayChu()}<br><b>${esc(st.ngay.noi)}</b> · ${st.ngay.khu}</span></div>
      ${khung('Nhiệm vụ', `<ul class="nvu">${D.nhiemVu.map(v => `<li class="nv-${v.loai}">${IC(v.loai === 'chinh' ? 'cuon' : 'co')}<span>${v.ten}<em>${v.con}</em></span></li>`).join('')}</ul>`)}
      ${dev === 'tablet' ? khung('Thử', `<div class="hang">${nut('tranMo', 'Trận', { ic: 'kiem', cls: 'phu' })}${nut('skMo', 'Sự kiện', { ic: 'cuon', cls: 'phu' })}</div>`) : ''}
    </aside>`;
  }

  // ---------- thẻ mục
  function the(st, dev) {
    if (dev === 'mobile') {
      const o = [['map', 'Bản đồ', 'map'], ['nhanvat', 'Nhân vật', 'nguoi'], ['tuluyen', 'Tu luyện', 'sen'], ['tui', 'Túi', 'tui'], ['them', 'Thêm', 'menu']];
      return `<nav class="dh" aria-label="Mục chính">${o.map(([k, t, ic]) => {
        const on = k === 'them' ? ['noi', 'caidat'].includes(st.tab) : st.tab === k;
        return `<button class="${k === 'tuluyen' ? 'giua' : ''}" data-act="${k === 'them' ? 'mo' : 'tab'}" data-a="${k}" data-k="dh-${k}" ${on ? 'aria-current="page"' : ''}><span class="dh-ic">${IC(ic)}</span><span>${t}</span></button>`;
      }).join('')}</nav>`;
    }
    return `<nav class="the" aria-label="Mục chính">${TAB.map(([k, t, ic, p]) => `<button data-act="tab" data-a="${k}" data-k="dh-${k}" ${st.tab === k ? 'aria-current="page"' : ''}>${IC(ic)}<span>${t}</span>${dev === 'desktop' ? `<kbd>${p}</kbd>` : ''}</button>`).join('')}</nav>`;
  }

  // ---------- màn
  const icNoi = n => ({ tran: 'thanh', thanh: 'thanh', tong: 'tong', rung: 'rung', ma: 'ma', hoang: 'nui' })[n.loai];
  const dauNoi = (n, dang) => `<circle class="dn-hao" r="20"/><circle class="dn-o" r="13"/><g transform="translate(-8 -8) scale(.666)" class="dn-ic">${IC(icNoi(n)).replace(/<svg[^>]*>|<\/svg>/g, '')}</g>${dang ? '<path class="dn-dang" d="M0 -30 l6 -9 h-12z"/>' : ''}<text class="dn-t" y="31">${n.ten}</text>${n.nguy >= 2 ? `<text class="dn-ng" y="45">${DL.nguyTen[n.nguy]}</text>` : ''}`;
  const theNoi = (n, st) => {
    const o = n.id === (st.ngay.noiId || 'thanhkhe');
    return `<div class="tn"><div class="tn-dau"><span class="tn-ic ng${n.nguy}">${IC(icNoi(n))}</span><div><h3 id="tn-t">${n.ten}</h3><span class="nhan ng${n.nguy}">${IC(n.nguy >= 2 ? 'set' : 'khien')}${D.nguyTen[n.nguy]}</span></div></div>
      <p class="mo">${n.mo}</p><div class="bang2"><span>Đường đi</span><b>${o ? 'Đang ở đây' : '6 ngày'}</b><span>Thế lực</span><b>${n.loai === 'ma' ? 'Ma đạo' : n.loai === 'tong' ? 'Chính đạo' : 'Phàm nhân'}</b></div>
      <div class="hang">${o ? nut('vao', 'Vào trong', { ic: 'thanh', cls: 'chinh', dau: 1 }) : nut('di', 'Đi tới', { a: n.id, ic: 'toi', cls: 'chinh', dau: 1 })}</div></div>`;
  };
  function manMap(st, dev) {
    const n = st.chonNoi && H.noi(st.chonNoi);
    const di = st.di ? `<div class="di" role="status"><span class="di-ic">${IC('dongho')}</span><span><small>Đang đi tới</small><b>${st.di.toi.ten}</b> · <span class="di-con">Còn 6 ngày</span></span>${nut('dung', 'Dừng', { cls: 'nguy nho' })}</div>` : '';
    const nutPhai = dev === 'mobile' ? `<div class="bd-phai">${nut('mo', '', { a: 'nvu', ic: 'cuon', cls: 'tron', nhan: 'Nhiệm vụ', k: 'bd-nvu' })}${nut('tranMo', '', { ic: 'kiem', cls: 'tron', nhan: 'Thử trận đánh' })}${nut('skMo', '', { ic: 'tin', cls: 'tron', nhan: 'Thử sự kiện' })}</div>` : '';
    const bn = dev === 'mobile' ? `<div class="bn" aria-label="Biên niên gần đây">${st.nhatKy.slice(0, 2).map(e => `<p><em>${e.ngay}</em>${esc(e.t)}</p>`).join('')}</div>` : '';
    const vao = !st.di && !n ? nut('vao', 'Vào ' + esc(st.ngay.noi), { ic: 'thanh', cls: 'chinh bd-vao' }) : '';
    const tn = n && dev !== 'mobile' ? `<div class="bd-tn" role="region" aria-labelledby="tn-t">${theNoi(n, st)}</div>` : '';
    return `<section class="man man-map"><div class="bd-khung">${veBanDo(st, { dau: dauNoi })}</div>${di}${nutPhai}${tn}${vao}${bn}</section>`;
  }

  function manNhanVat(st, dev) {
    const n = st.nv;
    const thu = ['vu', 'dau', 'giap', 'tay'], phai = ['giay', 'nhan', 'boi', 'tui'];
    const oTb = k => { const [ten, id] = st.tb[k], v = id && D.vat[id]; return `<button class="otb ${v ? 'q' + v.pham : 'trong'}" data-act="o" data-a="${k}" data-k="o-${k}" aria-label="${ten}: ${v ? v.ten : 'trống'}">${v ? IC(v.hinh) : IC('cong')}<span>${v ? v.ten : ten}</span></button>`; };
    const hinh = `<div class="nv-hinh"><div class="nv-cot">${thu.map(oTb).join('')}</div><div class="nv-giua" aria-hidden="true">${chanDung(st, dev === 'mobile' ? 96 : 132)}<b>${n.canhGioi}</b><small>Tầng ${n.tang} / ${n.tangMax}</small></div><div class="nv-cot">${phai.map(oTb).join('')}</div></div>`;
    const chien = `<div class="luc">${n.chien.map(([t, v]) => `<div><span>${t}</span><b>${v}</b></div>`).join('')}</div>`;
    const cs = `<ul class="cs">${n.chiSo.map(([t, v, g]) => `<li><span class="cs-t">${t}</span><b>${v}</b><span class="cs-g">${g}</span></li>`).join('')}</ul>`;
    if (dev === 'mobile') return `<section class="man cuon">${khung('Trang bị', hinh)}${khung('Chiến lực', chien)}${khung('Căn cơ', cs, { phu: n.linhCan })}</section>`;
    return `<section class="man luoi2">${khung('Trang bị', hinh + chien)}${khung('Căn cơ', cs, { phu: n.linhCan })}</section>`;
  }

  function chiTiet(id, st) {
    if (!id) return `<div class="ctv rong">${IC('tui')}<p>Chọn một món để xem.</p></div>`;
    const v = D.vat[id], deo = H.dangDeo(id);
    let h = '';
    if (v.loai === 'trang') h = deo ? nut('thao', 'Tháo', { a: v.o, dau: 1 }) : nut('deo', 'Đeo', { a: id, cls: 'chinh', dau: 1 });
    else if (v.dung) h = nut('dungVat', v.dung, { a: id, cls: 'chinh', dau: 1 });
    if (!deo && v.loai !== 'nv') h += nut('ban', 'Bán', { a: id, cls: 'nguy' });
    const cu = v.loai === 'trang' && !deo && st.tb[v.o][1] && D.vat[st.tb[v.o][1]];
    return `<div class="ctv q${v.pham}"><div class="ctv-dau"><span class="ctv-h">${IC(v.hinh)}</span><div><h3 id="vat-t">${v.ten}</h3><span class="pham">${'◆'.repeat(v.pham + 1)} ${D.phamTen[v.pham]}</span>${st.sl[id] > 1 ? `<small> · ×${st.sl[id]}</small>` : ''}</div></div>
      <p class="mo">${v.mo}</p>
      ${v.fx ? `<div class="bang2">${v.fx.map(([a, b]) => `<span>${a}</span><b class="${b[0] === '−' ? 'xau' : 'tot'}">${b}</b>`).join('')}</div>` : ''}
      ${cu ? `<p class="so">So với đang đeo <b>${cu.ten}</b>: ${cu.fx.map(f => f.join(' ')).join(', ')}</p>` : ''}${deo ? `<p class="so tot">${IC('dung')} Đang đeo</p>` : ''}
      <div class="hang">${h}</div></div>`;
  }
  function manTui(st, dev) {
    const ds = H.tuiLoc();
    const loc = `<div class="loc" role="tablist" aria-label="Lọc">${D.locTui.map(([k, t]) => `<button role="tab" aria-selected="${st.loc === k}" data-act="loc" data-a="${k}" data-k="loc-${k}">${t}</button>`).join('')}</div>`;
    const luoi = `<div class="luoi">${ds.map(id => oVat(id, st)).join('')}${st.loc === 'tat' ? '<span class="o rong" aria-hidden="true"></span>'.repeat(Math.max(0, D.tuiMax - st.tui.length)) : ''}</div>${ds.length ? '' : '<p class="rong-c">Không có món nào.</p>'}`;
    const dem = `<p class="dem"><span>${IC('tui')}${st.tui.length}/${D.tuiMax}</span><span>${IC('tien')}${H.tienChu()}</span><span>${IC('thach')}${so(st.nv.linhThach)}</span></p>`;
    if (dev === 'mobile') return `<section class="man cuon">${loc}${dem}${luoi}</section>`;
    return `<section class="man tui2"><div class="tui-trai">${loc}${dem}${luoi}</div>${khung('', chiTiet(st.chonVat, st), { cls: 'tui-phai' })}</section>`;
  }

  function manTuLuyen(st, dev) {
    const n = st.nv, du = n.tuVi >= n.tuViMax, bq = st.bq;
    const dai = `<div class="dai" aria-hidden="true"><div class="dai-hao"></div>${chanDung(st, dev === 'mobile' ? 150 : 190)}<p><b>${pt(n.tuVi, n.tuViMax)}%</b> tu vi tầng ${n.tang}</p></div>`;
    const bqHop = khung('Bế quan', `
      <div class="bq-dong"><label for="bq-nam">Thời gian</label><b><span class="bq-so">${bq.nam}</span> năm</b></div>
      <div class="bq-chinh">${nut('bqNam', '', { a: bq.nam - 1, ic: 'tru', cls: 'tron nho', tat: bq.nam <= 1 || bq.chay, k: 'bq-tru', nhan: 'Bớt một năm' })}<input id="bq-nam" type="range" min="1" max="10" value="${bq.nam}" data-in="bq" data-k="bq-in" ${bq.chay ? 'disabled' : ''}>${nut('bqNam', '', { a: bq.nam + 1, ic: 'cong', cls: 'tron nho', tat: bq.nam >= 10 || bq.chay, k: 'bq-cong', nhan: 'Thêm một năm' })}</div>
      <div class="bang2"><span>Tu vi dự kiến</span><b class="tot">+${Math.min(bq.nam * 90, n.tuViMax - n.tuVi)}</b><span>Tuổi khi xuất quan</span><b>${n.tuoi + bq.nam} / ${n.tho}</b><span>Linh lực</span><b>Hồi đầy</b></div>
      ${bq.chay ? `<div class="bq-chay" role="progressbar" aria-label="Đang bế quan"><i style="width:${bq.tien * 100}%"></i><span>Đang bế quan…</span></div>` : nut('bqBatDau', du ? 'Tu vi đã đầy' : 'Bế quan', { cls: 'chinh to', ic: 'sen', tat: du })}`);
    const dp = khung('Đột phá', `<ul class="dk">${[[du, 'Tu vi đầy'], [true, 'Tâm cảnh ổn'], [st.tui.includes('dan3'), 'Trúc Cơ Đan (thêm)']].map(([ok, t]) => `<li class="${ok ? 'tot' : 'xau'}">${IC(ok ? 'dung' : 'x')}${t}</li>`).join('')}</ul>
      ${nut('dotPha', du ? `Đột phá · ${H.tyLe()}%` : `Thiếu ${so(n.tuViMax - n.tuVi)} tu vi`, { cls: du ? 'vang to' : 'to', ic: 'set' })}`);
    if (dev === 'mobile') return `<section class="man cuon tl">${dai}${bqHop}${dp}</section>`;
    return `<section class="man tl tl2">${dai}<div class="tl-phai">${bqHop}${dp}</div></section>`;
  }

  function manNoi(st, dev) {
    return `<section class="man cuon noi">
      <header class="noi-dau"><h2>${esc(st.ngay.noi)}</h2><span class="nhan ng0">${IC('khien')}An toàn</span><span class="nhan">${IC('gio')}Buổi ${st.ngay.buoi.toLowerCase()}</span></header>
      <div class="ctl">${D.congTrinh.map(c => `<button class="ctb${c.dong ? ' dong' : ''}" data-act="ct" data-a="${c.id}" data-k="ct-${c.id}" ${c.dong ? 'aria-disabled="true"' : ''}><span class="ctb-ic">${IC(c.hinh)}</span><b>${c.ten}</b><small>${c.mo}</small><em class="${c.dong ? 'xau' : c.mo2 !== 'Mở cửa' ? 'vang-c' : 'tot'}">${c.dong ? IC('khoa') : ''}${c.mo2}</em></button>`).join('')}</div>
      ${khung('Người ở đây', `<ul class="nguoi">${D.nguoiO.map(t => `<li><span class="av">${IC('nguoi')}</span>${t}</li>`).join('')}</ul>`)}
      <div class="hang">${nut('tab', 'Ra bản đồ', { a: 'map', ic: 'lui', cls: 'phu' })}</div></section>`;
  }

  function manTran(st, dev) {
    const T = st.tran; if (!T) return manMap(st, dev);
    const d = T.dich, n = st.nv;
    const ben = (cls, ten, phu, ic, vachs) => `<div class="tb ${cls}${T.danh === cls ? ' trung' : ''}"><span class="tb-h">${IC(ic)}</span><b>${ten}</b><small>${phu}</small>${vachs}</div>`;
    return `<section class="man tran">
      <header class="tr-dau"><b>Lượt ${T.luot}</b><span class="${T.cho ? 'xau' : 'tot'}">${T.cho ? 'Đối thủ ra đòn…' : 'Lượt của bạn'}</span>${nut('chay', 'Bỏ chạy', { cls: 'phu nho', tat: T.xong, ic: 'lui' })}</header>
      <div class="tr-san">${ben('dich', d.ten, d.cap, d.hinh, vach('Khí huyết', d.kh, d.khMax, 'kh', 'KH'))}${ben('ta', n.ten, n.canhGioi + ' ' + n.tang, 'nguoi', vach('Khí huyết', n.kh, n.khMax, 'kh', 'KH') + vach('Linh lực', n.ll, n.llMax, 'll', 'LL'))}</div>
      <ol class="tr-log" aria-live="polite">${T.log.slice(0, dev === 'mobile' ? 4 : 8).map(l => `<li>${l}</li>`).join('')}</ol>
      <div class="tr-chieu">${D.chieu.map((c, i) => { const thieu = c.ll > n.ll, hoi = T.cd[c.id], het = c.hoi && st.sl.dan1 <= 0, tat = thieu || hoi || het || T.cho || T.xong;
        return `<button class="ch" data-act="chieu" data-a="${c.id}" data-k="ch-${c.id}" ${tat ? 'disabled' : ''}><span class="ch-ic">${IC(c.thu ? 'khien' : c.hoi ? 'dan' : 'kiem')}${hoi ? `<em>${hoi}</em>` : ''}</span><b>${c.ten}</b><small>${hoi ? 'Hồi ' + hoi + ' lượt' : thieu ? 'Thiếu linh lực' : het ? 'Hết đan' : c.ll ? c.ll + ' linh lực' : 'Không tốn'}</small>${dev === 'desktop' ? `<kbd>${'QWER'[i]}</kbd>` : ''}</button>`; }).join('')}</div>
    </section>`;
  }

  function manCaiDat(st) {
    const c = st.cfg;
    const truot = (k, t, min, max, b) => `<li><label for="cd-${k}">${t}</label><input id="cd-${k}" type="range" min="${min}" max="${max}" step="${b}" value="${c[k]}" data-in="${k}" data-k="cd-${k}"><output>${c[k]}%</output></li>`;
    const bat = (k, t, g) => `<li><span>${t}<small>${g}</small></span><button class="bat" role="switch" aria-checked="${!!c[k]}" aria-label="${t}" data-act="cfg" data-a="${k}" data-k="cd-${k}"><i></i></button></li>`;
    return `<section class="man cuon cdat">${khung('Hiển thị', `<ul class="cd-ds">${truot('co', 'Cỡ chữ', 85, 130, 5)}${bat('dong', 'Chuyển động', 'Tắt thì hoạt cảnh diễn ngay.')}</ul>`)}
      ${khung('Âm thanh', `<ul class="cd-ds">${truot('nhac', 'Nhạc nền', 0, 100, 5)}${truot('am', 'Tiếng động', 0, 100, 5)}</ul>`)}
      ${khung('Điều khiển', `<ul class="cd-ds">${bat('rung', 'Rung khi chạm', 'Điện thoại, máy tính bảng.')}</ul><p class="mo">Máy tính: phím 1–6 đổi mục, Q W E R tung chiêu, Esc đóng hộp.</p>`)}</section>`;
  }
  const MAN = { map: manMap, nhanvat: manNhanVat, tui: manTui, tuluyen: manTuLuyen, noi: manNoi, tran: manTran, caidat: manCaiDat };

  const bienNien = st => `<aside class="bnc" aria-label="Biên niên"><h3 class="k-t">Biên niên</h3><ol class="bnc-ds">${st.nhatKy.map(e => `<li class="${e.loai}"><em>${e.ngay}</em>${esc(e.t)}</li>`).join('')}</ol>
    <div class="hang doc">${nut('tranMo', 'Thử trận đánh', { ic: 'kiem', cls: 'phu' })}${nut('skMo', 'Thử sự kiện', { ic: 'cuon', cls: 'phu' })}</div></aside>`;

  function ve(st, dev) {
    const man = (MAN[st.tab] || manMap)(st, dev);
    if (dev === 'mobile') return `<div class="kh-dt">${hoSo(st, dev)}<main class="nd">${man}</main>${st.tab === 'tran' ? '' : the(st, dev)}</div>`;
    if (dev === 'tablet') return `<div class="kh-bang">${hoSo(st, dev)}<div class="kb-g">${st.tab === 'tran' ? '' : the(st, dev)}<main class="nd">${man}</main></div></div>`;
    return `<div class="kh-may">${hoSo(st, dev)}<div class="km-g">${st.tab === 'tran' ? '' : the(st, dev)}<main class="nd">${man}</main></div>${bienNien(st)}</div>`;
  }
  function nhatKy(stage, st) { const o = stage.querySelector('.bnc-ds'); if (o) o.innerHTML = st.nhatKy.map(e => `<li class="${e.loai}"><em>${e.ngay}</em>${esc(e.t)}</li>`).join(''); }

  // ---------- lớp nổi
  const hop = (m, nd, o = {}) => `<div class="nen" data-act="nen"><div class="hop ${o.cls || ''}" role="dialog" aria-modal="true" aria-labelledby="${o.t || 'hop-t'}">${o.khongX ? '' : `<button class="x" data-act="dong" data-k="x-${m.k}" aria-label="Đóng" title="Đóng (Esc)">${IC('x')}</button>`}${nd}</div></div>`;
  function lop(m, st, dev) {
    const tam = dev === 'mobile' ? 'tam' : 'giua';
    if (m.k === 'them') return hop(m, `<h3 id="hop-t" class="k-t">Thêm</h3><div class="them">${[['tab', 'noi', 'Trấn: ' + esc(st.ngay.noi), 'thanh'], ['tab', 'caidat', 'Cài đặt', 'cai'], ['mo', 'nvu', 'Nhiệm vụ', 'cuon'], ['mo', 'bn', 'Biên niên', 'sach'], ['tranMo', '', 'Thử trận đánh', 'kiem'], ['skMo', '', 'Thử sự kiện', 'tin']].map(([a, b, t, ic]) => `<button data-act="${a}" data-a="${b}" data-k="them-${a}${b}"><span class="them-ic">${IC(ic)}</span>${t}</button>`).join('')}</div>`, { cls: 'tam' });
    if (m.k === 'nvu') return hop(m, `<h3 id="hop-t" class="k-t">Nhiệm vụ</h3><ul class="nvu">${D.nhiemVu.map(v => `<li class="nv-${v.loai}">${IC(v.loai === 'chinh' ? 'cuon' : 'co')}<span>${v.ten}<em>${v.con}</em></span></li>`).join('')}</ul>`, { cls: tam });
    if (m.k === 'bn') return hop(m, `<h3 id="hop-t" class="k-t">Biên niên</h3><ol class="bnc-ds">${st.nhatKy.map(e => `<li><em>${e.ngay}</em>${esc(e.t)}</li>`).join('')}</ol>`, { cls: tam });
    if (m.k === 'noi') return hop(m, theNoi(H.noi(m.a), st), { cls: 'tam', t: 'tn-t' });
    if (m.k === 'vat') return hop(m, chiTiet(m.a, st), { cls: tam, t: 'vat-t' });
    if (m.k === 'ct') {
      const c = D.congTrinh.find(x => x.id === m.a);
      let r = `<p class="mo">${c.mo}</p><p class="loi">“Khách quan cần gì cứ nói.”</p>`;
      if (c.id === 'tiem' || c.id === 'y') r = `<p class="dem"><span>${IC('tien')}Bạn có ${H.tienChu()}</span></p><ul class="hb">${D.hang.map(h => { const v = D.vat[h.id]; return `<li class="q${v.pham}"><span class="ctv-h nho">${IC(v.hinh)}</span><span class="hb-t"><b>${v.ten}</b><small>${v.mo}</small></span><span class="gia">${IC('tien')}${h.gia}b</span>${nut('mua', 'Mua', { a: h.id, cls: 'chinh nho', k: 'mua-' + h.id })}</li>`; }).join('')}</ul>`;
      if (c.id === 'tro') r = `<p class="mo">Một đêm 5 bạc, hồi đầy khí huyết và linh lực.</p><div class="hang">${nut('nghi', 'Nghỉ một đêm', { cls: 'chinh', dau: 1 })}</div>`;
      if (c.id === 'tra') r += `<div class="hang">${nut('skMo', 'Nghe chuyện bàn bên', { cls: 'chinh', dau: 1 })}</div>`;
      return hop(m, `<div class="ct-dau"><span class="ctb-ic">${IC(c.hinh)}</span><h3 id="hop-t">${c.ten}</h3></div>${r}`, { cls: tam });
    }
    if (m.k === 'xac') { const a = m.a; return hop(m, `<h3 id="hop-t">${a.t}</h3><p class="mo">${a.m}</p><div class="hang">${nut('dong', 'Huỷ', { cls: 'phu', dau: 1, k: 'xac-huy' })}${nut(a.act, a.ok, { a: a.arg, cls: a.nguy ? 'nguy dac' : 'chinh', k: 'xac-ok' })}</div>`, { cls: 'giua nho-h', khongX: 1 }); }
    if (m.k === 'dotpha') {
      const n = st.nv, du = n.tuVi >= n.tuViMax;
      return hop(m, `<h3 id="hop-t">Đột phá Luyện Khí tầng ${n.tang + 1}</h3><div class="ty"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52" class="cd-nen"/><circle cx="60" cy="60" r="52" class="cd-vong" style="stroke-dasharray:${3.27 * H.tyLe()} 400"/></svg><b>${H.tyLe()}%</b><small>thành công</small></div>
        <div class="bang2"><span>Tu vi</span><b class="${du ? 'tot' : 'xau'}">${so(n.tuVi)} / ${so(n.tuViMax)}</b><span>Tâm cảnh</span><b class="tot">${n.tamCanh}</b><span>Trúc Cơ Đan</span><b>${st.tui.includes('dan3') ? '+30%' : 'Không có'}</b></div>
        <p class="mo">Thất bại: mất một phần tu vi, bị thương nhẹ.</p><div class="hang">${nut('dong', 'Để sau', { cls: 'phu', k: 'dp-huy' })}${nut('dotPhaOk', 'Đột phá', { cls: 'vang', tat: !du, dau: du, k: 'dp-ok' })}</div>`, { cls: 'giua' });
    }
    if (m.k === 'sk') {
      const s = D.suKien;
      const nd = m.a.buoc ? `<p class="ke">${m.a.kq}</p><div class="hang">${nut('dong', 'Tiếp tục', { cls: 'chinh', dau: 1, k: 'sk-tiep' })}</div>`
        : `<p class="ke">${s.ke}</p><div class="sk">${s.chon.map((c, i) => `<button data-act="skChon" data-a="${i}" data-k="sk-${i}" ${c.khoa ? 'aria-disabled="true" class="khoa"' : ''} ${i === 0 ? 'data-dau' : ''}><i>${i + 1}</i><span>${c.t}${c.ghi ? `<small>${c.khoa ? IC('khoa') : ''}${c.ghi}</small>` : ''}</span></button>`).join('')}</div>`;
      return hop(m, `<p class="sk-nhan">${IC('tin')}Kỳ ngộ</p><h3 id="hop-t">${s.tieuDe}</h3>${nd}`, { cls: 'giua sk-h', khongX: 1 });
    }
    if (m.k === 'thang') return hop(m, `<p class="sk-nhan">${IC('sao')}Thắng trận</p><h3 id="hop-t">Hạ Sói Xám Đầu Đàn</h3><div class="thuong"><span class="o q0">${IC('long')}<em>2</em><span>Lông Hạc Tuyết</span></span><span class="o q2">${IC('sen')}<em>40</em><span>Tu vi</span></span></div><div class="hang">${nut('thangOk', 'Nhận', { cls: 'chinh', dau: 1 })}</div>`, { cls: 'giua nho-h', khongX: 1 });
    return '';
  }
  // phím Q W E R tung chiêu trên máy tính
  addEventListener('keydown', e => { const st = KHUNG && KHUNG.st; if (!st || !st.tran || st.stack.length || st.dev !== 'desktop') return; const i = 'qwer'.indexOf(e.key.toLowerCase()); if (i >= 0) ACT.chieu(D.chieu[i].id); });
  return { ten: 'Bản B · Huyền Ngọc', ve, lop, nhatKy };
})();

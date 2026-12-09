// Nội dung các màn có ẢNH THẬT của game, dùng chung cho bản C và D (mỗi bản tự lo khung, điều hướng, màu, cỡ).
// Mọi lớp CSS mang tiền tố x- để bản C và D tô khác nhau.
window.ND = (() => {
  const D = DL, A = DL.anh, img = DL.img;
  const esc = s => H.esc(s), so = n => H.so(n), pt = (a, b) => H.pt(a, b);
  const nut = (act, chu, o = {}) => `<button class="x-n ${o.cls || ''}" data-act="${act}" ${o.a != null ? `data-a="${esc(o.a)}"` : ''} data-k="${o.k || act + (o.a || '')}" ${o.tat ? 'disabled' : ''} ${o.dau ? 'data-dau' : ''} ${o.nhan ? `aria-label="${o.nhan}"` : ''}>${o.anh ? img(o.anh, 'x-n-a') : o.ic ? IC(o.ic) : ''}${chu ? `<span>${chu}</span>` : ''}</button>`;
  const vach = (ten, a, b, loai) => `<div class="x-v x-v-${loai}" role="meter" aria-label="${ten}" aria-valuenow="${a}" aria-valuemin="0" aria-valuemax="${b}"><span class="x-v-t">${ten}</span><span class="x-v-r"><i style="width:${pt(a, b)}%"></i></span><b>${so(a)}/${so(b)}</b></div>`;
  const anhVat = id => img(A.vat[id] || 'it-ruong', 'x-va', '');
  const oVat = (id, st) => { const v = D.vat[id], sl = st.sl[id]; return `<button class="x-o x-q${v.pham}${st.chonVat === id ? ' chon' : ''}" data-act="vat" data-a="${id}" data-k="v-${id}" aria-label="${v.ten}, phẩm ${D.phamTen[v.pham]}${sl > 1 ? ', ' + sl + ' cái' : ''}">${anhVat(id)}<i class="x-o-p" aria-hidden="true">${D.phamTen[v.pham]}</i>${sl > 1 ? `<em>${sl}</em>` : ''}<span>${v.ten}</span></button>`; };
  const loaiChu = (v, st) => ({ trang: 'Trang bị · ' + (v.o ? st.tb[v.o][0] : ''), dan: 'Đan dược', lieu: 'Nguyên liệu', sach: 'Công pháp', nv: 'Vật nhiệm vụ' })[v.loai];

  function chiTiet(id, st) {
    if (!id) return `<div class="x-ct rong">${img('it-ruong', 'x-ct-rong')}<p>Chọn một món trong túi để xem.</p></div>`;
    const v = D.vat[id], deo = H.dangDeo(id);
    let h = '';
    if (v.loai === 'trang') h = deo ? nut('thao', 'Tháo ra', { a: v.o, dau: 1 }) : nut('deo', 'Đeo vào', { a: id, cls: 'chinh', dau: 1 });
    else if (v.dung) h = nut('dungVat', v.dung, { a: id, cls: 'chinh', dau: 1 });
    if (!deo && v.loai !== 'nv') h += nut('ban', 'Bán', { a: id, cls: 'nguy' });
    const cu = v.loai === 'trang' && !deo && st.tb[v.o][1] && D.vat[st.tb[v.o][1]];
    return `<div class="x-ct x-q${v.pham}"><div class="x-ct-anh">${anhVat(id)}</div>
      <h3 id="x-vat-t">${v.ten}</h3><p class="x-ct-loai"><span class="x-pham">${D.phamTen[v.pham]}</span> · ${loaiChu(v, st)}${st.sl[id] > 1 ? ' · có ' + st.sl[id] : ''}</p>
      <p class="x-mo">${v.mo}</p>
      ${v.fx ? `<dl class="x-fx">${v.fx.map(([a, b]) => `<div><dt>${a}</dt><dd class="${b[0] === '−' ? 'xau' : 'tot'}">${b}</dd></div>`).join('')}</dl>` : ''}
      ${cu ? `<p class="x-so">Đang đeo <b>${cu.ten}</b>: ${cu.fx.map(f => f.join(' ')).join(', ')}</p>` : ''}${deo ? `<p class="x-so tot">${IC('dung')}Đang đeo</p>` : ''}
      <div class="x-hang">${h}</div></div>`;
  }
  function tui(st, dev, o = {}) {
    const ds = H.tuiLoc();
    const loc = `<div class="x-loc" role="tablist" aria-label="Lọc túi">${D.locTui.map(([k, t]) => `<button role="tab" aria-selected="${st.loc === k}" data-act="loc" data-a="${k}" data-k="loc-${k}">${t}</button>`).join('')}</div>`;
    const dem = `<p class="x-dem"><span>${IC('tui')}${st.tui.length} / ${D.tuiMax} ô</span><span>${img(A.tien, 'x-ti')}${H.tienChu()}</span><span>${img(A.linhThach, 'x-ti')}${so(st.nv.linhThach)}</span></p>`;
    const luoi = `<div class="x-luoi">${ds.map(id => oVat(id, st)).join('')}${st.loc === 'tat' ? '<span class="x-o rong" aria-hidden="true"></span>'.repeat(Math.max(0, D.tuiMax - st.tui.length)) : ''}</div>${ds.length ? '' : '<p class="x-rong">Không có món nào thuộc loại này.</p>'}`;
    if (o.chia) return `<div class="x-tui chia"><div class="x-tui-t">${loc}${dem}${luoi}</div><div class="x-tui-p">${chiTiet(st.chonVat, st)}</div></div>`;
    return `<div class="x-tui">${loc}${dem}${luoi}</div>`;
  }
  function nhanVat(st, dev) {
    const n = st.nv;
    const oTb = k => { const [ten, id] = st.tb[k], v = id && D.vat[id]; return `<button class="x-tb ${v ? 'x-q' + v.pham : 'trong'}" data-act="o" data-a="${k}" data-k="o-${k}" aria-label="${ten}: ${v ? v.ten : 'trống'}">${v ? anhVat(id) : IC('cong')}<span>${v ? v.ten : ten}</span></button>`; };
    return `<div class="x-nv">
      <div class="x-nv-hinh"><div class="x-nv-cot">${['vu', 'dau', 'giap', 'tay'].map(oTb).join('')}</div>
        <figure class="x-nv-nguoi">${img('it-ao-lam', 'x-nv-dang', '')}<figcaption><b>${n.ten}</b><span>${n.canhGioi} tầng ${n.tang}</span></figcaption></figure>
        <div class="x-nv-cot">${['giay', 'nhan', 'boi', 'tui'].map(oTb).join('')}</div></div>
      <div class="x-nv-luc">${n.chien.map(([t, v]) => `<div><span>${t}</span><b>${v}</b></div>`).join('')}</div>
      <div class="x-nv-cs"><h4>Căn cơ <small>${n.linhCan}</small></h4><ul>${n.chiSo.map(([t, v, g]) => `<li><span>${t}</span><b>${v}</b><i><s style="width:${v}%"></s></i><small>${g}</small></li>`).join('')}</ul></div>
      <p class="x-nv-tt"><span>${IC('tim')}${n.tamCanh}</span><span class="xau">${IC('giot')}${n.thuong}</span><span>${IC('gio')}${n.tuoi} / ${n.tho} tuổi</span></p>
    </div>`;
  }
  function tuLuyen(st, dev) {
    const n = st.nv, du = n.tuVi >= n.tuViMax, bq = st.bq;
    return `<div class="x-tl">
      <figure class="x-tl-hinh">${img(A.tuLuyen, 'x-tl-nguoi', '')}<figcaption><b>${pt(n.tuVi, n.tuViMax)}%</b><span>${n.canhGioi} tầng ${n.tang}</span></figcaption></figure>
      ${vach('Tu vi', n.tuVi, n.tuViMax, 'tv')}
      <div class="x-tl-hop"><div class="x-tl-dong"><label for="x-bq">Bế quan</label><b><span class="bq-so">${bq.nam}</span> năm</b></div>
        <div class="x-tl-chinh">${nut('bqNam', '', { a: bq.nam - 1, ic: 'tru', cls: 'tron', tat: bq.nam <= 1 || bq.chay, k: 'bq-tru', nhan: 'Bớt một năm' })}<input id="x-bq" type="range" min="1" max="10" value="${bq.nam}" data-in="bq" data-k="bq-in" ${bq.chay ? 'disabled' : ''}>${nut('bqNam', '', { a: bq.nam + 1, ic: 'cong', cls: 'tron', tat: bq.nam >= 10 || bq.chay, k: 'bq-cong', nhan: 'Thêm một năm' })}</div>
        <p class="x-mo">Tu vi +${Math.min(bq.nam * 90, n.tuViMax - n.tuVi)} · tuổi ${n.tuoi} → ${n.tuoi + bq.nam} · linh lực hồi đầy</p>
        ${bq.chay ? `<div class="bq-chay x-chay" role="progressbar" aria-label="Đang bế quan"><i style="width:${bq.tien * 100}%"></i><span>Đang bế quan…</span></div>` : nut('bqBatDau', du ? 'Tu vi đã đầy' : 'Bắt đầu bế quan', { cls: 'chinh to', tat: du })}</div>
      <div class="x-tl-hop">${nut('dotPha', du ? 'Đột phá · ' + H.tyLe() + '%' : 'Đột phá — còn thiếu ' + so(n.tuViMax - n.tuVi) + ' tu vi', { cls: du ? 'vang to' : 'to', ic: 'set' })}</div>
    </div>`;
  }
  function noi(st, dev) {
    return `<div class="x-noi"><div class="x-noi-luoi">${D.congTrinh.map(c => `<button class="x-ctr${c.dong ? ' dong' : ''}" data-act="ct" data-a="${c.id}" data-k="ct-${c.id}" ${c.dong ? 'aria-disabled="true"' : ''}>${img(A.ct[c.id], 'x-ctr-a', '')}<b>${c.ten}</b><em class="${c.dong ? 'xau' : c.mo2 !== 'Mở cửa' ? 'moi' : ''}">${c.dong ? IC('khoa') : ''}${c.mo2}</em></button>`).join('')}</div>
      <p class="x-nguoi"><span>Người ở đây:</span>${D.nguoiO.map(t => `<b>${t}</b>`).join('')}</p></div>`;
  }
  function tran(st, dev) {
    const T = st.tran, d = T.dich, n = st.nv;
    return `<div class="x-tran">
      <div class="x-tr-dau"><b>Lượt ${T.luot}</b><span class="${T.cho ? 'xau' : 'tot'}">${T.cho ? 'Đối thủ đang ra đòn' : 'Tới lượt bạn'}</span>${nut('chay', 'Bỏ chạy', { cls: 'phu nho', tat: T.xong, ic: 'lui' })}</div>
      <div class="x-tr-san"><div class="x-tr-b dich${T.danh === 'dich' ? ' trung' : ''}">${img(A.dich, 'x-tr-a', d.ten)}<div class="x-tr-i"><b>${d.ten}</b><small>${d.cap}</small>${vach('Khí huyết', d.kh, d.khMax, 'kh')}</div></div>
        <div class="x-tr-b ta${T.danh === 'ta' ? ' trung' : ''}">${img(A.mat, 'x-tr-a', n.ten)}<div class="x-tr-i"><b>${n.ten}</b><small>${n.canhGioi} tầng ${n.tang}</small>${vach('Khí huyết', n.kh, n.khMax, 'kh')}${vach('Linh lực', n.ll, n.llMax, 'll')}</div></div></div>
      <ol class="x-tr-log" aria-live="polite">${T.log.slice(0, dev === 'mobile' ? 3 : 6).map(l => `<li>${l}</li>`).join('')}</ol>
      <div class="x-tr-chieu">${D.chieu.map((c, i) => { const thieu = c.ll > n.ll, hoi = T.cd[c.id], het = c.hoi && st.sl.dan1 <= 0, tat = thieu || hoi || het || T.cho || T.xong;
        return `<button class="x-ch" data-act="chieu" data-a="${c.id}" data-k="ch-${c.id}" ${tat ? 'disabled' : ''}><span class="x-ch-a">${img(A.chieu[c.id], '', '')}${hoi ? `<em>${hoi}</em>` : ''}</span><b>${c.ten}</b><small>${hoi ? 'Hồi ' + hoi + ' lượt' : thieu ? 'Thiếu linh lực' : het ? 'Hết đan' : c.ll ? c.ll + ' linh lực' : 'Không tốn'}</small>${dev === 'desktop' ? `<kbd>${'QWER'[i]}</kbd>` : ''}</button>`; }).join('')}</div></div>`;
  }
  function caiDat(st) {
    const c = st.cfg;
    const truot = (k, t, min, max, b) => `<li><label for="cd-${k}">${t}</label><input id="cd-${k}" type="range" min="${min}" max="${max}" step="${b}" value="${c[k]}" data-in="${k}" data-k="cd-${k}"><output>${c[k]}%</output></li>`;
    const bat = (k, t, g) => `<li><span>${t}<small>${g}</small></span><button class="x-bat" role="switch" aria-checked="${!!c[k]}" aria-label="${t}" data-act="cfg" data-a="${k}" data-k="cd-${k}"><i></i></button></li>`;
    return `<ul class="x-cd">${truot('co', 'Cỡ chữ', 85, 130, 5)}${bat('dong', 'Chuyển động', 'Tắt thì hoạt cảnh diễn ngay, không rung lắc.')}${truot('nhac', 'Nhạc nền', 0, 100, 5)}${truot('am', 'Tiếng động', 0, 100, 5)}${bat('rung', 'Rung khi chạm', 'Điện thoại và máy tính bảng.')}</ul>
      <p class="x-mo">Máy tính: phím 1–6 đổi mục, Q W E R tung chiêu, Esc đóng.</p>`;
  }
  function theNoi(n, st) {
    const o = n.id === (st.ngay.noiId || 'thanhkhe');
    return `<div class="x-tn"><h3 id="x-tn-t">${n.ten}</h3><p class="x-ng ng${n.nguy}">${IC(n.nguy >= 2 ? 'set' : 'khien')}${D.nguyTen[n.nguy]}</p><p class="x-mo">${n.mo}</p>
      <p class="x-tn-di">${IC('dongho')}${o ? 'Bạn đang ở đây' : '6 ngày đi bộ'}</p>
      <div class="x-hang">${o ? nut('vao', 'Vào trong', { cls: 'chinh', dau: 1, ic: 'thanh' }) : nut('di', 'Đi tới', { a: n.id, cls: 'chinh', dau: 1, ic: 'toi' })}</div></div>`;
  }
  // hộp chung: xác nhận, đột phá, sự kiện, thắng, công trình
  function hopNoiDung(m, st) {
    if (m.k === 'xac') { const a = m.a; return { t: a.t, nd: `<p class="x-mo">${a.m}</p><div class="x-hang">${nut('dong', 'Huỷ', { cls: 'phu', dau: 1, k: 'xac-huy' })}${nut(a.act, a.ok, { a: a.arg, cls: a.nguy ? 'nguy dac' : 'chinh', k: 'xac-ok' })}</div>`, nho: 1, khongX: 1 }; }
    if (m.k === 'dotpha') {
      const n = st.nv, du = n.tuVi >= n.tuViMax, dan = st.tui.includes('dan3');
      return { t: 'Đột phá tầng ' + (n.tang + 1), nd: `<div class="x-dp">${img('it-dan-vang', 'x-dp-a', '')}<p><b>${H.tyLe()}%</b><span>tỉ lệ thành công</span></p></div>
        <ul class="x-dk">${[[du, 'Tu vi đầy', so(n.tuVi) + '/' + so(n.tuViMax)], [true, 'Tâm cảnh', n.tamCanh], [dan, 'Trúc Cơ Đan', dan ? '+30%' : 'Không có']].map(([ok, t, g]) => `<li class="${ok ? 'tot' : 'xau'}">${IC(ok ? 'dung' : 'x')}<span>${t}</span><b>${g}</b></li>`).join('')}</ul>
        <p class="x-mo">Thất bại: mất một phần tu vi và bị thương nhẹ.</p><div class="x-hang">${nut('dong', 'Để sau', { cls: 'phu', k: 'dp-huy' })}${nut('dotPhaOk', 'Đột phá', { cls: 'vang', tat: !du, dau: du, k: 'dp-ok' })}</div>` };
    }
    if (m.k === 'sk') {
      const s = D.suKien;
      return { t: s.tieuDe, khongX: 1, nd: m.a.buoc ? `<p class="x-ke">${m.a.kq}</p><div class="x-hang">${nut('dong', 'Tiếp tục', { cls: 'chinh', dau: 1, k: 'sk-tiep' })}</div>`
        : `${img('cd-nu', 'x-sk-a', 'Thiếu nữ áo xanh')}<p class="x-ke">${s.ke}</p><div class="x-sk">${s.chon.map((c, i) => `<button data-act="skChon" data-a="${i}" data-k="sk-${i}" ${c.khoa ? 'aria-disabled="true" class="khoa"' : ''} ${i === 0 ? 'data-dau' : ''}><span>${c.t}</span>${c.ghi ? `<small>${c.khoa ? IC('khoa') : ''}${c.ghi}</small>` : ''}</button>`).join('')}</div>` };
    }
    if (m.k === 'thang') return { t: 'Thắng trận', khongX: 1, nho: 1, nd: `<p class="x-mo">Sói Xám Đầu Đàn đã bị hạ.</p><div class="x-thuong"><span class="x-o x-q0">${img('it-long-vu', 'x-va')}<em>2</em><span>Lông Hạc Tuyết</span></span><span class="x-o x-q2">${img('it-be-quan', 'x-va')}<em>40</em><span>Tu vi</span></span></div><div class="x-hang">${nut('thangOk', 'Nhận phần thưởng', { cls: 'chinh', dau: 1 })}</div>` };
    if (m.k === 'ct') {
      const c = D.congTrinh.find(x => x.id === m.a);
      let r = `<p class="x-mo">${c.mo}</p><p class="x-ke">“Khách quan cần gì cứ nói.”</p>`;
      if (c.id === 'tiem' || c.id === 'y') r = `<p class="x-dem"><span>${img(A.tien, 'x-ti')}Bạn có ${H.tienChu()}</span></p><ul class="x-hb">${D.hang.map(h => { const v = D.vat[h.id]; return `<li class="x-q${v.pham}">${anhVat(h.id)}<span class="x-hb-t"><b>${v.ten}</b><small>${v.mo}</small></span><span class="x-gia">${h.gia} bạc</span>${nut('mua', 'Mua', { a: h.id, cls: 'chinh nho', k: 'mua-' + h.id })}</li>`; }).join('')}</ul>`;
      if (c.id === 'tro') r = `<p class="x-mo">Một đêm 5 bạc, hồi đầy khí huyết và linh lực.</p><div class="x-hang">${nut('nghi', 'Nghỉ một đêm', { cls: 'chinh', dau: 1 })}</div>`;
      if (c.id === 'tra') r += `<div class="x-hang">${nut('skMo', 'Nghe chuyện bàn bên', { cls: 'chinh', dau: 1 })}</div>`;
      return { t: c.ten, anh: A.ct[c.id], nd: r };
    }
    if (m.k === 'vat') return { t: '', nd: chiTiet(m.a, st), nhanId: 'x-vat-t' };
    if (m.k === 'noi') return { t: '', nd: theNoi(H.noi(m.a), st), nhanId: 'x-tn-t' };
    if (m.k === 'nvu') return { t: 'Nhiệm vụ', nd: nhiemVu() };
    return null;
  }
  const nhiemVu = () => `<ul class="x-nvu">${D.nhiemVu.map(v => `<li class="nv-${v.loai}">${IC(v.loai === 'chinh' ? 'cuon' : 'co')}<span>${v.ten}<em>${v.con}</em></span></li>`).join('')}</ul>`;
  return { nut, vach, img, oVat, chiTiet, tui, nhanVat, tuLuyen, noi, tran, caiDat, theNoi, hopNoiDung, nhiemVu, anhVat };
})();

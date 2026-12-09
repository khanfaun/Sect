// Khung chạy chung của hai bản giao diện thử:
// - chọn thiết bị (điện thoại / máy tính bảng / máy tính) MỘT LẦN, mỗi loại có bố cục riêng, không co giãn kiểu trang web
// - mỗi bố cục vẽ ở cỡ chuẩn rồi phóng to/thu nhỏ cả khối cho vừa màn (như game), cạnh dư thì nới ra
// - chồng màn: hộp mở sau nằm trên, chỉ hộp trên cùng nhận thao tác (lớp dưới bị khoá), Esc / nút Lùi đóng hộp trên cùng
// - trạng thái và các việc (mua, đeo đồ, tu luyện, đánh…) dùng chung; mỗi bản chỉ lo phần vẽ (UIV.ve, UIV.lop)
(() => {
  const D = window.DL;
  const REF = { mobile: [390, 844], tablet: [1180, 820], desktop: [1600, 900] };
  const q = new URLSearchParams(location.search);
  const thatCam = matchMedia('(pointer: coarse)').matches;
  const canhNho = Math.min(screen.width, screen.height);
  const thatSu = thatCam ? (canhNho < 700 ? 'mobile' : 'tablet') : 'desktop';
  const ep = q.get('d');
  const dev = REF[ep] ? ep : thatSu;
  const xemThu = dev !== thatSu; // ví dụ mở bản điện thoại trên máy tính: vẽ trong khung máy
  document.documentElement.dataset.dev = dev;
  if (xemThu) document.documentElement.dataset.xemthu = '';

  const luu = (() => { try { return JSON.parse(localStorage.getItem('ui-moi-cfg') || '{}'); } catch (e) { return {}; } })();
  const st = {
    dev, tab: 'map', stack: [], loc: 'tat', chonNoi: null, di: null,
    cfg: Object.assign({ co: 100, dong: 1, nhac: 60, am: 80, rung: 1 }, luu),
    nv: JSON.parse(JSON.stringify(D.nv)), tb: JSON.parse(JSON.stringify(D.trangBi)), tui: D.tui.slice(),
    sl: Object.fromEntries(Object.entries(D.vat).map(([k, v]) => [k, v.sl || 1])),
    ngay: Object.assign({}, D.ngay), trong: null, bq: { nam: 3, chay: 0, tien: 0 }, tran: null,
    nhatKy: [['Tới Thanh Khê Trấn, trọ lại nhà trọ đầu phố.', 'Năm 3 tháng 4'], ['Hạ một con sói xám ở bìa Bách Lâm.', 'Năm 3 tháng 3'], ['Đột phá Luyện Khí tầng 7.', 'Năm 3 tháng 1'], ['Nhận thư sư huynh nhờ đưa tới Vân Hà Tông.', 'Năm 2 tháng 11']].map(([t, ngay]) => ({ t, ngay, loai: '' })),
  };
  const H = {
    esc: s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])),
    so: n => typeof n === 'number' ? n.toLocaleString('vi-VN') : n,
    pt: (a, b) => Math.max(0, Math.min(100, Math.round(a / b * 100))),
    vat: id => D.vat[id], D, st,
    noi: id => D.noi.find(n => n.id === id),
    tuiLoc: () => st.tui.filter(id => st.loc === 'tat' || D.vat[id].loai === st.loc),
    dangDeo: id => Object.values(st.tb).some(o => o[1] === id),
    ngayChu: () => `Năm ${st.ngay.nam}, tháng ${st.ngay.thang} · ${st.ngay.mua} · ${st.ngay.buoi}`,
    tienChu: () => `${st.nv.vang} vàng ${st.nv.bac} bạc`,
    tyLe: () => Math.round(35 + (st.nv.tuVi >= st.nv.tuViMax ? 15 : 0) + (st.tui.includes('dan3') ? 30 : 0)),
  };
  window.H = H;

  // ---- cỡ khung: vẽ ở cỡ chuẩn, nhân hệ số cho vừa màn; chiều dư thì nới khung (không méo, không lề đen)
  const vp = document.getElementById('vp'), stage = document.getElementById('stage');
  function doCo() {
    let W = innerWidth, Hh = innerHeight;
    const [rw, rh] = REF[dev];
    if (xemThu) { // khung máy giả: giữ đúng tỉ lệ thiết bị, đặt giữa
      const k = Math.min((W - 48) / rw, (Hh - 48) / rh);
      vp.style.width = rw * k + 'px'; vp.style.height = rh * k + 'px';
      W = rw * k; Hh = rh * k;
    } else { vp.style.width = vp.style.height = ''; }
    const cs = getComputedStyle(vp);
    const iw = W - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    const ih = Hh - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
    // điện thoại: khớp bề ngang, chiều cao tuỳ máy (chỉ thu nhỏ khi màn thấp hơn 600 đơn vị); bảng, máy: vừa cả hai chiều
    const s = dev === 'mobile' ? Math.min(iw / rw, ih / 600) : Math.min(iw / rw, ih / rh);
    stage.style.width = iw / s + 'px'; stage.style.height = ih / s + 'px';
    stage.style.transform = `scale(${s})`;
    // xoay sai chiều
    const ngang = innerWidth > innerHeight;
    const sai = !xemThu && !st.boXoay && ((dev === 'mobile' && ngang) || (dev === 'tablet' && !ngang));
    document.getElementById('xoay').hidden = !sai;
  }
  addEventListener('resize', doCo);
  addEventListener('orientationchange', doCo);

  // ---- vẽ
  function ve() {
    const ae = document.activeElement, fk = ae && ae.dataset && ae.dataset.k;
    document.documentElement.style.setProperty('--co', st.cfg.co / 100);
    document.documentElement.dataset.dong = st.cfg.dong ? '1' : '0';
    let html = `<div class="lop-goc" ${st.stack.length ? 'inert' : ''}>${UIV.ve(st, dev)}</div>`;
    st.stack.forEach((m, i) => {
      const tren = i === st.stack.length - 1;
      html += `<div class="lop" data-lop="${m.k}" ${tren ? '' : 'inert'}>${UIV.lop(m, st, dev)}</div>`;
    });
    // giữ chỗ đã kéo bản đồ khi vẽ lại; lần đầu thì đặt nơi đang đứng vào giữa
    const bk = stage.querySelector('.bd-khung'); if (bk) st._cuon = [bk.scrollLeft, bk.scrollTop];
    stage.innerHTML = html;
    const bk2 = stage.querySelector('.bd-khung');
    if (bk2) {
      if (st._cuon) { bk2.scrollLeft = st._cuon[0]; bk2.scrollTop = st._cuon[1]; }
      else { const n = H.noi(st.ngay.noiId || 'thanhkhe'), sv = bk2.querySelector('svg'); bk2.scrollLeft = n.x / 1000 * sv.clientWidth - bk2.clientWidth / 2; bk2.scrollTop = n.y / 620 * sv.clientHeight - bk2.clientHeight / 2; }
    } else st._cuon = null;
    if (UIV.sau) UIV.sau(stage, st, dev);
    // giữ chỗ con trỏ bàn phím; mở hộp mới thì đặt vào nút đầu tiên của hộp
    let f = fk && stage.querySelector(`[data-k="${CSS.escape(fk)}"]:not([inert] *)`);
    if (st._moiMo) {
      const top = stage.querySelector('.lop:last-child');
      f = top && (top.querySelector('[data-dau]') || top.querySelector('button:not([disabled]),[tabindex="0"],input'));
      st._moiMo = 0;
    }
    if (st._traVe) { f = stage.querySelector(`[data-k="${CSS.escape(st._traVe)}"]`) || f; st._traVe = null; }
    if (f) f.focus({ preventScroll: true });
  }

  // ---- thông báo nổi (vùng đọc cho người dùng trình đọc màn hình)
  function bao(t, loai = '') {
    st.nhatKy.unshift({ t, loai, ngay: `Năm ${st.ngay.nam} tháng ${st.ngay.thang}` }); st.nhatKy.length = Math.min(st.nhatKy.length, 30);
    if (UIV.nhatKy) UIV.nhatKy(stage, st);
    const box = document.getElementById('bao');
    const el = document.createElement('div');
    el.className = 'bao ' + loai; el.textContent = t;
    box.append(el);
    setTimeout(() => el.classList.add('mat'), 2600);
    setTimeout(() => el.remove(), 3100);
  }
  // ---- chồng màn
  function mo(k, a) { st._tu = document.activeElement && document.activeElement.dataset.k; st.stack.push({ k, a, tu: st._tu }); st._moiMo = 1; ve(); }
  function dong() { const m = st.stack.pop(); if (m) st._traVe = m.tu; ve(); }

  // ---- các việc
  const ACT = {
    tab(t) { if (st.tran && t !== 'tran') return bao('Đang trong trận, không rời được.', 'xau'); st.tab = t; st.stack = []; ve(); },
    mo(k, a) { mo(k, a); }, dong, xoay() { st.boXoay = 1; doCo(); },
    noi(id) { if (dev === 'mobile') return mo('noi', id); st.chonNoi = st.chonNoi === id ? null : id; ve(); },
    di(id) {
      const n = H.noi(id); st.stack = []; st.chonNoi = null;
      if (n.nguy >= 3 && !st._xacNguy) { st._xacNguy = 1; return mo('xac', { t: 'Đi tới ' + n.ten + '?', m: 'Nơi này rất nguy hiểm với cảnh giới của bạn. Có thể gặp ma tu mạnh hơn nhiều.', ok: 'Vẫn đi', act: 'di', arg: id, nguy: 1 }); }
      st._xacNguy = 0;
      const tu = H.noi(st.ngay.noiId || 'thanhkhe');
      st.di = { tu, toi: n, p: 0 }; ve();
      const t0 = performance.now(), dai = st.cfg.dong ? 2400 : 300;
      const buoc = now => {
        if (!st.di) return;
        st.di.p = Math.min(1, (now - t0) / dai);
        const dot = stage.querySelector('.di-cham'); const vach = stage.querySelector('.di-con');
        if (dot) { dot.setAttribute('cx', tu.x + (n.x - tu.x) * st.di.p); dot.setAttribute('cy', tu.y + (n.y - tu.y) * st.di.p); }
        if (vach) vach.textContent = `Còn ${Math.max(0, Math.ceil((1 - st.di.p) * 6))} ngày`;
        if (st.di.p < 1) requestAnimationFrame(buoc);
        else { st.di = null; st.ngay.noi = n.ten; st.ngay.noiId = n.id; st.ngay.thang = st.ngay.thang % 12 + 1; bao('Đã tới ' + n.ten + '.'); ve(); }
      };
      requestAnimationFrame(buoc);
    },
    dung() { st.di = null; bao('Dừng lại giữa đường.'); ve(); },
    vao() { st.tab = 'noi'; st.stack = []; ve(); },
    ct(id) { const c = D.congTrinh.find(x => x.id === id); if (c.dong) return bao(c.ten + ': ' + c.mo2.toLowerCase() + '.', 'xau'); mo('ct', id); },
    mua(id) { const h = D.hang.find(x => x.id === id); mo('xac', { t: 'Mua ' + D.vat[id].ten + '?', m: `Giá ${h.gia} bạc. Bạn đang có ${H.tienChu()}.`, ok: 'Mua', act: 'muaOk', arg: id }); },
    muaOk(id) {
      const h = D.hang.find(x => x.id === id); const tong = st.nv.vang * 100 + st.nv.bac;
      st.stack.pop();
      if (tong < h.gia) { bao('Không đủ tiền.', 'xau'); return ve(); }
      if (st.tui.length >= D.tuiMax && !st.tui.includes(id)) { bao('Túi đã đầy.', 'xau'); return ve(); }
      const con = tong - h.gia; st.nv.vang = Math.floor(con / 100); st.nv.bac = con % 100;
      if (st.tui.includes(id)) st.sl[id]++; else { st.tui.push(id); st.sl[id] = 1; }
      bao('Đã mua ' + D.vat[id].ten + '.', 'tot'); ve();
    },
    loc(k) { st.loc = k; st.chonVat = null; ve(); },
    vat(id) { if (dev === 'mobile') mo('vat', id); else { st.chonVat = id; ve(); } },
    deo(id) {
      const v = D.vat[id], o = st.tb[v.o], cu = o[1];
      o[1] = id; st.tui = st.tui.filter(x => x !== id); if (cu) st.tui.push(cu);
      st.stack = st.stack.filter(m => m.k !== 'vat'); st.chonVat = cu || null;
      bao('Đã đeo ' + v.ten + '.', 'tot'); ve();
    },
    thao(o) {
      const id = st.tb[o][1]; if (!id) return;
      if (st.tui.length >= D.tuiMax) return bao('Túi đã đầy, không tháo được.', 'xau');
      st.tb[o][1] = null; st.tui.push(id); st.stack = st.stack.filter(m => m.k !== 'vat'); bao('Đã tháo ' + D.vat[id].ten + '.'); ve();
    },
    o(o) { const id = st.tb[o][1]; if (id) mo('vat', id); else { st.loc = 'trang'; st.tab = 'tui'; bao('Ô ' + st.tb[o][0].toLowerCase() + ' đang trống. Chọn đồ trong túi để đeo.'); ve(); } },
    dungVat(id) {
      const v = D.vat[id];
      if (id === 'dan1') { st.nv.kh = Math.min(st.nv.khMax, st.nv.kh + 60); }
      else if (id === 'dan2') { st.nv.tuVi = Math.min(st.nv.tuViMax, st.nv.tuVi + 80); }
      else return bao(v.ten + ': chưa dùng được trong bản thử.');
      if (--st.sl[id] <= 0) { st.tui = st.tui.filter(x => x !== id); st.stack = st.stack.filter(m => m.k !== 'vat'); st.chonVat = null; }
      bao('Đã dùng ' + v.ten + '.', 'tot'); ve();
    },
    ban(id) { mo('xac', { t: 'Bán ' + D.vat[id].ten + '?', m: 'Bán rồi không lấy lại được. Nhận 12 bạc.', ok: 'Bán', act: 'banOk', arg: id, nguy: 1 }); },
    banOk(id) {
      st.tui = st.tui.filter(x => x !== id); st.nv.bac += 12; if (st.nv.bac >= 100) { st.nv.vang++; st.nv.bac -= 100; }
      st.stack = []; st.chonVat = null; bao('Đã bán ' + D.vat[id].ten + ', nhận 12 bạc.'); ve();
    },
    bqNam(v) { st.bq.nam = Math.max(1, Math.min(10, +v)); ve(); },
    bqBatDau() {
      if (st.bq.chay) return;
      st.bq.chay = 1; st.bq.tien = 0; ve();
      const t0 = performance.now(), dai = st.cfg.dong ? 2200 : 200, nam = st.bq.nam;
      const buoc = now => {
        st.bq.tien = Math.min(1, (now - t0) / dai);
        const b = stage.querySelector('.bq-chay i'); if (b) b.style.width = st.bq.tien * 100 + '%';
        if (st.bq.tien < 1) return requestAnimationFrame(buoc);
        st.bq.chay = 0; st.nv.tuoi += nam; st.ngay.nam += nam;
        const cu = st.nv.tuVi; st.nv.tuVi = Math.min(st.nv.tuViMax, st.nv.tuVi + nam * 90);
        st.nv.ll = st.nv.llMax;
        bao(`Bế quan ${nam} năm, tu vi +${st.nv.tuVi - cu}.` + (st.nv.tuVi >= st.nv.tuViMax ? ' Đã đủ để đột phá.' : ''), 'tot'); ve();
      };
      requestAnimationFrame(buoc);
    },
    dotPha() { mo('dotpha'); },
    dotPhaOk() {
      st.stack = [];
      if (st.nv.tuVi < st.nv.tuViMax) { bao('Tu vi chưa đầy.', 'xau'); return ve(); }
      st.nv.tang = Math.min(st.nv.tangMax, st.nv.tang + 1); st.nv.tuVi = 0; st.nv.tuViMax = Math.round(st.nv.tuViMax * 1.25);
      bao('Đột phá thành công: Luyện Khí tầng ' + st.nv.tang + '.', 'tot'); ve();
    },
    tranMo() {
      st.tran = { dich: JSON.parse(JSON.stringify(D.dich)), luot: 1, log: ['Sói Xám Đầu Đàn gầm lên, lao tới.'], cd: {}, thu: 0, cho: 0 };
      st.tab = 'tran'; st.stack = []; ve();
    },
    chieu(id) {
      const T = st.tran; if (!T || T.cho) return;
      const c = D.chieu.find(x => x.id === id);
      if (c.ll > st.nv.ll) return bao('Không đủ linh lực.', 'xau');
      if (T.cd[id]) return bao('Chiêu đang hồi.', 'xau');
      st.nv.ll -= c.ll;
      if (c.sat) { const s = c.sat[0] + Math.floor(Math.random() * (c.sat[1] - c.sat[0])); T.dich.kh = Math.max(0, T.dich.kh - s); T.log.unshift(`Bạn dùng ${c.ten}, gây ${s} sát thương.`); T.danh = 'dich'; }
      if (c.thu) { T.thu = 2; T.log.unshift('Màn nước bao quanh thân, giảm sát thương 2 lượt.'); }
      if (c.hoi) { if (st.sl.dan1 <= 0) return bao('Hết đan.', 'xau'); st.sl.dan1--; st.nv.kh = Math.min(st.nv.khMax, st.nv.kh + c.hoi); T.log.unshift('Bạn uống Hồi Xuân Đan, hồi 60 khí huyết.'); }
      if (c.cd) T.cd[id] = c.cd + 1;
      Object.keys(T.cd).forEach(k => { if (--T.cd[k] <= 0) delete T.cd[k]; });
      if (T.dich.kh <= 0) { T.log.unshift('Sói Xám Đầu Đàn ngã xuống.'); T.xong = 1; ve(); return setTimeout(() => mo('thang'), st.cfg.dong ? 500 : 0); }
      T.cho = 1; ve();
      setTimeout(() => {
        if (!st.tran) return;
        let s = 14 + Math.floor(Math.random() * 14); if (T.thu) { s = Math.round(s / 2); T.thu--; }
        st.nv.kh = Math.max(1, st.nv.kh - s); T.log.unshift(`Sói Xám cắn trả, bạn mất ${s} khí huyết.`); T.danh = 'ta';
        T.luot++; T.cho = 0; ve();
      }, st.cfg.dong ? 650 : 50);
    },
    chay() { mo('xac', { t: 'Bỏ chạy?', m: 'Có ba phần mười bị đuổi kịp và mất thêm khí huyết.', ok: 'Bỏ chạy', act: 'chayOk', nguy: 1 }); },
    chayOk() { st.tran = null; st.tab = 'map'; st.stack = []; bao('Bạn chạy thoát vào rừng.'); ve(); },
    thangOk() { st.tran = null; st.tab = 'map'; st.stack = []; if (st.tui.length < D.tuiMax) { st.tui.push('lieu3'); } st.sl.lieu3 = (st.sl.lieu3 || 0) + 2; bao('Nhận 2 Lông Hạc Tuyết, 40 tu vi.', 'tot'); st.nv.tuVi = Math.min(st.nv.tuViMax, st.nv.tuVi + 40); ve(); },
    skMo() { mo('sk', { buoc: 0 }); },
    skChon(i) {
      const c = D.suKien.chon[i]; if (c.khoa) return;
      if (i === 0) { st.sl.dan1--; }
      st.stack[st.stack.length - 1] = { k: 'sk', a: { buoc: 1, kq: c.kq } }; st._moiMo = 1; ve();
    },
    cfg(k, v) {
      st.cfg[k] = k === 'dong' || k === 'rung' ? (st.cfg[k] ? 0 : 1) : +v;
      try { localStorage.setItem('ui-moi-cfg', JSON.stringify(st.cfg)); } catch (e) {}
      ve();
    },
    nghi() { st.nv.kh = st.nv.khMax; st.nv.ll = st.nv.llMax; st.nv.bac = Math.max(0, st.nv.bac - 5); st.stack = []; bao('Nghỉ một đêm ở nhà trọ: hồi đầy khí huyết và linh lực, trả 5 bạc.', 'tot'); ve(); },
  };
  Object.assign(ACT, UIV.act || {});
  window.ACT = ACT;

  // ---- bấm: mọi nút mang data-act (+ data-a); thanh trượt dùng data-in
  stage.addEventListener('click', e => {
    const b = e.target.closest('[data-act]'); if (!b || b.disabled || b.getAttribute('aria-disabled') === 'true') return;
    if (b.dataset.act === 'nen' && e.target !== b) return; // bấm nền mờ ngoài hộp mới đóng
    const f = ACT[b.dataset.act === 'nen' ? 'dong' : b.dataset.act];
    if (f) { if (st.cfg.rung && navigator.vibrate && dev !== 'desktop') try { navigator.vibrate(8); } catch (x) {} f(b.dataset.a, b.dataset.b); }
  });
  stage.addEventListener('input', e => { const t = e.target; if (t.dataset.in === 'bq') { st.bq.nam = +t.value; const o = stage.querySelector('.bq-so'); if (o) o.textContent = t.value; } });
  stage.addEventListener('change', e => { const t = e.target; if (t.dataset.in === 'bq') ACT.bqNam(t.value); else if (t.dataset.in) ACT.cfg(t.dataset.in, t.value); });
  // phím: Esc đóng hộp trên cùng; máy tính có phím tắt từng mục
  const PHIM = { 1: 'map', 2: 'nhanvat', 3: 'tui', 4: 'tuluyen', 5: 'noi', 6: 'caidat', m: 'map', c: 'nhanvat', i: 'tui', b: 'tuluyen' };
  addEventListener('keydown', e => {
    if (e.key === 'Escape') { if (st.stack.length) { e.preventDefault(); dong(); } else if (!['map', 'tran'].includes(st.tab)) { st._traVe = 'dh-' + st.tab; ACT.tab('map'); } return; }
    if (e.target.tagName === 'INPUT' && e.target.type !== 'range') return;
    const P = UIV.phim || PHIM, v = P[e.key.toLowerCase()];
    if (dev === 'desktop' && !st.stack.length && !e.ctrlKey && !e.metaKey && !e.altKey && v) { if (v === 'nvu') mo('nvu'); else ACT.tab(v); }
  });
  // chặn phóng to khi chạm hai lần / chụm tay trên thiết bị cảm ứng (game, không phải trang đọc)
  document.addEventListener('gesturestart', e => e.preventDefault());

  window.KHUNG = { st, ve, bao, mo, dong, dev, REF };
  doCo(); ve();
})();

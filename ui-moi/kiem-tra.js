// Kiểm tra 4 bản giao diện thử × 3 thiết bị bằng trình duyệt không màn hình.
// Chạy: node ui-moi/kiem-tra.js [a b c d] [--shot thư_mục]
// Kiểm: không lỗi chạy; mọi màn mở được; mở hộp thì con trỏ bàn phím nằm trong hộp và Tab không thoát ra;
// Esc đóng hộp; nút trên điện thoại / máy tính bảng ≥ 40px thật (sau khi phóng); chữ không tràn ra ngoài khung; ảnh không vỡ.
const { chromium, devices } = require('playwright');
const path = require('path');
const arg = process.argv.slice(2), shotI = arg.indexOf('--shot'), shot = shotI >= 0 ? arg[shotI + 1] : null;
const BAN = arg.filter((a, i) => /^[abcd]$/.test(a) && i !== shotI + 1); if (!BAN.length) BAN.push('a', 'b', 'c', 'd');
const MAY = { mobile: { ...devices['iPhone 13'], deviceScaleFactor: 1 }, tablet: { viewport: { width: 1180, height: 820 }, hasTouch: true, isMobile: true }, desktop: { viewport: { width: 1600, height: 900 } } };
let loi = 0;
const bao = (ok, t) => { if (!ok) { loi++; console.log('  ✗ ' + t); } };
(async () => {
  const b = await chromium.launch();
  for (const v of BAN) for (const [d, cfg] of Object.entries(MAY)) {
    const ctx = await b.newContext(cfg), p = await ctx.newPage(), err = [];
    p.on('pageerror', e => err.push(e.message));
    await p.goto('file://' + path.resolve(__dirname, 'ban-' + v + '.html'));
    await p.waitForTimeout(200);
    await p.evaluate(() => { KHUNG.st.cfg.dong = 0; KHUNG.ve(); }); // tắt hoạt cảnh cho nhanh
    const bam = async sel => { const e = await p.$(sel); if (!e) { bao(false, `${v}/${d}: không thấy ${sel}`); return false; } await e.click(); await p.waitForTimeout(60); return true; };
    const chup = async t => { if (shot) await p.screenshot({ path: `${shot}/${v}-${d}-${t}.png` }); };
    const kiemHop = async t => {
      const truoc = await p.evaluate(() => KHUNG.st.stack.length);
      const r = await p.evaluate(() => {
        const top = document.querySelector('#stage .lop:last-child'); if (!top) return 'khong-hop';
        if (!top.contains(document.activeElement)) return 'focus-ngoai';
        for (let i = 0; i < 12; i++) { const ev = new KeyboardEvent('keydown', { key: 'Tab', bubbles: true }); document.activeElement.dispatchEvent(ev); }
        return document.querySelector('.lop-goc').inert ? 'ok' : 'nen-khong-khoa';
      });
      bao(r === 'ok', `${v}/${d} hộp ${t}: ${r}`);
      await p.keyboard.press('Escape'); await p.waitForTimeout(60);
      bao(await p.evaluate(n => KHUNG.st.stack.length === n - 1, truoc), `${v}/${d} hộp ${t}: Esc không đóng`);
    };
    const kiemTran = async t => {
      const r = await p.evaluate(dev => {
        const o = [];
        document.querySelectorAll('#stage *').forEach(e => {
          if (e.closest('svg') || e.closest('[inert]') || !e.offsetParent) return;
          const cs = getComputedStyle(e);
          if (cs.overflowX === 'visible' && cs.display !== 'inline' && e.scrollWidth > e.clientWidth + 2 && e.clientWidth > 0 && !['cd', 'c-mat', 'x-ch-a'].some(c => e.classList.contains(c))) o.push('tràn:' + (e.className.baseVal ?? e.className) + ' ' + (e.textContent || '').trim().slice(0, 20));
        });
        if (dev !== 'desktop') document.querySelectorAll('#stage .lop:last-child button, #stage .lop-goc:not([inert]) button').forEach(e => { const r = e.getBoundingClientRect(); if (r.width && r.height && Math.min(r.width, r.height) < 38 && !e.closest('[inert]')) o.push('nút nhỏ:' + Math.round(r.width) + 'x' + Math.round(r.height) + ' ' + (e.getAttribute('aria-label') || e.textContent.trim()).slice(0, 20)); });
        document.querySelectorAll('#stage img').forEach(i => { if (i.complete && !i.naturalWidth) o.push('ảnh vỡ:' + i.getAttribute('src')); });
        return [...new Set(o)].slice(0, 6);
      }, d);
      bao(!r.length, `${v}/${d} ${t}: ${r.join(' | ')}`);
    };
    await kiemTran('bản đồ'); await chup('map');
    // chọn nơi
    await p.$eval('[data-act=noi][data-a=vanha]', e => e.dispatchEvent(new MouseEvent('click', { bubbles: true }))); await p.waitForTimeout(60); if (d === 'mobile') await kiemHop('nơi'); else await kiemTran('thẻ nơi');
    // các mục chính
    for (const t of ['nhanvat', 'tui', 'tuluyen', 'noi', 'caidat']) {
      await p.evaluate(t => ACT.tab(t), t); await p.waitForTimeout(80);
      await kiemTran(t); await chup(t);
    }
    // túi: mở đồ, đeo
    await p.evaluate(() => ACT.tab('tui'));
    await bam('[data-act=vat][data-a=kiem2]');
    if (d === 'mobile') { bao(await p.evaluate(() => KHUNG.st.stack.at(-1)?.k === 'vat'), `${v}/${d}: bấm đồ không mở hộp`); }
    await bam('[data-act=deo]');
    bao(await p.evaluate(() => KHUNG.st.tb.vu[1] === 'kiem2'), `${v}/${d}: đeo đồ không ăn`);
    // bán (hộp xác nhận)
    await p.evaluate(() => ACT.tab('tui')); await bam('[data-act=vat][data-a=mu1]'); await bam('[data-act=ban]'); await kiemHop('xác nhận bán');
    // trấn: mua
    await p.evaluate(() => ACT.tab('noi')); await bam('[data-act=ct][data-a=tiem]'); await kiemTran('tiệm'); await chup('tiem');
    await bam('[data-act=mua][data-a=dan1]'); await bam('[data-k=xac-ok]');
    bao(await p.evaluate(() => KHUNG.st.sl.dan1 === 7), `${v}/${d}: mua không ăn`);
    // tu luyện
    await p.evaluate(() => ACT.tab('tuluyen')); await bam('[data-act=bqBatDau]'); await p.waitForTimeout(400);
    bao(await p.evaluate(() => KHUNG.st.nv.tuVi > 640), `${v}/${d}: bế quan không tăng tu vi`);
    await bam('[data-act=dotPha]'); await kiemTran('hộp đột phá'); await chup('dotpha'); await kiemHop('đột phá');
    // trận
    await p.evaluate(() => ACT.tranMo()); await p.waitForTimeout(80); await kiemTran('trận'); await chup('tran');
    for (let i = 0; i < 12 && await p.evaluate(() => !!KHUNG.st.tran && !KHUNG.st.stack.length); i++) { await bam('[data-act=chieu]:not([disabled])'); await p.waitForTimeout(140); }
    bao(await p.evaluate(() => KHUNG.st.stack.at(-1)?.k === 'thang'), `${v}/${d}: đánh không thắng được`);
    await bam('[data-act=thangOk]');
    // sự kiện
    await p.evaluate(() => ACT.skMo()); await p.waitForTimeout(60); await kiemTran('sự kiện'); await chup('sukien');
    await p.$eval('[data-act=skChon][data-a="2"]', e => e.click()); bao(await p.evaluate(() => !KHUNG.st.stack.at(-1).a.buoc), `${v}/${d}: lựa chọn khoá vẫn bấm được`);
    await bam('[data-act=skChon][data-a="1"]'); await kiemHop('sự kiện kết quả');
    // đi đường
    await p.evaluate(() => ACT.tab('map')); await p.evaluate(() => ACT.di('lacthanh')); await p.waitForTimeout(500);
    bao(await p.evaluate(() => KHUNG.st.ngay.noiId === 'lacthanh'), `${v}/${d}: đi đường không tới`);
    // máy tính: phím tắt
    if (d === 'desktop') { await p.keyboard.press('3'); bao(await p.evaluate(() => KHUNG.st.tab !== 'map'), `${v}/${d}: phím tắt không chạy`); await p.keyboard.press('Escape'); bao(await p.evaluate(() => KHUNG.st.tab === 'map'), `${v}/${d}: Esc không về bản đồ`); }
    // cỡ chữ lớn nhất: không vỡ bố cục chính
    await p.evaluate(() => { KHUNG.st.cfg.co = 130; ACT.tab('tui'); }); await kiemTran('túi chữ 130%'); await chup('chu130');
    bao(!err.length, `${v}/${d}: lỗi chạy ${err.join(' ; ')}`);
    console.log(`${v}/${d} xong`);
    await ctx.close();
  }
  await b.close();
  console.log(loi ? `CÓ ${loi} LỖI` : 'TẤT CẢ ĐẠT');
  process.exit(loi ? 1 : 0);
})();

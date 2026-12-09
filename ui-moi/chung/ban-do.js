// Bản đồ vẽ bằng SVG (dùng chung hình đất; màu, nét, dấu địa điểm do từng bản quyết định).
window.veBanDo = (st, o) => {
  const D = DL;
  const nui = (x, y, s) => `<path class="bd-nui" d="M${x - 30 * s} ${y}l${18 * s} ${-34 * s} ${10 * s} ${14 * s} ${12 * s} ${-26 * s} ${20 * s} ${46 * s}z"/>`;
  const cay = (x, y) => `<path class="bd-cay" d="M${x} ${y}l-7 0 7-16 7 16zM${x} ${y}v5"/>`;
  let dat = `
    <path class="bd-bien" d="M0 470 C120 450 160 520 260 560 S420 640 520 620 L0 620z M840 620 C880 560 960 540 1000 520 L1000 620z"/>
    <path class="bd-dat" d="M0 0H1000V520C960 540 880 560 840 620H520C420 640 360 580 260 560S120 450 0 470z"/>
    <path class="bd-song" d="M300 0 C320 90 380 140 400 220 S470 330 440 400 S500 520 560 620"/>
    <path class="bd-duong" d="M260 170 L430 330 L640 250 M430 330 L200 430 M640 250 L760 430 M640 250 L880 150"/>
    <g>${[[110, 120, 1.3], [170, 90, .9], [560, 120, 1.1], [820, 300, 1.4], [880, 380, 1], [720, 520, 1.2], [930, 260, .8], [380, 90, .8]].map(a => nui(...a)).join('')}</g>
    <g>${[[160, 400], [185, 420], [215, 395], [240, 450], [175, 455], [700, 380], [330, 470], [355, 490]].map(a => cay(...a)).join('')}</g>
    <text class="bd-khu" x="470" y="470">TRUNG CHÂU</text>`;
  if (o.anh) dat = `<image href="anh/${o.anh}.webp" x="0" y="0" width="1000" height="620" preserveAspectRatio="xMidYMid slice"/><path class="bd-duong" d="M260 170 L430 330 L640 250 M430 330 L200 430 M640 250 L760 430 M640 250 L880 150"/>`;
  if (st.di) dat += `<line class="di-vach" x1="${st.di.tu.x}" y1="${st.di.tu.y}" x2="${st.di.toi.x}" y2="${st.di.toi.y}"/><circle class="di-cham" r="7" cx="${st.di.tu.x}" cy="${st.di.tu.y}"/>`;
  const noi = D.noi.map(n => {
    const o2 = n.id === (st.ngay.noiId || 'thanhkhe'), chon = st.chonNoi === n.id;
    return `<g class="bd-noi ng${n.nguy}${o2 ? ' dang' : ''}${chon ? ' chon' : ''}" transform="translate(${n.x} ${n.y})" role="button" tabindex="0" data-act="noi" data-a="${n.id}" data-k="noi-${n.id}" aria-label="${n.ten}, ${D.nguyTen[n.nguy]}${o2 ? ', bạn đang ở đây' : ''}">${o.dau(n, o2, chon)}</g>`;
  }).join('');
  return `<svg class="bd" viewBox="0 0 1000 620" preserveAspectRatio="xMidYMid slice" role="group" aria-label="Bản đồ Trung Châu">${dat}${noi}</svg>`;
};
// phím Enter / cách trên các phần tử role=button không phải <button>
addEventListener('keydown', e => {
  const t = e.target;
  if ((e.key === 'Enter' || e.key === ' ') && t.getAttribute && t.getAttribute('role') === 'button' && t.tagName !== 'BUTTON') { e.preventDefault(); t.dispatchEvent(new MouseEvent('click', { bubbles: true })); }
});
// kéo bản đồ bằng chuột (cảm ứng đã có cuộn sẵn của trình duyệt); kéo quá 5px thì không tính là bấm
(() => {
  let k = null, keo = 0;
  addEventListener('pointerdown', e => {
    const b = e.pointerType === 'mouse' && e.button === 0 && e.target.closest && e.target.closest('.bd-khung');
    if (b) { k = { b, x: e.clientX, y: e.clientY, l: b.scrollLeft, t: b.scrollTop }; keo = 0; }
  });
  addEventListener('pointermove', e => {
    if (!k) return;
    const s = k.b.getBoundingClientRect().width / k.b.offsetWidth || 1, dx = (e.clientX - k.x) / s, dy = (e.clientY - k.y) / s;
    if (Math.abs(dx) + Math.abs(dy) > 5) { keo = 1; k.b.style.cursor = 'grabbing'; }
    if (keo) { k.b.scrollLeft = k.l - dx; k.b.scrollTop = k.t - dy; }
  });
  addEventListener('pointerup', () => { if (k) k.b.style.cursor = ''; k = null; });
  addEventListener('click', e => { if (keo) { e.stopPropagation(); e.preventDefault(); keo = 0; } }, true);
})();

// Cảnh bên trong một nơi có dân / tông môn (người dùng 2026-11-30): nền tranh 16:9 + công trình đứng trên các bệ cố định.
// Nền và công trình theo bộ: 5 đại khu vực (tc, dh, nt, tl, bn) cho thành / trấn; tông môn chính đạo (chinh) / ma đạo (ma).
// Ảnh: src/assets/ui/cn-nen-<bộ>-<bố cục>.webp, cn-<bộ>-<khoá>.webp (tools/canh-dd.py xuat). Chỗ đặt: CN_SLOT (khớp SLOT trong canh-dd.py).
// Dải trên cùng (.cn-npc) để trống cho danh sách NPC có mặt. Điện thoại (không có data-pc): cảnh DỌC 2:3, nền cn-nen-<bộ>-<bố cục>-doc, chỗ đặt CN_SLOT_DOC, vuốt dọc để xem.
// Tên công trình chữ ngang, dưới chân ảnh (người dùng 2026-12-08, cả tông môn).
import { useLayoutEffect, useRef } from 'react';
import { PS } from '../html';
import { tip } from '../chung';
import { I } from '../giao-dien/anh';
import { anhCongTrinh } from '../giao-dien/cong-trinh';
import { nhaChu, evTheoNha } from './nha-chu';

export const CN_SLOT = {
  tran: [[.50, .52, .20], [.24, .60, .16], [.76, .58, .16], [.12, .82, .15], [.38, .80, .15], [.62, .82, .15], [.88, .80, .14], [.30, .40, .13], [.70, .40, .13]],
  thanh: [[.50, .44, .20], [.22, .50, .15], [.78, .48, .15], [.10, .70, .14], [.34, .68, .15], [.62, .70, .15], [.88, .68, .14], [.20, .90, .14], [.44, .92, .15], [.68, .92, .14], [.90, .92, .12], [.36, .36, .12], [.64, .34, .12]],
  tong: [[.50, .34, .20], [.24, .42, .15], [.76, .40, .15], [.10, .62, .13], [.34, .60, .14], [.62, .62, .14], [.88, .58, .13], [.18, .86, .14], [.42, .88, .14], [.66, .90, .14], [.88, .86, .12], [.08, .32, .10], [.92, .28, .10]],
};
// điện thoại: bố cục dọc, cùng thứ tự chỗ như CN_SLOT (khớp SLOT_DOC trong canh-dd.py)
export const CN_SLOT_DOC = {
  tran: [[.50, .30, .42], [.22, .47, .34], [.78, .47, .34], [.17, .66, .30], [.50, .68, .30], [.83, .66, .30], [.50, .88, .32], [.17, .24, .26], [.83, .24, .26]],
  thanh: [[.50, .27, .40], [.20, .41, .32], [.80, .41, .32], [.17, .57, .30], [.50, .56, .30], [.83, .57, .30], [.17, .73, .30], [.50, .74, .30], [.83, .73, .30], [.28, .91, .30], [.72, .91, .30], [.15, .21, .24], [.85, .21, .24]],
  tong: [[.50, .25, .40], [.22, .39, .32], [.78, .39, .32], [.17, .56, .30], [.50, .55, .30], [.83, .56, .30], [.83, .90, .26], [.17, .73, .28], [.50, .90, .30], [.83, .73, .28], [.17, .90, .26], [.14, .19, .24], [.86, .19, .24]],
};
const laDoc = () => typeof document !== 'undefined' && !document.documentElement.hasAttribute('data-pc');
const BO_KV = ['tc', 'dh', 'nt', 'tl', 'bn'];
// tông môn: công trình -> chỗ (chỉ số trong CN_SLOT.tong)
const TONG_CHO = { nghisu: 0, tangkinh: 1, tubao: 2, nhiemvu: 4, danphong: 3, luyenkhi: 5, lieuthuong: 6, tinhthat: 11, dienvo: 9, linhdien: 7, huyettri: 7, linhthu: 10, luyenhon: 10, sonmon: 8, truyen: 12 };
// việc ở thành trấn -> ảnh công trình theo bộ (việc không có ảnh riêng thì dùng ảnh cũ)
const CT_ANH = new Set(['inn', 'tea', 'tuu', 'board', 'taphoa', 'laibuon', 'tram', 'camdo', 'vay', 'shop', 'doilt', 'ghost', 'amhoi', 'loidai', 'thuongcac', 'quanphu', 'truyen']);
const CHINH = ['quanphu', 'shop', 'board', 'thuongcac', 'tea', 'inn', 'taphoa'];

export function laCanhNoi(n) { return !!n && (n.type === 'tong' || PS.isTownT(n.type) || PS.isThanhT(n.type)); }
function boCuc(n) { return n.type === 'tong' ? 'tong' : PS.isThanhT(n.type) ? 'thanh' : 'tran'; }
function boOf(n) { if (n.type === 'tong') { const s = PS.tmSect(n); return PS.tmMa(s) ? 'ma' : 'chinh'; } return BO_KV[PS.idReg(n.id)] || 'tc'; }
const anh = (k, alt) => I(k) || (alt ? I(alt) : '');

// một công trình: ảnh đứng trên bệ, tên chữ ngang dưới chân
// ev: chỉ số sự kiện trước mắt đang ở công trình này -> dấu chấm than đỏ trên mái, bấm vào là vào sự kiện (evGo)
// them: có nhiệm vụ / người / chuyện lớn gửi vào công trình -> dấu chấm than vàng (bấm công trình là thấy)
function CT({ st, src, ten, sub, act, arg, dis, on, w, cao, ev, evTen, them }) {
  const co = ev != null;
  return (
    <button className={'cn-ct' + (dis && !co ? ' dis' : '') + (on ? ' on' : '') + (co ? ' co-ev' : '')} style={st} data-act={act} data-arg={arg} disabled={!!dis && !co} {...tip(ten + (sub ? '\n' + sub : ''))}>
      {co && <span className="cn-ex" data-act="evGo" data-arg={ev} {...tip(evTen || 'Có chuyện đang xảy ra')}>!</span>}
      {!co && them && <span className="cn-ex vang" {...tip(them)}>!</span>}
      <img src={src} alt="" draggable="false" style={{ width: w, maxHeight: cao }} />
      <span className="cn-ten">{ten}</span>
    </button>
  );
}
const LOAI = ['bq1', 'bq3', 'explore', 'xk', 'bt'];
// mọi việc của nơi này theo nhóm (giống DiaDiem): [[việc, tên nhóm]]
export function viecCua(n) {
  const acts = PS.placeActs(n).filter(a => !LOAI.includes(a.a)), by = k => acts.find(a => a.a === k);
  return PS.PGROUP.flatMap(([name, ks]) => ks.map(by).filter(Boolean).map(a => [a, name]));
}
// việc lẻ gửi vào công trình nào: { khoá công trình: [[việc, nhóm]] }
export function viecGui(n, all, co, chinh) {
  const out = {}; for (const x of chiaViec(n, all)[1]) { const h = nhaChu(n, x[0].a, co, chinh); (out[h] || (out[h] = [])).push(x); } return out;
}
// công trình đang hiện trên cảnh (khoá) và công trình chính
export function congTrinhCo(n, all) {
  const co = n.type === 'tong' ? PS.tmCongTrinh(n).map(c => c.k) : chiaViec(n, all)[0].map(([a]) => a.a);
  if (n.type !== 'tong') { const ck = CHINH.find(k => co.includes(k)); if (ck) co.sort((x, y) => (y === ck) - (x === ck)); }
  return [co, n.type === 'tong' ? (co.includes('nghisu') ? 'nghisu' : co[0]) : co[0]];
}

// nhiệm vụ cần làm ở đây, người đang dừng chân, chuyện lớn (người dùng 2026-12-08: bảng lời kể chỉ còn lời kể)
// -> gửi vào công trình hợp lý: { khoá công trình: [dòng việc] }
export function viecThem(n, co, chinh) {
  const r = PS.G.run, w = PS.W(), out = {}, add = (h, x) => (out[h] || (out[h] = [])).push(x);
  const chon = L => L.find(h => co.includes(h)) || chinh, tong = n.type === 'tong';
  for (const q of r.quests.filter(q => q.state === 'open' && q.node === n.id))
    add(tong ? chon(['nhiemvu', 'nghisu']) : chon(['board', 'quanphu', 'tea', 'inn']), { k: 'q' + q.id, t: q.kind === 'den' ? 'Giao tận tay' : 'Lùng tìm mục tiêu', d: q.text, act: 'qDo', arg: q.id, ex: 1 });
  for (const e of PS.entsHere(r.region).filter(e => e.to == null && e.at === n.id))
    add(tong ? chon(['sonmon', 'nghisu']) : chon(['tea', 'inn', 'tuu']), { k: 'e' + e.id, t: 'Gặp ' + e.name, d: PS.ENT_T[e.type].n + ' đang dừng chân ở đây, rời đi sau ' + PS.durH(Math.max(1, e.until - w.t)), act: 'meet', arg: e.id, ex: 1 });
  const acts = PS.placeActs(n);
  for (const a of PS.PNOW.map(k => acts.find(x => x.a === k)).filter(a => a && !LOAI.includes(a.a)))
    add(chinh, { k: 'b' + a.a, t: PS.PL_N[a.a] || a.l, d: a.tip, act: 'cnPact', arg: a.a, ex: 1 });
  return out;
}

export function CanhNoi({ n, all, sc }) {
  const doc = laDoc(), bc = boCuc(n), bo = boOf(n), S = (doc ? CN_SLOT_DOC : CN_SLOT)[bc], ref = useRef(null);
  const nen = doc ? anh('cn-nen-' + bo + '-' + bc + '-doc', 'cn-nen-tc-' + bc + '-doc') : anh('cn-nen-' + bo + '-' + bc, 'cn-nen-tc-' + bc);
  let ds = [];
  if (n.type === 'tong') {
    ds = PS.tmCongTrinh(n).map(c => ({ c, i: TONG_CHO[c.k] }));
  } else {
    const L = chiaViec(n, all)[0].map(([a, nhom]) => ({ a, nhom }));
    const ck = CHINH.find(k => L.some(x => x.a.a === k));
    L.sort((x, y) => (y.a.a === ck) - (x.a.a === ck));
    ds = L.slice(0, S.length).map((x, i) => ({ ...x, i }));
  }
  // công trình đang có -> nhận việc lẻ và sự kiện trước mắt
  const [co, chinh] = congTrinhCo(n, all), gui = viecGui(n, all, co, chinh), evs = evTheoNha(n, co), evL = PS.nodeEvs(n) || [];
  const th = viecThem(n, co, chinh);
  const evOf = k => evs[k] ? { ev: evs[k][0], evTen: (PS.EVMAP[evL[evs[k][0]]] || {}).n } : th[k] ? { them: th[k].map(x => x.t).join('\n') } : {};
  // vừa vào: về đầu cảnh (công trình chính ở trên)
  useLayoutEffect(() => { const el = ref.current; if (el) el.scrollTop = 0; }, [n.id]);
  return (
    <div className={'cn-wrap' + (doc ? ' cn-doc' : '')} ref={ref}>
      <div className={'cn-canh cn-' + bo} style={{ backgroundImage: nen ? `url(${nen})` : undefined }}>
        <div className="cn-npc" aria-hidden="true"></div>
        {ds.slice().sort((p, q) => (S[p.i] || [0, 1])[1] - (S[q.i] || [0, 1])[1]).map(({ c, a, nhom, i }) => {
          const [x, y, w] = S[i] || S[S.length - 1];
          const st = { left: (x * 100) + '%', top: (y * 100) + '%', width: (w * 100) + '%' };
          const cao = 'calc(' + Math.round((doc ? Math.min(.14, y - .11) : Math.min(bc === 'tran' && (i === 1 || i === 2) ? .19 : .28, y - .19)) * 1000) / 10 + ' * 1cqh)';   // không cao quá dải NPC, không che hàng trên (chừa chỗ tên dưới chân hàng trên)
          if (c) return <CT key={c.k} cao={cao} st={st} src={anh('cn-' + bo + '-' + c.k, 'bd-chinh-dien')} ten={c.ten} sub={c.ai} act="tmCt" arg={c.k} on={PS.UI.modal && PS.UI.modal.b === c.k} w="88%" {...evOf(c.k)} />;
          const src = CT_ANH.has(a.a) ? anh('cn-' + bo + '-' + a.a, anhCongTrinh(a.a, nhom).ten) : anhCongTrinh(a.a, nhom).src;
          const ten = PS.PL_N[a.a] || PS.VENUE_N[a.a] || a.l;
          const them = gui[a.a];   // mọi công trình: bấm mở hộp chung (KhungCT), có việc gửi thêm thì liệt kê ở cuối hộp
          return <CT key={a.a} cao={cao} st={st} src={src} ten={ten} sub={them ? 'Còn có: ' + them.map(([v]) => PS.PL_N[v.a] || PS.VENUE_N[v.a] || v.l).join(', ') : a.tip} act="cnCt" arg={a.a} dis={a.dis && !them && !th[a.a]}
            on={PS.UI.ctMo === a.a && !!PS.UI.modal} w={CT_ANH.has(a.a) ? '88%' : '45%'} {...evOf(a.a)} />;
        })}
      </div>
    </div>
  );
}
// chia việc: [việc có công trình trên cảnh, việc lẻ (cơ duyên, đất đai…) hiện thành hàng nút nhỏ dưới cảnh]
// chỉ việc có ảnh công trình theo bộ mới đứng trên cảnh
export function chiaViec(n, all) {
  if (n.type === 'tong') { const giu = new Set(PS.tmCongTrinh(n).flatMap(c => c.viec)); return [[], all.filter(([a]) => !giu.has(a.a))]; }
  const UU = ['truyen', 'quanphu', 'shop', 'board', 'inn', 'tea', 'taphoa', 'tram'];
  const nha = all.filter(([a]) => CT_ANH.has(a.a)).sort((x, y) => (UU.indexOf(x[0].a) + 1 || 99) - (UU.indexOf(y[0].a) + 1 || 99)), le = all.filter(x => !nha.includes(x));
  const S = (laDoc() ? CN_SLOT_DOC : CN_SLOT)[boCuc(n)].length; return [nha.slice(0, S), le.concat(nha.slice(S))];
}

// Cảnh bên trong một nơi có dân / tông môn (người dùng 2026-11-30): nền tranh 16:9 + công trình đứng trên các bệ cố định.
// Nền và công trình theo bộ: 5 đại khu vực (tc, dh, nt, tl, bn) cho thành / trấn; tông môn chính đạo (chinh) / ma đạo (ma).
// Ảnh: src/assets/ui/cn-nen-<bộ>-<bố cục>.webp, cn-<bộ>-<khoá>.webp (tools/canh-dd.py xuat). Chỗ đặt: CN_SLOT (khớp SLOT trong canh-dd.py).
// Dải trên cùng (.cn-npc) để trống cho danh sách NPC có mặt. Điện thoại (màn dọc): cảnh giữ tỉ lệ 16:9 theo chiều cao, vuốt ngang để xem.
import { useLayoutEffect, useRef } from 'react';
import { PS } from '../html';
import { tip } from '../chung';
import { I } from '../giao-dien/anh';
import { anhCongTrinh } from '../giao-dien/cong-trinh';

export const CN_SLOT = {
  tran: [[.50, .52, .20], [.24, .60, .16], [.76, .58, .16], [.12, .82, .15], [.38, .80, .15], [.62, .82, .15], [.88, .80, .14], [.30, .40, .13], [.70, .40, .13]],
  thanh: [[.50, .44, .20], [.22, .50, .15], [.78, .48, .15], [.10, .70, .14], [.34, .68, .15], [.62, .70, .15], [.88, .68, .14], [.20, .90, .14], [.44, .92, .15], [.68, .92, .14], [.90, .92, .12], [.36, .36, .12], [.64, .34, .12]],
  tong: [[.50, .34, .20], [.24, .42, .15], [.76, .40, .15], [.10, .62, .13], [.34, .60, .14], [.62, .62, .14], [.88, .58, .13], [.18, .86, .14], [.42, .88, .14], [.66, .90, .14], [.88, .86, .12], [.08, .32, .10], [.92, .28, .10]],
};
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

// một công trình: ảnh đứng trên bệ, tên (tông môn: viết dọc)
function CT({ st, src, ten, sub, act, arg, doc, dis, on, w }) {
  return (
    <button className={'cn-ct' + (doc ? ' doc' : '') + (dis ? ' dis' : '') + (on ? ' on' : '')} style={st} data-act={act} data-arg={arg} disabled={!!dis} {...tip(ten + (sub ? '\n' + sub : ''))}>
      <img src={src} alt="" draggable="false" style={{ width: w }} />
      <span className="cn-ten">{ten}</span>
    </button>
  );
}

export function CanhNoi({ n, all, sc }) {
  const bc = boCuc(n), bo = boOf(n), S = CN_SLOT[bc], ref = useRef(null);
  const nen = anh('cn-nen-' + bo + '-' + bc, 'cn-nen-tc-' + bc);
  let ds = [];
  if (n.type === 'tong') {
    ds = PS.tmCongTrinh(n).map(c => ({ c, i: TONG_CHO[c.k] }));
  } else {
    const L = chiaViec(n, all)[0].map(([a, nhom]) => ({ a, nhom }));
    const ck = CHINH.find(k => L.some(x => x.a.a === k));
    L.sort((x, y) => (y.a.a === ck) - (x.a.a === ck));
    ds = L.slice(0, S.length).map((x, i) => ({ ...x, i }));
  }
  // vừa vào: cuộn ngang tới công trình chính (điện thoại)
  useLayoutEffect(() => { const el = ref.current; if (el && el.scrollWidth > el.clientWidth) el.scrollLeft = (el.scrollWidth - el.clientWidth) / 2; }, [n.id]);
  return (
    <div className="cn-wrap" ref={ref}>
      <div className={'cn-canh cn-' + bo} style={{ backgroundImage: nen ? `url(${nen})` : undefined }}>
        <div className="cn-npc" aria-hidden="true"></div>
        {ds.map(({ c, a, nhom, i }) => {
          const [x, y, w] = S[i] || S[S.length - 1];
          const st = { left: (x * 100) + '%', top: (y * 100) + '%', width: (w * 100) + '%' };
          if (c) return <CT key={c.k} st={st} src={anh('cn-' + bo + '-' + c.k, 'bd-chinh-dien')} ten={c.ten} sub={c.ai} act="tmCt" arg={c.k} doc on={PS.UI.modal && PS.UI.modal.b === c.k} w="88%" />;
          const src = CT_ANH.has(a.a) ? anh('cn-' + bo + '-' + a.a, anhCongTrinh(a.a, nhom).ten) : anhCongTrinh(a.a, nhom).src;
          const ten = PS.PL_N[a.a] || PS.VENUE_N[a.a] || a.l;
          return <CT key={a.a} st={st} src={src} ten={ten} sub={a.tip} act="pact" arg={a.a} dis={a.dis} on={sc.venue === a.a} w={CT_ANH.has(a.a) ? '88%' : '45%'} />;
        })}
      </div>
    </div>
  );
}
// chia việc: [việc có công trình trên cảnh, việc lẻ (cơ duyên, đất đai…) hiện thành hàng nút nhỏ dưới cảnh]
const NHOM_NHA = new Set(['Sự vụ', 'Mua bán', 'Nghỉ chân', 'Đi lại', 'Mưu sinh']);
export function chiaViec(n, all) {
  if (n.type === 'tong') { const giu = new Set(PS.tmCongTrinh(n).flatMap(c => c.viec)); return [[], all.filter(([a]) => !giu.has(a.a))]; }
  const UU = ['truyen', 'quanphu', 'shop', 'board', 'inn', 'tea', 'taphoa', 'tram'];
  const nha = all.filter(([a, g]) => CT_ANH.has(a.a) || NHOM_NHA.has(g)).sort((x, y) => (UU.indexOf(x[0].a) + 1 || 99) - (UU.indexOf(y[0].a) + 1 || 99)), le = all.filter(x => !nha.includes(x));
  const S = CN_SLOT[boCuc(n)].length; return [nha.slice(0, S), le.concat(nha.slice(S))];
}

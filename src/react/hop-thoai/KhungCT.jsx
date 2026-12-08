// Khung chung cho hộp của mọi công trình (người dùng 2026-12-08): giống hộp Tiệm tạp hoá —
// tên + tên nơi, lời giới thiệu, thân (lưới hàng / danh sách việc), chân "Trong túi" + nút Rời đi.
// Nút X và Rời đi chỉ tắt hộp (về lại cảnh địa điểm), không rời khỏi nơi này.
import { PS } from '../html';
import { Ic, Ke, Stone, GiaTien, tip } from '../chung';
import { viecCua, viecGui, congTrinhCo, laCanhNoi, viecThem } from '../canh/CanhNoi';

// tiền trong túi: linh thạch (nếu có hoặc đã là tu sĩ) + tiền phàm
export function TienTui() {
  const r = PS.G.run; if (!r) return null;
  const st = (r.st > 0 || !PS.isPham()) ? <Stone v={r.st} /> : null, bac = PS.isPham() || (r.bac || 0) > 0 ? <GiaTien v={r.bac || 0} /> : null;
  return <span className="hct-tien">{st}{bac}</span>;
}

// một dòng việc trong hộp: tên, mô tả, bên phải là giá / thời gian / lý do chưa làm được
export function DongCT({ t, d, gia, why, act, arg, ex }) {
  return (
    <button className={'row hct-v' + (why ? ' dim' : '')} data-act={act} data-arg={arg} disabled={!!why} {...tip(why || d || '')}>
      {ex && <span className="ex">!</span>}
      <span className="r-t"><b>{t}</b>{(why || d) && <small>{why || d}</small>}</span>
      {gia && <span className="r-x">{gia}</span>}
    </button>
  );
}
const tenViec = a => PS.PL_N[a.a] || PS.VENUE_N[a.a] || a.l;
const lyDo = a => a.dis ? (a.cho ? 'chờ ' + a.cho : 'chưa làm được') : '';
// việc gửi vào công trình b (đổi linh thạch, tìm việc làm thuê, đất đai…) + nhiệm vụ / người đang ở đây gửi vào công trình này
export function ViecGuiCT({ b, n }) {
  n = n || (PS.G.run && PS.nodeById(PS.G.run.at));
  if (!n || !b || !laCanhNoi(n)) return null;
  const all = viecCua(n), [co, chinh] = congTrinhCo(n, all), L = (viecGui(n, all, co, chinh)[b] || []).filter(([a]) => a.a !== b), T = viecThem(n, co, chinh)[b] || [];
  if (!L.length && !T.length) return null;
  return <>
    <h4 className="sgrp">Còn có</h4>
    <div className="rows">
      {T.map(x => <DongCT key={x.k} {...x} />)}
      {L.map(([a]) => <DongCT key={a.a} t={tenViec(a)} d={a.tip} why={lyDo(a)} gia={a.h ? PS.durH(a.h) : ''} act="cnPact" arg={a.a} />)}
    </div>
  </>;
}

export function KhungCT({ ten, sub, ke, b, tui, them, children, cls, roi = 'modalX' }) {
  const r = PS.G.run, n = r && PS.nodeById(r.at);
  return (
    <div className={'mbox hct' + (cls ? ' ' + cls : '')}>
      <header className="sc-h">
        <h2>{ten}</h2>{(sub || (n && n.name)) && <small>{sub || n.name}</small>}
        <button className="xb sc-x" data-act="modalX" aria-label="Đóng" {...tip('Tắt hộp, vẫn ở lại nơi này')}><Ic n="close" /></button>
      </header>
      <div className="sc-b">
        {ke && <Ke className="hct-ke" t={ke} />}
        {children}
        <ViecGuiCT b={b} n={n} />
      </div>
      <footer className="sc-f">
        <span className="grow hct-tui">{tui !== undefined ? tui : <>Trong túi: <TienTui /></>}</span>
        {them}
        <button className="btn pri hct-roi" data-act={roi}>Rời đi</button>
      </footer>
    </div>
  );
}
export { tenViec, lyDo };

// Chiến lợi phẩm (chọn một món), phường thị (mua, trị thương), lĩnh ngộ công pháp mới (quên bớt môn cũ).
import { Html, PS } from '../html';
import { Chips, Stone, Tabs, pcs, tip, Ke, GiaTien, Ic } from '../chung';
import { KhungCT, TienTui } from '../hop-thoai/KhungCT';
import { Card, ChoiceBtn, GoBtn } from './Khung';

export function ChienLoiPham({ sc }) {
  const r = PS.G.run;
  return (
    <Card title={sc.kind === 'boss' ? 'Chiến thắng' : 'Chiến lợi phẩm'} sub={r.place.n}
      foot={<GoBtn act="rcont" label={sc.picks.length && sc.taken < 0 ? 'Bỏ qua' : 'Tiếp tục'} />}>
      <div className="story"><Html as="p" className="new" h={PS.txt(sc.text)} /></div>
      <Chips list={sc.chips} />
      {sc.picks.length > 0 && <>
        <p className="hint">{sc.taken < 0 ? 'Chọn một món' : 'Đã chọn'}</p>
        <div className="rows">
          {sc.picks.map((p, i) => {
            const v = PS.itemView(p), cls = sc.taken === i ? ' taken' : sc.taken >= 0 ? ' dim' : '';
            return (
              <button key={i} className={'row prow' + cls} data-act="pick" data-arg={i} disabled={sc.taken >= 0} style={v.t != null ? pcs(v.t) : undefined} {...tip(v.tip)}>
                <Html className="qi" h={v.ic} />
                <span className="r-t"><b className={v.t != null ? 'qt' : ''}>{v.n}</b><small>{v.sub}</small></span>
              </button>
            );
          })}
        </div>
      </>}
    </Card>
  );
}

// thân hộp tiệm: thẻ Mua (lưới hàng) / Việc khác (trị thương)
function TiemThan({ sc }) {
  const r = PS.G.run, tab = PS.UI.tab.shop || 'buy';
  return <>
    <Tabs k="shop" list={[['buy', 'Mua'], ['svc', 'Việc khác']]} cur={tab} />
    {tab === 'buy' ? <>
      <div className="grid">
        {sc.items.map((it, i) => {
          const v = PS.itemView(it), no = it.sold || (it.bac ? !PS.bacCan(it.bac) : r.st < it.p);
          return (
            <button key={i} className={'cell qc' + (it.sold ? ' sold' : '')} data-act="buy" data-arg={i} disabled={!!no} style={v.t != null ? pcs(v.t) : undefined} {...tip(v.tip || v.n)}>
              <Html className="c-i" h={v.ic} />
              <span className={'c-n' + (v.t != null ? ' qt' : '')}>{v.n}</span>
              <span className="c-p">{it.sold ? 'hết hàng' : it.bac ? <GiaTien v={it.bac} /> : <Stone v={it.p} />}</span>
              {!it.sold && it.qty != null && <span className="c-q">còn {it.qty}</span>}
            </button>
          );
        })}
      </div>
      <p className="hint">Chạm giữ một món để xem công dụng. Chạm để mua. Hàng mới sau {PS.durH(PS.shopResetIn())}.</p>
    </> : (
      <div className="rows">
        <button className="row" data-act="heal" disabled={!!(sc.healed || (sc.healBac ? !PS.bacCan(sc.healBac) : r.st < sc.heal))} {...tip('Hồi đầy khí huyết và linh lực')}>
          <span className="r-i">🩹</span>
          <span className="r-t"><b>Mời y sư trị thương</b><small>Hồi đầy khí huyết, linh lực</small></span>
          <span className="r-x">{sc.healed ? 'xong' : sc.healBac ? <GiaTien v={sc.healBac} /> : <Stone v={sc.heal} />}</span>
        </button>
      </div>
    )}
  </>;
}
const tenTiem = r => ['tran', 'tutran'].includes(r.place && r.place.t) ? 'Tiệm tạp hóa' : 'Phường thị';

// tiệm là cả một cảnh (mở từ nơi không phải thành trấn): X / Rời đi về lại cảnh trước
export function PhuongThi({ sc }) {
  const r = PS.G.run;
  return (
    <section className="scard tall">
      <header className="sc-h"><h2>{tenTiem(r)}</h2><small>{r.place.n}</small><button className="xb sc-x" data-act="next" aria-label="Đóng" {...tip('Rời tiệm')}><Ic n="close" /></button></header>
      <div className="sc-b"><Ke className="hct-ke" t={sc.text} /><TiemThan sc={sc} /></div>
      <footer className="sc-f"><span className="grow hct-tui">Trong túi: <TienTui /></span><GoBtn act="next" label="Rời đi" arg="" cls="pri" /></footer>
    </section>
  );
}
// tiệm mở trong cảnh thành / trấn: hộp nổi (ui/45, cảnh tiệm ở sc.shopSc)
export function TiemHop() {
  const r = PS.G.run, p = r && r.scene, sc = p && p.shopSc;
  if (!sc) return null;
  return <KhungCT ten={tenTiem(r)} ke={sc.text} b={PS.UI.ctMo || 'shop'} cls="tiem"><TiemThan sc={sc} /></KhungCT>;
}

export function LinhNgo({ sc }) {
  const r = PS.G.run, SK = PS.SK, sk = SK[sc.id];
  return (
    <Card title="Lĩnh ngộ" sub="">
      <div className="story"><p>Ngươi lĩnh ngộ được <b className="qt" style={pcs(sk.t)} {...tip(PS.skillTip(sk, 1))}>{sk.n}</b>. Nhưng tâm trí chỉ chứa nổi bốn môn. Quên đi môn nào?</p></div>
      <div className="choices">
        {r.skills.map((k, i) => {
          const s0 = SK[k.id];
          return <ChoiceBtn key={i} n={PS.elSeal(s0.el)} act="swap" arg={i} label={<b className="qt" style={pcs(s0.t)}>{s0.n}</b>} extra={<span className="cx">quên</span>} t={PS.skillTip(s0, k.lv)} />;
        })}
        <ChoiceBtn n="·" act="swap" arg={-1} label={'Không học ' + sk.n} cls="soft" />
      </div>
    </Card>
  );
}

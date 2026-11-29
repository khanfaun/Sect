// Truyền tống trận (core2/94): bản đồ nhỏ các nơi có trận; chọn nơi đến -> nút ghi rõ linh thạch + thời gian.
import { PS } from '../html';
import { tip } from '../chung';
import { I } from '../giao-dien/anh';

const LOAI = { thanh: 'Thành', tong: 'Tông môn', ma: 'Thế lực' };
export function TruyenTong({ m }) {
  const r = PS.G.run, a = PS.nodeById(m.from), L = PS.ttDs().filter(n => n.id !== a.id);
  const b = m.sel != null ? PS.nodeById(m.sel) : null;
  const p = b ? PS.ttPhi(a, b) : 0, h = b ? PS.ttGio(a, b) : 0, di = b ? PS.travelHours(PS.findPath(a.id, b.id)) : 0;
  const du = (r.st || 0) >= p;
  const pos = n => ({ left: (n.x / PS.WORLD_W * 100) + '%', top: (n.y / PS.WORLD_H * 100) + '%' });
  return (
    <div className="mbox truyen">
      <h3>Truyền tống trận · {a.name}</h3>
      <p className="hint">Chọn nơi đến trên bản đồ. Chỉ thấy những nơi có trận mà ngươi đã biết tới.</p>
      <div className="tt-map" style={{ backgroundImage: `url(${I('map-nho')})` }}>
        <span className="tt-d tt-me" style={pos(a)} {...tip('Ngươi đang ở đây: ' + a.name)} />
        {L.map(n => (
          <button key={n.id} className={'tt-d tt-' + n.type + (b && b.id === n.id ? ' on' : '')} style={pos(n)} data-act="ttChon" data-arg={n.id}
            {...tip(n.name + ' · ' + LOAI[n.type] + '\n' + PS.ttPhi(a, n) + ' linh thạch hạ phẩm · ' + PS.durH(PS.ttGio(a, n)))} aria-label={n.name} />
        ))}
      </div>
      <div className="tt-ft">
        {b ? <>
          <div className="tt-den"><b>{b.name}</b><small>{LOAI[b.type]} · {PS.REG[PS.idReg(b.id)].n} · tự đi mất chừng {PS.durH(di)}</small></div>
          <button className="btn pri tt-go" data-act="ttDi" data-arg={b.id} disabled={!du} {...tip(du ? 'Xác nhận truyền tống' : 'Không đủ linh thạch')}>
            Truyền tống<span className="tt-c"><img src={I('it-linh-thach')} alt="" />{PS.fmtN ? PS.fmtN(p) : p}</span><span className="tt-c">{PS.durH(h)}</span>
          </button>
        </> : <p className="hint">Chưa chọn nơi đến ({L.length} nơi có trận).</p>}
        <small className="tt-co">Đang có {(r.st || 0)} linh thạch hạ phẩm</small>
      </div>
    </div>
  );
}

// Hộp một công trình trong tông môn (core2/95): khung mái nhà + bảng hiệu, việc bên trái, người tiếp chuyện bên phải.
import { PS } from '../html';
import { tip } from '../chung';
import { I } from '../giao-dien/anh';
import { viecCua, viecGui, congTrinhCo } from '../canh/CanhNoi';

const hsh = s => { let h = 7; for (const c of String(s)) h = (h * 31 + c.charCodeAt(0)) | 0; return Math.abs(h); };
const AI = ['cd-dt0', 'cd-dt1', 'cd-dt2', 'cd-dt3', 'cd-dt4', 'cd-dt6'];
const Ls = ({ ch }) => <span className="ctt-gia">{ch} cống hiến</span>;

// một dòng việc: tên, mô tả, giá / lý do không làm được
function Dong({ t, d, gia, why, act, arg }) {
  return (
    <button className={'ctt-v' + (why ? ' no' : '')} data-act={act} data-arg={arg} disabled={!!why} {...tip(why || d || '')}>
      <span className="ctt-t">{t}</span>{d && <small>{d}</small>}
      <span className="ctt-r">{why ? <em>{why}</em> : gia}</span>
    </button>
  );
}
// việc cũ (placeActs) gom vào công trình
function ViecCu({ n, ks }) {
  const L = PS.placeActs(n).filter(a => ks.includes(a.a));
  return L.map(a => <Dong key={a.a} t={PS.PL_N[a.a] || PS.VENUE_N[a.a] || a.l} d={a.tip} why={a.dis ? (a.cho ? 'chờ ' + a.cho : 'chưa làm được') : ''} gia={a.h ? PS.durH(a.h) : ''} act="pact" arg={a.a} />);
}

function NoiDung({ b, n }) {
  const ta = PS.tmLaTa(n), t = ta ? PS.tmS() : null, ch = t ? PS.chGet('sect:' + t.k) : 0, s = PS.tmSect(n);
  switch (b) {
    case 'nghisu': {
      const f = PS.tmInfo(n); if (!f) return null;
      const why = ta ? PS.tmThangWhy() : '', bong = ta ? PS.tmBongCo() : 0;
      return <>
        <dl className="ctt-info">
          <dt>Tông môn</dt><dd>{f.ten} · {f.al}</dd>
          <dt>Tôn chỉ</dt><dd>{f.tc}</dd>
          <dt>Môn quy</dt><dd>{f.mq.map((x, i) => <span key={i}>{x}</span>)}</dd>
          {f.dt && <><dt>Đặc tính</dt><dd><b>{f.dt.n}</b> — {f.dt.d}</dd></>}
          {f.thu.length > 0 && <><dt>Đối địch</dt><dd>{f.thu.join(', ')}</dd></>}
          {ta && <><dt>Chức vị</dt><dd>{PS.tmCvTen(t.cv, s)} · cống hiến {ch} (tổng từng kiếm {t.tich})</dd></>}
        </dl>
        {ta && <Dong t="Thăng chức" d={PS.TM_CV[t.cv + 1] ? 'Lên ' + (PS.tmMa(s) ? PS.TM_CV[t.cv + 1].ma : PS.TM_CV[t.cv + 1].n) : ''} why={why} act="tmDo" arg="thang" />}
        {ta && <Dong t="Lĩnh bổng lộc" d={'Mỗi tháng ' + (PS.TM_CV[t.cv].bong) + ' (nhân theo cảnh giới), dồn tối đa 12 tháng'} why={bong ? '' : 'Chưa tới kỳ lĩnh'} gia={<span className="ctt-gia"><img src={I('it-linh-thach')} alt="" />{bong}</span>} act="tmDo" arg="bong" />}
        <ViecCu n={n} ks={['nhansu', 'dungdau', 'quyen']} />
      </>;
    }
    case 'nhiemvu': return <>{PS.tmNvList().map(o => <Dong key={o.id} t={o.n} d={o.d} why={PS.tmNvWhy(o)} gia={<Ls ch={o.ch} />} act="tmDo" arg={'nv:' + o.id} />)}<ViecCu n={n} ks={['tongviec']} /></>;
    case 'tangkinh': return <>{PS.tmTkList().map(o => <Dong key={o.id} t={'Tầng ' + (o.tang + 1) + ' · ' + o.book.name} d={PS.GRADE ? PS.GRADE[o.book.tier] : ''} why={PS.tmTkWhy(o)} gia={<Ls ch={PS.tmGia(o.ch, 'tk')} />} act="tmDo" arg={'tk:' + o.id} />)}<ViecCu n={n} ks={['lib']} /></>;
    case 'tubao': return <>{PS.tmTbList().map(o => <Dong key={o.id} t={o.n} d={o.k === 'pill' ? 'Đan dược' : 'Pháp bảo'} why={PS.tmTbWhy(o)} gia={<Ls ch={PS.tmGia(o.ch, o.k === 'pill' ? 'dan' : 'khi')} />} act="tmDo" arg={'tb:' + o.id} />)}<ViecCu n={n} ks={['conghien', 'taphoa']} /></>;
    case 'danphong': return <Dong t="Nhờ đan sư luyện một lò" d="Ba ngày, được một viên đan" why={ch < PS.tmNhoGia('dan') ? 'Thiếu cống hiến' : ''} gia={<Ls ch={PS.tmNhoGia('dan')} />} act="tmDo" arg="nho:dan" />;
    case 'luyenkhi': return <Dong t="Nhờ khí sư rèn một món" d="Ba ngày, được một pháp bảo" why={ch < PS.tmNhoGia('khi') ? 'Thiếu cống hiến' : ''} gia={<Ls ch={PS.tmNhoGia('khi')} />} act="tmDo" arg="nho:khi" />;
    case 'lieuthuong': return <><Dong t="Chữa thương" d="Hai ngày, lành thương thế, khí huyết linh lực hồi đầy" why={ch < PS.tmLtGia() ? 'Thiếu cống hiến' : ''} gia={PS.tmLtGia() ? <Ls ch={PS.tmLtGia()} /> : 'miễn phí'} act="tmDo" arg="chua" /><ViecCu n={n} ks={['heal']} /></>;
    case 'tinhthat': return <ViecCu n={n} ks={['tinhthat', 'tinh']} />;
    case 'dienvo': return <><Dong t="Luận bàn với đồng môn" d="Một ngày, được lịch luyện; thắng thêm cống hiến" why={PS.tmDvWhy()} act="tmDo" arg="dv" /><ViecCu n={n} ks={['luyenvo', 'loidai']} /></>;
    case 'linhdien': return <Dong t="Thu hoạch linh thảo" d="Một ngày, mỗi tháng một lần" why={PS.tmLdWhy()} act="tmDo" arg="ld" />;
    case 'linhthu': return <Dong t="Đổi trứng linh thú" d="Ba tháng nữa nở" why={ch < PS.tmTrungGia() ? 'Thiếu cống hiến' : ''} gia={<Ls ch={PS.tmTrungGia()} />} act="tmDo" arg="trung" />;
    case 'huyettri': return <Dong t="Ngâm huyết trì" d="Ba ngày: lành thương, tăng tu vi, nghiệp nặng thêm" why={PS.tmHtWhy('ht')} gia={<Ls ch={60} />} act="tmDo" arg="ht" />;
    case 'luyenhon': return <Dong t="Luyện hóa hồn phách" d="Ba ngày: tu vi tăng nhanh, nghiệp nặng thêm" why={PS.tmHtWhy('lh')} gia={<Ls ch={60} />} act="tmDo" arg="lh" />;
    case 'sonmon': return <ViecCu n={n} ks={['join', 'congmon']} />;
    case 'truyen': return <ViecCu n={n} ks={['truyen']} />;
  }
  return null;
}

// việc lẻ gửi vào công trình này (đổi linh thạch, tìm việc làm thuê, đất đai…): bấm là đóng hộp rồi làm
function ViecGui({ n, b }) {
  const all = viecCua(n), [co, chinh] = congTrinhCo(n, all), L = viecGui(n, all, co, chinh)[b] || [];
  return L.map(([a]) => <Dong key={a.a} t={PS.PL_N[a.a] || PS.VENUE_N[a.a] || a.l} d={a.tip} why={a.dis ? (a.cho ? 'chờ ' + a.cho : 'chưa làm được') : ''} gia={a.h ? PS.durH(a.h) : ''} act="cnPact" arg={a.a} />);
}
// hộp một công trình ở thành / trấn có việc gửi thêm: việc chính của công trình + các việc gửi
export function CongTrinhThanh({ m }) {
  const r = PS.G.run, n = PS.nodeById(r.at); if (!n) return null;
  const a = PS.placeActs(n).find(x => x.a === m.b); if (!a) return null;
  const ten = PS.PL_N[a.a] || PS.VENUE_N[a.a] || a.l;
  return (
    <div className="mbox ctt cnct">
      <div className="ctt-mai"><span className="ctt-bien">{ten}</span></div>
      <div className="ctt-than">
        <div className="ctt-ds">
          <Dong t={ten} d={a.tip} why={a.dis ? (a.cho ? 'chờ ' + a.cho : 'đang đóng cửa') : ''} gia={a.h ? PS.durH(a.h) : ''} act="cnPact" arg={a.a} />
          <ViecGui n={n} b={m.b} />
        </div>
        <div className="ctt-ai">
          <span className="ctt-noi">Khách quan cần gì?</span>
          <img src={I(AI[hsh(m.b + n.id) % AI.length])} alt="" />
        </div>
      </div>
    </div>
  );
}

export function CongTrinhTong({ m }) {
  const r = PS.G.run, n = PS.nodeById(r.at), c = PS.TM_CT.find(x => x.k === m.b);
  if (!n || !c) return null;
  const ma = PS.tmMa(PS.tmSect(n)), ta = PS.tmLaTa(n);
  const loi = ta ? 'Sư ' + (r.g === 'nu' ? 'muội' : 'đệ') + ' cần gì?' : 'Ngươi là người ngoài, tới có việc gì?';
  return (
    <div className={'mbox ctt' + (ma ? ' ma' : '')}>
      <div className="ctt-mai"><span className="ctt-bien">{c.ten}</span></div>
      <div className="ctt-than">
        <div className="ctt-ds">
          {ta && <p className="ctt-ch">Cống hiến: <b>{PS.chGet('sect:' + PS.tmS().k)}</b></p>}
          <NoiDung b={c.k} n={n} />
          <ViecGui n={n} b={c.k} />
        </div>
        <div className="ctt-ai">
          <span className="ctt-noi">{loi}</span>
          <img src={I(AI[hsh(c.k + n.id) % AI.length])} alt="" />
          <span className="ctt-ten">{c.ai}</span>
        </div>
      </div>
    </div>
  );
}

// Việc lẻ và sự kiện trước mắt ở cảnh thành / trấn / tông môn (người dùng 2026-12-08):
// - việc không có ảnh công trình riêng (đổi linh thạch, tìm việc làm thuê, đất đai…) gửi vào một công trình hợp lý ("nhà chủ");
// - mỗi sự kiện trước mắt hiện ở một công trình (dấu chấm than đỏ), chọn theo lời kể của sự kiện.
import { PS } from '../html';

// việc lẻ -> các công trình có thể nhận (lấy cái đầu tiên đang có), không có thì về công trình chính
const NHA_THANH = {
  muusinh: ['board', 'tram', 'tea'], nha: ['inn', 'tea'], tinh: ['inn'], heal: ['shop', 'inn'], luyenvo: ['loidai', 'quanphu'],
  datdai: ['quanphu', 'thuongcac', 'vay'], quyen: ['quanphu', 'thuongcac'], dungdau: ['loidai', 'quanphu'], tuu: ['tea', 'inn'], loidai: ['quanphu'],
  amhoi: ['ghost', 'thuongcac'], camdo: ['vay', 'taphoa'], vay: ['camdo', 'thuongcac'], doilt: ['shop', 'thuongcac'], ghost: ['shop'], laibuon: ['taphoa', 'tram'],
  taphoa: ['laibuon', 'shop'], tram: ['inn'], board: ['quanphu', 'tea'], shop: ['taphoa'], thuongcac: ['quanphu'], inn: ['tea'], tea: ['inn'],
  coduyen: ['tea', 'inn'], goback: ['tram'], khaiphu: ['thuongcac', 'shop'], thinhgiao: ['tea'], patron: ['tea', 'inn'], quyan: ['inn'], caitrang: ['taphoa'],
  aocanh: ['tea'], daomo: ['ghost'], grave: ['ghost'], bury: ['ghost'], chapphap: ['quanphu'], join: ['quanphu'], congmon: ['quanphu'], truyen: ['tram'],
};
const NHA_TONG = {
  muusinh: 'nhiemvu', tongviec: 'nhiemvu', doilt: 'tubao', taphoa: 'tubao', conghien: 'tubao', shop: 'tubao', datdai: 'nghisu', quyen: 'nghisu', dungdau: 'nghisu',
  nhansu: 'nghisu', heal: 'lieuthuong', tinh: 'tinhthat', tinhthat: 'tinhthat', luyenvo: 'dienvo', loidai: 'dienvo', lib: 'tangkinh', khaiphu: 'tangkinh',
  thinhgiao: 'tangkinh', tumon: 'sonmon', join: 'sonmon', congmon: 'sonmon', coduyen: 'sonmon', goback: 'truyen', tram: 'truyen',
};
export function nhaChu(n, k, co, chinh) {
  if (n.type === 'tong') { const h = NHA_TONG[k]; return co.includes(h) ? h : chinh; }
  return (NHA_THANH[k] || []).find(h => co.includes(h)) || chinh;
}

// sự kiện -> công trình theo lời kể (tên + đoạn đầu)
const EV_TONG = [['danphong', /luyện đan|lò đan|đan dược|đan sư/], ['luyenkhi', /luyện khí|lò rèn|rèn |pháp khí|khí sư/], ['tangkinh', /tàng kinh|kinh thư|điển tịch|bí kíp|công pháp|sách/],
  ['dienvo', /luận võ|so tài|tỉ thí|đấu |giao đấu|diễn võ/], ['linhdien', /linh điền|vườn thuốc|linh thảo|ruộng|hái thuốc/], ['linhthu', /linh thú|thú cưng|con hạc|hạc |ấp trứng|chuồng/],
  ['lieuthuong', /chữa thương|bị thương|bệnh|thương thế|liệu thương/], ['tinhthat', /tĩnh tu|bế quan|phòng tĩnh|tĩnh thất|đả tọa|tọa thiền/], ['nhiemvu', /nhiệm vụ|việc vặt|giao việc/],
  ['tubao', /tụ bảo|bảo khố|đổi |linh thạch|cống hiến/], ['sonmon', /sơn môn|cổng|khách lạ|người ngoài|xuống núi|bậc đá/], ['truyen', /truyền tống|trận pháp/],
  ['nghisu', /trưởng lão|chưởng môn|tông chủ|giám luật|môn quy|phạt|nghị sự/]];
const EV_THANH = [['tea', /trà|tin đồn|kể chuyện|nghe ngóng|thuyết thư/], ['tuu', /rượu|say|tửu/], ['inn', /khách điếm|nhà trọ|quán trọ|ngủ trọ|phòng trọ/],
  ['shop', /đan dược|thuốc|bùa|phường thị/], ['taphoa', /tạp hóa|tạp hoá|mua |bán |món hàng/], ['laibuon', /lái buôn|thương đội|xe hàng|buôn/], ['loidai', /lôi đài|đánh nhau|ẩu đả|đấu |võ/],
  ['quanphu', /quan phủ|nha môn|bổ khoái|lính|kiện|án |huyện lệnh|thành chủ/], ['tram', /trạm|đưa thư|lá thư|ngựa|đưa tin/], ['camdo', /cầm đồ|chuộc/], ['vay', /nợ|vay |lãi/],
  ['board', /treo thưởng|truy nã|cáo thị/], ['ghost', /quỷ thị|chợ đêm|ma quỷ|hồn ma/], ['amhoi', /âm hội|bí mật|hắc thị/], ['thuongcac', /đấu giá|thương các|cổ vật/], ['doilt', /linh thạch/]];
const hsh = s => { let h = 7; for (const c of String(s)) h = (h * 31 + c.charCodeAt(0)) | 0; return Math.abs(h); };
export function evNha(n, id, co) {
  const e = PS.EVMAP[id]; if (!e || !co.length) return co[0];
  const t = ((e.n || '') + ' ' + [].concat(e.t || []).join(' ')).toLowerCase();
  for (const [k, re] of (n.type === 'tong' ? EV_TONG : EV_THANH)) if (co.includes(k) && re.test(t)) return k;
  return co[hsh(id) % co.length];   // không đoán được: một công trình cố định theo sự kiện
}
// sự kiện trước mắt của nơi này gom theo công trình: { khoá công trình: [chỉ số trong nodeEvs] }
export function evTheoNha(n, co) {
  const out = {}; (PS.nodeEvs(n) || []).forEach((id, i) => { const k = evNha(n, id, co); (out[k] || (out[k] = [])).push(i); }); return out;
}

// Các hộp thoại theo loại (UI.modal.k). Loại nào chưa có ở đây thì dùng bản cũ.
import { TuDia, GhiChu, KetQua, DienBienTran, TranDangDo, NhanSu } from './ThongTin';
import { DevTest } from './DevTest';
import { DienCongHien, LaiBuon, TramDich } from './MuaBan';
import { ThamDo } from './ThamDo';
import { HopChon } from './HopChon';
import { BeQuan } from './BeQuan';
import { LinhNgoGap, LinhNgoThem } from './LinhNgoGap';
import { KhiVan, ChonTienThien } from './KhiVan';
import { TracLinh } from './TracLinh';
import { XemVatPham, XemCongPhap, CacPham, TieuHuyet } from './VatPham';
import { XacNhanViec, XacNhanNoiChon, LamNhiemVu, HuyNhiemVu } from './XacNhan';
import { ThuongCac } from './ThuongCac';
import { BangTreoThuongHop } from '../canh/ViecKhac';
import { MuuSinh } from './MuuSinh';
import { HopThu } from './HopThu';
import { TruyenTong } from './TruyenTong';
import { CongTrinhTong, CongTrinhThanh } from './CongTrinhTong';
import { TiemHop } from '../canh/ChienLoiPham';
import { BoQuaTanThu, NguyenVong } from '../chung/TanThu';

export const HOP_THOAI = {
  truyen: TruyenTong,
  tmct: CongTrinhTong,
  cnct: CongTrinhThanh,
  shop: TiemHop,
  danger: TuDia,
  note: GhiChu,
  res: KetQua,
  clog: DienBienTran,
  cbResume: TranDangDo,
  dev: DevTest,
  nhansu: NhanSu,
  conghien: DienCongHien,
  laibuon: LaiBuon,
  tram: TramDich,
  vehi: TramDich,
  explore: ThamDo,
  pconf: XacNhanViec,
  board: BangTreoThuongHop,
  vconf: XacNhanNoiChon,
  vreq: XacNhanNoiChon,
  qdo: LamNhiemVu,
  qdrop: HuyNhiemVu,
  pick: HopChon,
  bq: BeQuan,
  bbLearn: LinhNgoGap,
  bbLearn2: LinhNgoThem,
  asc: KhiVan,
  tlfx: TracLinh,
  kvPick: ChonTienThien,
  item: XemVatPham,
  art: XemCongPhap,
  pham: CacPham,
  th: TieuHuyet,
  thuongcac: ThuongCac,
  muusinh: MuuSinh,
  tutSkip: BoQuaTanThu,
  wish: NguyenVong,
  hopthu: HopThu,
};

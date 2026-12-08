// Hộp công trình ở thành / trấn / tông môn (người dùng 2026-12-08): mọi công trình bấm vào đều mở một hộp chung (KhungCT, giống Tiệm tạp hoá).
// - Nơi chọn việc (trà lâu, tửu phường…): danh sách lựa chọn nằm trong hộp (UI.modal 'cnct' + sc.venue), không còn ở bảng lời kể.
// - Công trình có hộp riêng (tiệm, trạm dịch, lái buôn, bảng treo thưởng, Thưởng Các…): mở hộp đó (cũng dựng bằng KhungCT).
// - Tiệm tạp hoá / phường thị: trước là cả một cảnh thay chỗ địa điểm, nay là hộp nổi trên cảnh (UI.modal 'shop', cảnh tiệm cất ở sc.shopSc).
// - X và Rời đi chỉ tắt hộp; làm xong một việc thì hộp tắt, chuyện vừa xảy ra kể ở bảng lời kể.
const CT_RIENG=new Set(['tram','laibuon','board','thuongcac','muusinh','truyen','nhansu','conghien']);
const CT_TIEM=new Set(['shop','taphoa']);
function cnNoi(){const sc=G.run&&G.run.scene;if(!sc||sc.type!=='place')return null;const n=nodeById(sc.id);return n&&laNoiCanh(n)?n:null;}
ACT.cnCt=k=>{const sc=G.run&&G.run.scene;UI.confirm=null;UI.ctMo=k;dbg('cn.ct',{k});
  if(CT_TIEM.has(k)){const A=placeActs(nodeById(sc.id)).find(x=>x.a===k);if(A&&!A.dis){placeAct(k);return;}}
  else if(CT_RIENG.has(k)){ACT.pact(k);if(UI.modal)return;}
  if(VENUE_N[k]&&sc){sc.venue=k;}
  UI.modal={k:'cnct',b:k};};
// chọn một việc trong hộp: đóng hộp rồi làm như bấm việc đó; việc có hộp riêng / nơi chọn việc thì mở hộp của nó
ACT.cnPact=k=>{const m=UI.modal;UI.modal=null;dbg('cn.pact',{k});const sc=G.run&&G.run.scene;if(sc&&sc.type==='place')sc.venue=null;
  if(CT_TIEM.has(k)||CT_RIENG.has(k)||VENUE_N[k]){ACT.cnCt(k);return;}
  ACT.pact(k);if(UI.modal&&UI.modal!==m&&UI.modal.k==='pconf'&&m)UI.modal.ve=m;};
// bấm thẳng vào nơi chọn việc (phím tắt, bot…) ở cảnh liền: cũng mở trong hộp
{const _p=ACT.pact;ACT.pact=function(a){if(VENUE_N[a]&&cnNoi()&&!(UI.modal&&UI.modal.k==='cnct')){ACT.cnCt(a);return;}return _p.apply(this,arguments);};}
// tiệm mở từ cảnh liền: giữ cảnh địa điểm, tiệm thành hộp nổi
{const _os=openShop;openShop=function(n){const r=G.run,p=r&&r.scene;const o=_os.apply(this,arguments);
  if(p&&p.type==='place'&&r.scene&&r.scene!==p&&r.scene.type==='shop'&&typeof document!=='undefined'){const nn=nodeById(p.id);if(nn&&laNoiCanh(nn)){p.shopSc=r.scene;r.scene=p;UI.modal={k:'shop'};dbg('cn.shop',{id:p.id});}}
  return o;};}
// mua / trị thương trong hộp tiệm: chạy trên cảnh tiệm rồi trả cảnh địa điểm (lĩnh ngộ công pháp mới thì để cảnh đó hiện)
function cnTiem(f){return function(){const r=G.run,p=r&&r.scene;if(!(UI.modal&&UI.modal.k==='shop'&&p&&p.shopSc))return f.apply(this,arguments);
  const s=p.shopSc;r.scene=s;const o=f.apply(this,arguments);if(r.scene===s)r.scene=p;else{UI.modal=null;delete p.shopSc;}return o;};}
ACT.buy=cnTiem(ACT.buy);ACT.heal=cnTiem(ACT.heal);
// chọn một mục ở nơi chọn việc: hộp xác nhận nhớ hộp công trình, bấm Thôi thì quay lại
{const _v=ACT.vopt;ACT.vopt=function(){const m=UI.modal;const o=_v.apply(this,arguments);if(m&&m.k==='cnct'&&UI.modal&&UI.modal!==m)UI.modal.ve=m;return o;};}
{const _g=ACT.vgo;ACT.vgo=function(){const o=_g.apply(this,arguments);const sc=G.run&&G.run.scene;if(sc&&sc.type==='place'&&cnNoi()&&sc.venue&&!UI.modal)sc.venue=null;return o;};}
{const _x=ACT.modalX;ACT.modalX=function(){const m=UI.modal,sc=G.run&&G.run.scene;const o=_x.apply(this,arguments);
  if(m&&m.ve){UI.modal=m.ve;return o;}
  if(sc&&sc.type==='place'){if(m&&m.k==='cnct')sc.venue=null;if(m&&m.k==='shop')delete sc.shopSc;}
  return o;};}
// đặt sc.venue bằng đường khác (bài kiểm tra, bot, bản lưu) mà chưa mở hộp: tự mở hộp công trình cho nơi chọn việc đó
{const _r=render;render=function(){const sc=G.run&&G.run.scene;if(sc&&sc.venue&&!UI.modal&&cnNoi())UI.modal={k:'cnct',b:sc.venue};return _r.apply(this,arguments);};}

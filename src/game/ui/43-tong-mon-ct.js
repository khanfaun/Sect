// Công trình tông môn (core2/95): bấm công trình trên cảnh -> hộp riêng (hop-thoai/CongTrinhTong.jsx)
ACT.tmCt=k=>{UI.modal={k:'tmct',b:k};dbg('tm.ct',{k});render();};
ACT.tmDo=x=>{const [a,b]=String(x).split(':');let ok=false;
  if(a==='thang')ok=tmThangChuc();else if(a==='bong')ok=tmLinhBong();else if(a==='nv')ok=tmNvNhan(x.slice(3));else if(a==='tk')ok=tmTkDoi(x.slice(3));
  else if(a==='tb')ok=tmTbDoi(x.slice(3));else if(a==='nho')ok=tmNho(b);else if(a==='chua')ok=tmChua();else if(a==='dv')ok=tmLuanBan();else if(a==='ld')ok=tmThuHoach();
  else if(a==='trung')ok=tmDoiTrung();else if(a==='ht')ok=tmHuyetTri();else if(a==='lh')ok=tmLuyenHon();
  if(!G.run)return;if(G.run.scene&&G.run.scene.type!=='place')UI.modal=null;render();};
// việc cũ bấm trong hộp công trình: đóng hộp rồi làm như bấm ở địa điểm
{const _p=ACT.pact;ACT.pact=function(a){if(UI.modal&&UI.modal.k==='tmct'&&a!=='truyen')UI.modal=null;return _p.apply(this,arguments);};}

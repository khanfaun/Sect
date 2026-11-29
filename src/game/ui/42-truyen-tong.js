// Truyền tống trận: nút + hộp chọn nơi đến (luật ở core2/94-truyen-tong.js, giao diện hop-thoai/TruyenTong.jsx)
{const g=PGROUP.find(x=>x[0]==='Đi lại');if(g&&!g[1].includes('truyen'))g[1].push('truyen');}
{const _p=ACT.pact;ACT.pact=function(a){if(a==='truyen'){ttMo();render();return;}return _p.apply(this,arguments);};}
ACT.ttChon=id=>{if(UI.modal&&UI.modal.k==='truyen'){UI.modal.sel=+id;render();}};
ACT.ttDi=id=>{ttDi(+id);render();};

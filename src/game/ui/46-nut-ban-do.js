// Nút trên bản đồ điện thoại (người dùng 2026-12-09): nút Cài đặt nằm trên Lưới ô (thanh đầu bỏ nút Thêm), cụm tiền thu gọn được.
ACT.cfgOpen=()=>{if(UI.panel==='more'){UI.panel=null;return;}UI.panel='more';UI.tab.more='cfg';dbg('nut.cfg',{});};
try{UI.tienThu=typeof localStorage!=='undefined'&&localStorage.getItem('ps_tienThu')==='1';}catch(e){}
ACT.tienTg=()=>{UI.tienThu=!UI.tienThu;try{localStorage.setItem('ps_tienThu',UI.tienThu?'1':'0');}catch(e){}dbg('nut.tien',{thu:UI.tienThu});};

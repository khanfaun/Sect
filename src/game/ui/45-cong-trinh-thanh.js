// Hộp một công trình ở thành / trấn (người dùng 2026-12-08): công trình nhận thêm việc lẻ (tìm việc làm thuê, đất đai…) thì bấm vào mở hộp liệt kê các việc.
ACT.cnCt=k=>{UI.modal={k:'cnct',b:k};dbg('cn.ct',{k});render();};
// chọn một việc trong hộp công trình (thành trấn hoặc tông môn): đóng hộp rồi làm như bấm việc đó
ACT.cnPact=k=>{UI.modal=null;dbg('cn.pact',{k});ACT.pact(k);};

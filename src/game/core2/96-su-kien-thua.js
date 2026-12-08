// Sự kiện trước mắt ở thành / trấn / tông môn (người dùng 2026-12-08): không còn liên tục.
// Mỗi vài tháng (ngẫu nhiên 2–6 tháng) mới có 1–2 chuyện, hiện ở một công trình (dấu chấm than đỏ, src/react/canh/nha-chu.js).
// Chuyện còn hạn 1–2 tháng; làm hết hoặc hết hạn thì nghỉ một quãng mới có chuyện mới. Nơi hoang dã giữ cách cũ.
const EVT_NGHI=[2,6], EVT_HAN=[1,2], EVT_SO=[1,2];
function laNoiCanh(n){return !!n&&(n.type==='tong'||isTownT(n.type)||isThanhT(n.type));}
{const _ne=nodeEvs;nodeEvs=function(n){if(!laNoiCanh(n))return _ne(n);
 const r=G.run,w=W();if(!r)return [];
 const original=r.place;r.place={n:n.name,t:n.type,owner:n.owner};
 try{const hop=id=>EVMAP[id]&&contentPoolOk(EVMAP[id],tAs(n.type),'explore',!!EVMAP[id].spec);
  const rnd=(k,[a,b])=>a+Math.floor(seeded('evt:'+n.id+':'+r.kiep+':'+k+':'+Math.floor(w.t/HM),()=>R())*(b-a+1)); // bộ ngẫu nhiên riêng, không lệch chuỗi chung
  let e=n.evs;
  if(!e||e.kiep!==r.kiep||e.stamp!=='thua'){e=n.evs={stamp:'thua',kiep:r.kiep,L:[],until:0,den:w.t+rnd('dau',[0,3])*HM};dbg('evt.moi',{id:n.id,den:e.den});}
  e.L=e.L.filter(id=>EVMAP[id]);
  if(e.L.length&&w.t>e.until){dbg('evt.het',{id:n.id,L:e.L.length});e.L=[];}
  if(!e.L.length){
   if(e.until&&!e.nghi){e.nghi=1;e.den=w.t+rnd('nghi',EVT_NGHI)*HM;dbg('evt.nghi',{id:n.id,den:e.den});}
   if(w.t>=e.den){const so=rnd('so',EVT_SO),L=[];
    seeded('evt:boc:'+n.id+':'+r.kiep+':'+Math.floor(w.t/HM),()=>{for(let i=0;i<12&&L.length<so;i++){const id=pickEvent(n.type,'explore');if(id&&!L.includes(id)&&hop(id))L.push(id);}});
    if(L.length){e.L=L;e.until=w.t+rnd('han',EVT_HAN)*HM;e.nghi=0;dbg('evt.co',{id:n.id,L,until:e.until});}
    else e.den=w.t+HM;}
  }
  return e.L.filter(hop);
 }finally{r.place=original;}
};}

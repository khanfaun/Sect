// Điểm sự kiện trên bản đồ (người dùng 2026-11-28): chuyện ngẫu nhiên (cứu ông lão, yêu thú chặn đường, nhờ đưa thư…) hiện thành dấu chấm than vàng ở ô đất trống gần người chơi;
// bấm để xem thẻ + đi tới, tới nơi thì sự kiện bắt đầu. Mỗi tháng bổ sung tối đa EVP_MAX điểm trong vùng đã khám phá, mỗi điểm tự mất sau EVP_HAN ngày.
const EVP_MAX=3,EVP_R=9,EVP_HAN=30;
function evpList(){const r=G.run;if(!r)return [];r.evPts=r.evPts||[];return r.evPts;}
function evpAt(c){return evpList().find(p=>p.c===c)||null;}
function evpTick(){const r=G.run;if(!r||typeof VIS==='undefined'||!VIS)return;const w=W(),L=evpList();
  for(let i=L.length-1;i>=0;i--)if(w.t>L[i].t)L.splice(i,1);
  const m=Math.floor(w.t/HM);if(r.evpM===m||L.length>=EVP_MAX)return;r.evpM=m;
  const g=geo(),h0=nodeHex(nodeById(r.at)),[x0,y0]=hexCenter(h0),occ=new Set();
  for(const R0 of w.regions)for(const n of R0.nodes)for(const c of placeCells(n))for(const b of [c,...hexNb(c)])occ.add(b);
  const C=[];for(let c=0;c<HN;c++){if(!VIS[c]||occ.has(c)||L.some(p=>p.c===c)||g.reg[c]<0||!terWalk(g.ter[c])||g.ter[c]===4)continue;const [x,y]=hexCenter(c),d=Math.hypot(x-x0,y-y0)/HEXW;if(d<2||d>EVP_R)continue;C.push(c);}
  while(L.length<EVP_MAX&&C.length){const i=Math.floor(R()*C.length),c=C.splice(i,1)[0];const id=pickEvent(WP_TY[g.ter[c]],'road');if(!id||!EVMAP[id])continue;
    L.push({c,id,t:w.t+EVP_HAN*HD});for(const b of hexNb(c)){const j=C.indexOf(b);if(j>=0)C.splice(j,1);}dbg('evp.moi',{c,id});}}
// tới đúng ô có điểm sự kiện: sự kiện bắt đầu (không gieo thêm chuyện đi đường)
function evpArrive(id){const r=G.run;if(!r||r.moving||r.scene)return false;const n=nodeById(id);if(!n)return false;const p=evpAt(nodeHex(n));if(!p)return false;
  evpList().splice(evpList().indexOf(p),1);r.place={n:n.name,t:n.type};startEvent(p.id);if(r.scene){r.scene.back=null;r.scene.road=1;}dbg('evp.toi',{c:p.c,id:p.id});return true;}
{const _qa=questArrive;questArrive=function(b){const x=_qa.apply(this,arguments);evpArrive(b);return x;};}
{const _rr=roadRoll;roadRoll=function(){if(G.run&&G.run.scene)return;return _rr.apply(this,arguments);};}
{const _ar=arrive;arrive=function(id){const x=_ar.apply(this,arguments);evpTick();return x;};}

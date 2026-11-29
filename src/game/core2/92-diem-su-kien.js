// Điểm sự kiện trên bản đồ (người dùng 2026-11-28): chuyện ngẫu nhiên (cứu ông lão, yêu thú chặn đường, nhờ đưa thư…) hiện thành dấu chấm than vàng ở ô đất trống gần người chơi;
// bấm để xem thẻ + đi tới, tới nơi thì sự kiện bắt đầu. Tối đa EVP_MAX điểm cùng lúc, cách nhau ≥EVP_NGHI tháng và ≥EVP_XA ô, mỗi điểm tự mất sau EVP_HAN ngày.
const EVP_MAX=1,EVP_R=9,EVP_HAN=30,EVP_NGHI=3,EVP_XAC=0.6,EVP_XA=7; // người dùng 2026-11-29: không cùng lúc (tối đa 1), nghỉ ≥3 tháng giữa hai lần, 60% mỗi lần tới hạn, điểm mới cách điểm trước ≥7 ô
// nhóm hình cho từng sự kiện (ảnh src/assets/ui/map-ev-<nhóm>.webp, tools/su-kien-anh.py): đoán theo tên + lời kể
const EVP_NHOM=[['yeu',/yêu thú|yêu lang|sói|mãnh thú|hổ |rắn|mãng xà|quái vật|độc trùng|thú dữ|bầy thú/],['cuop',/cướp|đạo tặc|sơn tặc|thổ phỉ|chặn đường|sát thủ|phục kích|truy sát/],
  ['mo',/thi thể|xác chết|cái xác|nấm mộ|ngôi mộ|hài cốt|mộ /],['thu',/phong thư|lá thư|bức thư|đưa thư|truyền tin|tin nhắn|mật hàm|tờ giấy/],
  ['ruong',/rương|cái hòm|chiếc hòm|bảo vật|kho báu|di vật|pháp bảo/],['buon',/thương nhân|thương đội|buôn bán|hàng hóa|gánh hàng|xe hàng|tiểu thương/],
  ['nguoi',/lão nhân|ông lão|bà lão|lão già|cô gái|đứa trẻ|đứa bé|khách|tiều phu|nông phu|người/]];
function evpNhom(id){const e=EVMAP[id];if(!e)return 'di';const t=((e.n||'')+' '+[].concat(e.t||[]).join(' ')).toLowerCase();for(const [k,re] of EVP_NHOM)if(re.test(t))return k;return 'di';}
function evpList(){const r=G.run;if(!r)return [];r.evPts=r.evPts||[];return r.evPts;}
function evpAt(c){return evpList().find(p=>p.c===c)||null;}
function evpTick(){const r=G.run;if(!r)return;return seeded('evp:'+(W().seed||0)+':'+(r.rid||'')+':'+r.kiep+':'+Math.floor(W().t/HM),evpTick0);} // bộ ngẫu nhiên riêng: không làm lệch chuỗi ngẫu nhiên chung của game
function evpTick0(){const r=G.run;if(!r||typeof VIS==='undefined'||!VIS)return;const w=W(),L=evpList();
  for(let i=L.length-1;i>=0;i--)if(w.t>L[i].t)L.splice(i,1);
  const m=Math.floor(w.t/HM);if(r.evpM===m||L.length>=EVP_MAX)return;r.evpM=m;
  if(r.evpLastM!=null&&m-r.evpLastM<EVP_NGHI)return;if(R()>EVP_XAC)return; // không xuất hiện liên tục
  const xa=r.evpLastC!=null?hexCenter(r.evpLastC):null;
  const g=geo(),h0=nodeHex(nodeById(r.at)),[x0,y0]=hexCenter(h0),occ=new Set();
  // không đặt lên địa điểm: cả cụm ô, vùng tranh đã vẽ (rộng hơn cụm ô) và một vòng quanh cụm ô — người dùng 2026-11-29
  for(const R0 of w.regions)for(const n of R0.nodes){const P=placeCells(n),V=(typeof O_ANH!=='undefined'&&O_ANH.ve&&O_ANH.ve.includes(n.id)&&typeof vungVe==='function')?vungVe(n.veHex!=null?n.veHex:nodeHex(n),veR(n),n.type,0):[];
    for(const c of V)occ.add(c);for(const c of P){occ.add(c);for(const b of hexNb(c))occ.add(b);}
    if(w.roi&&typeof noiChe==='function')for(const c of noiChe(n))occ.add(c);} // hình rời (core2/93): ô dưới hình không đặt sự kiện, kề bên thì được
  const C=[];for(let c=0;c<HN;c++){if(!VIS[c]||occ.has(c)||L.some(p=>p.c===c)||g.reg[c]<0||!terWalk(g.ter[c])||g.ter[c]===4)continue;const [x,y]=hexCenter(c),d=Math.hypot(x-x0,y-y0)/HEXW;if(d<2||d>EVP_R)continue;if(xa&&Math.hypot(x-xa[0],y-xa[1])/HEXW<EVP_XA)continue;C.push(c);}
  while(L.length<EVP_MAX&&C.length){const i=Math.floor(R()*C.length),c=C.splice(i,1)[0];const id=pickEvent(WP_TY[g.ter[c]],'road');if(!id||!EVMAP[id])continue;
    L.push({c,id,k:evpNhom(id),t:w.t+EVP_HAN*HD});r.evpLastM=m;r.evpLastC=c;for(const b of hexNb(c)){const j=C.indexOf(b);if(j>=0)C.splice(j,1);}dbg('evp.moi',{c,id});}}
// tới đúng ô có điểm sự kiện: sự kiện bắt đầu (không gieo thêm chuyện đi đường)
function evpArrive(id){const r=G.run;if(!r||r.moving||r.scene)return false;const n=nodeById(id);if(!n)return false;const p=evpAt(nodeHex(n));if(!p)return false;
  evpList().splice(evpList().indexOf(p),1);r.place={n:n.name,t:n.type};startEvent(p.id);if(r.scene){r.scene.back=null;r.scene.road=1;}dbg('evp.toi',{c:p.c,id:p.id});return true;}
{const _qa=questArrive;questArrive=function(b){const x=_qa.apply(this,arguments);evpArrive(b);return x;};}
{const _rr=roadRoll;roadRoll=function(){if(G.run&&G.run.scene)return;return _rr.apply(this,arguments);};}
{const _ar=arrive;arrive=function(id){const x=_ar.apply(this,arguments);evpTick();return x;};}

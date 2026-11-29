// ================= TRUYỀN TỐNG TRẬN (người dùng 2026-11-30) =================
// Có ở mọi thành, tông môn, thế lực (ma đạo) — trấn thì không. Bấm công trình -> bản đồ nhỏ các nơi có trận,
// chọn nơi đến -> nút ghi rõ linh thạch (hạ phẩm) và thời gian. Đi càng xa càng tốn; nhanh hơn tự đi rất nhiều.
// Tông môn: người ngoài dùng trận của tông phải trả thêm (TT.ngoai), đồng môn được bớt (TT.dongMon).
const TT={goc:12,moi100:9,gioGoc:2,giam:0.04,ngoai:1.5,dongMon:0.5};
function ttCo(n){return !!n&&n.state!=='ruin'&&(n.type==='thanh'||n.type==='tong'||n.type==='ma');}
function ttDs(){const L=[];for(const R0 of W().regions)for(const n of R0.nodes)if(ttCo(n)&&(n.fog>=1||n.memory))L.push(n);return L;}
function ttLaDongMon(n){return n&&n.type==='tong'&&typeof contentOwnSect==='function'&&contentOwnSect(n);}
// phí: theo khoảng cách thẳng (đơn vị bản đồ); trận của tông môn: tính theo nơi đi và nơi đến
function ttPhi(a,b){const d=Math.hypot(a.x-b.x,a.y-b.y);let p=TT.goc+d/100*TT.moi100;
  for(const n of [a,b])if(n.type==='tong')p*=ttLaDongMon(n)?TT.dongMon:TT.ngoai;
  return Math.max(1,Math.round(p*(SC[rT()]||1)));}
// thời gian: vài giờ cộng một phần nhỏ thời gian đi bộ
function ttGio(a,b){const di=travelHours(findPath(a.id,b.id));return Math.max(TT.gioGoc,Math.round(TT.gioGoc+(isFinite(di)?di:0)*TT.giam));}
function ttMo(){const r=G.run,n=curNode();if(!r||!ttCo(n))return false;if(typeof UI!=='undefined')UI.modal={k:'truyen',from:n.id,sel:null};dbg('tt.mo',{n:n.id});return true;}
function ttDi(to,from){const r=G.run;if(!r)return false;const U=typeof UI!=='undefined'?UI:{};const a=nodeById(from!=null?from:U.modal&&U.modal.from!=null?U.modal.from:r.at),b=nodeById(to);
  if(!a||!b||a===b||!ttCo(b))return false;const p=ttPhi(a,b),h=ttGio(a,b);if((r.st||0)<p){note('Không đủ '+p+' linh thạch hạ phẩm để truyền tống.','dn');return false;}
  r.st-=p;r.moving=null;U.modal=null;r.scene=null;advanceTime(h);if(!G.run)return true;
  r.region=idReg(b.id);arrive(b.id);if(typeof visReset==='function'){visReset();visLoad();}
  log('Truyền tống từ '+a.name+' tới '+b.name+', tốn '+p+' linh thạch, '+durH(h)+'.');note('Đã truyền tống tới '+b.name+'.','up');
  dbg('tt.di',{tu:a.id,toi:b.id,p,h});openPlace(b.id);return true;}
// công trình trong địa điểm
{const _pa=placeActs;placeActs=function(n){const L=_pa.apply(this,arguments);
  if(G.run&&ttCo(n)&&!L.some(a=>a.a==='truyen'))L.push({a:'truyen',i:'',l:'Truyền tống trận',h:0,tip:'Dùng linh thạch truyền tống tới thành, tông môn hay thế lực khác. Đi càng xa càng tốn, nhanh hơn tự đi nhiều.',dis:false,x:''});return L;};}

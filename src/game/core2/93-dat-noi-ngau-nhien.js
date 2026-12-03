// ================= ĐẶT ĐỊA ĐIỂM NGẪU NHIÊN THEO CHỖ HỢP LÝ (người dùng 2026-11-29) =================
// Bản đồ chỉ còn MỘT ảnh (bản đồ đã mở gốc, không vẽ công trình); mỗi địa điểm là một HÌNH RỜI dán lên (ui/05-gfx.js, map-dd-*).
// Vị trí ngẫu nhiên theo hạt giống của thế giới: thế giới mới (kiếp đầu) rải lại, các kiếp sau dùng chung thế giới nên giữ nguyên.
// Chỗ đứng theo loại ô (CHO_DAT, tools/cho-dat.py): d đỉnh núi, r đất rộng, b đất bằng, s sườn, k núi rừng dày, n nước, 0 bỏ.
//  - tông môn / thế lực: đỉnh núi lớn hoặc đất rộng thoáng      - thành, trấn, chợ: chỉ đất bằng, không sườn núi, không sát nước
//  - hang động, bí cảnh, di tích, mỏ, mộ…: sườn núi / rừng / đỉnh  - nước: sông, biển, thuỷ phủ (bí cảnh / linh địa dưới nước)
// Cùng loại không gần nhau (DN_CACH), mọi nơi cách nhau ít nhất DN_MIN, hình rời không chồng hình rời (khung hình + khe DN_KHE).
const DN_CHO={tong:'dr',ma:'dsr',thanh:'rb',tuthanh:'rb',tran:'rb',tutran:'rb',cho:'rb',ancu:'bsr',duoc:'brs',
  dong:'skd',dongthien:'skd',bicanh:'skdr',ditich:'sbkd',khoang:'skd',como:'sbk',yeusao:'ks',sao:'ks',linhdia:'sbkr',phe:'bsr',
  nui:'dk',rung:'ks',hoang:'bsr',dam:'bs',thien:'drkbs',song:'n',bien:'n',ai:'sk'};
const DN_NUOC={bicanh:0.2,linhdia:0.15}; // tỉ lệ bí cảnh / linh địa nằm dưới nước (thuỷ phủ, long cung, linh tuyền giữa hồ)
// khung hình rời (đơn vị thế giới): bề ngang, tỉ lệ cao / ngang. Khớp tools/dia-diem-roi.py ghephet (W, tông môn ×1.35)
const DN_HINH={tong:[210,1.0],thanh:[99,0.72],tuthanh:[99,0.8],tutran:[75,0.75],ma:[90,0.85]};
const dnHinh=t=>DN_HINH[t]||[58,0.8];
const DN_MIN=60,DN_KHE=8;
const DN_CACH={'tong:tong':240,'thanh:thanh':260,'thanh:tuthanh':220,'tuthanh:tuthanh':220,'thanh:tran':130,'thanh:tutran':130,'tuthanh:tran':120,'tuthanh:tutran':120,
  'tran:tran':120,'tran:tutran':110,'tutran:tutran':120,'cho:cho':150,'ma:ma':260,'ma:tong':220,'tong:thanh':180,'tong:tuthanh':160};
function dnCach(a,b){return DN_CACH[a+':'+b]||DN_CACH[b+':'+a]||(a===b?90:DN_MIN);}
// khung hình rời của một nơi: chân hình ở dưới tâm ô gốc một chút, hình vươn lên phía bắc
function dnKhung(t,x,y){const [w,k]=dnHinh(t),h=w*k,fy=y+HEXP*0.45;return [x-w/2,fy-h,x+w/2,fy];}
function noiKhung(n){return dnKhung(n.type,n.x,n.y);}
// các ô nằm dưới hình rời (sự kiện không đặt lên, rê chuột vào là trúng nơi đó)
function noiChe(n){const [x0,y0,x1,y1]=noiKhung(n),out=[];for(let c=0;c<HN;c++){const [x,y]=hexCenter(c);if(x>=x0&&x<=x1&&y>=y0&&y<=y1)out.push(c);}return out;}
// Gộp loại (người dùng 2026-11-29): thành tu sĩ -> thành, trấn tu sĩ -> trấn. Thành có đủ công trình phàm nhân + tu sĩ;
// trấn bán đồ phàm nhân, một số trấn (ngẫu nhiên, n.tuSi) có thêm quầy đồ tu sĩ nhỏ, ít và kém hơn thành.
// Theo quận: tối đa DN_THANH thành, tối thiểu DN_TRAN trấn (quận toàn núi thì trấn đứng ở chỗ bằng nhất có thể).
const DN_THANH=2,DN_TRAN=2,DN_TRAN_MAX=4,DN_TUSI=0.35;
const dnLaNuoc=(g,c)=>!terWalk(g.ter[c])||g.ter[c]===4||(typeof O_NUOC!=='undefined'&&O_NUOC[c]==="1");
function datNoi(w){const g=geoFor(w);
  return seeded('datnoi'+w.seed,()=>{
    const moi=!w.roi&&!w.giuSo;
    if(moi)for(const R0 of w.regions)for(const n of R0.nodes){if(n.type==='tuthanh'){n.type='thanh';n.goc='tuthanh';}else if(n.type==='tutran'){n.type='tran';n.tuSi=1;n.goc='tutran';}else if(n.type==='tran'&&R()<DN_TUSI)n.tuSi=1;}
    const all=[];for(const R0 of w.regions)for(const n of R0.nodes)all.push(n);
    const da=[],blk=new Uint8Array(HN);const nuocK=c=>dnLaNuoc(g,c);
    const theo={};for(let c=0;c<HN;c++){const k=g.reg[c];if(k<0)continue;let ch=CHO_DAT[c]||'0';if(nuocK(c))ch='n';else if(ch==='0')continue;
      if(ch!=='n'&&'rb'.includes(ch)&&hexNb(c).some(nuocK))ch='s'; // sát nước: thành trấn không đứng
      (theo[k+ch]||(theo[k+ch]=[])).push(c);}
    const tron=a=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(R()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;};
    const quanDem={};const qd=(d,t)=>(quanDem[d+t]||0);
    const regOf=n=>{const h=nodeHex(n);return g.reg[h]>=0?g.reg[h]:idReg(n.id);};
    // tìm chỗ cho n trong khu k, loại chỗ `cho`, lọc quận `qf`; nới dần khoảng cách
    function tim(n,k,cho,qf,lans){const R_=n.type==='tong'?((n.quy||1)>=3?3:2):isThanhT(n.type)||n.type==='ma'?1:0;
      for(const lan of lans){const he=[1,0.8,0.6,0.45,0.3][lan];
        const C=[];for(const x of cho)if(theo[k+x])C.push(...theo[k+x]);tron(C);
        for(const c of C){if(blk[c]||(qf&&!qf(g.dist[c])))continue;const [x,y]=hexCenter(c);const kh=dnKhung(n.type,x,y);
          if(kh[0]<20||kh[2]>WORLD_W-20||kh[1]<10||kh[3]>WORLD_H-10)continue;
          const cells=R_?hinhLG(c,R_):[c];if(!cells||cells.some(q=>blk[q]||g.reg[q]!==k||(cho!=='n'&&nuocK(q))))continue;
          let ok=true;for(const o of da){const d=Math.hypot(o.x-x,o.y-y);if(d<dnCach(n.type,o.t)*he){ok=false;break;}
            if(kh[0]<o.k[2]+DN_KHE&&kh[2]>o.k[0]-DN_KHE&&kh[1]<o.k[3]+DN_KHE&&kh[3]>o.k[1]-DN_KHE){ok=false;break;}}
          if(ok)return {c,x,y,kh,cells,lan};}}
      return null;}
    function dat(n,got,k){n.hex=got.c;n.x=Math.round(got.x*10)/10;n.y=Math.round(got.y*10)/10;n.cells=got.cells;n.hinh=String(got.cells.length);delete n.veHex;delete n.veR;
      n.bt=Math.floor(R()*1e6);for(const q of got.cells){blk[q]=1;for(const b of hexNb(q))blk[b]=1;}
      const d=g.dist[got.c];quanDem[d+n.type]=qd(d,n.type)+1;da.push({t:n.type,r:k,x:got.x,y:got.y,k:got.kh});n.datOk=1;}
    const boDuoc=n=>moi&&!n.anchor&&!n.sectFix&&!n.dp&&n.type!=='tong';
    let thieu=0;
    // 1. tông môn, ma đạo
    for(const n of tron(all.filter(n=>n.type==='tong'||n.type==='ma'))){n.nuoc=0;const k=regOf(n);const got=tim(n,k,DN_CHO[n.type],null,[0,1,2,3,4])||tim(n,k,'drbsk',null,[3,4]);
      if(got)dat(n,got,k);}
    // 2. thành: tối đa DN_THANH mỗi quận; thừa thì thành trấn
    for(const n of tron(all.filter(n=>n.type==='thanh'))){const k=regOf(n);const got=tim(n,k,'rb',d=>qd(d,'thanh')<DN_THANH,[0,1,2]);
      if(got)dat(n,got,k);else if(moi&&!n.anchor){n.type='tran';n.name=placeName('tran',w);}else{const g2=tim(n,k,'rbs',d=>qd(d,'thanh')<DN_THANH,[2,3,4])||tim(n,k,'rbs',null,[2,3,4]);if(g2)dat(n,g2,k);}}
    // 3. trấn: mỗi quận ít nhất DN_TRAN (thiếu nút thì sinh thêm), còn lại rải tối đa DN_TRAN_MAX mỗi quận
    const quan={};for(let c=0;c<HN;c++){const d=g.dist[c],k=g.reg[c];if(d>=0&&k>=0&&CHO_DAT[c]!=='0'&&!nuocK(c))(quan[d]||(quan[d]={k,n:0})).n++;}
    const cho=all.filter(n=>n.type==='tran'&&!n.datOk);tron(cho);
    for(const d of tron(Object.keys(quan).map(Number))){const k=quan[d].k;
      for(let i=qd(d,'tran');i<DN_TRAN;i++){let n=cho.find(x=>regOf(x)===k);
        if(!n&&moi){const R0=w.regions[k],tp=all.find(x=>x.type==='tran')||R0.nodes[0];let j=R0.nodes.length;while(R0.nodes.some(x=>x.id===mkId(k,j)))j++;
          n=Object.assign(JSON.parse(JSON.stringify(tp)),{id:mkId(k,j),r:k,type:'tran',name:placeName('tran',w),anchor:0,dp:0,sectFix:0,owner:null,shop:null,quy:0,tuSi:R()<DN_TUSI?1:0,datOk:0});
          R0.nodes.push(n);all.push(n);const nb=R0.nodes[0];if(nb&&nb!==n)R0.edges.push({a:n.id,b:nb.id,len:1});cho.push(n);}
        if(!n)break;
        let got=tim(n,k,'rb',x=>x===d,[0,1,2,3])||tim(n,k,'sb',x=>x===d,[2,3,4])||tim(n,k,'skd',x=>x===d,[3,4])||tim(n,k,'rbskd',x=>x===d,[4]);
        if(!got){let c=-1;for(let q=0;q<HN&&c<0;q++)if(!blk[q]&&g.dist[q]===d&&g.reg[q]===k&&!nuocK(q))c=q; // quận chật / toàn núi: ô trống bất kỳ trong quận
          if(c>=0){const [x,y]=hexCenter(c);got={c,x,y,kh:dnKhung(n.type,x,y),cells:[c]};dbg('dn.tranEp',{d});}}
        if(!got)break;cho.splice(cho.indexOf(n),1);dat(n,got,k);}}
    for(const n of cho.slice()){const k=regOf(n);const got=tim(n,k,'rb',d=>qd(d,'tran')<DN_TRAN_MAX,[0,1,2]);if(got){dat(n,got,k);continue;}
      if(boDuoc(n)){n.xoa=1;thieu++;}else{const g2=tim(n,k,'rbsk',null,[3,4]);if(g2)dat(n,g2,k);}}
    // 4. còn lại
    for(const n of tron(all.filter(n=>!n.datOk&&!n.xoa))){const k=regOf(n);n.nuoc=0;
      let ch=DN_CHO[n.type]||'sbk';if(DN_NUOC[n.type]&&R()<DN_NUOC[n.type]){ch='n';n.nuoc=1;}
      let got=tim(n,k,ch,null,[0,1,2,3]);if(!got&&ch==='n'){n.nuoc=0;ch=DN_CHO[n.type]||'sbk';got=tim(n,k,ch,null,[0,1,2,3]);}
      if(!got&&!isTownT(n.type))got=tim(n,k,'bsrkd',null,[4]);
      if(got){dat(n,got,k);continue;}
      if(boDuoc(n)){n.xoa=1;thieu++;continue;}
      thieu++;const c0=nodeHex(n),[x0,y0]=hexCenter(c0);let c=c0,bd=1e18;for(let q=0;q<HN;q++){if(blk[q]||g.reg[q]!==k||nuocK(q))continue;const [x,y]=hexCenter(q),d=(x-x0)**2+(y-y0)**2;if(d<bd){bd=d;c=q;}}const [x,y]=hexCenter(c);dat(n,{c,x,y,kh:dnKhung(n.type,x,y),cells:[c]},k);dbg('dn.thieu',{id:n.id,t:n.type});}
    for(const n of all)delete n.datOk;
    for(const R0 of w.regions){const xo=new Set(R0.nodes.filter(n=>n.xoa).map(n=>n.id));if(xo.size){R0.nodes=R0.nodes.filter(n=>!n.xoa);R0.edges=R0.edges.filter(e=>!xo.has(e.a)&&!xo.has(e.b));}
      for(const n of R0.nodes)if(!R0.edges.some(e=>e.a===n.id||e.b===n.id)){const o=R0.nodes.filter(m=>m!==n).sort((a,b)=>Math.hypot(a.x-n.x,a.y-n.y)-Math.hypot(b.x-n.x,b.y-n.y))[0];if(o)R0.edges.push({a:n.id,b:o.id,len:1});}}
    // đường nối dựng lại theo chỗ mới: mỗi nơi nối 3 nơi gần nhất, rồi nối các mảng rời cho cả khu liền một mạng
    const allId=new Map();for(const R1 of w.regions)for(const n of R1.nodes)allId.set(n.id,n);
    for(const R0 of w.regions){const N=R0.nodes,E=new Map(),key=(a,b)=>a<b?a+':'+b:b+':'+a,d=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y);
      const add=(a,b)=>{if(a!==b)E.set(key(a.id,b.id),{a:a.id,b:b.id,len:Math.round(d(a,b))});};
      if(moi){for(const n of N)N.filter(m=>m!==n).sort((p,q)=>d(n,p)-d(n,q)).slice(0,3).forEach(m=>add(n,m));}else for(const e of R0.edges){const a=N.find(n=>n.id===e.a),b=N.find(n=>n.id===e.b);if(a&&b)add(a,b);}
      const goc={};const tim=x=>goc[x]===undefined||goc[x]===x?(goc[x]=x):(goc[x]=tim(goc[x]));for(const e of E.values())goc[tim(e.a)]=tim(e.b);
      for(let lap=0;lap<N.length;lap++){const nh={};for(const n of N)(nh[tim(n.id)]||(nh[tim(n.id)]=[])).push(n);const M=Object.values(nh);if(M.length<=1)break;
        let best=null;for(const a of M[0])for(const L of M.slice(1))for(const b of L){const x=d(a,b);if(!best||x<best[2])best=[a,b,x];}add(best[0],best[1]);goc[tim(best[0].id)]=tim(best[1].id);}
      for(const e of R0.edges){const a=allId.get(e.a),b=allId.get(e.b);if(a&&b&&(N.indexOf(a)<0||N.indexOf(b)<0))add(a,b);} // giữ đường sang khu khác
      R0.edges=[...E.values()];}
    w.roi=1;if(GEO){GEO.paths={};GEO.nodeAt=null;}dbg('dn.xong',{n:all.length,thieu});return w;});}
// công trình tu sĩ: thành có đủ, trấn có quầy tu sĩ (n.tuSi) thì thêm phường thị + ngân phường
if(typeof DAT!=='undefined'){const T_=DAT.goc.tuthanh||[];DAT.goc.thanh=[...new Set([...(DAT.goc.thanh||[]),...T_])];
  for(const k in CONG_TRINH){const c=CONG_TRINH[k];if(!c.noi)continue;if(c.noi.includes('tuthanh')&&!c.noi.includes('thanh'))c.noi.push('thanh');if(c.noi.includes('tutran')&&!c.noi.includes('tran'))c.noi.push('tran');}}
if(typeof datGen==='function'){const _dg=datGen;datGen=function(n,L){const d=_dg.apply(this,arguments);
  if(n&&n.type==='tran'&&n.tuSi)for(const ct of ['phuong_thi','doi_lt'])if(CONG_TRINH[ct]&&!d.o.some(c=>c.ct===ct))d.o.push({ct,chu:null,goc:1});return d;};}
// đồ tu sĩ ở trấn: ít hơn và kém hơn thành
if(typeof openShop==='function'){const _os=openShop;openShop=function(n){_os.apply(this,arguments);const sc=G.run&&G.run.scene;
  if(n&&n.type==='tran'&&sc&&sc.type==='shop'&&!(n.shop&&n.shop.tran)){let bo=0;sc.items=sc.items.filter(it=>{if(it.k==='skill'&&!bo){bo=1;return false;}if(it.k==='pill'&&it.q>0)it.q=0;return true;});
    for(const it of sc.items)if(it.k==='relic'&&it.rel&&it.rel.tier>0){const rel=genRelic(Math.max(0,it.rel.tier-1));it.rel=rel;it.p=price(70+rel.tier*45);}
    if(n.shop){n.shop.items=sc.items;n.shop.tran=1;}dbg('dn.shopTran',{n:n.id,sl:sc.items.length});}};}
{const _gw=genWorld;genWorld=function(seed){const w=_gw.apply(this,arguments);datNoi(w);return w;};}
// bản lưu cũ (địa điểm vẽ thẳng vào ảnh): rải lại theo luật mới, giữ tên / id
if(typeof loadData==='function'){const _ld=loadData;loadData=function(d){const w=d&&d.meta&&d.meta.world;const cu=w&&w.regions&&!w.roi;if(cu){w.giuSo=1;datNoi(w);}const x=_ld.apply(this,arguments);
  if(cu&&G.run){G.run.moving=null;if(typeof visReset==='function'){visReset();visLoad();}}return x;};}
// biến thể hình rời của một nơi: tông môn theo phái (sect.kind), nơi khác theo loại; nơi dưới nước dùng hình thuỷ phủ
const DN_PHAI={dao:['chinh','thu'],kiem:['kiem'],dan:['dan'],tran:['tran'],khi:['khi','khoi'],phu:['phu'],ma:['ma'],am:['hon','doc'],phat:['phat']};
function noiAnhKhoa(n){const M=typeof ASSET!=='undefined'&&ASSET.map;if(!M)return null;const ds=k=>Object.keys(M).filter(x=>x.startsWith(k)).sort();
  let L=[];
  if(n.type==='tong'){const s=(W().sects||[]).find(x=>x.n===n.owner||x.n===n.name);const P_=(s&&DN_PHAI[s.kind])||[s&&s.al==='ma'?'ma':'chinh'];for(const ph of P_)L=L.concat(ds('map-dd-tong-'+ph+'-'));if(!L.length)L=ds('map-dd-tong-');}
  else if(n.nuoc)L=ds('map-dd-thuy-');
  else if(n.type==='tran'&&n.tuSi)L=ds('map-dd-tutran-');
  if(!L.length)L=ds('map-dd-'+n.type+'-');if(!L.length&&n.type==='yeusao')L=ds('map-dd-sao-');
  return L.length?L[(n.bt||0)%L.length]:null;}
// 2026-12: tên ghép tiền tố + hậu tố trùng chữ ("Thi Âm Thi Động", "Thúy Trúc Trúc Xá"): đổi sang hậu tố khác cùng loại không trùng chữ.
// Không gọi máy ngẫu nhiên (giữ nguyên hạt giống thế giới); chỉ áp cho thế giới mới tạo.
function tenTrungChu(n){const w=String(n||'').toLowerCase().split(/\s+/);return new Set(w).size<w.length;}
function tenDoiHauTo(n){if(!tenTrungChu(n))return n;const ds=[...Object.values(SECT_SFX)].concat(Object.values(NEWT||{}).map(x=>x.sfx||[]),Object.values((typeof PLACE!=='undefined'&&PLACE.sfx)||{}).filter(Array.isArray));
  for(const L of ds){const s=L.filter(x=>n.endsWith(' '+x)).sort((a,b)=>b.length-a.length)[0];if(!s)continue;const pre=n.slice(0,n.length-s.length-1);
    const pw=new Set(pre.toLowerCase().split(/\s+/));const alt=L.find(x=>x!==s&&!x.toLowerCase().split(/\s+/).some(t=>pw.has(t))&&!tenTrungChu(pre+' '+x));if(alt)return pre+' '+alt;}
  // không có hậu tố thay thế: bỏ chữ lặp lần sau ("Hắc Sát Sát Môn" → "Hắc Sát Môn")
  const seen=new Set(),o=[];for(const x of String(n).split(/\s+/)){const k=x.toLowerCase();if(seen.has(k))continue;seen.add(k);o.push(x);}return o.length>=2?o.join(' '):n;}
{const _gw=genWorld;genWorld=function(seed){const w=_gw.apply(this,arguments);try{const doi={};
  for(const sc of w.sects||[]){const m=tenDoiHauTo(sc.n);if(m!==sc.n){doi[sc.n]=m;sc.n=m;}}
  for(const R0 of w.regions||[])for(const n of R0.nodes||[]){if(doi[n.name])n.name=doi[n.name];else{const m=tenDoiHauTo(n.name);if(m!==n.name){doi[n.name]=m;n.name=m;}}if(n.owner&&doi[n.owner])n.owner=doi[n.owner];}
  const K=Object.keys(doi);if(K.length){dbg('ten.hauTo',doi);
    // đổi đồng bộ mọi chỗ khác trong thế giới có ghi tên cũ (thiên kiêu thuộc tông nào, sử ký…)
    const sua=v=>{let x=v;for(const k of K)if(x.includes(k))x=x.split(k).join(doi[k]);return x;};
    const di=(o,d)=>{if(!o||typeof o!=='object'||d>8)return;for(const k of Object.keys(o)){const v=o[k];if(typeof v==='string'){const m=sua(v);if(m!==v)o[k]=m;}else if(v&&typeof v==='object')di(v,d+1);}};
    for(const k of Object.keys(w))if(k!=='regions')di(w[k],0);}
  }catch(e){console.error(e);}return w;};}

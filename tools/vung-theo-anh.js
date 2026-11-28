// Chia lại ô đất mỗi nơi theo đúng tranh đã vẽ (người dùng 2026-11-28): ô nào bị tranh của nơi đó phủ đủ nhiều thì thuộc nơi đó, hình dạng tự do.
//   python tools/vung-theo-anh.py && node tools/vung-theo-anh.js   -> sửa src/game/core2/03e-bo-cuc-co-dinh.js (cells, hex, x, y, độ dài đường)
const fs = require('fs'), vm = require('vm');
const ctx = vm.createContext({ console, Math, JSON, Date, performance: { now: () => Date.now() } });
vm.runInContext(require('./ghep').script(['core', 'core2', 'data']), ctx, { filename: 'l.js' });
const P = JSON.parse(fs.readFileSync('work/vung-diem.json', 'utf8'));
const p = 'src/game/core2/03e-bo-cuc-co-dinh.js'; let t = fs.readFileSync(p, 'utf8');
const m = t.match(/const DD_BOCUC=(\{.*\});/s); const D = JSON.parse(m[1]);
ctx.VTA_D = D; ctx.VTA_P = P;
const kq = vm.runInContext(`(()=>{const w=ddBoCuc(DD_HAT),g=geoFor(w);const NN=VTA_D.regions.flatMap(R=>R.nodes);
  const DT=(${'HEXW'}*${'HEXW'}*0.866)/((VTA_P.buoc/VTA_P.S2)**2); // số điểm phủ kín một ô
  const dem={};for(const [id,L] of Object.entries(VTA_P.diem)){const c={};for(const [x,y] of L){const h=hexAt(x,y);if(h>=0)c[h]=(c[h]||0)+1;}dem[id]=c;}
  const KV={},LOAI={};for(const R of VTA_D.regions)for(const n of R.nodes){KV[n.id]=R.k;LOAI[n.id]=n.type;}
  const hop=(id,h)=>terWalk(g.ter[h])&&g.reg[h]===KV[id]&&!(LOAI[id]==='tong'&&g.ter[h]===4); // ô đi được, cùng đại khu vực; tông môn không lấy ô sông
  const chu=new Map(); // ô -> [id, độ phủ]
  for(const [id,c] of Object.entries(dem))for(const [h,v] of Object.entries(c)){const f=v/DT;if(f<0.2||!hop(+id,+h))continue;const o=chu.get(+h);if(!o||o[1]<f)chu.set(+h,[+id,f]);}
  const nhan={};for(const [h,[id]] of chu)(nhan[id]||(nhan[id]=[])).push(h);
  let doi=0,thieu=[];const di=x=>terWalk(g.ter[x])&&g.ter[x]!==4;
  for(const n of NN){if(!dem[n.id])continue;let L=nhan[n.id]||[];
    if(!L.length){const best=Object.entries(dem[n.id]).sort((a,b)=>b[1]-a[1]).find(([h])=>!chu.has(+h)&&hop(n.id,+h));if(best){L=[+best[0]];chu.set(+best[0],[n.id,0]);}else{thieu.push(n.id);const c0=n.hex;let tot=null;for(let c=0;c<HN;c++){if(chu.has(c)||!hop(n.id,c))continue;const [a1,b1]=hexCenter(c),[e1,f1]=hexCenter(c0),d1=Math.hypot(a1-e1,b1-f1);if(!tot||d1<tot[0])tot=[d1,c];}if(!tot)continue;L=[tot[1]];chu.set(tot[1],[n.id,0]);}}
    const ys=L.map(c=>hexCenter(c)[1]),y0=Math.min(...ys),y1=Math.max(...ys);
    const diem=c=>(dem[n.id][c]||0)*(1+1.5*(hexCenter(c)[1]-y0)/Math.max(1,y1-y0))*(di(c)?1:0.2); // gốc: ô dưới chân tranh (cổng / lối vào), ưu tiên đi được
    const goc=L.slice().sort((a,b)=>diem(b)-diem(a))[0];
    if(n.veHex==null)n.veHex=n.hex; if(n.veR==null)n.veR={1:0,7:1,19:2,37:3}[(n.cells||[n.hex]).length]||0;
    const cu=JSON.stringify([n.hex,(n.cells||[]).slice().sort()]);n.cells=L.slice().sort((a,b)=>a-b);n.hex=goc;const [x,y]=hexCenter(goc);n.x=Math.round(x*10)/10;n.y=Math.round(y*10)/10;n.hinh='tu';
    if(cu!==JSON.stringify([n.hex,n.cells]))doi++;}
  // nơi không có tranh (nếu còn) mà ô gốc bị nơi khác chiếm: dời sang ô trống gần nhất
  for(const n of NN){if(dem[n.id])continue;const c0=n.hex;if(!chu.has(c0))continue;let tot=null;for(let c=0;c<HN;c++){if(chu.has(c)||!di(c)||g.dist[c]!==g.dist[c0]||g.reg[c]!==KV[n.id])continue;const [a,b]=hexCenter(c),[e,f]=hexCenter(c0),d=Math.hypot(a-e,b-f);if(!tot||d<tot[0])tot=[d,c];}
    if(tot){n.hex=tot[1];n.cells=[tot[1]];const [x,y]=hexCenter(tot[1]);n.x=x;n.y=y;}}
  const by={};for(const n of NN)by[n.id]=n;for(const R of VTA_D.regions)for(const e of R.edges){const a=by[e.a],b=by[e.b];if(a&&b)e.len=Math.round(Math.hypot(a.x-b.x,a.y-b.y));}
  return JSON.stringify({doi,thieu,nh:Object.keys(dem).length});})()`, ctx);
console.log(kq);
t = t.replace(m[1], JSON.stringify(D)); fs.writeFileSync(p, t);

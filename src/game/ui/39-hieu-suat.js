// Bảng hiệu suất góc trên trái, nút ✕ để tắt (Dev test > Bản đồ > "Bảng hiệu suất"): khung hình/giây của bản đồ và của trình duyệt, thời gian vẽ một khung
// (tách từng phần: nền ảnh, lưới/ranh, mây, tên, điểm), số lần treo dài (>50 ms), bộ nhớ JS, độ nét. Bật/tắt lưu ở localStorage.
var PERF_ON=(()=>{try{return localStorage.getItem('ps-perf')==='1';}catch(e){return false;}})();
const PERF={raf:0,rafN:0,rafT:performance.now(),lt:0,ltN:0,ltMax:0,slow:0};
(function perfRaf(){const t=performance.now();if(PERF.last){const d=t-PERF.last;if(d>50)PERF.slow++;}PERF.last=t;PERF.rafN++;if(t-PERF.rafT>=1000){PERF.raf=Math.round(PERF.rafN*1000/(t-PERF.rafT));PERF.rafN=0;PERF.rafT=t;}requestAnimationFrame(perfRaf);})();
try{new PerformanceObserver(l=>{for(const e of l.getEntries()){PERF.ltN++;PERF.ltMax=Math.max(PERF.ltMax,e.duration);}}).observe({entryTypes:['longtask']});}catch(e){}
function perfText(){const M=typeof Map2!=='undefined'?Map2:null,pf=(M&&M.pf)||{},r1=x=>(Math.round((x||0)*10)/10).toFixed(1);
  const mem=performance.memory?Math.round(performance.memory.usedJSHeapSize/1048576)+' MB':'—';
  const L=['Bản đồ: '+(M?M.fps:0)+' khung/giây · trình duyệt '+PERF.raf,
    'Vẽ 1 khung: '+r1(M&&M.ms)+' ms',
    '  nền '+r1(pf.nen)+' · lưới '+r1(pf.luoi)+' · mây '+r1(pf.may),
    '  tên '+r1(pf.ten)+' · điểm '+r1(pf.diem),
    'Khựng >50ms: '+PERF.slow+' · treo dài: '+PERF.ltN+(PERF.ltMax?' (lâu nhất '+Math.round(PERF.ltMax)+' ms)':''),
    'Bộ nhớ JS: '+mem+' · DOM '+document.getElementsByTagName('*').length,
    'Độ nét: dpr '+(M?r1(M.dpr):'?')+' · mức '+(M?M.lv:'?')+' · ảnh '+(M&&M.anhLon||0)+'px · z '+(M?r1(M.cam.z):'?')];
  return L.join('\n');}
setInterval(()=>{let el=document.getElementById('perfb');if(!PERF_ON){if(el)el.hidden=true;return;}
  if(!el){el=document.createElement('div');el.id='perfb';el.style.cssText='position:fixed;left:8px;top:8px;z-index:99999;background:rgba(20,12,6,.86);color:#f1dcaa;font:12px/1.45 ui-monospace,Consolas,monospace;white-space:pre;padding:8px 30px 8px 10px;border-radius:8px;pointer-events:none;border:1px solid #6b4a26';
    const tx=document.createElement('div');tx.className='pf-tx';const x=document.createElement('button');x.textContent='✕';x.title='Tắt bảng hiệu suất';
    x.style.cssText='position:absolute;right:4px;top:4px;pointer-events:auto;cursor:pointer;background:none;border:0;color:#f1dcaa;font:14px/1 sans-serif;padding:3px 5px';
    x.onclick=e=>{e.stopPropagation();ACT.devPerf();};el.append(tx,x);document.body.appendChild(el);}
  el.hidden=false;el.querySelector('.pf-tx').textContent=perfText();PERF.slow=0;PERF.ltN=0;PERF.ltMax=0;},1000);
ACT.devPerf=()=>{PERF_ON=!PERF_ON;try{localStorage.setItem('ps-perf',PERF_ON?'1':'0');}catch(e){}if(typeof dbg==='function')dbg('dev.perf',{on:PERF_ON});note(PERF_ON?'Đã bật bảng hiệu suất (góc trên trái).':'Đã tắt bảng hiệu suất.','up');render();};

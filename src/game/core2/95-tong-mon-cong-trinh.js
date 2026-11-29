// ================= TÔNG MÔN: CHỨC VỊ, BỔNG LỘC, CÔNG TRÌNH (người dùng 2026-11-30) =================
// Bên trong tông môn là một cảnh có các công trình (canh/DiaDiem.jsx, TM_CT); bấm công trình mở hộp riêng (hop-thoai/CongTrinhTong.jsx).
// Dữ liệu người chơi: r.tmon = {k: tên tông, cv: chức vị, tich: tổng cống hiến từng kiếm, bongM: tháng lĩnh bổng gần nhất,
//   nv/nvM: nhiệm vụ tông tháng này, tk/tkM: sách ở Tàng Kinh Các, tb/tbM: hàng ở Tụ Bảo Lâu, dvM/ldM/ltM/htM/lhM: tháng đã dùng}.
// Cống hiến (chGet/chAdd, core2/03) là tiền của tông; tổng từng kiếm (tich) quyết định thăng chức.
const TM_CV=[{n:'Ngoại môn đệ tử',ma:'Tạp dịch',ch:0,realm:0,bong:6,tk:1},{n:'Nội môn đệ tử',ma:'Môn đồ',ch:300,realm:1,bong:20,tk:2},
  {n:'Chân truyền đệ tử',ma:'Hộ pháp',ch:1200,realm:2,bong:60,tk:3},{n:'Chấp sự',ma:'Đường chủ',ch:3000,realm:2,bong:120,tk:4},{n:'Trưởng lão',ma:'Thánh sứ',ch:8000,realm:3,bong:300,tk:5}];
const TM_BONG_MAX=12; // bổng để dồn tối đa 12 tháng
// công trình của tông môn: k = khoá công trình (ảnh ct-<bộ>-<k>), ten, ai (người tiếp chuyện), viec = việc cũ gom vào công trình
const TM_CT=[
  {k:'sonmon',ten:'Sơn Môn',ai:'Đệ tử canh cổng',viec:['join','congmon'],khach:1},
  {k:'nghisu',ten:'Nghị Sự Điện',ai:'Chấp sự',viec:['nhansu','dungdau','quyen'],khach:1},
  {k:'nhiemvu',ten:'Nhiệm Vụ Đường',ai:'Chấp sự nhiệm vụ',viec:['tongviec']},
  {k:'tangkinh',ten:'Tàng Kinh Các',ai:'Trưởng lão giữ kinh',viec:['lib']},
  {k:'tubao',ten:'Tụ Bảo Lâu',ai:'Quản sự Tụ Bảo',viec:['conghien','taphoa']},
  {k:'danphong',ten:'Đan Phòng',ai:'Đan sư',viec:[]},
  {k:'luyenkhi',ten:'Luyện Khí Đường',ai:'Khí sư',viec:[]},
  {k:'lieuthuong',ten:'Liệu Thương Viện',ai:'Y sư',viec:['heal']},
  {k:'tinhthat',ten:'Tu Luyện Thất',ai:'Đệ tử trực',viec:['tinhthat','tinh']},
  {k:'dienvo',ten:'Diễn Võ Trường',ai:'Giáo tập',viec:['luyenvo','loidai']},
  {k:'linhdien',ten:'Linh Điền',ai:'Đệ tử trông vườn',viec:[],chinh:1},
  {k:'linhthu',ten:'Linh Thú Phong',ai:'Ngự thú sư',viec:[],chinh:1},
  {k:'huyettri',ten:'Huyết Trì',ai:'Huyết lão',viec:[],ma:1},
  {k:'luyenhon',ten:'Luyện Hồn Điện',ai:'Hồn sư',viec:[],ma:1},
  {k:'truyen',ten:'Truyền Tống Trận',ai:'Đệ tử giữ trận',viec:['truyen'],khach:1}];
// tôn chỉ, môn quy, đặc tính theo phái (sect.kind): đặc tính có tác dụng thật (TM_DT.fx)
const TM_TC={chinh:['Trừ ma vệ đạo, che chở chúng sinh.','Thuận thiên tu tâm, lấy đức phục người.','Kiếm tâm thông minh, không thẹn trời đất.'],
  ma:['Mạnh được yếu thua, đạo lấy máu mà thành.','Nghịch thiên cải mệnh, không màng thiện ác.','Hồn phách là đan, sinh linh là lò.'],
  phat:['Từ bi phổ độ, tu thân diệt khổ.']};
const TM_MQ={chinh:['Cấm tàn sát phàm nhân.','Cấm cấu kết ma đạo.','Đồng môn không được tự ý tư đấu.','Cấm lộ bí truyền ra ngoài.'],
  ma:['Phản tông thì hồn phách bị luyện.','Đồ của kẻ yếu thuộc về kẻ mạnh.','Lệnh trên phải theo, không hỏi vì sao.','Cấm nói tên tông ở đất chính đạo.'],
  phat:['Cấm sát sinh vô cớ.','Cấm rượu thịt trong chùa.','Cấm vọng ngữ.']};
const TM_DT={kiem:{n:'Kiếm ý trùng tiêu',d:'Diễn Võ Trường cho lịch luyện gấp rưỡi.',fx:{dv:1.5}},dan:{n:'Đan hương bốn mùa',d:'Đan Phòng, Tụ Bảo Lâu bán đan rẻ một phần năm.',fx:{dan:0.8}},
  dao:{n:'Đạo pháp tự nhiên',d:'Tu Luyện Thất hiệu quả hơn.',fx:{tt:1.2}},tran:{n:'Hộ sơn đại trận',d:'Truyền tống trận của tông miễn phí cho đồng môn; tu luyện thất tốt hơn.',fx:{tt:1.15,tt0:1}},
  khi:{n:'Lò rèn vạn binh',d:'Luyện Khí Đường, Tụ Bảo Lâu bán pháp bảo rẻ một phần năm.',fx:{khi:0.8}},phu:{n:'Phù lục như mưa',d:'Tàng Kinh Các rẻ một phần năm.',fx:{tk:0.8}},
  phat:{n:'Từ bi phổ độ',d:'Liệu Thương Viện chữa miễn phí.',fx:{lt:0}},ma:{n:'Huyết sát luyện thân',d:'Huyết Trì mạnh hơn.',fx:{ht:1.4}},am:{n:'U hồn bất diệt',d:'Luyện Hồn Điện mạnh hơn.',fx:{lh:1.4}}};
function tmSect(n){n=n||curNode();if(!n||n.type!=='tong')return null;return (W().sects||[]).find(s=>s.n===(n.owner||n.name))||null;}
function tmMa(s){return !!s&&(s.al==='ma');}
function tmLaTa(n){return typeof contentOwnSect==='function'&&contentOwnSect(n);}
function tmS(){const r=G.run;if(!r||!r.flags.tongmon)return null;const k=contentSectName();if(!r.tmon||r.tmon.k!==k)r.tmon={k,cv:0,tich:chGet('sect:'+k)||0,bongM:ncMonth()};return r.tmon;}
function tmThang(){return Math.floor(W().t/HM);}
function tmLaChuong(){const n=nodeById(G.run.at);return n&&n.type==='tong'&&typeof ddLa==='function'&&ddLa('tong:'+n.id);}
function tmCvTen(cv,s){if(tmLaChuong())return tmMa(s)?'Giáo chủ':'Chưởng môn';const C=TM_CV[clamp(cv,0,TM_CV.length-1)];return tmMa(s)?C.ma:C.n;}
function tmFx(s){return (s&&TM_DT[s.kind]&&TM_DT[s.kind].fx)||{};}
// thông tin hiện ở Nghị Sự Điện (cho cả khách)
function tmInfo(n){const s=tmSect(n);if(!s)return null;const h=hashS('tm'+s.n);const al=s.kind==='phat'?'phat':tmMa(s)?'ma':'chinh';
  const tc=TM_TC[al][h%TM_TC[al].length],mq=[TM_MQ[al][h%TM_MQ[al].length],TM_MQ[al][(h>>3)%TM_MQ[al].length]].filter((x,i,a)=>a.indexOf(x)===i);
  const dt=TM_DT[s.kind]||null;const thu=(W().sects||[]).filter(x=>x!==s&&tmMa(x)!==tmMa(s)).sort((a,b)=>hashS(a.n+s.n)-hashS(b.n+s.n)).slice(0,2).map(x=>x.n);
  return {s,ten:s.n,al:tmMa(s)?'Ma đạo':s.kind==='phat'?'Phật môn':'Chính đạo',tc,mq,dt,thu};}
// cống hiến tích luỹ: mọi lần được cộng cống hiến cho tông mình đều tính vào tổng (để thăng chức)
{const _ca=chAdd;chAdd=function(k,x){const v=_ca.apply(this,arguments);try{const t=tmS();if(t&&x>0&&k==='sect:'+t.k)t.tich+=v;}catch(e){}return v;};}
// ---- thăng chức, bổng lộc ----
function tmThangWhy(){const t=tmS();if(!t)return 'Chưa là đệ tử tông này.';const nx=TM_CV[t.cv+1];if(!nx)return 'Đã ở chức cao nhất (muốn hơn nữa thì tranh ngôi chưởng môn).';
  const L=[];if(t.tich<nx.ch)L.push('cần tổng cống hiến '+nx.ch+' (đang '+t.tich+')');if(G.run.realm<nx.realm)L.push('cần '+REALM[nx.realm]);return L.join(', ');}
function tmThangChuc(){const t=tmS();if(!t||tmThangWhy())return false;t.cv++;const s=tmSect();const tx='Được thăng làm '+tmCvTen(t.cv,s)+' của '+t.k+'.';note(tx,'up');log(tx);dbg('tm.thang',{cv:t.cv});return true;}
function tmBongCo(){const t=tmS();if(!t)return 0;const m=Math.min(TM_BONG_MAX,Math.max(0,ncMonth()-(t.bongM||0)));const b=tmLaChuong()?800:TM_CV[t.cv].bong;return Math.round(m*b*(SC[rT()]||1));}
function tmLinhBong(){const t=tmS(),v=tmBongCo();if(!t||v<=0)return false;G.run.st=(G.run.st||0)+v;t.bongM=ncMonth();note('Lĩnh '+v+' linh thạch bổng lộc.','up');dbg('tm.bong',{v});return true;}
// ---- Nhiệm Vụ Đường: nhiệm vụ tông làm mới mỗi tháng ----
const TM_NV={tuan:{n:'Tuần tra sơn môn',d:'Đi tuần quanh núi năm ngày.',h:5*HD,ch:[12,20]},thu:{n:'Thu gom vật liệu',d:'Nộp vật liệu cho kho tông.',ch:[18,30]},
  diet:{n:'Trừ yêu',d:'Diệt yêu thú quấy nhiễu địa giới của tông.',ch:[35,60]},den:{n:'Đưa thư',d:'Mang thư của tông tới nơi khác.',ch:[20,35]},dan:{n:'Nộp đan dược',d:'Kho đan đang thiếu, nộp một viên đan bất kỳ.',ch:[25,40]}};
function tmNvList(){const t=tmS(),n=curNode();if(!t||!n)return [];const m=tmThang();if(t.nvM!==m||!t.nv){t.nvM=m;
    t.nv=seeded('tmnv'+(W().seed||0)+':'+m+':'+t.k,()=>{const L=[];const ks=['tuan','thu','diet','den','dan'];const mats=Object.keys(MAT||{});
      const ns=regionOf(idReg(n.id)).nodes.filter(x=>x.id!==n.id);
      for(const kd of ks){if(kd!=='tuan'&&R()<0.25)continue;const D=TM_NV[kd];const ch=Math.round(ri(D.ch[0],D.ch[1])*(1+(t.cv||0)*0.4));const o={id:'tm'+m+kd,kd,n:D.n,d:D.d,ch,xong:0};
        if(kd==='thu'&&mats.length){o.mat=pick(mats);o.sl=ri(2,4);o.d='Nộp '+o.sl+' '+MAT[o.mat].n.toLowerCase()+'.';}
        if(kd==='diet'||kd==='den'){const L2=ns.filter(x=>kd==='den'?isTownT(x.type)||isThanhT(x.type):x.danger>=1);const tg=L2.length?pick(L2):null;if(!tg)continue;o.node=tg.id;o.d=(kd==='diet'?'Trừ yêu ở ':'Đưa thư tới ')+tg.name+'.';}
        L.push(o);}return L;});}
  return t.nv;}
function tmNvWhy(o){const r=G.run;if(!o||o.xong)return 'Đã nhận / đã xong';if(o.kd==='thu'&&(r.mats[o.mat]||0)<o.sl)return 'Thiếu '+MAT[o.mat].n.toLowerCase();
  if(o.kd==='dan'&&!r.pills.length)return 'Không có viên đan nào';if((o.kd==='diet'||o.kd==='den')&&r.quests.filter(x=>x.state==='open').length>=3)return 'Đang nhận đủ ba việc';return '';}
function tmNvNhan(id){const r=G.run,o=tmNvList().find(x=>x.id===id),n=curNode();if(!o||tmNvWhy(o))return false;const k='sect:'+tmS().k;
  if(o.kd==='tuan'){advanceTime(o.h);if(!G.run)return true;chAdd(k,o.ch);llAdd(3,'tm');o.xong=1;note('Tuần tra xong, được '+o.ch+' cống hiến.','up');}
  else if(o.kd==='thu'){r.mats[o.mat]-=o.sl;chAdd(k,o.ch);o.xong=1;note('Nộp vật liệu, được '+o.ch+' cống hiến.','up');}
  else if(o.kd==='dan'){r.pills.splice(0,1);chAdd(k,o.ch);o.xong=1;note('Nộp đan, được '+o.ch+' cống hiến.','up');}
  else{const tg=nodeById(o.node);hearOf(tg);const days=Math.ceil(pathLen(findPath(n.id,tg.id)||[n.id])/walkSpeed()/24)+ri(4,9);
    r.quests.push({id:o.id,text:o.d,node:o.node,kind:o.kd,due:W().t+days*HD,reward:{st:0,tv:o.kd==='diet'?6:3,v:2,ll:4,it:[]},state:'open',from:n.id,tmCh:o.ch,tmK:k});o.xong=1;
    note('Nhận nhiệm vụ: '+o.d+' Xong được '+o.ch+' cống hiến.','up');}
  dbg('tm.nv',{kd:o.kd,ch:o.ch});return true;}
// nhiệm vụ tông xong: cộng cống hiến
{const _qg=questGive;questGive=function(q){const x=_qg.apply(this,arguments);if(q&&q.tmCh){chAdd(q.tmK,q.tmCh);note('+'+q.tmCh+' cống hiến tông môn.','up');}return x;};}
// ---- Tàng Kinh Các: sách công pháp / tâm pháp, tầng theo chức vị ----
function tmTkList(){const t=tmS();if(!t)return [];const m=Math.floor(W().t/(3*HM));if(t.tkM!==m||!t.tk){t.tkM=m;
    t.tk=seeded('tmtk'+(W().seed||0)+':'+m+':'+t.k,()=>{const L=[];for(let tang=0;tang<5;tang++)for(let i=0;i<2;i++){const type=i?'tp':'cp';const tier=clamp(tang+(R()<0.3?1:0),0,6);
      L.push({id:'tk'+tang+i,tang,book:bookOf(genArt(type,tier)),ch:Math.round(60*Math.pow(tier+1,2)),xong:0});}return L;});}
  return t.tk;}
function tmGia(ch,loai){const f=tmFx(tmSect())[loai];return Math.max(1,Math.round(ch*(f!=null?f:1)));}
function tmTkWhy(o){const t=tmS();if(!o||o.xong)return 'Đã đổi';if(o.tang>=TM_CV[t.cv].tk)return 'Tầng '+(o.tang+1)+' cần chức '+TM_CV[o.tang].n;if(chGet('sect:'+t.k)<tmGia(o.ch,'tk'))return 'Thiếu cống hiến';return '';}
function tmTkDoi(id){const r=G.run,t=tmS(),o=tmTkList().find(x=>x.id===id);if(!o||tmTkWhy(o))return false;chAdd('sect:'+t.k,-tmGia(o.ch,'tk'));r.relics.push(o.book);o.xong=1;note('Đổi được '+o.book.name+'.','up');dbg('tm.tk',{id});return true;}
// ---- Tụ Bảo Lâu: đổi đan, pháp bảo bằng cống hiến ----
function tmTbList(){const t=tmS();if(!t)return [];const m=tmThang();if(t.tbM!==m||!t.tb){t.tbM=m;
    t.tb=seeded('tmtb'+(W().seed||0)+':'+m+':'+t.k,()=>{const L=[];for(let i=0;i<4;i++){const id=rollPill();L.push({id:'tbp'+i,k:'pill',pid:id,n:PILL[id].n,ch:Math.max(8,Math.round(PILL[id].p*0.8)),xong:0});}
      for(let i=0;i<2;i++){const rel=genRelic(clamp(rT()+(i&&R()<0.35?1:0),0,4));L.push({id:'tbr'+i,k:'relic',rel,n:rel.name,ch:Math.round(50+rel.tier*60),xong:0});}return L;});}
  return t.tb;}
function tmTbWhy(o){const r=G.run,t=tmS();if(!o||o.xong)return 'Đã đổi';if(o.k==='pill'&&r.pills.length>=S().pillMax)return 'Túi đan đã đầy';if(chGet('sect:'+t.k)<tmGia(o.ch,o.k==='pill'?'dan':'khi'))return 'Thiếu cống hiến';return '';}
function tmTbDoi(id){const r=G.run,t=tmS(),o=tmTbList().find(x=>x.id===id);if(!o||tmTbWhy(o))return false;chAdd('sect:'+t.k,-tmGia(o.ch,o.k==='pill'?'dan':'khi'));
  if(o.k==='pill')gainPill(o.pid,0);else{r.relics.push(o.rel);clampHp();}o.xong=1;note('Đổi được '+o.n+'.','up');dbg('tm.tb',{id});return true;}
// ---- Đan Phòng / Luyện Khí Đường: nhờ đan sư / khí sư luyện ----
function tmNho(loai){const r=G.run,t=tmS();if(!t)return false;const ch=tmGia(loai==='dan'?40:90,loai);if(chGet('sect:'+t.k)<ch)return false;if(loai==='dan'&&r.pills.length>=S().pillMax)return false;
  chAdd('sect:'+t.k,-ch);advanceTime(3*HD);if(!G.run)return true;
  if(loai==='dan'){const id=rollPill();gainPill(id,rT()>=1?ri(0,1):0);note('Đan sư luyện xong một lò, được '+PILL[id].n+'.','up');}
  else{const rel=genRelic(clamp(rT()+(R()<0.25?1:0),0,4));r.relics.push(rel);clampHp();note('Khí sư rèn xong '+rel.name+'.','up');}
  dbg('tm.nho',{loai,ch});return true;}
function tmNhoGia(loai){return tmGia(loai==='dan'?40:90,loai);}
// ---- Liệu Thương Viện ----
function tmLtGia(){const f=tmFx(tmSect()).lt;return f===0?0:Math.round(15+(G.run.inj?25:0));}
function tmChua(){const r=G.run,t=tmS();if(!t)return false;const ch=tmLtGia();if(chGet('sect:'+t.k)<ch)return false;chAdd('sect:'+t.k,-ch);advanceTime(2*HD);if(!G.run)return true;
  const s=S();r.hp=s.maxHp;r.mp=s.maxMp;injHeal();note('Y sư chữa lành thương thế, khí huyết linh lực hồi đầy.','up');dbg('tm.chua',{ch});return true;}
// ---- Diễn Võ Trường: luận bàn với đồng môn (mỗi tháng một lần) ----
function tmDvWhy(){const t=tmS();if(!t)return 'Chưa là đệ tử';if(t.dvM===tmThang())return 'Tháng này đã luận bàn';return '';}
function tmLuanBan(){const t=tmS();if(tmDvWhy())return false;t.dvM=tmThang();advanceTime(HD);if(!G.run)return true;const s=tmSect();const f=tmFx(s).dv||1;
  const thang=R()<clamp(0.45+(S().tp||0)/200,0.2,0.85);const ll=Math.round((thang?6:3)*f);llAdd(ll,'tm');if(thang)chAdd('sect:'+t.k,8);
  note(thang?'Luận bàn thắng đồng môn, được lịch luyện và 8 cống hiến.':'Luận bàn thua một chiêu, vẫn học được nhiều điều.',thang?'up':'');dbg('tm.dv',{thang});return true;}
// ---- Linh Điền: mỗi tháng thu hoạch linh thảo ----
function tmLdWhy(){const t=tmS();if(!t)return 'Chưa là đệ tử';if(t.ldM===tmThang())return 'Tháng này đã thu hoạch';return '';}
function tmThuHoach(){const r=G.run,t=tmS();if(tmLdWhy())return false;t.ldM=tmThang();advanceTime(HD);if(!G.run)return true;const k=MAT.thao?'thao':Object.keys(MAT)[0];const x=ri(2,4)+t.cv;
  r.mats[k]=(r.mats[k]||0)+x;note('Thu hoạch '+x+' '+MAT[k].n.toLowerCase()+' ở linh điền.','up');dbg('tm.ld',{x});return true;}
// ---- Linh Thú Phong: đổi trứng linh thú ----
function tmTrungGia(){return 120;}
function tmDoiTrung(){const r=G.run,t=tmS();if(!t||chGet('sect:'+t.k)<tmTrungGia())return false;const ks=Object.keys(EN).filter(k=>EN[k].nb);if(!ks.length)return false;
  chAdd('sect:'+t.k,-tmTrungGia());const k=pick(ks);const en={k,i:EN[k].i,el:EN[k].el};r.eggs=r.eggs||[];r.eggs.push({k,n:petName(en),i:EN[k].i,el:EN[k].el||'vo',t:W().t+3*HM});
  note('Ngự thú sư trao một quả trứng linh thú, ba tháng nữa nở.','up');dbg('tm.trung',{k});return true;}
// ---- ma đạo: Huyết Trì, Luyện Hồn Điện ----
function tmHtWhy(k){const t=tmS();if(!t)return 'Chưa là đệ tử';if(t[k+'M']===tmThang())return 'Tháng này đã dùng';if(chGet('sect:'+t.k)<60)return 'Thiếu cống hiến (60)';return '';}
function tmHuyetTri(){const r=G.run,t=tmS();if(tmHtWhy('ht'))return false;t.htM=tmThang();chAdd('sect:'+t.k,-60);advanceTime(3*HD);if(!G.run)return true;const f=tmFx(tmSect()).ht||1;
  r.tv=Math.min(100,(r.tv||0)+tvSimAdd(4*f));injHeal();if(typeof r.karma==='number')r.karma-=4;note('Ngâm mình trong huyết trì: thương thế lành, tu vi tăng, sát khí bám thân.','up');dbg('tm.ht',{});return true;}
function tmLuyenHon(){const r=G.run,t=tmS();if(tmHtWhy('lh'))return false;t.lhM=tmThang();chAdd('sect:'+t.k,-60);advanceTime(3*HD);if(!G.run)return true;const f=tmFx(tmSect()).lh||1;
  r.tv=Math.min(100,(r.tv||0)+tvSimAdd(6*f));if(typeof r.karma==='number')r.karma-=6;note('Luyện hóa hồn phách, tu vi tăng nhanh, tâm thần u ám.','up');dbg('tm.lh',{});return true;}
// danh sách công trình của một tông (cho cảnh tông môn): khách chỉ thấy sơn môn, nghị sự, truyền tống
function tmCongTrinh(n){const s=tmSect(n),ta=tmLaTa(n),ma=tmMa(s);return TM_CT.filter(c=>(ta||c.khach)&&(!c.ma||ma)&&(!c.chinh||!ma));}

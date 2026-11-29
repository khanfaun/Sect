// ================= THỬ HIỆU ỨNG GIẢ 3D CHO BẢN ĐỒ (người dùng 2026-11-29, đang thử) =================
// Lớp WebGL phủ lên #mapcv (không nhận chuột, chuột vẫn tới bản đồ bên dưới), chép khung bản đồ mỗi nhịp rồi:
//  - Thị sai (P3D): dời từng điểm ảnh theo ảnh độ sâu (map-sau.webp, trắng = gần) và vị trí chuột -> núi gần nhích nhiều hơn đất xa.
//  - Tilt-shift (TILT): khi chọn một địa điểm, phần trên / dưới màn hình mờ dần như máy ảnh nghiêng, chỗ chọn rõ nét.
// Bật tắt: Dev test > Bản đồ, lưu localStorage 'ps-p3d' / 'ps-tilt'. Đo / kiểm: P3D_ST (số khung đã vẽ, lỗi).
let P3D_ON=false,TILT_ON=false;try{P3D_ON=localStorage.getItem('ps-p3d')==='1';TILT_ON=localStorage.getItem('ps-tilt')==='1';}catch(e){}
const P3D_ST={n:0,loi:null};
const P3D=(()=>{let gl=null,cv=null,pr=null,tMap=null,tSau=null,sauOk=false,raf=0,mx=0,my=0,tx=0,ty=0,tilt=0;
  const VS='attribute vec2 p;varying vec2 v;void main(){v=vec2(p.x*0.5+0.5,0.5-p.y*0.5);gl_Position=vec4(p,0.,1.);}';
  const FS=`precision mediump float;varying vec2 v;uniform sampler2D uMap,uSau;uniform vec2 uRes,uCam,uM,uF;uniform float uZ,uVcy,uK,uT,uP;
    float sau(vec2 s){vec2 w=(s-vec2(uRes.x*0.5,uVcy))/uZ+uCam;return texture2D(uSau,clamp(w/vec2(3556.,2000.),0.,1.)).r;}
    void main(){vec2 s=v*uRes;vec2 o=uP*uM*(sau(s)-0.45)*uK;vec2 q=(s-o)/uRes;
      vec4 c=texture2D(uMap,q);
      if(uT>0.001){float d=abs(s.y-uF.y)/uRes.y;float b=smoothstep(0.12,0.45,d)*uT*5.;
        if(b>0.05){vec4 a=vec4(0.);for(int i=-3;i<=3;i++)for(int j=-3;j<=3;j++){a+=texture2D(uMap,q+vec2(float(i),float(j))*b*0.45/uRes);}c=mix(c,a/49.,min(1.,b));}
        c.rgb*=1.-0.06*uT*smoothstep(0.2,0.6,d);}
      gl_FragColor=vec4(c.rgb,1.);}`;
  function sh(t,src){const s=gl.createShader(t);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(s));return s;}
  function tex(){const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);for(const [k,v] of [[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);return t;}
  function init(){if(gl)return true;try{cv=document.createElement('canvas');cv.id='p3dcv';cv.style.cssText='position:absolute;pointer-events:none;z-index:1;';gl=cv.getContext('webgl',{alpha:false,premultipliedAlpha:false});if(!gl)throw new Error('không có WebGL');
      pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
      const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
      tMap=tex();tSau=tex();const im=new Image();im.onload=()=>{gl.bindTexture(gl.TEXTURE_2D,tSau);gl.texImage2D(gl.TEXTURE_2D,0,gl.LUMINANCE,gl.LUMINANCE,gl.UNSIGNED_BYTE,im);sauOk=true;};im.src=(ASSET.map||{})['map-sau']||'';
      window.addEventListener('pointermove',e=>{mx=(e.clientX/innerWidth-0.5)*2;my=(e.clientY/innerHeight-0.5)*2;});return true;}catch(e){P3D_ST.loi=String(e.message||e);gl=null;return false;}}
  const U=k=>gl.getUniformLocation(pr,k);
  function step(){raf=0;const map=document.getElementById('mapcv');const want=(P3D_ON||TILT_ON)&&map&&map.isConnected&&G.run&&!(G.run.scene&&G.run.scene.type==='combat');
    if(!want){if(cv&&cv.parentElement)cv.remove();if(map)map.style.opacity='';return;}
    if(!init()){if(map)map.style.opacity='';return;}
    if(cv.parentElement!==map.parentElement)map.parentElement.insertBefore(cv,map.nextSibling);
    const W_=map.width,H_=map.height;if(cv.width!==W_||cv.height!==H_){cv.width=W_;cv.height=H_;}
    cv.style.left=map.offsetLeft+'px';cv.style.top=map.offsetTop+'px';cv.style.width=map.offsetWidth+'px';cv.style.height=map.offsetHeight+'px';
    tx+=(mx-tx)*0.08;ty+=(my-ty)*0.08;const sel=UI.sel!=null?nodeById(UI.sel):null;tilt+=((TILT_ON&&sel?1:0)-tilt)*0.1;
    const dz=map.offsetWidth/Math.max(1,map.width/(Map2.dpr||1)),rw=map.width/(Map2.dpr||1),rh=map.height/(Map2.dpr||1);
    let fy=rh/2;if(sel){fy=(Map2.vcy||rh/2)+(sel.y-Map2.cam.y)*Map2.cam.z;}
    gl.viewport(0,0,W_,H_);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tMap);
    try{gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,map);}catch(e){P3D_ST.loi=String(e.message||e);}
    gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,tSau);
    gl.uniform1i(U('uMap'),0);gl.uniform1i(U('uSau'),1);gl.uniform2f(U('uRes'),rw,rh);gl.uniform2f(U('uCam'),Map2.cam.x,Map2.cam.y);gl.uniform1f(U('uZ'),Map2.cam.z);gl.uniform1f(U('uVcy'),Map2.vcy||rh/2);
    gl.uniform2f(U('uM'),tx,ty);gl.uniform1f(U('uK'),18);gl.uniform1f(U('uP'),P3D_ON&&sauOk?1:0);gl.uniform1f(U('uT'),tilt);gl.uniform2f(U('uF'),rw/2,fy);
    gl.drawArrays(gl.TRIANGLE_STRIP,0,4);map.style.opacity='0';P3D_ST.n++;void dz;
    raf=requestAnimationFrame(step);}
  return {go(){if(!raf)raf=requestAnimationFrame(step);}};})();
setInterval(()=>{if(P3D_ON||TILT_ON)P3D.go();},500);
ACT.devP3d=()=>{P3D_ON=!P3D_ON;try{localStorage.setItem('ps-p3d',P3D_ON?'1':'0');}catch(e){}dbg('dev.p3d',{on:P3D_ON});P3D.go();note(P3D_ON?'Đã bật thị sai giả 3D (rê chuột để thấy núi nhích).':'Đã tắt thị sai giả 3D.');render();};
ACT.devTilt=()=>{TILT_ON=!TILT_ON;try{localStorage.setItem('ps-tilt',TILT_ON?'1':'0');}catch(e){}dbg('dev.tilt',{on:TILT_ON});P3D.go();note(TILT_ON?'Đã bật tilt-shift khi chọn địa điểm.':'Đã tắt tilt-shift.');render();};

// Bộ máy 3D dùng chung. Mọi số riêng của phim nằm trong canh.json (dung.py đổi thành data.js); không sửa file này khi đổi bài.
// Luật: khung hình chỉ phụ thuộc vào t. Không đồng hồ thật, không Math.random(), không mô phỏng tuần tự.
import * as THREE from "./three.module.js";
import K from "./data.js";
import {canhDiaHinh} from "./dia-hinh.js";
import {luaKhoi,thuRoi,tiaSet} from "./hieu-ung.js";
import {maDen,denKhoi,doanDuoc,hatKhoi} from "./khoi.js";
const CO=+new URLSearchParams(location.search).get("co")||K.co||1,W=Math.round(1080*CO),H=Math.round(1920*CO),PX=CO.toFixed(4),V2=THREE.Vector2,V3=THREE.Vector3,C3=THREE.Color,RAD=Math.PI/180;
const R=new THREE.WebGLRenderer({canvas:document.getElementById("c"),preserveDrawingBuffer:true,antialias:false});
R.setSize(W,H,false);R.outputColorSpace=THREE.LinearSRGBColorSpace;R.autoClear=false;R.setClearColor(0,1);
let seed=K.hat_giong||7;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
const mau=h=>{const n=parseInt(h.slice(1),16);return new V3((n>>16&255)/255,(n>>8&255)/255,(n&255)/255)};
const M=K.mau;
// nối mốc [giây, ...giá trị] cho mượt mà không vọt quá mốc (Hermite đơn điệu)
function track(K,t){const n=K.length;if(t<=K[0][0])return K[0].slice(1);if(t>=K[n-1][0])return K[n-1].slice(1);
 let i=0;while(t>K[i+1][0])i++;const a=K[i],b=K[i+1],h=b[0]-a[0],u=(t-a[0])/h,o=[];
 for(let c=1;c<a.length;c++){const d=(b[c]-a[c])/h,tg=j=>{if(j<=0||j>=n-1)return 0;const p=(K[j][c]-K[j-1][c])/(K[j][0]-K[j-1][0]),q=(K[j+1][c]-K[j][c])/(K[j+1][0]-K[j][0]);return p*q<=0?0:2*p*q/(p+q)};
  const m0=tg(i)*h,m1=tg(i+1)*h,u2=u*u,u3=u2*u;o.push((2*u3-3*u2+1)*a[c]+(u3-2*u2+u)*m0+(-2*u3+3*u2)*b[c]+(u3-u2)*m1)}return o}
// ---------- kết cấu dùng chung
const ND=256,nd=new Uint8Array(ND*ND*4);
for(let ch=0;ch<4;ch++){const f=new Float32Array(ND*ND);let amp=1,sum=0;for(let oc=0;oc<5;oc++){const c=8<<oc,g=Float32Array.from({length:c*c},rnd);
  for(let y=0;y<ND;y++)for(let x=0;x<ND;x++){const fx=x*c/ND,fy=y*c/ND,ix=fx|0,iy=fy|0;let u=fx-ix,v=fy-iy;u=u*u*(3-2*u);v=v*v*(3-2*v);const q=(a,b)=>g[((iy+b)%c)*c+(ix+a)%c];
   f[y*ND+x]+=amp*((q(0,0)*(1-u)+q(1,0)*u)*(1-v)+(q(0,1)*(1-u)+q(1,1)*u)*v)}sum+=amp;amp*=.55}
  for(let i=0;i<ND*ND;i++)nd[i*4+ch]=cl((f[i]/sum-.5)*1.7+.5)*255}
const noise=new THREE.DataTexture(nd,ND,ND);noise.wrapS=noise.wrapT=THREE.RepeatWrapping;noise.magFilter=THREE.LinearFilter;noise.minFilter=THREE.LinearMipmapLinearFilter;noise.generateMipmaps=true;noise.needsUpdate=true;
const RT=(w,h,d=true)=>new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,depthBuffer:d,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter});
const rA=RT(W,H),rB=RT(W,H),rT=RT(W,H,false),rg1=RT(270,480,false),rg2=RT(270,480,false),rg3=RT(135,240,false),rg4=RT(135,240,false);
const G={t:{value:0},nz:{value:noise}};
const SN=`uniform sampler2D nz;uniform float t;vec4 n4(vec2 p){return texture2D(nz,p);}`;
const FS=`varying vec2 vu;void main(){vu=uv;gl_Position=vec4(position.xy,0.,1.);}`;
const quadG=new THREE.PlaneGeometry(2,2),fsCam=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const U=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,{value:v}]));
const fsq=(u,f,them={})=>{const s=new THREE.Scene(),m=new THREE.Mesh(quadG,new THREE.ShaderMaterial({uniforms:u,vertexShader:FS,fragmentShader:f,depthTest:false,depthWrite:false,...them}));m.frustumCulled=false;s.add(m);return s};
const tex={};const tai=(u,mm=1,guong=0)=>tex[u]||(tex[u]=new THREE.TextureLoader().loadAsync("assets/"+u).then(x=>{x.colorSpace=THREE.NoColorSpace;x.generateMipmaps=!!mm;x.minFilter=mm?THREE.LinearMipmapLinearFilter:THREE.LinearFilter;x.premultiplyAlpha=false;if(mm)x.anisotropy=4;if(guong)x.wrapS=x.wrapT=THREE.MirroredRepeatWrapping;return x}));
const anh=u=>new Promise((o,k)=>{const i=new Image;i.onload=()=>o(i);i.onerror=k;i.src="assets/"+u});
const RUNG=(K.vfx.rung||[]);const rung=(t,n=7,w=55)=>{let s=0;for(const[d,g=1]of RUNG)if(t>=d&&t<d+1.2)s+=g*Math.exp(-(t-d)*n)*Math.sin((t-d)*w);return s};
const den3=ds=>{const o=(ds||[]).slice(0,4).map(q=>new THREE.Vector4(q[0],q[1],q[2],q[3]));while(o.length<4)o.push(new THREE.Vector4(0,0,1,0));return o};

const B3={THREE,V3,R,G,U,SN,M,mau,track,cl,ss,mix,tai:(...a)=>tai(...a),rung,W,H,PX,RAD};      // đồ nghề đưa cho dia-hinh.js và hieu-ung.js

// lưới của một lớp chỉ giữ những ô có hình. Lớp trên phần lớn trong suốt, vẽ cả tấm là tính thừa; bỏ ô rỗng thì hình không đổi mà nhanh hơn hẳn
function luoiCoHinh(g,im,lan,nx=96,ny=170){
 const w=im.width,h=im.height,v=document.createElement("canvas");v.width=w;v.height=h;const x=v.getContext("2d",{willReadFrequently:true});x.drawImage(im,0,0);const dd=x.getImageData(0,0,w,h).data,B=16,bw=Math.ceil(w/B),bh=Math.ceil(h/B),o=new Uint8Array(bw*bh);
 for(let j=0,i=3;j<h;j++)for(let k=0;k<w;k++,i+=4)if(dd[i])o[(j/B|0)*bw+(k/B|0)]=1;
 const guong=a=>{a=Math.abs((a+1)%2+(a+1<0?2:0)-1)||0;return a},co=(x0,x1,y0,y1)=>{for(let y=y0;y<=y1+.5/bh;y+=.5/bh)for(let a=x0;a<=x1+.5/bw;a+=.5/bw)if(o[Math.min(bh-1,(1-guong(y))*bh|0)*bw+Math.min(bw-1,guong(a)*bw|0)])return true;return false};
 const cu=g.index.array,moi=[],q=u=>(u-.5)*1.5+.5;for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)if(co(q(i/nx)-lan,q((i+1)/nx)+lan,q(1-(j+1)/ny)-lan,q(1-j/ny)+lan)){const k=(j*nx+i)*6;for(let e=0;e<6;e++)moi.push(cu[k+e])}
 const n=new THREE.BufferGeometry();for(const k in g.attributes)n.setAttribute(k,g.attributes[k]);n.setIndex(moi);return n}

// ================= CẢNH "lop": một ảnh phẳng tách lớp, máy quay đi thật giữa các lớp
function canhLop(c){
 const zg=c.gan||3,zx=c.xa||13,tan=Math.tan((c.goc||52)*RAD/2),cam=new THREE.PerspectiveCamera(c.goc||52,W/H,.05,300),S=new THREE.Scene();cam.rotation.order="YXZ";const lop=[];
 const u0={...G,...U({cS:mau(c.mau_suong||M.suong),suong:c.suong??.35,vai:c.vai??1,den:den3(c.den_sang),cD:mau(M.sang),toi:c.toi||0,net:.5,mo:0})},them=[],DK=c.den_khoi||c.nen_toi!==undefined?denKhoi(c.den_khoi,B3,c.nen_toi):null;if(DK)Object.assign(u0,DK.u);
 return{cam,async tai(){const n=c.so_lop,sau=await tai(c.anh+"_sau.png",0),soDen=Math.min(4,(c.den_sang||[]).length),moMax=Array.isArray(c.mo)?Math.max(...c.mo.map(q=>q[1])):c.mo||0,lan=.008+(moMax>.01?.0145*moMax+2**(2.14*moMax)/1152:0);const g=new THREE.PlaneGeometry(1,1,96,170);
   for(let i=0;i<n;i++){const map=await tai(`${c.anh}_${i}.${i?"png":"jpg"}`,1,1);const m=new THREE.Mesh(i?luoiCoHinh(g,map.image,lan):g,new THREE.ShaderMaterial({uniforms:{...u0,map:{value:map},sau:{value:sau}},transparent:i>0,depthTest:false,depthWrite:false,
vertexShader:`varying vec2 q;varying float d;uniform sampler2D sau;void main(){q=(uv-.5)*1.5+.5;vec2 s=abs(mod(q+1.,2.)-1.);s=vec2(s.x,s.y);s=mix(vec2(.012),vec2(.988),s);
 d=texture2D(sau,vec2((s.x+${i}.)/${n}.,s.y)).r;float Z=1./mix(1./${zx.toFixed(3)},1./${zg.toFixed(3)},d);vec2 p=(q-.5)*2.*vec2(${(tan*9/16).toFixed(6)},${tan.toFixed(6)})*Z;gl_Position=projectionMatrix*viewMatrix*vec4(p,-Z,1.);}`,
fragmentShader:`varying vec2 q;varying float d;uniform sampler2D map;uniform vec3 cS,cD;uniform float suong,vai,toi,net,mo;uniform vec4 den[4];${DK?maDen.khai:""}${SN}
vec4 moNet(vec2 p,float r){vec2 z=vec2(textureSize(map,0));float L=max(0.,.5*log2(max(dot(dFdx(p)*z,dFdx(p)*z),dot(dFdy(p)*z,dFdy(p)*z))));if(r<.03)return textureLod(map,p,L);vec4 s=vec4(0.);for(int i=0;i<16;i++){float a=float(i)*2.39996,k=sqrt((float(i)+.5)/16.)*r*.0075;s+=textureLod(map,p+vec2(cos(a),sin(a)*.5625)*k,L+r*1.1);}return s/16.;}
void main(){vec2 p=q;vec3 b=texture2D(map,p,3.2).rgb;float m=smoothstep(.13,.26,b.r-max(b.g,b.b))*smoothstep(.62,.45,b.g)*vai; // vải đỏ: gợn
 float ph=p.x*24.+p.y*14.-t*4.6;p+=vec2(sin(ph)*.0030+sin(ph*1.7+1.)*.0014,sin(ph*.9+.6)*.0036)*m;
 vec4 a=mo>.01?moNet(p,mo*max(abs(d-net)-.12,0.)*2.2):texture2D(map,p);vec3 c=a.rgb*(1.-toi*.6);
 for(int i=0;i<${soDen};i++){vec2 v=(vec2(q.x,1.-q.y)-den[i].xy)*vec2(.5625,1.);float n=.86+.14*sin(t*9.+float(i)*2.)*sin(t*13.7+float(i));c+=(c*1.6+.05)*cD*exp(-dot(v,v)/(den[i].z*den[i].z))*den[i].w*n;}
 ${DK?maDen.than:""}float f=n4(vec2(q.x*.42-t*.010*(1.+d),q.y*.60+d*.7)).r*.65+n4(vec2(q.x*1.1+t*.014,q.y*1.7-d)).g*.35;f=smoothstep(.36,.74,f)*suong*(1.15-d)*smoothstep(1.05,.55,q.y);
 c=mix(c,cS*(1.-toi*.55)${DK?"*mix(.30,1.,min(dn.x,1.))":""},clamp(f,0.,.92));gl_FragColor=vec4(c,a.a);}`}));m.frustumCulled=false;m.renderOrder=i;S.add(m);lop.push(m)}
   for(const loai of["khoi","lua"])for(const q of c[loai]||[]){const d=q.sau??.7,Z=1/mix(1/zx,1/zg,d),m=luaKhoi(loai,{...(loai==="lua"?{mau:"#D9691F",mau_sang:"#F6CF86",dam:.95}:{}),...q},B3,q.x*9+q.y*5),h=q.co*2*tan*Z;m.position.set((q.x-.5)*2*tan*9/16*Z,(.5-q.y)*2*tan*Z,-Z);m.scale.set(h*(q.rong||.8),h,1);m.material.depthTest=false;m.renderOrder=q.sau_lop!==undefined?q.sau_lop+.5:n+d;S.add(m)}
   if(DK)u0.kh.value=await tai(c.anh+"_khoi.png",0);
   if(c.duoc){const im=await anh(c.anh+"_khoi.png"),v=document.createElement("canvas");v.width=im.width;v.height=im.height;const x=v.getContext("2d",{willReadFrequently:true});x.drawImage(im,0,0);const dd=x.getImageData(0,0,v.width,v.height).data,st=(a,b)=>dd[((cl(b)*(v.height-1)|0)*v.width+(cl(a)*(v.width-1)|0))*4+2]/255,gn=(a,b,d)=>{const Z=1/mix(1/zx,1/zg,d);return[(a-.5)*2*tan*9/16*Z,(.5-b)*2*tan*Z,-Z]};
    for(const q of c.duoc){const o=doanDuoc(q,B3,st,gn);o.p.renderOrder=n+2;S.add(o.p);them.push(o)}}},
 ve(t,rt){if(DK)DK.dat(t);for(const o of them)o.dat(t);u0.mo.value=Array.isArray(c.mo)?track(c.mo,t-c.tu)[0]:c.mo||0;u0.net.value=Array.isArray(c.net)?track(c.net,t-c.tu)[0]:c.net??c.tieu??.6;const u=t-c.tu,[x,y,z,ng=0,le=0]=track(c.may,u),zc=1/mix(1/zx,1/zg,c.tieu??.6),s=rung(t);
  cam.position.set(x+Math.sin(t*.7)*.012,y+Math.sin(t*.9+1)*.009,-z);cam.rotation.set(le*RAD-Math.atan2(y,zc-z)*(c.bam??1)+s*.006,-ng*RAD+Math.atan2(x,zc-z)*(c.bam??1),Math.sin(t*.4)*.004+s*.004);cam.updateMatrixWorld();
  R.setRenderTarget(rt);R.clear();R.render(S,cam)}}}

// ================= CẢNH "bay": bay xuyên thế giới dựng bằng các tấm cắt rời, mặt nước phản chiếu thật
function canhBay(c){
 const S=new THREE.Scene(),cam=new THREE.PerspectiveCamera(c.goc||56,W/H,.5,6000),camR=cam.clone();cam.rotation.order=camR.rotation.order="YXZ";const rRef=RT(360,640);
 const g0={...G,...U({cT:mau(c.mau_troi||M.troi||M.suong),cS:mau(c.mau_suong||M.suong),cN:mau(c.mau_nuoc||M.nuoc||M.suong),cG:mau(M.giay||"#FFFFFF"),cD:mau(c.mau_mat_troi||M.sang),nang:c.nang??.35,fogK:c.suong??.0035,mt:new V3(...(c.mat_troi?[c.mat_troi[0]*RAD,c.mat_troi[1]*RAD,c.mat_troi[2]??.05]:[0,-9,.05])),phan:0})};
 const bien=c.mat!=="suong",coTroi=!!c.troi;
 const sky=new THREE.Mesh(new THREE.SphereGeometry(4500,48,32),new THREE.ShaderMaterial({uniforms:{...g0,tx:{value:null},may:{value:c.may_troi??.5}},side:THREE.BackSide,depthWrite:false,depthTest:false,
vertexShader:`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
fragmentShader:`varying vec3 d;uniform sampler2D tx;uniform vec3 cT,cS,cD,mt;uniform float may,nang;${SN}
void main(){vec3 r=normalize(d);float el=asin(r.y),az=atan(r.x,-r.z);vec3 c=mix(cS,cT,smoothstep(0.,.55,el));
 ${coTroi?`vec2 q=vec2(.5+az*.62+t*.0012,clamp(.02+max(el,0.)*1.28,0.,.995));q.x=abs(fract(q.x*.5)*2.-1.);c=mix(cS,texture2D(tx,q).rgb,smoothstep(0.,.10,el));`:
 `float n=n4(vec2(az*.35+t*.003,el*1.7)).r*.6+n4(vec2(az*1.1-t*.004,el*4.2)).g*.4;c=mix(c,mix(cS,vec3(1.),.35),smoothstep(.45,.75,n)*may*smoothstep(-.02,.12,el));`}
 float s=length(vec2(az-mt.x,el-mt.y));c=mix(c,cD,(exp(-s*s*60.)*.55+exp(-s*4.)*.30)*nang*step(-3.,mt.y));c=mix(c,cD,smoothstep(mt.z,mt.z*.94,s)*smoothstep(-.006,.006,el));gl_FragColor=vec4(c,1.);}`}));sky.renderOrder=-10;sky.frustumCulled=false;S.add(sky);
 const seaU={...g0,rf:{value:rRef.texture},cp:{value:new V3},so:{value:c.song??1}};
 const sea=new THREE.Mesh(new THREE.PlaneGeometry(8000,8000).rotateX(-Math.PI/2),new THREE.ShaderMaterial({uniforms:seaU,depthWrite:false,depthTest:false,
vertexShader:`varying vec3 w;varying vec4 s;void main(){w=(modelMatrix*vec4(position,1.)).xyz;s=projectionMatrix*viewMatrix*vec4(w,1.);gl_Position=s;}`,
fragmentShader:`varying vec3 w;varying vec4 s;uniform sampler2D rf;uniform vec3 cp,cS,cN,cD,mt;uniform float fogK,so,nang;${SN}
void main(){vec3 v=cp-w;float ds=length(v);v/=ds;vec2 p=w.xz;vec3 c;
 ${bien?`vec2 a=n4(p*.011+vec2(t*.006,t*.010)).rg-.5,b=n4(p*.047+vec2(-t*.017,t*.021)).ba-.5;float near=exp(-ds*.0045);vec2 n=(a*.9+b*1.1*near)*so;
 vec2 uv=s.xy/s.w*.5+.5;uv.y=1.-uv.y;uv+=vec2(n.x*.045,n.y*.075)*mix(.25,1.,near);vec3 rfl=texture2D(rf,clamp(uv,.002,.998)).rgb;
 float fr=.16+.84*pow(1.-clamp(v.y+n.y*.25,0.,1.),2.6);c=mix(cN*(1.+.35*(a.x+b.y)*so),rfl*.96,clamp(fr,0.,1.));
 float ga=n4(vec2(p.x*.018,p.y*.11+t*.05)).g*n4(vec2(p.x*.05-t*.02,p.y*.21)).r;c*=1.-.22*smoothstep(.34,.52,ga)*near*so;
 float gl=pow(max(n4(p*vec2(.05,.10)+vec2(t*.03,-t*.02)).r*n4(p*vec2(.083,.06)-vec2(t*.021,t*.03)).g*1.9-.42,0.),2.);c=mix(c,cD,clamp(gl*2.2,0.,1.)*nang*step(-3.,mt.y)*exp(-abs(p.x-cp.x-(cp.z-p.y)*tan(mt.x))/(16.+(cp.z-p.y)*.10))*near);`:
 `float n=n4(p*.004+t*.006).r*.6+n4(p*.013-t*.008).g*.4;c=mix(cS,cN,smoothstep(.45,.8,n)*.5);`}
 c=mix(c,cS,1.-exp(-pow(ds*fogK*.85,1.35)));gl_FragColor=vec4(c,1.);}`}));sea.frustumCulled=false;sea.renderOrder=-5;S.add(sea);
 const BV=`varying vec2 vu;varying vec3 w;void main(){vu=uv;vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`;
 const BF=`varying vec2 vu;varying vec3 w;uniform sampler2D map;uniform float fogK,sang,phan,nang;uniform vec3 cS,cG,cD,mt;${SN}
void main(){vec4 a=texture2D(map,vu);if(a.a<.02)discard;float ds=length(cameraPosition-w);vec3 c=a.rgb*cG*sang;
 c+=c*cD*.5*nang*step(-3.,mt.y)*smoothstep(1.2,.0,abs(atan(w.x-cameraPosition.x,cameraPosition.z-w.z)-mt.x));
 float f=1.-exp(-pow(ds*fogK,1.35));float m=n4(vec2(w.x*.006+t*.006,w.z*.004+w.y*.012)).r;f=max(f,(smoothstep(12.,0.,w.y)*.55+smoothstep(30.,2.,w.y)*.40*m)*smoothstep(30.,260.,ds));
 c=mix(c,cS,clamp(f,0.,1.));gl_FragColor=vec4(c,a.a*smoothstep(4.,26.,ds));}`;
 const bb=[],g=new THREE.PlaneGeometry(1,1).translate(0,.5,0);
 const tam=(ten,x,z,h,lat=1,sang=1,y=0,di=null)=>{const m=new THREE.Mesh(g,new THREE.ShaderMaterial({uniforms:{...g0,map:{value:null},sang:{value:sang}},vertexShader:BV,fragmentShader:BF,transparent:true,depthTest:false,depthWrite:false,side:THREE.DoubleSide}));m.userData={ten,x,z,h,lat,y,di};S.add(m);bb.push(m)};
 for(const q of c.tam||[])tam(q.tranh,q.x,q.z,q.cao,q.lat?-1:1,q.sang??1,q.y||0,q.di||null);
 for(const r of c.rai||[])for(let i=0;i<r.so;i++){const z=mix(r.z[0],r.z[1],(i+rnd()*.8)/r.so),ben=rnd()<.5?-1:1,trong=r.trong??40,x=ben*(trong+rnd()*((r.rong??220)-trong)),h=mix(r.cao[0],r.cao[1],rnd());tam(r.tranh[rnd()*r.tranh.length|0],x,z,h,rnd()<.5?1:-1,mix(.86,1.04,rnd()))}
 return{cam,async tai(){if(coTroi)sky.material.uniforms.tx.value=await tai(c.troi);for(const m of bb)m.material.uniforms.map.value=await tai(m.userData.ten+".png")},
 ve(t,rt){const u=t-c.tu,[x,y,z,ng=0,le=0]=track(c.may,u),s=rung(t)*.0035;
  cam.position.set(x+Math.sin(t*.7)*.35,y+Math.sin(t*.9)*.22,z);cam.rotation.set(le*RAD+s,-ng*RAD,Math.sin(t*.45)*.006);cam.updateMatrixWorld();
  camR.position.set(cam.position.x,-cam.position.y,z);camR.rotation.set(-cam.rotation.x,cam.rotation.y,-cam.rotation.z);camR.projectionMatrix.copy(cam.projectionMatrix);camR.projectionMatrixInverse.copy(cam.projectionMatrixInverse);camR.updateMatrixWorld();
  bb.sort((a,b)=>a.userData.z-b.userData.z).forEach((m,i)=>{const d=m.userData,im=m.material.uniforms.map.value.image;let X=d.x,Y=d.y,rz=0;
   if(d.di){X+=d.di[0]*u;Y+=Math.sin(t*1.25+d.z)*.20-.3;rz=Math.sin(t*.95+d.x)*.014}                  // thuyền: trôi và nhấp nhô
   m.position.set(X,Y,d.z);m.scale.set(d.h*im.width/im.height*d.lat,d.h,1);m.rotation.set(0,cam.rotation.y,rz);m.visible=d.z<z+2&&d.z>z-1600;m.renderOrder=i});
  sky.position.set(x,0,z);sea.position.set(x,0,z);seaU.cp.value.copy(cam.position);
  if(bien){sea.visible=false;R.setRenderTarget(rRef);R.clear();R.render(S,camR);sea.visible=true}
  R.setRenderTarget(rt);R.clear();R.render(S,cam)}}}

// ================= CẢNH "khac": chữ khắc vào mặt đá, từng chữ đúng lúc đọc
function canhKhac(c){
 const IW=1152,IH=2048,N=c.chu.length;                       // c.chu: [{c:"chữ", x, y, co, luc}], x y là tâm, 0-1 tính từ góc trên trái
 const V=U({hinh:null,sau:null,chu:null,o:null,k:new Float32Array(48),z:1,c:new V2(.5,.5),may:0,cV:mau(c.mau_chu||M.sang),toi:c.toi||0});Object.assign(V,G);
 const S=fsq(V,`varying vec2 vu;uniform sampler2D hinh,sau,chu,o;uniform float z,may,k[48],toi;uniform vec2 c;uniform vec3 cV;${SN}
float tien(float i){float s=0.;for(int j=0;j<48;j++)if(abs(float(j)-i)<.5)s=k[j];return s;}
float kh(vec2 p){vec4 e=texture2D(o,p);float i=floor(e.r*255.+.5)-1.;if(i<0.)return 0.;return texture2D(chu,p).r*smoothstep(-.02,.10,tien(i)*1.15-e.g);}
void main(){vec2 q=(vu-.5)/z+c;float d=texture2D(sau,q).r;vec2 p=q-vec2(may,0.)*(d-.55);vec3 a=texture2D(hinh,p).rgb*(1.-toi*.6);float Y=1.-p.y;
 vec2 e=vec2(1./1152.,1./2048.)*1.6;float m=kh(p),gx=kh(p+vec2(e.x,0.))-kh(p-vec2(e.x,0.)),gy=kh(p+vec2(0.,e.y))-kh(p-vec2(0.,e.y));
 float ng=n4(p*vec2(6.,10.)).r,nh=n4(p*vec2(23.,41.)).g;vec4 ce=texture2D(o,p);float i=floor(ce.r*255.+.5)-1.,s=i<0.?0.:tien(i);
 float an=gx*-1.05+gy*.75;vec3 va=cV*(.55+.62*ng+.35*nh)*(.80+.9*max(-an,0.));
 a=mix(a,a*.18,smoothstep(.1,.6,m));a=mix(a,va,smoothstep(.45,.95,m)*.93);a+=vec3(1.,.86,.55)*max(an,0.)*.55-vec3(.35)*max(-an,0.)*(1.-m);
 if(i>=0.){float fr=s*1.15-ce.g;a+=vec3(1.,.62,.22)*exp(-pow(fr/.10,2.))*step(.001,s)*step(s,.999)*texture2D(chu,p).r*1.8;}   // mép đang khắc nóng sáng
 float ha=0.;for(int j=0;j<8;j++){float g=float(j)*.785;ha+=kh(p+vec2(cos(g),sin(g)*.5625)*.014);}a+=cV*ha*.020*(.8+.2*sin(t*2.));
 a+=a*smoothstep(.09,.0,abs(p.x-.1-fract(t*.11)*1.1+Y*.25))*.30;gl_FragColor=vec4(a,1.);}`);
 const nm=90*N,g=new THREE.BufferGeometry(),P=new Float32Array(nm*3),A=new Float32Array(nm*4),B=new Float32Array(nm*2);
 for(let i=0;i<nm;i++){const q=c.chu[i/90|0],an=rnd()*6.283,sp=Math.pow(rnd(),1.5),rw=q.co/IW*.45,rh=q.co/IH*.45;P.set([q.x+(rnd()-.5)*2*rw,1-q.y-(rnd()-.5)*2*rh,0],i*3);A.set([q.luc+rnd()*.24,Math.cos(an)*sp*.30+.05,Math.abs(Math.sin(an))*sp*.24+.03,.35+rnd()*.85],i*4);B.set([rnd(),rnd()],i*2)}
 g.setAttribute("position",new THREE.BufferAttribute(P,3));g.setAttribute("a",new THREE.BufferAttribute(A,4));g.setAttribute("b",new THREE.BufferAttribute(B,2));
 const mat=new THREE.Points(g,new THREE.ShaderMaterial({uniforms:V,transparent:true,depthTest:false,blending:THREE.AdditiveBlending,
vertexShader:`attribute vec4 a;attribute vec2 b;uniform float t,z;uniform vec2 c;varying float v,h;void main(){float s=t-a.x,u=s/a.w;vec2 p=position.xy+a.yz*s*(1.-.35*u)+vec2(0.,-.30*s*s);vec2 q=(p-c)*z*2.;h=b.y;v=(s<0.||u>1.)?0.:(1.-u)*(1.-u*.3);gl_Position=vec4(v>0.?q:vec2(9.),0.,1.);gl_PointSize=(3.4+b.x*b.x*11.)*(1.-u*.5)*${PX};}`,
fragmentShader:`varying float v,h;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(mix(vec3(1.,.60,.20),vec3(1.,.9,.65),h)*exp(-d*d*4.)*v*2.2,1.);}`}));mat.frustumCulled=false;S.add(mat);
 return{async tai(){V.hinh.value=await tai(c.anh+".jpg");V.sau.value=await tai(c.anh+"_phang.png",0);const F=q=>`700 ${q.co}px ${q.phong||(/[\u3400-\u9fff]/.test(q.c)?"Han":"SC")}`;await Promise.all(c.chu.map(q=>document.fonts.load(F(q),q.c)));
   const mk=f=>{const v=document.createElement("canvas");v.width=IW;v.height=IH;const x=v.getContext("2d");x.fillStyle="#000";x.fillRect(0,0,IW,IH);f(x);const q=new THREE.CanvasTexture(v);q.colorSpace=THREE.NoColorSpace;q.generateMipmaps=false;return q};
   const a=mk(x=>{x.fillStyle=x.strokeStyle="#fff";x.lineWidth=2.5;x.textAlign="center";x.textBaseline="middle";x.filter="blur(1.4px)";for(const q of c.chu){x.font=F(q);x.fillText(q.c,q.x*IW,q.y*IH);x.strokeText(q.c,q.x*IW,q.y*IH)}});a.minFilter=a.magFilter=THREE.LinearFilter;V.chu.value=a;
   const o=mk(x=>c.chu.forEach((q,i)=>{x.font=F(q);const w=x.measureText(q.c).width+q.co*.10,h=q.co*1.25,y0=q.y*IH-h/2,ngang=w>h*1.3;     // chữ dài khắc từ trái sang, chữ Hán khắc từ trên xuống
     for(let y=0;y<(ngang?w:h);y++){x.fillStyle=`rgb(${i+1},${Math.round(y/(ngang?w:h)*255)},0)`;ngang?x.fillRect(Math.round(q.x*IW-w/2)+y,Math.round(y0),1,Math.round(h)):x.fillRect(Math.round(q.x*IW-w/2),Math.round(y0)+y,Math.round(w),1)}}));o.minFilter=o.magFilter=THREE.NearestFilter;V.o.value=o},
 ve(t,rt){let[z,cx,cy]=track(c.may,t-c.tu),r=0;z=Math.max(1.02,z);const le=.5/z+.004;cx=cl(cx,le,1-le);cy=1-cl(cy,le,1-le);for(const q of c.chu)if(t>=q.luc)r+=Math.exp(-(t-q.luc)*16)*Math.sin((t-q.luc)*95);V.z.value=z;V.c.value.set(cx+r*.0011,cy+r*.0016+rung(t)*.002);V.may.value=mix(-.03,.03,cl((t-c.tu)/(c.den-c.tu)));c.chu.forEach((q,i)=>V.k.value[i]=cl((t-q.luc+.03)/(q.dai||.34)));R.setRenderTarget(rt);R.clear();R.render(S,fsCam)}}}

// ================= HẠT TẠO HÌNH: phủ lên cảnh bất kỳ. Hình này tan thành dòng hạt rồi tụ thành hình kia
function lopHat(c){
 const NH=c.so||26000,V={...G,...U({u:0,on:0,vo:0,cD:mau(c.mau||M.sang),nen:c.nen??.6})},S=new THREE.Scene(),D=[];let pts=null,cap=-1;
 const lay=(ve)=>{const v=document.createElement("canvas");v.width=1080;v.height=1920;const x=v.getContext("2d",{willReadFrequently:true});x.fillStyle="#fff";ve(x);const d=x.getImageData(0,0,1080,1920).data,cd=new Float64Array(1080*1920);let s=0;for(let i=0;i<cd.length;i++){const q=d[i*4]/255*d[i*4+3]/255;s+=q*q;cd[i]=s}
  const o=[];for(let i=0;i<NH;i++){const r=rnd()*s;let a=0,b=cd.length-1;while(a<b){const m=a+b>>1;cd[m]<r?a=m+1:b=m}o.push([(a%1080+rnd())/540-1,1-((a/1080|0)+rnd())/960,d[a*4]/255])}return o.sort((p,q)=>q[1]-p[1])};
 return{async tai(){for(const h of c.hinh){if(h.anh){const im=await anh(h.anh+".png"),cao=h.co||1100,w=cao*im.width/im.height;D.push(lay(x=>x.drawImage(im,(h.x??540)-w/2,(h.y??860)-cao/2,w,cao)))}
    else{const f=`700 ${h.co||520}px ${h.phong||(/[\u3400-\u9fff]/.test(h.chu)?"Han":"SC")}`;await document.fonts.load(f,h.chu);D.push(lay(x=>{x.font=f;x.textAlign="center";x.textBaseline="middle";x.fillText(h.chu,h.x??540,h.y??860)}))}}
   const g=new THREE.BufferGeometry(),r=new Float32Array(NH*4).map(rnd);for(const n of["position","b"])g.setAttribute(n,new THREE.BufferAttribute(new Float32Array(NH*3),3));g.setAttribute("r",new THREE.BufferAttribute(r,4));
   pts=new THREE.Points(g,new THREE.ShaderMaterial({uniforms:V,transparent:true,depthTest:false,blending:THREE.AdditiveBlending,
vertexShader:`attribute vec3 b;attribute vec4 r;uniform float t,u,on,vo;uniform sampler2D nz;varying float v,m;float e(float x){x=clamp(x,0.,1.);return x*x*x*(x*(x*6.-15.)+10.);}
void main(){float w=e(u*1.55-(r.x*.40+(.5-position.y*.5)*.15));vec2 n=texture2D(nz,position.xy*.25+r.zw*.06+t*.018).rg-.5;float g=sin(w*3.1416);
 vec2 p=mix(position.xy,b.xy,w)+g*(n*vec2(1.4,.8)+vec2(sin(w*6.+r.y*6.28)*.16,.08))+vec2(sin(t*1.1+position.y*3.),cos(t*.9+position.x*3.))*.0035;
 float an=r.y*6.2832,sp=.25+1.5*r.z*r.z,q=1.-exp(-vo*1.6);p+=(vec2(cos(an)*sp,sin(an)*sp*.55+.30)*q+vec2(sin(t+r.w*20.)*.03,-.10*vo*vo*(1.-r.w)))*step(.0001,vo);
 float z=mix(position.z,b.z,w);m=g;v=on*(.40+.60*z*z)*(1.-.45*m)*exp(-vo*(1.2+r.w*1.6))*(.80+.20*sin(t*8.+r.w*60.))*(.55+.9*r.z*r.z);gl_Position=vec4(p,0.,1.);gl_PointSize=(1.7+pow(r.w,5.)*6.5)*(1.+m*.35+min(vo,1.)*.9)*${PX};}`,
fragmentShader:`varying float v,m;uniform vec3 cD;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(mix(mix(cD,vec3(1.),.25),cD*vec3(1.,.72,.5),m*.6)*exp(-d*d*2.6)*v*.72,1.);}`}));pts.frustumCulled=false;
   const n=new THREE.Mesh(quadG,new THREE.ShaderMaterial({uniforms:V,transparent:true,depthTest:false,vertexShader:FS,fragmentShader:`varying vec2 vu;uniform float on,vo,nen;void main(){vec2 q=(vu-vec2(.5,.55))*vec2(1.,.80);gl_FragColor=vec4(.02,.018,.016,exp(-dot(q,q)*6.)*nen*on*exp(-vo*4.));}`}));n.frustumCulled=false;S.add(n);S.add(pts)},
 ve(t,rt){if(t<c.tu||t>c.den)return;const n=D.length;let i=0;while(i<n-1&&t>=c.moc[i]+(c.doi||1.8))i++;if(i>n-2)i=Math.max(0,n-2);
  if(i!==cap){cap=i;const g=pts.geometry;for(let k=0;k<NH;k++){g.attributes.position.array.set(D[i][k],k*3);g.attributes.b.array.set(D[Math.min(n-1,i+1)][k],k*3)}g.attributes.position.needsUpdate=g.attributes.b.needsUpdate=true}
  V.u.value=n>1?cl((t-c.moc[i])/(c.doi||1.8)):0;V.on.value=ss(c.tu,c.tu+.5,t)*(c.vo?1:1-ss(c.den-.5,c.den,t));V.vo.value=c.vo?Math.max(0,t-c.vo):0;R.setRenderTarget(rt);R.render(S,fsCam)}}}

// ================= VFX phủ toàn phim
const X=K.vfx,buiS=new THREE.Scene();
const bui=(n,mau_,cao,co,sang)=>{const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.BufferAttribute(new Float32Array(n*3),3));g.setAttribute("sd",new THREE.BufferAttribute(new Float32Array(n*4).map(rnd),4));const u={...G,...U({cD:mau(mau_),mu:0,cao,co})};
 const p=new THREE.Points(g,new THREE.ShaderMaterial({uniforms:u,transparent:true,depthTest:false,blending:THREE.AdditiveBlending,
vertexShader:`attribute vec4 sd;uniform float t,cao,co;varying float a;void main(){float y=fract(sd.y+t*cao*(.35+sd.z)),x=fract(sd.x+t*(.010+.02*sd.w)+sin(t*(.6+cao*4.)+sd.w*40.)*(.012+cao*.08));gl_Position=vec4(x*2.2-1.1,y*2.2-1.1,0.,1.);float l=pow(max(sin(t*(1.2+sd.z*2.)+sd.x*50.),0.),4.);gl_PointSize=(2.5+sd.w*sd.w*8.)*co*${PX};a=(.16+.84*l)*smoothstep(0.,.12,y)*smoothstep(1.,.7,y);}`,
fragmentShader:`varying float a;uniform vec3 cD;uniform float mu;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(cD*exp(-d*d*4.)*a*mu,1.);}`}));p.frustumCulled=false;p.userData=u;buiS.add(p);return u};
const uB=bui(170,M.sang,.030,1,1),uL=bui(150,"#FF7A2E",.16,1.15,1);
const muc_=(k,t)=>{const v=X[k];return v===undefined?0:Array.isArray(v)?track(v,t)[0]:v};       // số cố định, hoặc mốc [[giây, mức], ...]
const muaS=fsq({...G,...U({mu:0,cS:mau(M.suong)})},`varying vec2 vu;uniform float mu;uniform vec3 cS;${SN}float h(float x){return fract(sin(x*127.1)*43758.5);}
void main(){float a=0.;for(int i=0;i<3;i++){float f=float(i),s=60.+f*45.;vec2 p=vu;p.x+=p.y*.10;float c=floor(p.x*s),r=h(c+f*71.),y=fract(p.y*(1.1+f*.5)+t*(2.6+r*1.4-f*.3)+r*9.);a+=smoothstep(.5,.0,abs(fract(p.x*s)-.5)*(5.+f*2.))*smoothstep(.0,.04,y)*smoothstep(.16,.04,y)*step(.45,r)*(.5-f*.12);}gl_FragColor=vec4(cS,a*mu);}`,{transparent:true});

const ROI=(X.roi||[]).map(q=>{const p=thuRoi(q,B3),S=new THREE.Scene();S.add(p);return{q,p,S}}),SET=X.set?.length?tiaSet(X.set,B3):null;

// ================= CHUYỂN CẢNH VÀ HẬU KỲ
// chuyển cảnh lấy từ gl-transitions: dung.py đọc template/transitions/<Tên>.glsl và gửi mã sang đây
const GLT={};for(const[k,q]of Object.entries(K.chuyen||{})){const u={...U({ta:null,tb:null,progress:0,ratio:W/H}),...Object.fromEntries(Object.entries(q.so).map(([a,v])=>[a,{value:Array.isArray(v)?new({2:THREE.Vector2,3:THREE.Vector3,4:THREE.Vector4})[v.length](...v):v}]))};
 GLT[k]={u,S:fsq(u,`varying vec2 vu;uniform sampler2D ta,tb;uniform float progress,ratio;vec4 getFromColor(vec2 p){return vec4(texture2D(ta,p).rgb,1.);}vec4 getToColor(vec2 p){return vec4(texture2D(tb,p).rgb,1.);}\n${q.ma}\nvoid main(){gl_FragColor=vec4(transition(vu).rgb,1.);}`)}}
const trU={...G,...U({a:rA.texture,b:rB.texture,k:0,kieu:0,cM:mau(M.muc),cD:mau(M.sang)})};
const tron=fsq(trU,`varying vec2 vu;uniform sampler2D a,b;uniform float k,kieu;uniform vec3 cM,cD;${SN}void main(){vec3 A=texture2D(a,vu).rgb,B=texture2D(b,vu).rgb,c;
 if(kieu<.5)c=mix(A,B,smoothstep(0.,1.,k));
 else{vec2 q=vu-.5;float n=n4(vu*vec2(.55,.95)).r*.62+n4(vu*vec2(2.3,4.1)).g*.24+(kieu<1.5?length(q)*.32:(1.-vu.y)*.14);float e=k*1.45-.22;
  if(kieu<1.5){float m=smoothstep(e+.05,e-.05,n),r=exp(-pow((n-e+.02)/.055,2.))*smoothstep(0.,.1,k)*smoothstep(1.,.85,k);c=mix(A,B,m);c=mix(c,cM,r*.88);c*=1.-.35*smoothstep(e+.16,e,n)*(1.-m)*smoothstep(0.,.1,k);}   // mực loang
  else{float m=smoothstep(e+.03,e-.03,n),r=exp(-pow((n-e)/.030,2.))*smoothstep(0.,.12,k)*smoothstep(1.,.88,k);c=mix(A,B,m)+cD*r*(.6+1.1*n4(vu*vec2(9.,16.)).b);}}                                            // vàng loang
 gl_FragColor=vec4(c,1.);}`);
const lamMo=(dx,dy,ng)=>`varying vec2 vu;uniform sampler2D s;uniform float ngu;void main(){vec3 a=vec3(0.);float w=0.;for(int i=-4;i<=4;i++){float g=exp(-float(i*i)*.12);vec3 c=texture2D(s,vu+vec2(${dx},${dy})*float(i)).rgb;${ng?"c*=smoothstep(ngu,ngu+.30,max(c.r,max(c.g,c.b)));":""}a+=c*g;w+=g;}gl_FragColor=vec4(a/w,1.);}`;
const gu=()=>U({s:null,ngu:X.nguong_sang??.88}),gA=gu(),gB=gu(),gC=gu(),gD=gu();
const q1=fsq(gA,lamMo("1./270.","0.",1)),q2=fsq(gB,lamMo("0.","1./480.",0)),q3=fsq(gC,lamMo("1.6/135.","0.",0)),q4=fsq(gD,lamMo("0.","1.6/240.",0));
const huU={...G,...U({a:null,g1:rg2.texture,g2:rg4.texture,loe:0,toi:1,vig:X.toi_goc??.45,quang:X.quang??.28,tia:0,mt:new V2(.5,.7),chu:0,cC:new V3(),cD:mau(M.sang),giay:X.van_giay??.04,tong:X.tong?1:0,tg:new V3(X.tong?.tuong_phan??1,X.tong?.bao_hoa??1,X.tong?.sang??1),cT:mau(X.tong?.mau_toi||"#808080"),cS:mau(X.tong?.mau_sang||"#808080")})};
const hau=fsq(huU,`varying vec2 vu;uniform sampler2D a,g1,g2;uniform float loe,toi,vig,quang,tia,chu,giay,tong;uniform vec2 mt;uniform vec3 cD,cC,tg,cT,cS;${SN}
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec3 c=texture2D(a,vu).rgb;c+=(texture2D(g1,vu).rgb*.42+texture2D(g2,vu).rgb*.50)*quang;
 if(tia>.001){vec3 s=vec3(0.);vec2 d=(mt-vu)/22.,p=vu;float w=1.;for(int i=0;i<22;i++){p+=d;s+=texture2D(g1,p).rgb*w;w*=.94;}c+=s/9.*cD*tia*(.75+.5*n4(vec2(atan(vu.y-mt.y,vu.x-mt.x)*1.6,t*.02)).r);}      // tia nắng
 if(tong>.5){float l=dot(c,vec3(.299,.587,.114));c=mix(vec3(l),c,tg.y);c=(c-.42)*tg.x+.42;c*=tg.z;c+=(cT-.5)*(1.-smoothstep(.0,.55,l))*.5+(cS-.5)*smoothstep(.40,.95,l)*.5;c=max(c,0.);}
 c=mix(c,cC,chu*smoothstep(.60,.72,vu.y)*smoothstep(.93,.83,vu.y)*.55);                                                                        // dải nền sau chữ
 vec2 q=vu-.5;c*=1.-vig*smoothstep(.30,.80,length(q*vec2(.92,1.)));c+=cD*loe*(.25+.75*exp(-dot(q,q)*5.));
 float L=max(c.r,max(c.g,c.b));c*=(L<.80?1.:(.80+.20*(1.-exp(-(L-.80)/.25)))/L);
 c*=1.-giay+2.*giay*(n4(vu*vec2(1.7,3.1)).b*.5+n4(vu*vec2(7.3,12.7)+.3).g*.5);c+=(h(vu*vec2(1080.,1920.)+floor(t*24.)*7.13)-.5)*.030;gl_FragColor=vec4(c*toi,1.);}`);

const KIEU={lop:canhLop,bay:canhBay,khac:canhKhac,"dia-hinh":c=>canhDiaHinh(c,B3)},CHUYEN={mo:0,muc:1,vang:2};
const DS=K.canh.map(c=>({c,may:KIEU[c.kieu](c)})),HAT=[...(K.hat||[]).map(lopHat),...(K.hat_khoi||[]).map(q=>{const h=hatKhoi(q,B3);return{tai:h.tai,ve:(t,rt)=>h.ve(t,rt,fsCam)}})];
let cuoi=0,xong=false;
function ve(t){cuoi=t;if(!xong)return;t=cl(t,0,K.thoi_luong-1e-3);G.t.value=t;
 let i=0;while(i<DS.length-1&&t>=DS[i+1].c.tu)i++;let A=DS[i],B=null,k=0,kieu=0;
 // chuyển cảnh nằm vắt qua mốc: nửa trước, nửa sau
 const nx=DS[i+1],vn=nx&&nx.c.vao,vi=A.c.vao;
 if(vn&&vn.dai&&t>nx.c.tu-vn.dai/2){B=nx;k=(t-nx.c.tu)/vn.dai+.5;kieu=CHUYEN[vn.kieu]??nx.c.ma_chuyen}
 else if(i&&vi&&vi.dai&&t<A.c.tu+vi.dai/2){B=A;A=DS[i-1];k=(t-B.c.tu)/vi.dai+.5;kieu=CHUYEN[vi.kieu]??B.c.ma_chuyen}
 A.may.ve(t,rA);let nguon=rA;if(B){B.may.ve(t,rB);R.setRenderTarget(rT);if(GLT[kieu]){const q=GLT[kieu];q.u.ta.value=rA.texture;q.u.tb.value=rB.texture;q.u.progress.value=cl(k);R.render(q.S,fsCam)}else{trU.k.value=k;trU.kieu.value=kieu;R.render(tron,fsCam)}nguon=rT}
 for(const h of HAT)h.ve(t,nguon);
 uB.mu.value=.75*(X.bui===undefined?.6:muc_("bui",t));uL.mu.value=muc_("tan_lua",t)*1.3;R.setRenderTarget(nguon);R.render(buiS,fsCam);
 const mu=muc_("mua",t);if(mu>.001){muaS.children[0].material.uniforms.mu.value=mu*.55;R.render(muaS,fsCam)}
 for(const{q,p,S}of ROI){const v=q.muc===undefined?1:Array.isArray(q.muc)?track(q.muc,t)[0]:q.muc;p.userData.mu.value=v;if(v>.004){R.setRenderTarget(nguon);R.render(S,fsCam)}}
 if(SET&&SET.dat(t)){R.setRenderTarget(nguon);R.render(SET.S,fsCam)}
 for(const[u,s,sc,o]of[[gA,nguon,q1,rg1],[gB,rg1,q2,rg2],[gC,rg2,q3,rg3],[gD,rg3,q4,rg4]]){u.s.value=s.texture;R.setRenderTarget(o);R.render(sc,fsCam)}
 let l=0;for(const[d,g=.4]of X.loe||[])if(t>=d)l+=g*Math.exp(-(t-d)*4.2);
 huU.a.value=nguon.texture;huU.loe.value=l;huU.tia.value=muc_("tia",t);if(X.nguon_tia)huU.mt.value.set(X.nguon_tia[0],1-X.nguon_tia[1]);
 let ch=0;for(const[a,b,m]of K.nen_chu||[]){const w=ss(a-.2,a+.2,t)*(1-ss(b-.25,b,t));if(w>ch){ch=w;huU.cC.value.copy(mau(m))}}huU.chu.value=ch;
 huU.toi.value=(X.mo_tu_den?ss(0,.4,t):1)*(X.tat_ve_den?1-ss(K.thoi_luong-.9,K.thoi_luong-.1,t):1);R.setRenderTarget(null);R.render(hau,fsCam)}
window.addEventListener("hf-seek",e=>ve(e.detail.time));window.veKhung=ve;
window.__hf=window.__hf||{};window.__hf.buildReady=window.__hf.buildReady||{};
window.__hf.buildReady.scene=(async()=>{for(const d of DS)await d.may.tai();for(const h of HAT)await h.tai();xong=true;ve(cuoi)})();

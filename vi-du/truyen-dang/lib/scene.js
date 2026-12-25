// Đề vách núi Truyền Đăng — mọi chuyển động chỉ phụ thuộc vào t (giây phim)
import * as THREE from "./three.module.js";
const W=1080,H=1920,V2=THREE.Vector2,V3=THREE.Vector3,C3=THREE.Color;
const R=new THREE.WebGLRenderer({canvas:document.getElementById("c"),preserveDrawingBuffer:true,antialias:false});
R.setSize(W,H,false);R.outputColorSpace=THREE.LinearSRGBColorSpace;R.autoClear=false;R.setClearColor(0,1);
let seed=7;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
// nối mốc mượt (Hermite đơn điệu)
function track(K,t){const n=K.length;if(t<=K[0][0])return K[0].slice(1);if(t>=K[n-1][0])return K[n-1].slice(1);
 let i=0;while(t>K[i+1][0])i++;const a=K[i],b=K[i+1],h=b[0]-a[0],u=(t-a[0])/h,o=[];
 for(let c=1;c<a.length;c++){const d=(b[c]-a[c])/h,tg=j=>{if(j<=0||j>=n-1)return 0;const p=(K[j][c]-K[j-1][c])/(K[j][0]-K[j-1][0]),q=(K[j+1][c]-K[j][c])/(K[j+1][0]-K[j][0]);return p*q<=0?0:2*p*q/(p+q)};
  const m0=tg(i)*h,m1=tg(i+1)*h,u2=u*u,u3=u2*u;o.push((2*u3-3*u2+1)*a[c]+(u3-2*u2+u)*m0+(-2*u3+3*u2)*b[c]+(u3-u2)*m1)}return o}
// MỐC THỜI GIAN (khớp giọng)
const HAN=[25.198,25.438,25.838,26.158,26.558,26.878,27.158,28.198,28.438,28.918,29.158,29.558,29.878,30.118];
const T1=[9.2,9.95],T2=[16.45,17.3],T3=[24.0,24.95],T4=[31.15,32.3],BOI=38.40; // chuyển cảnh, và lúc "bình" vỡ sáng
const TRONG=[.15,9.9,14.95,17.4,25.0,28.1,35.1,38.42];
// ---------- kết cấu dùng chung
const ND=256,nd=new Uint8Array(ND*ND*4);{ // nhiễu lặp được: 4 kênh
 for(let ch=0;ch<4;ch++){const f=new Float32Array(ND*ND);let amp=1,sum=0;for(let oc=0;oc<5;oc++){const c=8<<oc,g=Float32Array.from({length:c*c},rnd);
  for(let y=0;y<ND;y++)for(let x=0;x<ND;x++){const fx=x*c/ND,fy=y*c/ND,ix=fx|0,iy=fy|0;let u=fx-ix,v=fy-iy;u=u*u*(3-2*u);v=v*v*(3-2*v);const q=(a,b)=>g[((iy+b)%c)*c+(ix+a)%c];
   f[y*ND+x]+=amp*((q(0,0)*(1-u)+q(1,0)*u)*(1-v)+(q(0,1)*(1-u)+q(1,1)*u)*v)}sum+=amp;amp*=.55}
  for(let i=0;i<ND*ND;i++)nd[i*4+ch]=cl((f[i]/sum-.5)*1.7+.5)*255}}
const noise=new THREE.DataTexture(nd,ND,ND);noise.wrapS=noise.wrapT=THREE.RepeatWrapping;noise.magFilter=THREE.LinearFilter;noise.minFilter=THREE.LinearMipmapLinearFilter;noise.generateMipmaps=true;noise.needsUpdate=true;
const RT=(w,h,d=true)=>new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,depthBuffer:d,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter});
const rA=RT(W,H),rB=RT(W,H),rRef=RT(360,640),rg1=RT(270,480,false),rg2=RT(270,480,false),rg3=RT(135,240,false),rg4=RT(135,240,false);
const G={t:{value:0},D:{value:0},nz:{value:noise},fogC:{value:new C3},fogK:{value:.004},sun:{value:0},ref:{value:0},moc:{value:0},ps:{value:1}};
const SN=`uniform sampler2D nz;vec4 n4(vec2 p){return texture2D(nz,p);}`;
const FS=`varying vec2 vu;void main(){vu=uv;gl_Position=vec4(position.xy,0.,1.);}`;
const quadG=new THREE.PlaneGeometry(2,2),fsCam=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const fsq=(u,f)=>{const s=new THREE.Scene(),m=new THREE.Mesh(quadG,new THREE.ShaderMaterial({uniforms:u,vertexShader:FS,fragmentShader:f,depthTest:false,depthWrite:false}));m.frustumCulled=false;s.add(m);return s};

// ================= THẾ GIỚI BIỂN ĐẢO (cách C: bay xuyên cảnh 3D)
const world=new THREE.Scene(),cam=new THREE.PerspectiveCamera(56,W/H,.5,5000),camR=cam.clone();cam.rotation.order=camR.rotation.order="YXZ";
const skyU={...G,tex:{value:null}};
const sky=new THREE.Mesh(new THREE.SphereGeometry(3800,48,32),new THREE.ShaderMaterial({uniforms:skyU,side:THREE.BackSide,depthWrite:false,
vertexShader:`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
fragmentShader:`varying vec3 d;uniform sampler2D tex;uniform float t,D,sun,moc;uniform vec3 fogC;${SN}
void main(){vec3 r=normalize(d);float el=asin(r.y),az=atan(r.x,-r.z);
 vec2 q=vec2(.5+az*.62+t*.0012,clamp(.02+max(el,0.)*1.28,0.,.995));q.x=abs(fract(q.x*.5)*2.-1.);
 vec3 a=texture2D(tex,q).rgb;float l=dot(a,vec3(.5,.45,.05)),lb=dot(texture2D(tex,q,6.).rgb,vec3(.5,.45,.05)),hp=l-lb;
 vec3 dem=mix(vec3(.016,.052,.082),vec3(.045,.155,.165),smoothstep(.55,.0,el))*(1.+hp*1.5)+vec3(1.,.72,.32)*pow(max(hp-.015,0.),1.15)*1.5;
 vec3 c=mix(dem,a*vec3(1.02,.86,.80),D);
 c=mix(c,fogC,smoothstep(.16,.0,el)*(.92-.25*D));
 float hy=mix(-.085,.056,moc),s=length(vec2(az-.02,el-hy)),tr=smoothstep(-.004,.004,el);c+=vec3(1.,.50,.18)*(exp(-s*s*160.)*.20*moc+exp(-s*5.)*.17*sun)*mix(1.,tr,.5);c=mix(c,mix(vec3(1.35,.70,.28),vec3(1.9,1.35,.78),smoothstep(-.06,.06,el-hy)),smoothstep(.0600,.0575,s)*tr);
 float st=n4(vec2(az*3.1,el*3.1)*2.).r;gl_FragColor=vec4(c,1.);}`}));sky.renderOrder=-10;sky.frustumCulled=false;world.add(sky);
// --- mặt biển: phản chiếu, đường bàn cờ, vòng sáng
const seaU={...G,rf:{value:rRef.texture},cp:{value:new V3},co:{value:0},coR:{value:0},coC:{value:new V2},vR:{value:0},vC:{value:new V2},lang:{value:0}};
const sea=new THREE.Mesh(new THREE.PlaneGeometry(6000,6000).rotateX(-Math.PI/2),new THREE.ShaderMaterial({uniforms:seaU,
vertexShader:`varying vec3 w;varying vec4 s;void main(){w=(modelMatrix*vec4(position,1.)).xyz;s=projectionMatrix*viewMatrix*vec4(w,1.);gl_Position=s;}`,
fragmentShader:`varying vec3 w;varying vec4 s;uniform sampler2D rf;uniform vec3 cp,fogC;uniform float t,D,fogK,co,coR,vR,lang,sun;uniform vec2 coC,vC;${SN}
void main(){vec3 v=cp-w;float ds=length(v);v/=ds;vec2 p=w.xz;
 vec2 a=n4(p*.011+vec2(t*.006,t*.010)).rg-.5,b=n4(p*.047+vec2(-t*.017,t*.021)).ba-.5;
 float near=exp(-ds*.0045);vec2 n=(a*.9+b*1.1*near)*mix(1.,.38,lang);
 vec2 uv=s.xy/s.w*.5+.5;uv.y=1.-uv.y;uv+=vec2(n.x*.055,n.y*.085)*mix(.25,1.,near);
 vec3 rfl=texture2D(rf,clamp(uv,.002,.998)).rgb;
 float fr=.10+.90*pow(1.-clamp(v.y+n.y*.25,0.,1.),3.2);
 vec3 deep=mix(vec3(.010,.062,.068),vec3(.020,.125,.120),D);
 vec3 c=mix(deep*(1.+.8*(a.x+b.y)),rfl*mix(.92,.98,D),clamp(fr,0.,1.));
 float gl=pow(max(n4(p*vec2(.05,.10)+vec2(t*.03,-t*.02)).r*n4(p*vec2(.083,.06)-vec2(t*.021,t*.03)).g*1.9-.42,0.),2.);
 c+=vec3(1.,.66,.30)*gl*(.35+2.2*sun*exp(-abs(p.x-cp.x-(cp.z-p.y)*.03)/(18.+(cp.z-p.y)*.10)))*near*mix(1.,.5,lang);
 // bàn cờ
 if(co>.001){vec2 g=abs(fract((p-24.)/48.+.5)-.5)*48.;float px=ds*.0011+.10,r=length(p-coC);float sh=smoothstep(coR,coR-60.,r)*co;
  float ln=smoothstep(px*1.5+.16,px*.4,min(g.x,g.y)),ha=exp(-min(g.x,g.y)*.55)*.16,nut=smoothstep(2.6,1.6,length(g));
  float br=exp(-pow((r-coR+20.)/26.,2.));c+=vec3(1.,.74,.32)*(ln*(.75+1.4*br)+ha*(1.+2.*br)+nut*.5)*sh*exp(-ds*.0022);}
 // vòng sáng lan khi bút chạm nước
 if(vR>.0){float r=length((p-vC)*vec2(1.,.8));float e=exp(-pow((r-vR)/(5.+vR*.10),2.))+.45*exp(-pow((r-vR*.72)/(4.+vR*.06),2.));c+=vec3(1.,.76,.36)*e*.95*exp(-vR*.0042)*(.7+n.x);}
 c=mix(c,fogC,1.-exp(-pow(ds*fogK*.85,1.35)));gl_FragColor=vec4(c,1.);}`}));sea.frustumCulled=false;sea.renderOrder=5;world.add(sea);
// --- tấm tranh dựng đứng
const BV=`varying vec2 vu;varying vec3 w;void main(){vu=uv;vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`;
const BF=`varying vec2 vu;varying vec3 w;uniform sampler2D map;uniform float t,D,fogK,sang,lua,ref;uniform vec3 fogC;${SN}
void main(){vec4 a=texture2D(map,vu);if(a.a<.32)discard;float ds=length(cameraPosition-w);
 vec3 c=a.rgb;float l=dot(c,vec3(.3,.55,.15));
 vec3 dem=c*vec3(.84,1.,1.14)+vec3(1.,.66,.30)*pow(l,1.7)*.62;c=mix(dem,c*vec3(1.22,1.13,.98)+vec3(.05,.045,.025),D)*sang;
 c+=vec3(1.,.55,.18)*lua*a.rgb;
 float f=1.-exp(-pow(ds*fogK,1.35));float m=n4(vec2(w.x*.006+t*.006,w.z*.004+w.y*.012)).r;
 f=max(f,(smoothstep(15.,0.,w.y)*.55+smoothstep(34.,4.,w.y)*.35*m)*smoothstep(25.,190.,ds));
 c=mix(c,fogC,clamp(f,0.,1.));gl_FragColor=vec4(c,smoothstep(.32,.62,a.a)*smoothstep(5.,24.,ds));}`;
const bb=[];const texs={};
function tam(name,x,z,h,flip=1,sang=1,lua=0){const g=new THREE.PlaneGeometry(1,1).translate(0,.5,0);
 const m=new THREE.Mesh(g,new THREE.ShaderMaterial({uniforms:{...G,map:{value:null},sang:{value:sang},lua:{value:lua}},vertexShader:BV,fragmentShader:BF,transparent:true}));
 m.position.set(x,0,z);m.userData={name,h,flip,x,z};world.add(m);bb.push(m);return m}
const dai=[2.28,.94,.81,1.47,.356,.95]; // cao/rộng từng đảo
function dao(k,x,z,h,s){return tam("dao"+k,x,z,h,rnd()<.5?1:-1,s??mix(.8,1.1,rnd()))}
// vùng 1: đảo đứng đúng giao điểm bàn cờ
for(let j=2;j<22;j++)for(let i=-6;i<6;i++){const x=24+48*i,z=-48*j+24,r=rnd(),trong=i==-1||i==0;if((j==3||j==4)&&(i==-1||i==0))continue;
 if(r<(trong?.42:.22)){rnd();continue}let k=trong?[0,3,0,5][rnd()*4|0]:[0,1,2,3,1,2,4,5][rnd()*8|0],h=k==4?14+rnd()*6:k==5?15+rnd()*8:k==2?22+rnd()*10:30+rnd()*22;if(trong)h*=.72;dao(k,x,z,h)}
// ngọn núi Truyền Đăng có lửa hiệu mở màn
const nui=tam("dao1",-34,-150,64,1,1.0,.25);
// vùng 2: chỗ hạm đội tụ về
for(let j=0;j<16;j++)for(const sd of[-1,1]){const z=-1270-j*42-rnd()*20,x=sd*(46+j*4.5+rnd()*46),k=[0,1,2,3,1][rnd()*5|0];dao(k,x,z,k==2?26+rnd()*12:34+rnd()*26)}
const hieu=[dao(0,-27,-1405,52,1),dao(1,30,-1440,55,1),dao(0,0,-1540,62,1)];
// vùng 3: bình minh
for(let j=0;j<22;j++)for(const sd of[-1,1]){const z=-2190-j*36-rnd()*22,x=sd*(38+j*2.4+rnd()*(20+j*3)),k=j<3?[1,0,1][j]:[0,1,2,3,1,4][rnd()*6|0];dao(k,x,z,k==4?16+rnd()*6:k==2?24+rnd()*14:32+rnd()*26)}
// thuyền: [loại, x đích, z, cao, x xuất phát, hướng]
const TH=[[0,0,-1297,21,-7,1],[2,-17,-1268,8.6,-60,1],[3,15,-1272,11,62,-1],[1,-23,-1322,20,-95,1],[1,24,-1330,20,105,-1],[2,-11,-1345,10.5,-90,1],[3,12,-1352,13,96,-1],[1,-34,-1368,20,-140,1],[1,35,-1376,20,150,-1],[1,1,-1392,20,-70,1],[2,-25,-1400,11,-130,1],[2,22,-1410,11,140,-1],
 [3,-15,-2215,8.5,-22,1],[3,17,-2262,10,24,-1],[1,-20,-2320,17,-26,1]];
const ships=TH.map(a=>{const m=tam("thuyen"+a[0],a[1],a[2],a[3],a[5],1.12);m.userData.s=a;return m});
// lửa hiệu + khói
const lh=[];function lua(x,y,z,sc,off){const u={...G,on:{value:1},off,sd:{value:rnd()*9}};
 const mk=(w,h,f,add)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h).translate(0,h*.5,0),new THREE.ShaderMaterial({uniforms:u,vertexShader:BV,fragmentShader:f,transparent:true,depthWrite:false,blending:add?THREE.AdditiveBlending:THREE.NormalBlending}));m.position.set(x,y,z);m.renderOrder=8;m.userData.bb=1;world.add(m);return m};
 const kh=mk(30*sc,62*sc,`varying vec2 vu;varying vec3 w;uniform float t,on,sd,D;uniform vec3 fogC;${SN}void main(){vec2 q=vu;float y=q.y;float dr=y*y*.24;float a=n4(vec2(q.x*.55+sd-dr,y*.62-t*.045)).r,b=n4(vec2(q.x*1.3+sd,y*1.1-t*.085)).g;
  float x=q.x-.36-dr-(a-.5)*.34*y;float wd=.035+.20*y;float m=exp(-x*x/(wd*wd))*smoothstep(1.,.45,y)*smoothstep(0.,.05,y)*(b*1.25-.12);
  vec3 c=mix(mix(vec3(.20,.235,.24),vec3(.55,.50,.42),D*.6),vec3(1.,.50,.16),exp(-y*9.)*on*.8);gl_FragColor=vec4(c,clamp(m*1.25,0.,.85)*on);}`,false);
 const fl=mk(11*sc,15*sc,`varying vec2 vu;uniform float t,on,sd;${SN}void main(){vec2 q=vu-vec2(.5,.08);float n=n4(vec2(vu.x*.55+sd,vu.y*.45-t*.72)).r-.5,m=n4(vec2(vu.x*1.4-sd,vu.y*1.1-t*1.35)).g-.5;q.x+=(n*.55+m*.28)*max(q.y,0.);
  float w=.17*(1.-q.y*1.12)+.02;float f=smoothstep(w,w*.12,abs(q.x))*smoothstep(-.05,.03,q.y)*smoothstep(.95,.25,q.y+m*.5);
  vec3 c=mix(vec3(1.,.26,.04),vec3(1.,.82,.42),smoothstep(.25,.95,f*(1.15-q.y*.7)));float ha=exp(-length((vu-vec2(.5,.24))*vec2(1.,1.1))*7.)*.55;gl_FragColor=vec4((c*f*1.5+vec3(1.,.45,.12)*ha)*on*(.88+.12*sin(t*17.+sd)),1.);}`,true);
 lh.push({kh,fl,u,off});}
lua(0,0,0,.72,99);lua(0,0,0,.95,21.15);lua(0,0,0,1.0,21.6);lua(0,0,0,1.15,22.05);
// trăm sông: dòng hạt vàng chảy tụ về một điểm
const NR=120,NP=130,gS=new THREE.BufferGeometry(),pS=new Float32Array(NR*NP*3),aS=new Float32Array(NR*NP*4),bS=new Float32Array(NR*NP*4);
for(let r=0;r<NR;r++){const sd=r%2?1:-1,x0=sd*(26+rnd()*190),z0=-175-rnd()*290,x1=(rnd()-.5)*46,z1=-470-rnd()*190,ph=rnd(),bd=(rnd()-.5)*50,sp=.05+rnd()*.05,wd=rnd();
 for(let i=0;i<NP;i++){const k=(r*NP+i)*4;aS.set([x0,z0,x1,z1],k);bS.set([(i+rnd())/NP*.55+ph,bd+(rnd()-.5)*7,sp,wd*.7+rnd()*.3],k)}}
gS.setAttribute("position",new THREE.BufferAttribute(pS,3));gS.setAttribute("a",new THREE.BufferAttribute(aS,4));gS.setAttribute("b",new THREE.BufferAttribute(bS,4));
const songU={...G,on:{value:0}};const song=new THREE.Points(gS,new THREE.ShaderMaterial({uniforms:songU,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
vertexShader:`attribute vec4 a,b;uniform float t;varying float v;void main(){float s=fract(b.x+t*b.z);float e=s*s*(3.-2.*s);vec3 p=vec3(mix(a.x,a.z,1.-pow(1.-s,2.1))+sin(s*8.+b.y*.12+a.x)*b.y*.30*(1.-s)+b.y*.10,.35,mix(a.y,a.w,s));
 vec4 m=viewMatrix*vec4(p,1.);gl_Position=projectionMatrix*m;gl_PointSize=clamp((1.1+b.w*1.4)*680./-m.z,1.6,15.);v=smoothstep(0.,.10,s)*smoothstep(1.,.55,s)*(.35+.65*b.w);}`,
fragmentShader:`varying float v;uniform float on;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(vec3(1.,.72,.30)*exp(-d*d*3.2)*v*on*.72,1.);}`}));song.frustumCulled=false;song.renderOrder=6;world.add(song);
// hoa đăng sau khi bút chạm nước
const NL=360,gL=new THREE.BufferGeometry(),lL=new Float32Array(NL*4),pL=new Float32Array(NL*3);const BC=[0,-2150];
for(let i=0;i<NL;i++){const tr=i%5<2,a=rnd(),z=BC[1]+16-Math.pow(rnd(),1.25)*430,wd=9+(BC[1]+40-z)*.36;pL.set([(rnd()*2-1)*wd,0,z],i*3);lL.set([tr?1:0,rnd(),rnd(),a],i*4)}
gL.setAttribute("position",new THREE.BufferAttribute(pL,3));gL.setAttribute("l",new THREE.BufferAttribute(lL,4));
const denU={...G,q:{value:0}};const den=new THREE.Points(gL,new THREE.ShaderMaterial({uniforms:denU,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
vertexShader:`attribute vec4 l;uniform float t,q,ps;varying float v,k;void main(){vec3 p=position;float r=length((p.xz-vec2(${BC[0]}.,${BC[1]}.))*vec2(1.,.8));float s=q-r/62.-l.y*.5;v=smoothstep(0.,.8,s)*(.75+.25*sin(t*3.+l.z*40.));k=l.x;
 p.y=.7+l.x*(max(s,0.)*(2.4+3.*l.z)+l.w*3.);p.x+=sin(t*.5+l.y*20.)*(.4+l.x*1.6);vec4 m=viewMatrix*vec4(p,1.);gl_Position=projectionMatrix*m;gl_PointSize=ps*clamp(2900./-m.z*(.7+.7*l.w),7.,64.);}`,
fragmentShader:`varying float v,k;void main(){vec2 q=(gl_PointCoord-.5)*2.;float d=length(q);float th=smoothstep(.34,.20,max(abs(q.x)*1.15,abs(q.y)*.85));gl_FragColor=vec4((vec3(1.5,1.02,.50)*th*1.1+vec3(1.,.42,.10)*exp(-d*d*4.5)*.30*(1.-smoothstep(.8,1.,d)))*v,1.);}`}));den.frustumCulled=false;den.renderOrder=9;world.add(den);
// đường máy quay [giây, x, cao, z, xoay ngang, ngẩng]
const RAD=Math.PI/180;
const P1=[[0,-39,57,-92,-6,4],[1.3,-33,60,-102,-7,1],[2.45,-10,61,-154,-3,-7],[3.6,0,37,-198,0,-10.5],[4.5,0,37,-224,0,-11.5],[5.8,0,56,-262,0,-15],[7.6,0,168,-300,0,-33],[10.4,0,186,-330,5,-34]];
const P2=[[16.2,-6,34,-1142,-4,-8],[18.0,-2,19,-1184,-1,-3],[20.4,1,15,-1203,1,-.3],[22.6,0,17.5,-1206,0,1.8],[25.2,0,20,-1209,0,2.6]];
const P3=[[31,0,26,-2056,0,-1],[34,0,21,-2072,0,0],[38.4,0,17,-2086,0,1.5],[41,0,18,-2094,0,3.2],[45.6,0,19,-2106,0,3.6]];
const NG=[[0,.035],[3,.06],[6,.12],[10.4,.18],[16.2,.22],[20.4,.27],[24.9,.50],[31,.62],[36,.80],[38.4,.88],[41,.98],[45.6,1.]];
const _c=new C3;function veBien(t,rt){
 const P=t<13?P1:t<28?P2:P3,[x,y,z,ya,pi]=track(P,t);const D=track(NG,t)[0];G.D.value=D;
 G.fogC.value.setRGB(mix(.040,.95,Math.pow(D,1.4)),mix(.140,.61,Math.pow(D,1.3)),mix(.150,.38,D));G.fogK.value=t<13?mix(.0030,.0021,ss(5.5,8,t)):t<28?.0042:.0040;
 G.sun.value=t<28?0:ss(31.5,38.4,t)*.75+ss(38.3,40,t)*.25;G.moc.value=t<28?0:cl(1-Math.pow(1-cl((t-37.9)/3.6),2.6));
 let sh=0;for(const d of TRONG)if(t>=d)sh+=Math.exp(-(t-d)*7)*Math.sin((t-d)*55);const rung=sh*.0035;
 cam.position.set(x+Math.sin(t*.7)*.35,y+Math.sin(t*.9)*.22,z);cam.rotation.set(pi*RAD+rung,-ya*RAD,Math.sin(t*.45)*.006);cam.updateMatrixWorld();
 camR.position.set(cam.position.x,-cam.position.y,z);camR.rotation.set(-cam.rotation.x,cam.rotation.y,-cam.rotation.z);
 camR.projectionMatrix.copy(cam.projectionMatrix);camR.projectionMatrixInverse.copy(cam.projectionMatrixInverse);camR.updateMatrixWorld();
 for(const m of bb){const d=m.userData,im=texs[d.name].image;let hh=d.h,X=d.x,Y=0,rz=0;
  if(d.s){const s=d.s,k=1-Math.pow(1-cl((t-16.4)/4.6),2.4),i=s[2]<-2000;X=i?s[1]+(t-31)*.35*s[5]:mix(s[4],s[1],k)+(t-20)*.12*s[5];Y=-.35+Math.sin(t*1.25+s[2])*.20;rz=Math.sin(t*.95+s[1])*.014}
  m.position.set(X,Y,d.z);m.scale.set(hh*im.width/im.height*d.flip,hh,1);m.rotation.set(0,cam.rotation.y,rz);m.visible=d.z<z+2&&d.z>z-1150;m.material.side=THREE.DoubleSide;m.renderOrder=1}
 for(const l of lh){const o=l.off,k=t<o?1:Math.exp(-(t-o)*2.6);l.u.on.value=k;l.fl.visible=l.kh.visible=l.fl.position.z<z&&l.fl.position.z>z-900&&k>.01;l.fl.rotation.y=l.kh.rotation.y=cam.rotation.y}
 nui.material.uniforms.lua.value=.55*(.85+.15*Math.sin(t*13));hieu.forEach((m,i)=>m.material.uniforms.lua.value=.5*lh[i+1].u.on.value);
 songU.on.value=ss(2.2,3.2,t)*(1-ss(6.6,7.6,t));song.visible=t<8;denU.q.value=Math.max(0,t-BOI-.05);den.visible=t>BOI;
 seaU.co.value=t<13?ss(5.7,6.7,t):0;seaU.coC.value.set(0,-520);seaU.coR.value=mix(20,560,ss(5.9,8.8,t));
 seaU.vR.value=t>BOI?Math.pow(t-BOI,.82)*95:0;seaU.vC.value.set(BC[0],BC[1]);seaU.lang.value=t<13?0:t<28?ss(20.8,23,t):.55;
 sky.position.set(x,0,z);sea.position.set(x,0,z);seaU.cp.value.copy(cam.position);
 // lượt phản chiếu
 sea.visible=song.visible=false;G.ps.value=1/3;const dv=den.visible;R.setRenderTarget(rRef);R.clear();R.render(world,camR);sea.visible=true;song.visible=t<8;den.visible=dv;G.ps.value=1;
 R.setRenderTarget(rt);R.clear();R.render(world,cam);}

// ================= VUA TRÊN MŨI THUYỀN (cách A+B: ảnh nổi, áo bay)
const vuaU={...G,hinh:{value:null},sau:{value:null},z:{value:1},c:{value:new V2},may:{value:0},troi:{value:0},toa:{value:0},rg:{value:0}};
const vua=fsq(vuaU,`varying vec2 vu;uniform sampler2D hinh,sau;uniform float t,z,may,troi,toa,rg;uniform vec2 c;${SN}
float dep(vec2 q){return texture2D(sau,vec2(q.x,q.y>1.?1.:q.y)).r;}
void main(){vec2 q=(vu-.5)/z+c;q.y+=rg;float d=dep(q);d=dep(q-vec2(may,0.)*(d-.35));vec2 p=q-vec2(may,may*.25)*(d-.35);
 float Y=1.-p.y; // từ trên xuống
 // áo bào bay: gợn sóng sin mượt, mạnh dần về mép vạt phải
 float ao=smoothstep(.62,.95,p.x)*smoothstep(.52,.66,Y)*smoothstep(.93,.80,Y)*smoothstep(.40,.5,d)+.55*smoothstep(.60,.80,Y)*smoothstep(.97,.86,Y)*smoothstep(.45,.80,p.x)*smoothstep(.40,.5,d);
 float ph=p.x*17.+p.y*9.-t*2.5;p+=vec2(sin(ph)*.0035+sin(ph*1.7+1.)*.0016,sin(ph*.9+.6)*.0055)*ao;
 float than=smoothstep(.34,.42,d)*(1.-smoothstep(.60,.72,d));p.y+=(sin(t*1.5)*.0011)*than*smoothstep(.58,.36,Y); // nhịp thở
 float nuoc=smoothstep(.30,.18,d)*smoothstep(.465,.50,Y);p.x+=(sin(Y*240.+t*2.6)*.0013+sin(Y*95.-t*1.7)*.0018)*nuoc;
 float ngoai=max(p.y-1.,0.);vec2 s=vec2(p.x,p.y>1.?2.-p.y:p.y);vec3 a=texture2D(hinh,s).rgb;a=mix(a,vec3(.018,.028,.04)*(.8+.5*n4(p*3.).r),smoothstep(.10,.24,ngoai));
 // sương trôi trên mặt vịnh
 float sg=n4(vec2(p.x*.55-t*.012,Y*1.5)).r*smoothstep(.27,.40,Y)*smoothstep(.53,.44,Y)*smoothstep(.30,.15,d);a+=vec3(.16,.21,.22)*sg*(.35+troi*.5);
 float xam=dot(a,vec3(.3,.55,.15));a=mix(vec3(xam)*vec3(.62,.80,.92)*.72,a,.42+.58*troi);a*=.92+.24*troi;
 vec2 m=vec2(.07,.355);float r=length((vec2(p.x,Y)-m)*vec2(.5625,1.));
 float rim=clamp((dep(q-vec2(.012,0.))-d)*-6.,0.,1.);
 a+=vec3(1.,.66,.26)*(exp(-r*8.)*.55*(1.-smoothstep(.3,.45,d))+rim*.30*xam*3.)*troi;
 float so=toa*1.45,e=exp(-pow((r-so)/(.035+.07*toa),2.));a+=(vec3(1.,.72,.30)*(.10+a*1.7))*e*(1.-toa*.55)*(1.-.80*smoothstep(.28,.42,d))*step(.001,toa);
 a+=a*vec3(.55,.36,.12)*smoothstep(so,so-.25,r)*step(.001,toa)*.55;
 gl_FragColor=vec4(a,1.);}`);
function veVua(t,rt){const[z,cx,cy]=track([[9.1,1.60,.545,.685],[12.9,1.74,.545,.695],[15.0,1.10,.50,.625],[17.6,1.17,.50,.625]],t);
 vuaU.z.value=z;vuaU.c.value.set(cx,cy);vuaU.may.value=mix(-.020,.022,cl((t-9.2)/8));vuaU.troi.value=ss(12.9,14.9,t);vuaU.toa.value=t>14.1?Math.pow(cl((t-14.1)/2.2),.85):0;
 let sh=0;for(const d of TRONG)if(t>=d)sh+=Math.exp(-(t-d)*8)*Math.sin((t-d)*50);vuaU.rg.value=sh*.0018;R.setRenderTarget(rt);R.clear();R.render(vua,fsCam)}

// ================= VÁCH ĐÁ: chữ được khắc đúng lúc đọc
const CH="天南萬古河山在正是修文偃武年",IW=1152,IH=2048,CT=i=>[i<7?.672:.402,.1815+(i%7)*.0725]; // tâm chữ (tính từ trên)
const vachU={...G,hinh:{value:null},sau:{value:null},chu:{value:null},o:{value:null},k:{value:new Float32Array(14)},z:{value:1},c:{value:new V2(.5,.5)},may:{value:0},bay:{value:0}};
const vach=fsq(vachU,`varying vec2 vu;uniform sampler2D hinh,sau,chu,o;uniform float t,z,may,k[14],bay;uniform vec2 c;${SN}
float kh(vec2 p){vec4 e=texture2D(o,p);int i=int(e.r*255./16.+.5)-1;if(i<0)return 0.;float s=0.;for(int j=0;j<14;j++)if(j==i)s=k[j];return texture2D(chu,p).r*smoothstep(-.02,.10,s*1.15-e.g);}
void main(){vec2 q=(vu-.5)/z+c;float d=texture2D(sau,q).r;vec2 p=q-vec2(may,0.)*(d-.55);vec3 a=texture2D(hinh,p).rgb;
 float Y=1.-p.y;float sg=smoothstep(.86,.97,Y);vec2 pw=p;pw.x+=sin(Y*300.+t*2.4)*.0015*smoothstep(.895,.92,Y);a=mix(a,texture2D(hinh,pw).rgb,smoothstep(.895,.92,Y));
 vec2 e=vec2(1./1152.,1./2048.)*1.6;float m=kh(p),gx=kh(p+vec2(e.x,0.))-kh(p-vec2(e.x,0.)),gy=kh(p+vec2(0.,e.y))-kh(p-vec2(0.,e.y));
 float ng=n4(p*vec2(6.,10.)).r,nh=n4(p*vec2(23.,41.)).g;
 vec4 ce=texture2D(o,p);int i=int(ce.r*255./16.+.5)-1;float s=0.;for(int j=0;j<14;j++)if(j==i)s=k[j];
 a*=.92;float anh=gx*-1.05+gy*.75; // mép khắc bắt sáng từ trái trên
 vec3 vang=vec3(.98,.70,.28)*(.52+.62*ng+.35*nh);vang*=.80+.9*max(-anh,0.);
 a=mix(a,a*.18,smoothstep(.1,.6,m));a=mix(a,vang,smoothstep(.45,.95,m)*.93);a+=vec3(1.,.86,.55)*max(anh,0.)*.55-vec3(.35)*max(-anh,0.)*(1.-m);
 float nong=0.;if(i>=0){float fr=s*1.15-ce.g;nong=exp(-pow(fr/.10,2.))*step(.001,s)*step(s,.999);a+=vec3(1.,.62,.22)*nong*texture2D(chu,p).r*1.8;}
 // quầng sáng vàng quanh chữ
 float ha=0.;for(int j=0;j<8;j++){float an=float(j)*.785;ha+=kh(p+vec2(cos(an),sin(an)*.5625)*.014);}a+=vec3(1.,.60,.20)*ha*.022*(.8+.2*sin(t*2.));
 float qs=smoothstep(.09,.0,abs(p.x-.1-fract(t*.11)*1.1+Y*.25));a+=a*qs*.35; // vệt nắng quét
 a+=vec3(1.,.75,.4)*bay*m*.6;
 float s2=n4(vec2(p.x*.5+t*.02,Y*1.2)).r*smoothstep(.80,.93,Y);a+=vec3(.30,.27,.20)*s2*.6;gl_FragColor=vec4(a,1.);}`);
// mạt đá bắn ra theo từng chữ
const NM=90*14,gM=new THREE.BufferGeometry(),mP=new Float32Array(NM*3),mA=new Float32Array(NM*4),mB=new Float32Array(NM*2);
for(let i=0;i<NM;i++){const c=i/90|0,[x,y]=CT(c),an=rnd()*6.283,sp=Math.pow(rnd(),1.5);mP.set([x+(rnd()-.5)*.085,1-y-(rnd()-.5)*.052,0],i*3);mA.set([HAN[c]+rnd()*.24,Math.cos(an)*sp*.30+.05,Math.abs(Math.sin(an))*sp*.24+.03,.35+rnd()*.85],i*4);mB.set([rnd(),rnd()],i*2)}
gM.setAttribute("position",new THREE.BufferAttribute(mP,3));gM.setAttribute("a",new THREE.BufferAttribute(mA,4));gM.setAttribute("b",new THREE.BufferAttribute(mB,2));
const mat=new THREE.Points(gM,new THREE.ShaderMaterial({uniforms:vachU,transparent:true,depthTest:false,blending:THREE.AdditiveBlending,
vertexShader:`attribute vec4 a;attribute vec2 b;uniform float t,z;uniform vec2 c;varying float v,h;void main(){float s=t-a.x,u=s/a.w;vec2 p=position.xy+a.yz*s*(1.-.35*u)+vec2(0.,-.30*s*s);vec2 q=(p-c)*z*2.;h=b.y;
 v=(s<0.||u>1.)?0.:(1.-u)*(1.-u*.3);gl_Position=vec4(v>0.?q:vec2(9.),0.,1.);gl_PointSize=(3.4+b.x*b.x*11.)*(1.-u*.5);}`,
fragmentShader:`varying float v,h;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(mix(vec3(1.,.60,.20),vec3(1.,.9,.65),h)*exp(-d*d*4.)*v*2.2,1.);}`}));mat.frustumCulled=false;vach.add(mat);
function camVach(t){const[z,cx,cy]=track([[23.9,1.30,.53,.60],[25.6,1.12,.53,.545],[31,1.17,.533,.545],[32.6,1.22,.533,.55]],t);let r=0;for(const h of HAN)if(t>=h)r+=Math.exp(-(t-h)*16)*Math.sin((t-h)*95);return[z,cx+r*.0011,cy+r*.0016]}
function veVach(t,rt){const[z,cx,cy]=camVach(t);vachU.z.value=z;vachU.c.value.set(cx,cy);vachU.may.value=mix(-.03,.03,cl((t-24)/8));for(let i=0;i<14;i++)vachU.k.value[i]=cl((t-HAN[i]+.03)/.34);vachU.bay.value=ss(30.9,31.6,t);R.setRenderTarget(rt);R.clear();R.render(vach,fsCam)}

// ================= HẠT TẠO HÌNH (cách D): chữ khắc → kiếm → bút → muôn ánh đèn
const NH=26000;const hatU={...G,k1:{value:0},k2:{value:0},k3:{value:0},on:{value:0},ha:{value:0},bk:{value:0}};let hat=null;const hatS=new THREE.Scene();
function layDiem(img,cb,n){const c=document.createElement("canvas");c.width=1080;c.height=1920;const x=c.getContext("2d",{willReadFrequently:true});cb(x);const d=x.getImageData(0,0,1080,1920).data,cd=new Float64Array(1080*1920);let s=0;
 for(let i=0;i<cd.length;i++){const v=d[i*4]/255;s+=v*v;cd[i]=s}const o=[];for(let i=0;i<n;i++){const r=rnd()*s;let a=0,b=cd.length-1;while(a<b){const m=a+b>>1;cd[m]<r?a=m+1:b=m}o.push([(a%1080+rnd())/540-1,1-((a/1080|0)+rnd())/960,d[a*4]/255])}return o}
function taoHat(kiem,but){
 const[z,cx,cy]=camVach(31.5),FZ=`700 ${.0665*1920*z}px KhacDa`;
 const A=layDiem(null,x=>{x.fillStyle="#fff";x.textAlign="center";x.textBaseline="middle";x.font=FZ;[...CH].forEach((c,i)=>{const[u,v]=CT(i);x.fillText(c,((u-cx)*z+.5)*1080,((v-(1-cy))*z+.5)*1920)})},NH);
 const B=layDiem(kiem,x=>x.drawImage(kiem,0,0),NH),C=layDiem(but,x=>x.drawImage(but,0,0),NH);const by=(p,q)=>q[1]-p[1];B.sort(by);C.sort(by);
 // xáo cục bộ để dòng hạt không thẳng hàng
 const g=new THREE.BufferGeometry(),a=new Float32Array(NH*3),b=new Float32Array(NH*3),c=new Float32Array(NH*3),r=new Float32Array(NH*4);
 for(let i=0;i<NH;i++){a.set(A[i],i*3);b.set(B[i],i*3);c.set(C[i],i*3);r.set([rnd(),rnd(),rnd(),rnd()],i*4)}
 g.setAttribute("position",new THREE.BufferAttribute(a,3));g.setAttribute("b",new THREE.BufferAttribute(b,3));g.setAttribute("c",new THREE.BufferAttribute(c,3));g.setAttribute("r",new THREE.BufferAttribute(r,4));
 hat=new THREE.Points(g,new THREE.ShaderMaterial({uniforms:hatU,transparent:true,depthTest:false,blending:THREE.AdditiveBlending,
 vertexShader:`attribute vec3 b,c;attribute vec4 r;uniform float t,k1,k2,k3,on,ha,bk;varying float v,m;uniform sampler2D nz;
 float e(float x){x=clamp(x,0.,1.);return x*x*x*(x*(x*6.-15.)+10.);}
 vec2 xoay(vec2 p,vec2 o,float a){p-=o;p.x*=.5625;p=mat2(cos(a),sin(a),-sin(a),cos(a))*p;p.x/=.5625;return p+o;}
 void main(){float d1=r.x*.45+(.5-position.y*.5)*.20,d2=r.x*.30+(b.y+.65)*.18;float u=e((k1*1.65-d1)/1.),w=e((k2*1.5-d2)/1.);
  vec2 n=texture2D(nz,position.xy*.25+r.zw*.06+t*.018).rg-.5,n2=texture2D(nz,b.xy*.4+r.xy*.08+t*.03).ba-.5;
  float ng1=sin(u*3.1416),ng2=sin(w*3.1416);
  vec2 K=xoay(b.xy,vec2(0.,-.10),sin(t*1.1)*.012);vec2 B=xoay(c.xy+vec2(0.,-ha*.085),vec2(0.,-.2),-bk*.20+sin(t*1.3)*.010);
  vec2 p=mix(position.xy,K,u);p+=ng1*(n*vec2(1.5,.8)+vec2(sin(u*6.+r.y*6.28)*.16,.10));
  p=mix(p,B,w);p+=ng2*(n2*vec2(1.1,.5)+vec2(cos(w*6.28+r.y*6.28)*.20*(.3+r.z),0.));
  float an=r.y*6.2832,sp=.25+1.5*r.z*r.z;vec2 vv=vec2(cos(an)*sp,sin(an)*sp*.55+.30);float q=1.-exp(-k3*1.6);p+=(vv*q+vec2(sin(t+r.w*20.)*.03,-.10*k3*k3*(1.-r.w)))*step(.0001,k3);
  float giu=mix(position.z,mix(b.z,c.z,w),u);m=clamp(ng1+ng2,0.,1.);
  v=on*(.42+.58*giu*giu)*(1.-.45*m)*exp(-k3*(1.2+r.w*1.6))*(.82+.18*sin(t*8.+r.w*60.));
  gl_Position=vec4(p,0.,1.);gl_PointSize=(2.1+r.w*r.w*2.8)*(1.+m*.35+min(k3,1.)*.9);}`,
 fragmentShader:`varying float v,m;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(mix(vec3(1.,.78,.40),vec3(1.,.52,.16),m*.6)*exp(-d*d*2.6)*v*.62,1.);}`}));hat.frustumCulled=false;
 // nền tối nhẹ sau khối hạt cho nổi hình
 const nen=new THREE.Mesh(quadG,new THREE.ShaderMaterial({uniforms:hatU,transparent:true,depthTest:false,vertexShader:FS,fragmentShader:`varying vec2 vu;uniform float k1,k3,on;void main(){vec2 q=(vu-vec2(.5,.42))*vec2(1.,.72);float a=exp(-dot(q,q)*9.)*.62*smoothstep(.2,1.,k1)*on*exp(-k3*5.);gl_FragColor=vec4(.012,.030,.034,a);}`}));nen.frustumCulled=false;hatS.add(nen);hatS.add(hat)}
function veHat(t,rt){if(t<30.95||t>42.5)return;hatU.on.value=ss(30.95,31.35,t);hatU.k1.value=cl((t-31.5)/2.5);hatU.k2.value=cl((t-35.15)/1.75);hatU.k3.value=Math.max(0,t-BOI);hatU.ha.value=ss(37.3,38.38,t);hatU.bk.value=ss(36.7,37.6,t)*(1-ss(38.0,38.4,t)*.6);R.setRenderTarget(rt);R.render(hatS,fsCam)}

// ================= HẬU KỲ: vàng loang, chuyển cảnh, hạt phim, tối góc
const lamMo=(src,dx,dy,ng)=>`varying vec2 vu;uniform sampler2D s;void main(){vec3 a=vec3(0.);float w=0.;for(int i=-4;i<=4;i++){float g=exp(-float(i*i)*.12);vec3 c=texture2D(s,vu+vec2(${dx},${dy})*float(i)).rgb;${ng?"c*=smoothstep(.62,1.05,max(c.r,max(c.g,c.b)));":""}a+=c*g;w+=g;}gl_FragColor=vec4(a/w,1.);}`;
const gu=()=>({s:{value:null}});const gA=gu(),gB=gu(),gC=gu(),gD=gu();
const q1=fsq(gA,lamMo(0,"1./270.","0.",1)),q2=fsq(gB,lamMo(0,"0.","1./480.",0)),q3=fsq(gC,lamMo(0,"1.6/135.","0.",0)),q4=fsq(gD,lamMo(0,"0.","1.6/240.",0));
const trU={...G,a:{value:rA.texture},b:{value:rB.texture},k:{value:0}},rT=RT(W,H,false);
const tron=fsq(trU,`varying vec2 vu;uniform sampler2D a,b;uniform float k,t;${SN}void main(){float n=n4(vu*vec2(.55,.95)).r*.62+n4(vu*vec2(2.3,4.1)).g*.24+(1.-vu.y)*.14;float e=k*1.3-.15;float m=smoothstep(e+.03,e-.03,n);
 vec3 c=mix(texture2D(a,vu).rgb,texture2D(b,vu).rgb,m);float g=exp(-pow((n-e)/.030,2.))*smoothstep(0.,.12,k)*smoothstep(1.,.88,k);c+=vec3(1.,.70,.28)*g*(.6+1.1*n4(vu*vec2(9.,16.)).b);gl_FragColor=vec4(c,1.);}`);
const huU={...G,a:{value:null},g1:{value:rg2.texture},g2:{value:rg4.texture},loe:{value:0},toi:{value:1},chu:{value:0},vig:{value:.6},ex:{value:1},ket:{value:0},no:{value:1}};
const hau=fsq(huU,`varying vec2 vu;uniform sampler2D a,g1,g2;uniform float t,loe,toi,chu,vig,ex,ket,no;${SN}
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec3 c=texture2D(a,vu).rgb;c+=(texture2D(g1,vu).rgb*.42+texture2D(g2,vu).rgb*.50)*no;c*=ex;
 c*=1.-chu*smoothstep(.62,.86,vu.y)*.52;                         // làm dịu nền sau chữ
 c*=1.-ket*.50*smoothstep(.52,.68,vu.y);vec2 q=vu-.5;c*=1.-vig*smoothstep(.30,.78,length(q*vec2(.92,1.)));
 c+=vec3(1.,.80,.48)*loe*(.25+.75*exp(-dot(q,q)*5.));
 float L=max(c.r,max(c.g,c.b));c*=(L<.70?1.:(.70+.30*(1.-exp(-(L-.70)/.34)))/L);c=mix(c,vec3(1.,.955,.83)*max(c.r,max(c.g,c.b)),smoothstep(.95,2.3,L)*.80);c=pow(max(c,0.),vec3(.97,1.,1.03));
 float sm=n4(vu*vec2(5.,9.)).b;c*=.97+.06*sm;                      // vân sơn mài
 c+=(h(vu*vec2(1080.,1920.)+floor(t*24.)*7.13)-.5)*.034;gl_FragColor=vec4(c*toi,1.);}`);
// bụi vàng lơ lửng
const NB=170,gB2=new THREE.BufferGeometry();gB2.setAttribute("position",new THREE.BufferAttribute(new Float32Array(NB*3),3));gB2.setAttribute("sd",new THREE.BufferAttribute(new Float32Array(NB*4).map(rnd),4));
const buiS=new THREE.Scene(),bui=new THREE.Points(gB2,new THREE.ShaderMaterial({uniforms:{...G,m:{value:1}},transparent:true,depthTest:false,blending:THREE.AdditiveBlending,
vertexShader:`attribute vec4 sd;uniform float t;varying float a;void main(){float y=fract(sd.y+t*(.012+sd.z*.028)),x=fract(sd.x+t*(.010+.02*sd.w)+sin(t*.6+sd.w*40.)*.012);gl_Position=vec4(x*2.2-1.1,y*2.2-1.1,0.,1.);float l=pow(max(sin(t*(1.2+sd.z*2.)+sd.x*50.),0.),4.);gl_PointSize=2.5+sd.w*sd.w*8.;a=(.16+.84*l)*smoothstep(0.,.15,y)*smoothstep(1.,.8,y);}`,
fragmentShader:`varying float a;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(vec3(1.,.72,.32)*exp(-d*d*4.)*a*.75,1.);}`}));bui.frustumCulled=false;buiS.add(bui);

const CANH=t=>t<T1[0]?[veBien]:t<T1[1]?[veBien,veVua,T1]:t<T2[0]?[veVua]:t<T2[1]?[veVua,veBien,T2]:t<T3[0]?[veBien]:t<T3[1]?[veBien,veVach,T3]:t<T4[0]?[veVach]:t<T4[1]?[veVach,veBien,T4]:[veBien];
let cuoi=0,xong=false;
function ve(t){cuoi=t;if(!xong)return;t=cl(t,0,45.5);G.t.value=t;const[a,b,T]=CANH(t);
 a(t,rA);let nguon=rA;if(b){b(t,rB);trU.k.value=(t-T[0])/(T[1]-T[0]);R.setRenderTarget(rT);R.render(tron,fsCam);nguon=rT}
 veHat(t,nguon);R.setRenderTarget(nguon);R.render(buiS,fsCam);
 for(const[u,s,sc,o]of[[gA,nguon,q1,rg1],[gB,rg1,q2,rg2],[gC,rg2,q3,rg3],[gD,rg3,q4,rg4]]){u.s.value=s.texture;R.setRenderTarget(o);R.render(sc,fsCam)}
 let l=0;for(const[d,g]of[[.15,.30],[14.95,.16],[17.4,.12],[25.0,.10],[BOI,.62]])if(t>=d)l+=g*Math.exp(-(t-d)*4.2);
 huU.a.value=nguon.texture;huU.loe.value=l;huU.ex.value=1+.38*ss(1.8,3.2,t)*(1-ss(9.2,9.9,t))+.22*ss(16.6,17.3,t)*(1-ss(24.0,24.9,t));huU.no.value=1-.72*ss(38.6,40,t);huU.ket.value=ss(39.3,40.2,t);huU.toi.value=ss(0,.35,t)*(1-ss(44.6,45.4,t));huU.chu.value=ss(2.2,2.6,t)*(1-ss(23.2,24.2,t))+ss(31.9,32.3,t)*(1-ss(38.7,39.3,t))+ss(39.6,40.4,t)*.85;
 huU.vig.value=mix(.72,.42,G.D.value)+(t>9.6&&t<16.5?(1-ss(13,15,t))*.42:0);
 R.setRenderTarget(null);R.render(hau,fsCam)}
window.addEventListener("hf-seek",e=>ve(e.detail.time));window.veKhung=ve;
const tai=(u,mm)=>new THREE.TextureLoader().loadAsync(u).then(x=>{x.colorSpace=THREE.NoColorSpace;x.generateMipmaps=!!mm;x.minFilter=mm?THREE.LinearMipmapLinearFilter:THREE.LinearFilter;x.premultiplyAlpha=false;if(mm)x.anisotropy=4;return x});
const anh=u=>new Promise((o,k)=>{const i=new Image;i.onload=()=>o(i);i.onerror=k;i.src=u});
window.__hf=window.__hf||{};window.__hf.buildReady=window.__hf.buildReady||{};
window.__hf.buildReady.scene=(async()=>{
 const ten=[...Array(6).keys()].map(i=>"dao"+i).concat([0,1,2,3].map(i=>"thuyen"+i));
 const[ds,vj,vs,cj,cs,tr,ki,bu]=await Promise.all([Promise.all(ten.map(n=>tai(`assets/${n}.png`,1))),tai("assets/vua.jpg",1),tai("assets/vua_sau.png"),tai("assets/vach.jpg",1),tai("assets/vach_sau.png"),tai("assets/troi.jpg",1),anh("assets/kiem.png"),anh("assets/but.png"),document.fonts.load("700 140px KhacDa",CH)]);
 ten.forEach((n,i)=>texs[n]=ds[i]);bb.forEach(m=>m.material.uniforms.map.value=texs[m.userData.name]);
 const dinh=im=>{const c=document.createElement("canvas");c.width=im.width;c.height=im.height;const x=c.getContext("2d",{willReadFrequently:true});x.drawImage(im,0,0);const d=x.getImageData(0,0,c.width,c.height).data;for(let y=0;y<c.height;y++){let a=0,n=0;for(let i=0;i<c.width;i++)if(d[(y*c.width+i)*4+3]>150){a+=i;n++}if(n>c.width*.05)return[a/n/c.width-.5,1-y/c.height]}};
 [nui,...hieu].forEach((m,i)=>{const d=m.userData,im=texs[d.name].image,[u,v]=dinh(im);for(const q of[lh[i].kh,lh[i].fl])q.position.set(d.x+u*d.h*im.width/im.height*d.flip,d.h*v-1.6,d.z+.6)});
 vuaU.hinh.value=vj;vuaU.sau.value=vs;vachU.hinh.value=cj;vachU.sau.value=cs;skyU.tex.value=tr;
 const mk=(cb)=>{const c=document.createElement("canvas");c.width=IW;c.height=IH;const x=c.getContext("2d");x.fillStyle="#000";x.fillRect(0,0,IW,IH);cb(x);const q=new THREE.CanvasTexture(c);q.colorSpace=THREE.NoColorSpace;q.generateMipmaps=false;return q};
 const chu=mk(x=>{x.fillStyle="#fff";x.strokeStyle="#fff";x.lineWidth=3.5;x.textAlign="center";x.textBaseline="middle";x.font=`700 ${.0665*IH}px KhacDa`;x.filter="blur(1.6px)";[...CH].forEach((c,i)=>{const[u,v]=CT(i);x.fillText(c,u*IW,v*IH);x.strokeText(c,u*IW,v*IH)})});chu.minFilter=chu.magFilter=THREE.LinearFilter;vachU.chu.value=chu;
 const o=mk(x=>{for(let i=0;i<14;i++){const[u,v]=CT(i),h=.0725*IH,y0=(v-.03625)*IH,xw=.22*IW;for(let y=0;y<h;y++){x.fillStyle=`rgb(${(i+1)*16},${Math.round(y/h*255)},0)`;x.fillRect(Math.round(u*IW-xw/2),Math.round(y0)+y,xw,1.0)}}});o.minFilter=o.magFilter=THREE.NearestFilter;vachU.o.value=o;
 taoHat(ki,bu);xong=true;ve(cuoi)})();

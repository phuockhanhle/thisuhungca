// CẢNH "dia-hinh": thế giới có mặt đất thật, ghép từ các khối rời: đất, trời, nước, mây, cỏ, vật dựng, lửa, khói. Không gắn với một nơi nào.
// Ý tưởng lấy từ các repo ghi ở references/nguon-repo.md, viết lại để khung hình chỉ phụ thuộc vào t.
import * as THREE from "./three.module.js";
import {luaKhoi} from "./hieu-ung.js";
const V3=THREE.Vector3;

// ---------- số ngẫu nhiên và nhiễu có hạt giống riêng, không đụng tới dãy số của cảnh khác
export const gieo=s=>{let a=(s*2654435761>>>0)||1;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
function nhieu2(seed){const r=gieo(seed),P=new Uint8Array(512),q=[...Array(256).keys()];for(let i=255;i>0;i--){const j=r()*(i+1)|0;[q[i],q[j]]=[q[j],q[i]]}for(let i=0;i<512;i++)P[i]=q[i&255];
 const gx=[],gy=[];for(let i=0;i<16;i++){gx.push(Math.cos(i*Math.PI/8));gy.push(Math.sin(i*Math.PI/8))}
 return(x,y)=>{const X=Math.floor(x),Y=Math.floor(y),u=x-X,v=y-Y,a=X&255,b=Y&255,f=t=>t*t*t*(t*(t*6-15)+10),g=(i,j,dx,dy)=>{const h=P[P[a+i]+b+j]&15;return gx[h]*dx+gy[h]*dy},U=f(u),n0=g(0,0,u,v),n1=g(1,0,u-1,v),n2=g(0,1,u,v-1),n3=g(1,1,u-1,v-1),V=f(v);
  return 1.5*((n0+(n1-n0)*U)*(1-V)+(n2+(n3-n2)*U)*V)}}
const fbm=(n,x,y,o=5,g=.5)=>{let s=0,a=1,m=0;for(let i=0;i<o;i++){s+=a*n(x,y);m+=a;a*=g;const t=x*1.6-y*1.2;y=x*1.2+y*1.6+7.3;x=t+3.1}return s/m};
const song=(n,x,y,o=6)=>{let s=0,a=1,m=0,p=1;for(let i=0;i<o;i++){let v=1-Math.abs(n(x,y));v*=v*p;s+=a*v;m+=a;p=Math.min(1,v*1.6);a*=.5;const t=x*1.6-y*1.2;y=x*1.2+y*1.6+1.7;x=t+9.2}return s/m};      // sống núi
const sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};

// ---------- mặt đất: lưới độ cao đều SxS trên vùng RxR, tâm vùng ở (0, z0)
const S=384,VUNG=2000;
function matDat(d,may,anhCao){
 const n=nhieu2(d.hat||3),n2=nhieu2((d.hat||3)+17),cao=d.cao??({nui:230,doi:46,ruong:150,cat:20,"dong-bang":5,"thung-lung":150}[d.dang]||60),co=d.co??({nui:420,doi:260,ruong:300,cat:250,"dong-bang":160,"thung-lung":380}[d.dang]||300),loi=d.loi_di??(d.dang==="nui"?90:d.dang==="thung-lung"?70:d.dang==="ruong"||d.dang==="cat"?0:26);
 const z0=may[0][3]-VUNG*.40,H=new Float32Array(S*S),duong=z=>(d.uon??30)*Math.sin(z*.006+1.3);                          // lối đi uốn lượn cho máy quay (hoặc dòng sông)
 for(let j=0;j<S;j++)for(let i=0;i<S;i++){const x=(i/(S-1)-.5)*VUNG,z=z0+(j/(S-1)-.5)*VUNG,u=x/co,v=z/co;let h;const xa=Math.abs(x-duong(z));
  if(anhCao)h=anhCao[(j/(S-1)*(anhCao.h-1)|0)*anhCao.w+(i/(S-1)*(anhCao.w-1)|0)]*cao;
  else if(d.dang==="nui"){const w=fbm(n2,u*.8,v*.8,3)*.55;const g=song(n,u+w,v-w);h=(Math.pow(g,1.55)*1.55-.16)*cao*(1.05+.6*fbm(n2,u*.45+4,v*.45,2))}
  else if(d.dang==="ruong"){let k=(fbm(n,u,v,3)*.62+.5)*cao;h=k}                                              // bậc thang: mặt phẳng rộng, bờ dốc
  else if(d.dang==="cat"){const w=fbm(n2,u*.7,v*.7,3);const q=(v*.62+u*.30+w*1.25)%1,f=q<0?q+1:q,e=f<.72?sm(0,1,f/.72)*.5+f/.72*.5:1-sm(0,1,(f-.72)/.28);h=e*cao*(.55+.6*fbm(n2,u*.6+9,v*.6,3)*1.2+.25)+fbm(n,u*.5,v*.5,3)*cao*.8}
  else if(d.dang==="dong-bang")h=fbm(n,u,v,4)*cao;
  else if(d.dang==="thung-lung"){const t=sm(loi,loi+co*.75,xa);h=t*cao*(.55+.75*song(n,u*1.1,v*1.1,5))+fbm(n2,u*2,v*2,3)*6*t-(1-t)*6}
  else h=fbm(n,u,v,5)*cao;
  if(d.dang!=="thung-lung"&&!anhCao&&loi){const k=sm(loi*.5,loi*2.6,xa),day=d.dang==="nui"?Math.min(h,0)*.2+fbm(n2,u*3,v*3,3)*5:h*.35;h=day+(h-day)*k}
  H[j*S+i]=h}
 // nước mưa xói mòn: thả giọt nước chạy xuống dốc, bào chỗ dốc, bồi chỗ thoải. Nhờ vậy sườn núi có khe rãnh, không tròn như cục bột
 const giot=d.xoi??({nui:90000,"thung-lung":60000,doi:12000}[d.dang]||0),r=gieo((d.hat||3)+5);
 for(let g=0;g<giot;g++){let x=1+r()*(S-3),y=1+r()*(S-3),dx=0,dy=0,v=1,w=1,s=0;
  for(let k=0;k<36;k++){const i=x|0,j=y|0,u=x-i,q=y-j,a=j*S+i,h00=H[a],h10=H[a+1],h01=H[a+S],h11=H[a+S+1],gx=(h10-h00)*(1-q)+(h11-h01)*q,gy=(h01-h00)*(1-u)+(h11-h10)*u,h=h00*(1-u)*(1-q)+h10*u*(1-q)+h01*(1-u)*q+h11*u*q;
   dx=dx*.12-gx*.88;dy=dy*.12-gy*.88;const l=Math.hypot(dx,dy);if(l<1e-6)break;dx/=l;dy/=l;x+=dx;y+=dy;if(x<1||y<1||x>=S-2||y>=S-2)break;
   const i2=x|0,j2=y|0,u2=x-i2,q2=y-j2,b=j2*S+i2,hn=H[b]*(1-u2)*(1-q2)+H[b+1]*u2*(1-q2)+H[b+S]*(1-u2)*q2+H[b+S+1]*u2*q2,dh=hn-h,suc=Math.max(-dh*.22,.004)*v*w*3.2;let e;
   if(s>suc||dh>0){e=dh>0?Math.min(dh,s):(s-suc)*.28;s-=e}else{e=-Math.min((suc-s)*.32,-dh);s-=e}
   H[a]+=e*(1-u)*(1-q);H[a+1]+=e*u*(1-q);H[a+S]+=e*(1-u)*q;H[a+S+1]+=e*u*q;v=Math.sqrt(Math.max(.05,v*v-dh*.12));w*=.965}}
 const bac=d.dang==="ruong"?(d.bac??4.2):0,chia=h=>{if(!bac)return h;const q=h/bac,f=Math.floor(q);return(f+sm(.80,.99,q-f))*bac};
 const tron=(x,z)=>{let a=(x/VUNG+.5)*(S-1),b=((z-z0)/VUNG+.5)*(S-1);a=Math.min(S-1.001,Math.max(0,a));b=Math.min(S-1.001,Math.max(0,b));const i=a|0,j=b|0,u=a-i,v=b-j,k=j*S+i;return(H[k]*(1-u)+H[k+1]*u)*(1-v)+(H[k+S]*(1-u)+H[k+S+1]*u)*v};
 return{H:bac?H.map(chia):H,z0,lay:(x,z)=>chia(tron(x,z)),tron,cao,duong}}

// ---------- giờ trong ngày: [chân trời, đỉnh trời, nắng, sương, độ sáng chung]
const GIO={"binh-minh":["#E9B98C","#8C97A6","#FFB46B","#D9B79A",.92],trua:["#E7DDC6","#8FA6B4","#FFF1D0","#DDD3BC",1],"hoang-hon":["#D98A4E","#5B5566","#FF9A45","#B98562",.80],dem:["#2A3440","#0A0F18","#A9BEDC","#1C2530",.42]};

const PHU=`uniform vec3 cS,cN,cD,nang;uniform float sg,dem,fogK,thap,mucS;uniform vec4 lua[6];uniform vec3 cLua;
vec3 den(vec3 w,vec3 b){vec3 s=vec3(0.);for(int i=0;i<6;i++){float d=length(w-lua[i].xyz);float r=max(lua[i].w,.001);s+=cLua*step(.002,lua[i].w)*(.82+.18*sin(t*11.+float(i)*2.1)*sin(t*7.3+float(i)))*exp(-d*d/(r*r*9.));}return b*s*2.4+s*.10;}
vec3 suongMu(vec3 c,vec3 w,float ds){float f=1.-exp(-pow(ds*fogK,1.35));float m=n4(vec2(w.x*.0022+t*.004,w.z*.0022)).r;float g=thap*smoothstep(mucS+26.+m*34.,mucS-6.,w.y)*smoothstep(10.,220.,ds);
 vec3 v=normalize(w-cameraPosition);vec3 k=mix(cS,cS*.6+cD*.55,pow(max(dot(v,nang),0.),6.)*.55);return mix(c,k,clamp(max(f,g),0.,1.));}`;

export function canhDiaHinh(c,B){
 const{R,G,U,SN,M,mau,track,cl,mix,tai,rung,W,H:CH,RAD}=B,d={dang:"doi",...c.dat},T=c.troi||{},P=GIO[c.gio||"trua"];if(!P)throw Error("gio: "+Object.keys(GIO));
 const chan=T.mau?.[0]||P[0],dinh=T.mau?.[1]||P[1],hd=(T.trang||T.mat_troi||[c.gio==="trua"?35:14,c.gio==="trua"?42:c.gio==="dem"?38:9]),az=hd[0]*RAD,el=hd[1]*RAD,nang=new V3(Math.sin(az)*Math.cos(el),Math.sin(el),-Math.cos(az)*Math.cos(el));
 const S3=new THREE.Scene(),cam=new THREE.PerspectiveCamera(c.goc||56,W/CH,.4,7000);cam.rotation.order="YXZ";let D=null,rand=gieo((d.hat||3)+101);const vat=[],nhom=[];
 const u0={...G,...U({cS:mau(c.mau_suong||P[3]),cN:mau(chan),cD:mau(T.mau_nang||P[2]),nang,sg:c.sang??P[4],dem:c.gio==="dem"?1:0,fogK:c.suong??.0016,thap:c.suong_thap??.5,mucS:0,cLua:mau(c.mau_lua||"#FF8A3A"),lua:Array.from({length:6},()=>new THREE.Vector4(0,-999,0,0))})};
 const lop=(g,u,vs,fs,o={})=>{const m=new THREE.Mesh(g,new THREE.ShaderMaterial({uniforms:{...u0,...u},vertexShader:SN+vs,fragmentShader:SN+PHU+fs,...o}));m.frustumCulled=false;S3.add(m);return m};
 // có bang_mau: tô lại cả cảnh theo thang mực -> giấy của kênh, chỉ giữ màu nhấn (cờ, lửa). Không có thì giữ màu đặt sẵn của `gio`
 const TO=M.thang&&c.mau_rieng!==true?(()=>{const n=M.thang.length,r=new THREE.WebGLRenderTarget(W,CH,{type:THREE.HalfFloatType,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter}),S=new THREE.Scene();
  S.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({uniforms:{...G,a:{value:r.texture},th:{value:M.thang.map(mau)},nh:{value:mau(M.nhan||"#9F5B41")}},depthTest:false,depthWrite:false,vertexShader:`varying vec2 vu;void main(){vu=uv;gl_Position=vec4(position.xy,0.,1.);}`,
   fragmentShader:SN+`varying vec2 vu;uniform sampler2D a;uniform vec3 th[${n}],nh;const vec3 Y=vec3(.299,.587,.114);void main(){vec3 c=texture2D(a,vu).rgb;float l=dot(c,Y);l+=(n4(vu*vec2(3.1,5.3)).g-.5)*.05*smoothstep(.03,.2,l);
 vec3 o=th[0]*l/max(dot(th[0],Y),.001);for(int i=0;i<${n-1};i++){float p=dot(th[i],Y),q=dot(th[i+1],Y);if(l>=p)o=mix(th[i],th[i+1],clamp((l-p)/max(q-p,.001),0.,1.));}
 float do_=smoothstep(.08,.20,(c.r-c.g)-(c.g-c.b));o=mix(o,mix(nh*l/max(dot(nh,Y),.001),c,.35),do_);gl_FragColor=vec4(o,1.);}`})));S.children[0].frustumCulled=false;return{r,S,cam:new THREE.OrthographicCamera(-1,1,1,-1,0,1)}})():null;
 // trời: chuyển màu, mây vẽ, mặt trời hoặc trăng, sao
 const tr=T.trang||(c.gio==="dem"&&T.trang!==0?[hd[0],hd[1],.05]:null),troi=lop(new THREE.SphereGeometry(5000,48,32),U({cT:mau(dinh),cC:mau(chan),may:T.may??.5,sao:T.sao??(c.gio==="dem"?1:0),co:tr?tr[2]||.05:(T.mat_troi?.[2]??.032),trang:tr?1:0,hien:T.mat_troi||tr||c.gio!=="trua"?1:0,cM:mau(T.mau_may||(c.gio==="dem"?"#3A4654":"#F4E6CC"))}),
  `varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  `varying vec3 d;uniform vec3 cT,cC,cM;uniform float may,sao,co,trang,hien;float hs(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){vec3 r=normalize(d);float el=asin(clamp(r.y,-1.,1.)),az=atan(r.x,-r.z);vec3 c=mix(cC,cT,smoothstep(-.02,.95,sqrt(max(el,0.))));
 float g=dot(r,nang),k=acos(clamp(g,-1.,1.));
 if(sao>.01){vec2 q=vec2(az,el)*46.;vec2 i=floor(q),f=fract(q)-.5;float h=hs(i);vec2 o=(vec2(hs(i+7.1),hs(i+3.7))-.5)*.7;float s=pow(hs(i+19.),6.);float m=smoothstep(.055+.05*s,.0,length(f-o))*step(.55,h)*(.25+1.2*s)*(.75+.25*sin(t*(1.5+h*3.)+h*40.));
  float n=n4(vec2(az*.5+el*.45,el*.9-az*.35)).r;float band=exp(-pow((el-.75-az*.45)/.26,2.))*smoothstep(.35,.75,n);c+=(m*vec3(.95,.97,1.)+band*vec3(.16,.17,.20))*sao*smoothstep(.02,.25,el);}
 c+=cD*(exp(-k*5.)*.40+exp(-k*k*22.)*.22)*(trang>.5?.35:1.)*hien;
 float x=smoothstep(co,co*.965,k);vec2 mp=vec2(az-atan(nang.x,-nang.z),el-asin(nang.y))/co;float lo=n4(mp*.16+.3).g;c=mix(c,trang>.5?mix(vec3(.96,.94,.86),vec3(.66,.66,.64),smoothstep(.46,.60,lo)):cD*1.06,x*hien);
 vec2 p=vec2(az*.55+t*.0022,el*1.9-az*.06);float a=n4(p).r*.55+n4(p*2.7+vec2(t*.001,.3)).g*.30+n4(p*7.1).b*.15;float m=smoothstep(.62-.24*may,.80-.16*may,a)*may*smoothstep(.0,.10,el);float vien=smoothstep(.0,.35,m)*smoothstep(.75,.3,m);
 c=mix(c,mix(cM,cM*.6+cD*.5,exp(-k*2.6)*hien),m*.86);c-=vien*.07*(1.-dem);c=mix(cS,c,smoothstep(-.02,.13,el));gl_FragColor=vec4(c,1.);}`,{side:THREE.BackSide,depthWrite:false,depthTest:false});troi.renderOrder=-10;

 async function dung(){let ac=null;if(d.anh){const x=(await tai(d.anh)).image,v=document.createElement("canvas");v.width=x.width;v.height=x.height;const k=v.getContext("2d",{willReadFrequently:true});k.drawImage(x,0,0);const q=k.getImageData(0,0,x.width,x.height).data;ac=new Float32Array(x.width*x.height);for(let i=0;i<ac.length;i++)ac[i]=q[i*4]/255;ac.w=x.width;ac.h=x.height}
  D=matDat(d,c.may,ac);const h=D.lay,nuoc=c.nuoc===undefined||c.nuoc===false?null:(c.nuoc===true?(d.dang==="thung-lung"?-2.5:0):c.nuoc);u0.mucS.value=nuoc??c.muc_suong??0;
  // lưới đất: dày ở gần máy quay, thưa ra xa
  const nx=300,nz=420,g=new THREE.BufferGeometry(),p=new Float32Array((nx+1)*(nz+1)*3),nm=new Float32Array((nx+1)*(nz+1)*3),ht=new Float32Array((nx+1)*(nz+1)),ix=[],zd=c.may[0][3]+40,zc=Math.min(...c.may.map(q=>q[3])),gan=zd-zc;
  const zi=v=>v<.45?zd-(gan+60)*v/.45:zd-gan-60-(VUNG*.86-gan-100)*Math.pow((v-.45)/.55,1.9),xi=u=>Math.sign(u)*Math.pow(Math.abs(u),2.1)*VUNG*.48,cx=c.may[0][1];
  for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++){const k=(j*(nx+1)+i)*3,x=cx+xi(i/nx*2-1),z=zi(j/nz),e=3.2,hh=D.tron,X=(hh(x-e,z)-hh(x+e,z))/(2*e),Z=(hh(x,z-e)-hh(x,z+e))/(2*e),l=Math.hypot(X,1,Z);p.set([x,h(x,z),z],k);nm.set([X/l,1/l,Z/l],k);ht[k/3]=hh(x,z);if(i<nx&&j<nz){const a=j*(nx+1)+i;ix.push(a,a+1,a+nx+1,a+1,a+nx+2,a+nx+1)}}
  g.setAttribute("position",new THREE.BufferAttribute(p,3));g.setAttribute("normal",new THREE.BufferAttribute(nm,3));g.setAttribute("ht",new THREE.BufferAttribute(ht,1));g.setIndex(ix);
  const md=d.mau||({nui:["#8E8468","#5C5346","#E6DCC6"],doi:["#8A8456","#6E6748","#B5A878"],ruong:["#9AA06A","#5E5A3C","#C9BE86"],cat:["#E6BE86","#C08E58","#F3D9A8"],"dong-bang":["#8F8A5C","#6B6446","#A89E70"],"thung-lung":["#7F8560","#575243","#CFC6AE"]}[d.dang]||["#8A8468","#5C5648","#D8CDB4"]);
  lop(g,U({bac:d.dang==="ruong"?(d.bac??4.2):0,m0:mau(md[0]),m1:mau(md[1]),m2:mau(md[2]),cMuc:mau(M.muc),net:c.net??.6,cao:D.cao,tuyet:d.tuyet??0,cat:d.dang==="cat"?1:0}),
   `attribute float ht;varying float h0;varying vec3 w,n;void main(){h0=ht;w=position;n=normal;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,
   `varying float h0;varying vec3 w,n;uniform vec3 m0,m1,m2,cMuc;uniform float net,cao,tuyet,cat,bac;
void main(){vec3 N=normalize(n);float ds=length(cameraPosition-w),doc=1.-N.y,h=clamp(w.y/cao,0.,1.);float a=n4(w.xz*.0047).r,b=n4(w.xz*.021).g,e=n4(w.xz*.083).b;
 vec3 c=mix(m0,m2,smoothstep(.45,.95,h+.35*(a-.5)));c=mix(c,m1,smoothstep(.10,.42,doc+.16*(b-.5)));c*=.86+.30*b*(.6+.8*e);
 c=mix(c,vec3(.93,.92,.90),min(tuyet*1.15,1.)*smoothstep(mix(.42,-.30,tuyet),mix(.62,.02,tuyet),h+.4*(a-.5))*smoothstep(.62,.32,doc+.2*(e-.5)-.12*tuyet));
 float l=clamp(dot(N,nang),0.,1.);c*=(.50+.72*l)*mix(1.,.95+.1*N.x,.5);
 if(bac>0.){float q=h0/bac,f=fract(q),aa=fwidth(q)+1e-4;float bo=smoothstep(.80,.80+aa,f);float o=fract(sin(floor(q)*37.7+floor(n4(w.xz*.0011).g*9.)*11.3)*911.);     // mỗi thửa một màu: lúa xanh, lúa chín, nước soi trời
  vec3 thua=o<.30?mix(cN,vec3(.74,.80,.80),.62):o<.72?mix(m0,m2,.75):m0*1.05;thua*=.90+.22*n4(vec2(w.x*.16,w.z*.16)).g;c=mix(thua*(.72+.34*l),mix(m1,m0,.45)*(.62+.55*l)*(.85+.3*n4(vec2(w.x*.09+w.z*.07,w.y*.4)).b),bo);c=mix(c,cMuc,.70*smoothstep(aa*1.3,0.,abs(f-.80))*smoothstep(.9,.2,aa));c=mix(c,m2,.35*smoothstep(.93,1.,f));}
 if(cat>.5){float g=n4(vec2(w.x*.020+w.y*.03,w.z*.16+w.x*.05)).g;c*=.90+.22*g;c=mix(c*vec3(.82,.74,.76),c*1.18,smoothstep(.05,.45,dot(N,nang)+.10));}      // đồi cát: gợn gió, sườn khuất ngả tím
 // nét mực: chải theo hướng dốc, đậm ở sườn khuất nắng và chỗ mép núi; gần thì thưa, xa thì gộp thành mảng
 vec2 D=normalize(N.xz+1e-4);float q=dot(w.xz,vec2(-D.y,D.x));float s1=n4(vec2(q*.030,w.y*.0042+a*.2)).r,s2=n4(vec2(q*.105,w.y*.012)).b;float co=smoothstep(.40,.62,s1*.62+s2*.38+(1.-l)*.13);
 vec3 V=normalize(cameraPosition-w);float mep=smoothstep(.30,.02,abs(dot(N,V)))*smoothstep(20.,160.,ds);float k=(bac>0.?.25:cat>.5?.15:1.)*net*clamp(co*smoothstep(.07,.40,doc)*.78+mep*.55,0.,.92);c=mix(c,cMuc,k);
 c*=sg;c+=den(w,c/max(sg,.2));gl_FragColor=vec4(suongMu(c,w,ds),1.);}`);
  // nước phẳng: soi màu trời, lấp lánh dưới nắng
  if(nuoc!==null)lop(new THREE.PlaneGeometry(9000,9000).rotateX(-Math.PI/2).translate(0,nuoc,0),U({cT:mau(dinh),cW:mau(c.mau_nuoc||(c.gio==="dem"?"#141C26":"#7E8A86")),trang:tr?1:0}),`varying vec3 w;void main(){w=position;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,
   `varying vec3 w;uniform vec3 cT,cW;uniform float trang;void main(){vec3 v=cameraPosition-w;float ds=length(v);v/=ds;vec2 p=w.xz;float g=exp(-ds*.006);vec2 a=n4(p*.012+vec2(t*.006,t*.009)).rg-.5,b=n4(p*.055+vec2(-t*.016,t*.02)).ba-.5;vec3 N=normalize(vec3((a.x*.10+b.x*.16*g),1.,(a.y*.10+b.y*.16*g)));
 float f=.12+.88*pow(1.-max(dot(N,v),0.),3.);vec3 r=reflect(-v,N);float e=max(r.y,0.);vec3 s=mix(cN,cT,smoothstep(0.,.9,sqrt(e)));float k=max(dot(r,nang),0.);vec3 c=mix(cW,s,f);c+=cD*(pow(k,420.)*1.6+pow(k,60.)*.35)*(trang>.5?.8:1.);
 c*=mix(1.,sg,.35)*(1.-.16*smoothstep(.5,.66,n4(vec2(p.x*.012,p.y*.09)).g)*g);c+=den(w,vec3(.4));gl_FragColor=vec4(suongMu(c,w,ds),1.);}`);
  // biển mây: mặt mây có khối thật, cuộn lên từng búi, soi nắng ở phía hướng mặt trời
  if(c.bien_may!==undefined){const g=new THREE.PlaneGeometry(1,1,280,340),q=g.attributes.position,z1=c.may[0][3]+120;for(let i=0;i<q.count;i++){const u=q.getX(i)*2,v=q.getY(i)+.5;q.setXYZ(i,Math.sign(u)*Math.pow(Math.abs(u),1.7)*2600,0,z1-Math.pow(v,1.8)*4200)}
   const F=`float bui(vec2 p,float chi){vec2 w=vec2(t*.0011,t*.0007);p=p*.00072+w;vec2 k=(n4(p*1.3).rg-.5)*.10;float a=n4(p*.9+k).r,b=n4(p*2.3+k*1.5+w).g;b=smoothstep(.15,.85,b);float h=a*.66+b*.46;if(chi>.5){float c=abs(n4(p*4.7+k*3.).b*2.-1.),d=abs(n4(p*10.1+k*4.).a*2.-1.);h+=(c*.105+d*.045)*(.35+b);}return h;}`;
   const m=lop(g,{...U({muc:c.bien_may,A:c.day_may??70,cB:mau(c.mau_bien_may||(c.gio==="dem"?"#8E9CB0":"#FFF8EA")),cT:mau(dinh),vz:D.z0}),ht:{value:luoiCao()}},
    `varying vec3 w;varying float b;uniform float muc,A;${F}void main(){vec3 p=position;b=bui(p.xz,0.);p.y=muc+(b-.55)*A*1.25;w=p;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
    `varying vec3 w;varying float b;uniform float muc,A,vz;uniform vec3 cB,cT;uniform sampler2D ht;${F}
void main(){float ds=length(cameraPosition-w),e=5.+ds*.006;float x=(bui(w.xz-vec2(e,0.),1.)-bui(w.xz+vec2(e,0.),1.))*A/(2.*e),z=(bui(w.xz-vec2(0.,e),1.)-bui(w.xz+vec2(0.,e),1.))*A/(2.*e);vec3 N=normalize(vec3(x*1.5,1.,z*1.5));
 float l=clamp(dot(N,normalize(nang+vec3(0.,.35,0.)))*.70+.30,0.,1.);float k=smoothstep(.36,.78,b);vec3 toi=mix(cS,cT,.62)*.78;vec3 c=mix(toi,cB,clamp(l*.80+k*.45-.18,0.,1.));c=mix(c,cB*.7+cD*.45,pow(l,3.)*k*.35*(1.-dem));c*=mix(sg,1.,.4*(1.-dem));
 vec3 V=normalize(cameraPosition-w);float vien=smoothstep(.0,.30,abs(dot(N,V))),H=texture2D(ht,(vec2(w.x/2000.+.5,(w.z-vz)/2000.+.5)*383.+.5)/384.).r;float a=mix(.93,1.,vien)*smoothstep(-2.,14.,w.y-H+n4(w.xz*.02).r*8.)*smoothstep(6.,90.,ds);
 float f=1.-exp(-pow(ds*fogK*.7,1.35));gl_FragColor=vec4(mix(c,cS,f),a);}`,{transparent:true,depthWrite:false});m.renderOrder=1500}
  // cỏ, lau, lúa: lá mọc quanh máy quay, đi tới đâu có cỏ tới đó
  if(c.co)coCay(c.co,h);
  // vật dựng: ảnh PNG đứng trên mặt đất
  const gv=new THREE.PlaneGeometry(1,1).translate(0,.5,0),them=async(ten,x,z,cao,o={})=>{const map=await tai(ten+".png"),m=lop(gv,{map:{value:map},...U({sa:o.sang??1,gio:o.gio??0,ph:x*.37+z*.11})},`varying vec2 q;varying vec3 w;uniform float gio,ph;void main(){q=uv;vec4 p=modelMatrix*vec4(position,1.);float k=position.y*position.y*gio;p.x+=k*(sin(t*1.3+ph)*.5+sin(t*2.9+ph*2.)*.22+.35);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
    `varying vec2 q;varying vec3 w;uniform sampler2D map;uniform float sa;void main(){vec4 a=texture2D(map,q,-.6);if(a.a<.30)discard;vec3 c=a.rgb*sa*sg*(.92+.16*cN);c+=den(w,a.rgb+.12);float ds=length(cameraPosition-w);gl_FragColor=vec4(suongMu(c,w,ds),smoothstep(.30,.62,a.a));}`,{transparent:true,side:THREE.DoubleSide});
   m.userData={x,z,cao,lat:o.lat?-1:1,y:(o.y??0)+(nuoc!==null&&h(x,z)<nuoc?nuoc:h(x,z)),di:o.di||null};vat.push(m)};
  for(const q of c.vat||[])await them(q.tranh,q.x,q.z,q.cao,q);
  for(const r of c.rai||[]){let i=0;for(let k=0;k<r.so*30&&i<r.so;k++){const z=mix(r.z[0],r.z[1],(i+rand()*.9)/r.so),ben=rand()<.5?-1:1,x=(c.may[0][1]||0)+ben*((r.trong??14)+rand()*((r.rong??160)-(r.trong??14))),y=h(x,z);if(nuoc!==null&&y<nuoc+1)continue;if(r.doc&&Math.abs(h(x+4,z)-h(x-4,z))+Math.abs(h(x,z+4)-h(x,z-4))>r.doc*8)continue;await them(r.tranh[rand()*r.tranh.length|0],x,z,mix(r.cao[0],r.cao[1],rand()),{lat:rand()<.5,sang:mix(.8,1.05,rand()),gio:r.gio??0,y:-.02*r.cao[0]});i++}}
  // lửa và khói đặt trên mặt đất; lửa hắt sáng ra đất, cỏ, cây
  let nl=0;for(const q of c.lua||[]){const y=h(q.x,q.z)+(q.y||0);if(nl<6)u0.lua.value[nl++]=new THREE.Vector4(q.x,y+q.cao*.35,q.z,q.cao*(q.hat_sang??1));const m=luaKhoi("lua",q,B,q.x*.7+q.z);m.position.set(q.x,y-q.cao*.03,q.z);m.scale.set(q.rong||q.cao*.9,q.cao,1);S3.add(m);nhom.push(m)}
  for(const q of c.khoi||[]){const m=luaKhoi("khoi",q,B,q.x*.3+q.z);m.position.set(q.x,h(q.x,q.z)+(q.y||0),q.z);m.scale.set(q.rong||q.cao*.6,q.cao,1);S3.add(m);nhom.push(m)}}

 let hxx=null;const luoiCao=()=>{if(!hxx){hxx=new THREE.DataTexture(Uint16Array.from(D.H,THREE.DataUtils.toHalfFloat),S,S,THREE.RedFormat,THREE.HalfFloatType);hxx.magFilter=hxx.minFilter=THREE.LinearFilter;hxx.needsUpdate=true}return hxx};
 function coCay(q,h){const L={co:[1.1,.055,0],lau:[2.6,.024,1],lua:[1.25,.026,2]}[q.kieu||"co"],cao=q.cao??L[0],so=q.so??(L[2]===2?90000:L[2]===0?80000:52000),ct=mau((q.mau||{co:["#5E6238","#B9AE6C"],lau:["#6E6440","#CDBB86"],lua:["#7E7434","#E2BC5C"]}[q.kieu||"co"])[0]),cn=mau((q.mau||{co:["#5E6238","#B9AE6C"],lau:["#6E6440","#CDBB86"],lua:["#7E7434","#E2BC5C"]}[q.kieu||"co"])[1]);
  const doan=6,vp=[],vi=[];for(let i=0;i<=doan;i++){vp.push(-1,i/doan,0,1,i/doan,0);if(i<doan){const a=i*2;vi.push(a,a+1,a+2,a+1,a+3,a+2)}}
  const htx=luoiCao();
  for(const[ti,dai,rong,bx]of[[.5,q.xa?q.xa*.22:cao<1.8?30:46,cao<1.8?16:30,1],[.5,q.xa||230,150,2.6]]){const n=so*ti|0,g=new THREE.InstancedBufferGeometry(),a=new Float32Array(n*4),b=new Float32Array(n*4);for(let i=0;i<n;i++){a.set([(rand()-.5)*2*rong,rand()*dai,rand(),rand()],i*4);b.set([rand(),rand(),rand(),rand()],i*4)}
   g.setAttribute("position",new THREE.Float32BufferAttribute(vp,3));g.setIndex(vi);g.setAttribute("a",new THREE.InstancedBufferAttribute(a,4));g.setAttribute("b",new THREE.InstancedBufferAttribute(b,4));g.instanceCount=n;
   const m=lop(g,{ht:{value:htx},...U({cao,bx:L[1]*bx*(q.day||1),kieu:L[2],gio:q.gio??1,ct,cn,dai,rong,vz:D.z0,nY:c.nuoc?u0.mucS.value:-1e4,cc:mau(q.mau_bong||"#F2E4C4"),trong:q.trong??0,cp:new V3()})},
    `attribute vec4 a,b;uniform sampler2D ht;uniform float cao,bx,kieu,gio,dai,rong,vz,trong,nY;uniform vec3 cp;varying vec3 w;varying float y,s,v,k;
void main(){y=position.y;s=position.x;v=b.x;float z=cp.z+4.-mod(cp.z+4.-a.y*dai-floor(a.x)*13.,dai);float x=cp.x+mod(a.x-cp.x+rong,2.*rong)-rong;vec2 P=vec2(x,z);float H=texture2D(ht,(vec2(x/${VUNG}.+.5,(z-vz)/${VUNG}.+.5)*${S-1}.+.5)/${S}.).r;
 float dam=n4(P*.011).g*.6+n4(P*.05).r*.4;k=smoothstep(.30,.50,dam+b.y*.25);float h=cao*(.55+.75*b.z)*(.45+.55*k);float an=b.w*6.283;vec2 D=vec2(cos(an),sin(an));
 float wv=n4(P*.0075-vec2(t*.030,t*.012)).r;float g=smoothstep(.36,.70,wv);vec2 wd=normalize(vec2(1.,.35));float cong=y*y*(.10+.16*b.y);float day=y*y*gio*(.18+.62*g+.07*sin(t*(3.5+b.x*2.)+b.y*40.)*(1.+g));
 float nang=kieu>1.5?y*y*y*.45:kieu>.5?y*y*y*y*.34:0.;float wi=bx*(kieu>.5&&kieu<1.5?mix(.40,3.1,smoothstep(.60,.76,y))*pow(smoothstep(1.04,.74,y),.7):kieu>1.5?mix(.75,2.9,smoothstep(.58,.76,y))*pow(smoothstep(1.03,.80,y),.6):(1.-y*.92));
 vec3 p=vec3(x,H,z);p.xz+=D*(cong+nang)*h+wd*day*h;p.y+=h*(y-.42*(cong+nang+day)*(cong+nang+day)-.25*day*y);float ds=length(cameraPosition-p);vec3 R=normalize(cross(vec3(0.,1.,0.),cameraPosition-p));p+=R*s*max(wi*h*.5,ds*.00042*(1.-y*.5));
 if(abs(x-cp.x)<trong||H<nY+.1||h<cao*.2)p.y-=999.;w=p;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
    `varying vec3 w;varying float y,s,v,k;uniform vec3 ct,cn,cc;uniform float kieu;void main(){if(kieu>.5&&y>.60){float x=n4(vec2(s*.42+y*.55+v*7.,y*.62-abs(s)*.30+v*3.)).b*.62+n4(vec2(s*.95+y*.9+v*5.,y*1.3-abs(s)*.6)).a*.38;if(x<.26+.36*abs(s)+.22*smoothstep(.93,1.,y))discard;}vec3 c=mix(ct*.55,mix(ct,cn,.35+.5*v),smoothstep(0.,.75,y));float bong=kieu>.5?smoothstep(.64,.74,y):0.;c=mix(c,kieu>1.5?cn*(1.02+.2*v):cc*(.70+.25*v+.28*n4(vec2(s*.42+v*7.,y*.62)).g),bong*(kieu>1.5?.9:.85*step(.35,v)));
 vec3 V=normalize(w-cameraPosition);float xuyen=pow(max(dot(V,nang),0.),3.);c*=(.55+.55*y)*(.80+.35*nang.y);c+=cD*xuyen*y*(.26+.5*bong)*(1.-dem*.8);c*=sg;c+=den(w,c*1.4+.05);gl_FragColor=vec4(suongMu(c,w,length(cameraPosition-w)),1.);}`,{side:THREE.DoubleSide});nhom.push({co:m.material.uniforms.cp})}}

 return{cam,async tai(){await dung()},
  ve(t,rt){const u=t-c.tu,[x,y,z,ng=0,le=0]=track(c.may,u),s=rung(t)*.004;let day=0;if(c.bam_dat!==false){for(const[a,b]of[[0,0],[0,-12],[0,10],[-7,-5],[7,-5]])day+=D.lay(x+a,z+b)/5;if(u0.mucS.value>day)day=u0.mucS.value}          // cao tính từ mặt đất
   const Y=Math.max(day+y,D.lay(x,z)+1.1);cam.position.set(x+Math.sin(t*.7)*.18,Y+Math.sin(t*.9)*.10,z);
   if(c.nhin){cam.lookAt(c.nhin[0],D.lay(c.nhin[0],c.nhin[2])+c.nhin[1],c.nhin[2]);cam.rotation.x+=le*RAD+s;cam.rotation.y-=ng*RAD}else cam.rotation.set(le*RAD+s,-ng*RAD,Math.sin(t*.45)*.005);cam.updateMatrixWorld();
   troi.position.copy(cam.position);for(const q of nhom){if(q.co)q.co.value.copy(cam.position);else{q.rotation.y=Math.atan2(cam.position.x-q.position.x,cam.position.z-q.position.z);q.renderOrder=1000-Math.hypot(cam.position.x-q.position.x,cam.position.z-q.position.z)*.4}}
   for(const m of vat){const q=m.userData,i=m.material.uniforms.map.value.image,X=q.x+(q.di?q.di[0]*u:0),Z=q.z+(q.di?(q.di[1]||0)*u:0);m.position.set(X,q.di?D.lay(X,Z):q.y,Z);m.scale.set(q.cao*i.width/i.height*q.lat,q.cao,1);m.rotation.y=Math.atan2(cam.position.x-X,cam.position.z-Z);m.renderOrder=1000-Math.hypot(cam.position.x-X,cam.position.z-Z)*.4;m.visible=Z<cam.position.z+3}
   if(!TO){R.setRenderTarget(rt);R.clear();R.render(S3,cam)}else{R.setRenderTarget(TO.r);R.clear();R.render(S3,cam);R.setRenderTarget(rt);R.render(TO.S,TO.cam)}}}}

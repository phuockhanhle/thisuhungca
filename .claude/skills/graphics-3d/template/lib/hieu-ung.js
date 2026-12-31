// Hiệu ứng ghép được vào mọi cảnh: lửa, khói, thứ rơi và bay, sét. Mỗi hiệu ứng là hàm của t, không có trạng thái giữa hai khung.
import * as THREE from "./three.module.js";
const V2=THREE.Vector2,V3=THREE.Vector3;
export const gieo=s=>{let a=(s*2654435761>>>0)||1;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};

// Lửa: dải màu theo chiều cao, bị nhiễu đẩy lên theo căn bậc hai của độ cao (cách của Fuller và cộng sự 2007, qua mattatz/THREE.Fire). Khói: cột nhiễu cuộn lên, loe dần.
const TB=`float tb(vec2 p){return abs(n4(p).r-.5)*2.+abs(n4(p*2.03+.37).g-.5)+abs(n4(p*4.1+.71).b-.5)*.5;}`;
export function luaKhoi(loai,q,B,pha=0){const{G,U,SN,mau,M}=B,lua=loai==="lua",th=M.thang;
 // có bang_mau: lửa pha từ màu nhấn, khói lấy từ thang mực, để không cam rực hay xám xanh giữa tranh
 const nh=th?mau(M.nhan):null,cam=th?new B.V3(nh.x*1.06,nh.y*.82,nh.z*.6):null,do_=th?mau(M.giay).multiply(new B.V3(.98,.85,.69)):null,c0=q.mau?mau(q.mau):th?(lua?cam:mau(th[1])):mau(lua?"#FF6A1E":"#3A322C"),c1=q.mau_sang?mau(q.mau_sang):th?(lua?do_:mau(th[3])):mau(lua?"#FFE08A":"#A89A86");
 const m=new THREE.Mesh(new THREE.PlaneGeometry(1.6,1.25).translate(0,.60,0),new THREE.ShaderMaterial({uniforms:{...G,...U({pha:pha%17,c0,c1,dam:q.dam??(lua?1:.75),gio:q.gio??.25,tu:q.tu??-99,het:q.het??1e6,nh:q.nhanh??1})},transparent:true,depthWrite:false,premultipliedAlpha:true,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,side:THREE.DoubleSide,
  vertexShader:`varying vec2 q;void main(){q=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader:`varying vec2 q;uniform float pha,dam,gio,tu,het,nh;uniform vec3 c0,c1;${SN}${TB}
void main(){float on=smoothstep(tu,tu+1.2,t)*(1.-smoothstep(het-.8,het,t));if(on<.001)discard;float T=t*nh+pha*3.7;vec2 p=q;p.x-=gio*p.y*p.y*.55;
${lua?`p.x+=(n4(vec2(p.y*.22-T*.16,pha*.13)).g-.5)*.30*p.y;float s=abs(p.x)*2.1/(.55+.45*on),y=p.y/max(on,.05);float k=tb(vec2(p.x*.42+pha*.31,p.y*.26-T*.30));float Y=y+sqrt(max(y,0.))*(k*.46-.10);
 float r=sqrt(max(1.-Y*.98,0.))*(.42+.58*smoothstep(-.05,.18,y));float e=(r-s*(1.+.5*k*y))*2.2;float day=n4(vec2(p.x*.9+pha,T*.05)).b;float f=smoothstep(0.,.55,e)*smoothstep(-.03,.05+.14*day,y-.10*s*s);float v=n4(vec2(p.x*.75+pha*.7,p.y*.42-T*.42)).r*.6+n4(vec2(p.x*1.7,p.y*.95-T*.70)).g*.4;float nong=clamp(e*.78-Y*.50+.10+(v-.5)*1.15,0.,1.);
 vec3 c=mix(c0*vec3(.66,.38,.26),c0,smoothstep(.0,.35,nong));c=mix(c,c1,smoothstep(.40,.95,nong)*.9);c=mix(c,vec3(1.,.95,.80),smoothstep(.93,1.,nong)*.5);f*=dam;gl_FragColor=vec4(c*f,f*(.35+.5*smoothstep(.1,.6,nong)));`
 :`float y=clamp(p.y,0.,1.25),w=.10+.40*pow(y,.75);p.x+=(n4(vec2(y*.30-T*.050,pha*.17)).r-.5)*.62*y;vec2 u=vec2(p.x*.34/(.35+y*.8)+pha*.21,y*.42-T*.075);vec2 k=n4(u*.8+vec2(0.,-T*.02)).rg-.5;float n=n4(u+k*.16).r*.52+n4(u*2.2+k*.22-vec2(0.,T*.05)).g*.30+n4(u*5.1-vec2(0.,T*.09)).b*.18;
 float s=abs(p.x)/w;float a=smoothstep(1.05,.25,s+(.5-n)*1.5)*smoothstep(.0,.10,p.y)*smoothstep(1.22,.55,p.y+(.5-n)*.5);float l=clamp((n-n4(u+vec2(.030,.022)).r*.52-.24)*2.6+.5,0.,1.);vec3 c=mix(c0,c1,l*.75+.15*y);a*=dam*on;gl_FragColor=vec4(c*a,a);`}}`}));
 m.frustumCulled=false;return m}

// Thứ rơi và bay: tuyết, lá, cánh hoa, tro, đom đóm. Quỹ đạo tính thẳng từ t nên tua tới giây nào cũng ra đúng khung đó
const LOAI={tuyet:[420,"#F4F1EA",7,.055,.35],la:[90,"#A4502A",26,.050,.9],hoa:[120,"#D98A86",17,.040,.8],tro:[170,"#2A2320",9,-.030,.6],dom_dom:[70,"#D8E27A",20,.004,.3]};
export function thuRoi(q,B){const{G,U,SN,mau}=B,L=LOAI[q.kieu];if(!L)throw Error("vfx.roi: kieu là "+Object.keys(LOAI).join(", "));const n=Math.round(L[0]*(q.day??1)),r=gieo((q.hat||1)*31+n),g=new THREE.BufferGeometry(),k=Object.keys(LOAI).indexOf(q.kieu),sang=k===4;
 g.setAttribute("position",new THREE.BufferAttribute(new Float32Array(n*3),3));g.setAttribute("a",new THREE.BufferAttribute(new Float32Array(n*4).map(r),4));g.setAttribute("b",new THREE.BufferAttribute(new Float32Array(n*4).map(r),4));
 const u={...G,...U({mu:0,c:mau(q.mau||L[1]),co:(q.co??1)*L[2],roi:L[3]*(q.nhanh??1),dao:L[4],gio:q.gio??.3,k})},p=new THREE.Points(g,new THREE.ShaderMaterial({uniforms:u,transparent:true,depthTest:false,depthWrite:false,blending:sang?THREE.AdditiveBlending:THREE.NormalBlending,
  vertexShader:`attribute vec4 a,b;uniform float t,co,roi,dao,gio,mu,k;varying float al,g,v,mo;varying vec2 L;
void main(){float gan=pow(b.x,2.2);float s=mix(.45,1.,b.x)+gan*1.3;float y=fract(a.y-t*roi*(.6+.8*b.y)*(.5+s*.5)),x=fract(a.x+t*gio*.05*(.5+s*.6)+sin(t*(.6+b.z)*1.3+b.w*40.)*.022*dao+sin(t*.37+a.z*30.)*.03*dao);
 if(k>3.5){x=fract(a.x+sin(t*(.17+.2*b.y)+a.z*30.)*.09+sin(t*.53+b.w*20.)*.03);y=.10+.50*a.y+cos(t*(.21+.2*b.z)+a.w*30.)*.045;}
 gl_Position=vec4(x*2.3-1.15,y*2.3-1.15,0.,1.);g=t*(1.+2.*b.y)*(b.z<.5?-1.:1.)+b.w*6.283;L=vec2(cos(t*(1.4+1.6*b.w)+b.z*6.283),b.w);v=b.y;mo=smoothstep(.72,1.,b.x);al=step(a.w,clamp(mu,0.,1.))*(k>3.5?pow(max(sin(t*(.8+.7*b.y)+b.w*40.),0.),3.):1.)*mix(1.,.62,mo);gl_PointSize=max(1.6,co*s*(k>3.5?1.6:1.))*${B.PX};}`,
  fragmentShader:`uniform vec3 c;uniform float k;varying float al,g,v,mo;varying vec2 L;void main(){vec2 p=(gl_PointCoord-.5)*2.;float r=length(p),a;vec3 C=c;
 if(k<.5)a=smoothstep(1.,.25,r)*.92;else if(k>3.5){a=exp(-r*r*3.2)*.55+exp(-r*r*40.);C=mix(c,vec3(1.),exp(-r*r*60.)*.7);}
 else{float cs=cos(g),sn=sin(g);p=mat2(cs,-sn,sn,cs)*p;float day=.22+.78*abs(L.x);p.y/=day;float w=k<1.5?.46*(1.-p.x*p.x)*(1.+.25*p.x):k<2.5?.60*sqrt(max(1.-p.x*p.x,0.))*(1.-.25*p.x):.5*sqrt(max(1.-p.x*p.x,0.))*(.7+.3*sin(p.x*9.+v*20.));float s=mix(.05,.32,mo);
  a=smoothstep(w+s*.4,w-s*.6,abs(p.y))*step(abs(p.x),1.);C*=.72+.45*v+.22*L.x;if(k<1.5)C*=1.-.35*smoothstep(.07,.0,abs(p.y));}
 if(a*al<.004)discard;gl_FragColor=vec4(C*(k>3.5?a*al:1.),a*al);}`}));p.frustumCulled=false;p.userData=u;return p}

// Sét: đường gấp khúc chia đôi nhiều lần, nhánh lệch nhỏ và mờ hơn thân. Mỗi cú chớp gồm vài nhịp sát nhau, không tắt dần đều
export function tiaSet(ds,B){const{G,U,W,H,M,mau}=B,vq=M.thang?mau(M.giay):null,qu=vq||new B.V3(.55,.66,1.),qn=vq||new B.V3(.62,.72,1.),g=new THREE.BufferGeometry(),P=[],A=[];ds.forEach((q,s)=>{const r=gieo(s*77+9),X=q[2]??(.25+.5*r()),day=q[3]??.62,ghi=(a,b,w,l)=>{const dx=b[0]-a[0],dy=(b[1]-a[1])*H/W,m=Math.hypot(dx,dy)||1,nx=-dy/m,ny=dx/m*W/H;for(const[p,e]of[[a,-1],[a,1],[b,-1],[b,-1],[a,1],[b,1]]){P.push(p[0]+nx*w*9*e,p[1]+ny*w*9*e,0);A.push(e,l,s)}};
  const nhanh=(a,b,cap,w,l,sau)=>{let d=[a,b],le=Math.hypot(b[0]-a[0],b[1]-a[1])*.17;for(let i=0;i<cap;i++){const e=[d[0]];for(let j=0;j<d.length-1;j++)e.push([(d[j][0]+d[j+1][0])/2+(r()-.5)*2*le,(d[j][1]+d[j+1][1])/2+(r()-.5)*le*.5],d[j+1]);d=e;le*=.54}
   for(let j=0;j<d.length-1;j++){ghi(d[j],d[j+1],w*(1-.5*j/d.length),l);if(sau>0&&j>2&&r()<.075){const L=(.10+.22*r())*(1-j/d.length),k=(r()<.5?-1:1)*(.28+.35*r());nhanh(d[j],[d[j][0]+k*L*1.5,d[j][1]-L],cap-2,w*.5,l*.45,sau-1)}}};
  nhanh([X+(r()-.5)*.2,1.06],[X,1-day],7,.0021,1,2)});
 const n=P.length/3;g.setAttribute("position",new THREE.Float32BufferAttribute(P.map((v,i)=>i%3===2?0:v*2-1),3));g.setAttribute("a",new THREE.Float32BufferAttribute(A,3));const u=U({mu:new Float32Array(8),qu}),S=new THREE.Scene(),cb={transparent:true,depthTest:false,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide};
 const m=new THREE.Mesh(g,new THREE.ShaderMaterial({uniforms:u,...cb,blendEquation:THREE.MaxEquation,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,vertexShader:`attribute vec3 a;uniform float mu[8];varying float e,l;void main(){e=a.x;l=a.y*mu[int(a.z+.5)];gl_Position=vec4(l>.01?position.xy:vec2(9.),0.,1.);}`,fragmentShader:`varying float e,l;uniform vec3 qu;void main(){float d=abs(e);gl_FragColor=vec4((vec3(1.,.99,.96)*smoothstep(.16,.07,d)*1.6+qu*exp(-d*d*9.)*.42)*min(l,1.2),1.);}`}));m.frustumCulled=false;
 const nen=U({mu:0,x:.5,qn}),mn=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({uniforms:nen,...cb,vertexShader:`varying vec2 q;void main(){q=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`varying vec2 q;uniform float mu,x;uniform vec3 qn;void main(){vec2 p=(q-vec2(x,.85))*vec2(.75,1.);gl_FragColor=vec4(qn*mu*(.10+.55*exp(-dot(p,p)*4.5)),1.);}`}));mn.frustumCulled=false;S.add(mn);S.add(m);
 const nhip=(x,s)=>{let v=0;for(const[d,g]of[[0,1],[.085+.02*(s%3),.55],[.21+.03*(s%2),.85]]){const u=x-d;if(u>=0)v=Math.max(v,g*Math.exp(-u*16))}return v};
 return{S,dat(t){let co=false,m=0,x=.5;ds.forEach((q,i)=>{const v=(q[1]??1)*nhip(t-q[0],i);u.mu.value[i]=v;if(v>m){m=v;x=q[2]??.5}});nen.mu.value=m;nen.x.value=x;return m>.01}}}

// Khối và lửa: đèn chiếu theo độ sâu của ảnh, đoàn đuốc đi trên mặt tranh, hình nổi bằng tàn lửa. Mọi thứ là hàm của t; số ngẫu nhiên lấy từ gieo() riêng để phim cũ không đổi.
import * as THREE from "./three.module.js";
import {gieo} from "./hieu-ung.js";
const TD=2;                                                                                          // số đèn tối đa một cảnh là TD+1

// ---------- đèn theo khối: gắn thêm vào shader của cảnh "lop"
export const maDen={
 khai:`uniform sampler2D kh;uniform vec4 dk[${TD+1}],dm[${TD+1}];uniform vec3 dn;`,
 // q: vị trí trên ảnh, d: độ sâu của lớp, c: màu đang có
 than:`{vec3 e=texture2D(kh,q).rgb;vec2 nn=e.rg*2.-1.;vec3 N=vec3(nn,sqrt(max(1.-dot(nn,nn),.02)));vec3 P=vec3(q.x*.5625,1.-q.y,d*.5);vec3 as=vec3(0.);float jt=fract(sin(dot(q,vec2(127.1,311.7)))*43758.5453);
 for(int i=0;i<${TD+1};i++){if(dk[i].w<.003)continue;vec3 D=dk[i].xyz-P;float r2=dot(D,D),nd=dot(N,D/sqrt(r2));nd=max(nd*.86+.14,0.);float at=pow(1.+r2/(dm[i].w*dm[i].w),-1.6),bo=1.;
  for(int j=1;j<9;j++){vec3 X=P+D*((float(j)-.4+jt*.8)/9.5);float oc=texture2D(kh,vec2(X.x/.5625,1.-X.y)).b*.5-X.z;bo=min(bo,1.-smoothstep(.012,.07,oc)*(1.-float(j)*.07));}
  as+=dm[i].rgb*dk[i].w*nd*at*mix(1.,bo,dn.y);}
 c=c*dn.x+(c*2.1+.018)*as;}`};
export function denKhoi(ds,B,nenToi){const{track,mau,M}=B,k=[],m=[];for(let i=0;i<=TD;i++){k.push(new THREE.Vector4(0,0,0,0));m.push(new THREE.Vector4(1,.7,.4,.3))}
 ds=(ds||[]).slice(0,TD+1);const u={kh:{value:null},dk:{value:k},dm:{value:m},dn:{value:new THREE.Vector3(1,1,0)}};
 return{u,dat(t){ds.forEach((q,i)=>{const[x,y,s,w,r]=q.di?track(q.di,t):[q.x,q.y,q.sau??.8,q.muc??1,q.tam??.3],n=q.nhay===0?1:1+(q.nhay??.22)*(Math.sin(t*9.1+i*2)*.42+Math.sin(t*15.7+i*4.1)*.3+Math.sin(t*4.3+i)*.28);
   k[i].set(x*.5625,y,s*.5,w*n);const c=mau(q.mau||(M.thang?"#E0A060":"#FFB066"));m[i].set(c.x,c.y,c.z,r??q.tam??.3)});
  u.dn.value.set(Array.isArray(nenToi)?track(nenToi,t)[0]:nenToi??1,ds[0]?.bong??.8,0)}}}

// ---------- đoàn đuốc: đi theo đường gấp khúc trên ảnh, giữ khoảng cách, có thể vỡ hàng
export function doanDuoc(q,B,sauTai,gn){const{G,U,ss,cl,mix,mau,M}=B,n=q.so||80,r=gieo((q.hat||3)*131+n),g=new THREE.BufferGeometry(),P=new Float32Array(n*3),A=new Float32Array(n*4),T=[];
 const D=q.duong,L=[0];for(let i=1;i<D.length;i++)L.push(L[i-1]+Math.hypot((D[i][0]-D[i-1][0])*.5625,D[i][1]-D[i-1][1]));const tong=L[L.length-1];
 const diem=s=>{const x=cl(s)*tong;let i=1;while(i<L.length-1&&L[i]<x)i++;const k=(x-L[i-1])/(L[i]-L[i-1]||1);return[mix(D[i-1][0],D[i][0],k),mix(D[i-1][1],D[i][1],k)]};
 for(let i=0;i<n;i++)T.push({lui:(i+r()*.7)/n,dx:(r()-.5)*(q.rong??.03),dy:(r()-.5)*(q.rong??.03)*.45,pha:r()*50,co:.72+.56*r(),tre:r()});
 g.setAttribute("position",new THREE.BufferAttribute(P,3));g.setAttribute("a",new THREE.BufferAttribute(A,4));const th=M.thang;
 const p=new THREE.Points(g,new THREE.ShaderMaterial({uniforms:{...G,...U({c0:mau(q.mau||(th?"#C8602C":"#FF6A1E")),c1:mau(q.mau_sang||(th?"#F3CE92":"#FFE08A"))})},transparent:true,depthTest:false,depthWrite:false,blending:THREE.AdditiveBlending,
  vertexShader:`attribute vec4 a;varying vec2 h;void main(){h=a.yz;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);if(a.y<.004)gl_Position=vec4(9.,9.,0.,1.);gl_PointSize=a.x*${B.PX};}`,
  fragmentShader:`varying vec2 h;uniform float t;uniform vec3 c0,c1;void main(){vec2 p=(gl_PointCoord-.5)*2.;p.y=-p.y;float l=.80+.12*sin(t*11.+h.y)+.08*sin(t*19.+h.y*3.);
   vec2 f=p*7.;f.x+=sin(t*7.+h.y+f.y*2.)*.16*max(f.y+.3,0.);float w=.62*sqrt(max(1.-pow(abs((f.y-.45)/1.45),2.),0.))*(1.-.42*smoothstep(-.4,1.8,f.y));float lua=smoothstep(w,w*.35,abs(f.x))*step(abs(f.y-.45),1.45);
   float r=length(p*vec2(1.,1.25)-vec2(0.,.05));vec3 c=c0*(exp(-r*r*9.)*.30+exp(-r*r*70.)*.7)*l+mix(c0,c1,smoothstep(1.7,-.2,f.y))*lua*1.15;gl_FragColor=vec4(c*h.x*smoothstep(1.,.75,length(p)),1.);}`}));p.frustumCulled=false;
 return{p,dat(t){for(let i=0;i<n;i++){const o=T[i],k=ss(0,1,cl((t-q.tu)/(q.den-q.tu)))*(1+(q.trai??.6))-o.lui*(q.trai??.6);let[x,y]=diem(Math.min(k,1-o.lui*(q.trai??.6)));x+=o.dx+Math.sin(t*1.7+o.pha)*.0016;y+=o.dy+Math.abs(Math.sin(t*3.1+o.pha))*-.0014;
   let v=ss(0,.05,k)*(q.het?1-ss(q.het-.6,q.het,t):1);
   if(q.vo&&t>q.vo[0]){const[tv,vx,vy]=q.vo,ax=(x-vx)*.5625,ay=y-vy,kc=Math.hypot(ax,ay),u=Math.max(0,t-tv-kc*1.6-o.tre*.35),e=1-Math.exp(-u*2.2);x+=ax/(kc+.02)*e*(.10+.08*o.tre)/.5625;y+=ay/(kc+.02)*e*(.07+.05*o.tre);v*=Math.exp(-Math.max(0,u-.10-o.tre*.35)*3.4)}
   const d=sauTai(x,y),X=gn(x,y,d);P.set(X,i*3);A.set([(q.co??.030)*1920*o.co*(.55+.9*d),v,o.pha,0],i*4)}g.attributes.position.needsUpdate=g.attributes.a.needsUpdate=true}}}

// ---------- hình nổi bằng tàn lửa: hạt có độ sâu, bay từ đống lửa lên, tụ lại, xoay được, tan theo gió
export function hatKhoi(c,B){const{R,G,U,SN,cl,ss,track,mau,W,H}=B,N=c.so||60000,r=gieo((c.hat||5)*977+N),S=new THREE.Scene(),V={...G,...U({ti:0,vo:-1,on:0,goc:0,co:1,tam:new THREE.Vector2(0,0),ng:new THREE.Vector2(0,-1.6),gio:c.gio??1,nen:c.nen??.6,cA:mau(c.mau_toi||"#6E2A16"),cB:mau(c.mau||"#D8742F"),cC:mau(c.mau_sang||"#F8DCA4")})};
 return{async tai(){const nap=u=>new Promise((o,k)=>{const i=new Image;i.onload=()=>o(i);i.onerror=k;i.src="assets/"+u}),[a,b]=await Promise.all([nap(c.anh+".png"),nap(c.anh+"_noi.png")]),w=b.width,h=b.height,doc=i=>{const v=document.createElement("canvas");v.width=w;v.height=h;const x=v.getContext("2d",{willReadFrequently:true});x.drawImage(i,0,0,w,h);return x.getImageData(0,0,w,h).data},A=doc(a),D=doc(b);
   const cd=new Float64Array(w*h);let s=0;for(let i=0;i<cd.length;i++){const q=A[i*4]/255,mk=D[i*4+1]/255;s+=(q*q*1.0+.050)*mk+q*q*.03;cd[i]=s}
   const P=new Float32Array(N*3),E=new Float32Array(N),K=new Float32Array(N*4).map(r),J=new Float32Array(N*2).map(r);
   for(let i=0;i<N;i++){const z=r()*s;let l=0,m=cd.length-1;while(l<m){const e=l+m>>1;cd[e]<z?l=e+1:m=e}const x=(l%w+r())/h*2-w/h,y=1-((l/w|0)+r())/h*2,d=D[l*4]/255,sau=r()<.34?-.72:1;P.set([x,y,d*sau*(c.day??.42)+(r()-.5)*.03],i*3);E[i]=A[l*4]/255*(sau<0?.55:1)}
   const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.BufferAttribute(P,3));g.setAttribute("s",new THREE.BufferAttribute(E,1));g.setAttribute("r",new THREE.BufferAttribute(K,4));g.setAttribute("j",new THREE.BufferAttribute(J,2));
   const m=new THREE.Points(g,new THREE.ShaderMaterial({uniforms:V,transparent:true,depthTest:false,depthWrite:false,blending:THREE.AdditiveBlending,
vertexShader:`attribute float s;attribute vec4 r;attribute vec2 j;uniform float t,ti,vo,on,goc,co,gio;uniform vec2 tam,ng;uniform sampler2D nz;varying float a,n;float e(float x){x=clamp(x,0.,1.);return x*x*(3.-2.*x);}
void main(){vec3 p=position;float ph=0.;vec3 o=vec3(0.);
 vec2 k=texture2D(nz,p.xy*.21+r.xy*.05+vec2(t*.05,-t*.09)).rg-.5,k2=texture2D(nz,p.yx*.6+r.zw*.1+vec2(-t*.11,t*.13)).ba-.5;
 p.xy+=k2*.022;                                                                                   // than lập loè, không đứng im
 float tl=step(.80,r.w),l=fract(t*(.34+.3*r.y)+j.x);p+=tl*l*vec3(-gio*.34*(.5+r.x),.16+.30*r.z,(j.y-.5)*.2)*(.35+.65*l)+tl*l*vec3(k*.45,0.);ph=tl*l;          // tàn lửa rời khỏi mình ngựa
 float gm=smoothstep(.0,.9,-p.x+p.y*.3);p.x-=gm*.02*sin(t*2.6+p.y*5.)*gio;p.y+=gm*.014*sin(t*3.1+p.x*6.);
 float w=0.;if(vo>=0.){w=max(0.,vo-(p.x*.5+.5)*.55-r.x*.30);p+=vec3(-gio*(.42*w+.55*w*w)*(.5+j.x),.30*w+.42*w*w*(.4+r.z),(j.y-.5)*w*.9)+vec3((k*1.5+k2*.8)*w,0.);}
 float cs=cos(goc),sn=sin(goc);vec3 q=vec3(p.x*cs+p.z*sn,p.y,p.z*cs-p.x*sn);float ps=1./(1.-q.z*.26);vec2 X=q.xy*ps*co*vec2(1.7778,1.)+tam;
 float u=e(ti*1.7-r.x*.45-(position.y*.5+.5)*.25);float g=sin(u*3.14159);vec2 bat=ng+vec2((r.y-.5)*.30,(r.z-.5)*.10);X=mix(bat,X,u)+g*(k*vec2(.9,.55)+vec2(sin(u*7.+r.y*6.28)*.10,.10));
 n=clamp(s*.62+r.z*.34+.10*sin(t*7.+r.y*50.)-w*.42-ph*.35+g*.12,0.,1.);a=on*(.22+.95*s*s+.20*r.z)*mix(.42,1.,smoothstep(-.35,.30,q.z))*(1.-ph*ph)*exp(-w*(.9+r.w))*mix(.55,1.,u)*step(.001,u+step(.5,ti));
 gl_Position=vec4(X.x,X.y,0.,1.);gl_PointSize=(1.5+2.0*r.y*r.y+pow(j.y,14.)*6.)*ps*(1.+.7*g+min(w,1.)*.8)*min(co*1.6,1.25)*${B.PX};if(a<.003)gl_Position=vec4(9.);}`,
fragmentShader:`varying float a,n;uniform vec3 cA,cB,cC;void main(){float d=length(gl_PointCoord-.5)*2.;vec3 c=n<.5?mix(cA,cB,n*2.):mix(cB,cC,n*2.-1.);gl_FragColor=vec4(c*exp(-d*d*2.4)*a*.80,1.);}`}));m.frustumCulled=false;
   const nen=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({uniforms:V,transparent:true,depthTest:false,depthWrite:false,premultipliedAlpha:true,blending:THREE.CustomBlending,blendSrc:THREE.ZeroFactor,blendDst:THREE.SrcColorFactor,vertexShader:`varying vec2 q;void main(){q=position.xy;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`varying vec2 q;uniform vec2 tam;uniform float on,nen,vo;void main(){vec2 p=(q-tam)*vec2(.62,1.);float k=exp(-dot(p,p)*1.5)*nen*on*(vo<0.?1.:exp(-vo*1.1));gl_FragColor=vec4(1.-k*vec3(.86,.92,.96),1.);}`}));nen.frustumCulled=false;S.add(nen);S.add(m)},
 ve(t,rt,cam){if(t<c.tu||t>c.den)return;const h=c.co||900,x=c.x??540,y=c.y??900,ng=c.nguon||[540,1500];V.ti.value=(t-c.tu)/(c.tu_lai||1.4);V.on.value=ss(c.tu,c.tu+.25,t)*(1-ss(c.den-.45,c.den,t));V.vo.value=c.vo&&t>=c.vo?t-c.vo:-1;V.goc.value=(c.quay?track(c.quay,t)[0]:0)*Math.PI/180;
  // khổ ngang hẹp hơn: đơn vị của hình là nửa chiều cao hình, đổi sang toạ độ màn hình
  V.co.value=h/H;V.tam.value.set(x/540-1,1-y/960);V.ng.value.set(ng[0]/540-1,1-ng[1]/960);R.setRenderTarget(rt);R.render(S,cam)}}}

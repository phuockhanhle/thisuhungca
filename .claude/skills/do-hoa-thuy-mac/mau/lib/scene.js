import * as THREE from "./three.module.js";
import D from "./data.js";
const W=1080,H=1920;
const R=new THREE.WebGLRenderer({canvas:document.getElementById("c"),preserveDrawingBuffer:true});
R.setSize(W,H,false);R.outputColorSpace=THREE.LinearSRGBColorSpace;
const scene=new THREE.Scene(),cam=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const U={t:{value:0},cx:{value:0},zm:{value:1},tip:{value:new THREE.Vector2()},net:{value:null},nui:{value:null},nuiA:{value:null},xa:{value:null},TL:{value:null},TM:{value:null},TF:{value:null},giot:{value:null},toe:{value:null},hoa:{value:null},hoaA:{value:null},TH:{value:null}};
const f=n=>Number(n).toFixed(3);   // moi so do rieng cua canh nam trong data.js, file nay khong phai sua khi doi bai
scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({uniforms:U,
vertexShader:`varying vec2 vu;void main(){vu=uv;gl_Position=vec4(position.xy,0.,1.);}`,
fragmentShader:`precision highp float;varying vec2 vu;uniform float t,cx,zm;uniform vec2 tip;uniform sampler2D net,nui,nuiA,xa,TL,TM,TF,giot,toe,hoa,hoaA,TH;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),g=fract(p);g=g*g*(3.-2.*g);return mix(mix(h(i),h(i+vec2(1,0)),g.x),mix(h(i+vec2(0,1)),h(i+1.),g.x),g.y);}
float fb(vec2 p){float a=0.,b=.5;for(int i=0;i<5;i++){a+=b*n(p);p=p*2.03+17.;b*=.5;}return a;}
// mot diem duoc muc cham toi luc T: ban dau nhoe va dam, roi net dan va kho lai
void loang(float d,float nhoe,out float hien,out float mo){hien=smoothstep(0.,.42,d);mo=nhoe*exp(-max(d,0.)*3.2);}
void main(){
  vec2 s=vec2(vu.x,1.-vu.y)*vec2(${f(W)},${f(H)});                       // toa do man hinh, goc tren trai
  vec2 c=vec2(${f(W/2)},960.);s=c+(s-c)/zm;
  vec2 p=vec2(s.x+cx,s.y),q=p/vec2(${f(D.W)},${f(D.H)});
  float soi=fb(p*.011),min_=fb(p*vec2(.05,.09)+soi*3.),jit=(soi-.5)*.55+(min_-.5)*.34;
  vec2 lech=vec2(fb(p*.03+9.)-.5,fb(p*.03+31.)-.5);
  // giay do
  float so=n(p*vec2(.012,.5)+soi*4.)*.5+n(p*vec2(.35,.02)+7.)*.5;
  vec3 giay=vec3(.925,.892,.822)*(1.-.045*so-.05*(fb(p*.0045+3.)-.3)-.018*h(floor(p)));
  float uot=0.;                                                          // vet nuoc loang di truoc muc
  // nui xa
  vec2 pf=vec2(s.x+cx*${D.KF},s.y),qf=pf/vec2(${f(D.WF)},${f(D.H)});
  float df=t-texture2D(TF,vec2(qf.x,1.-qf.y)).r-jit*1.6,hf,mf;loang(df,4.5,hf,mf);
  vec3 F=texture2D(xa,vec2(qf.x,1.-qf.y),mf).rgb;if(qf.x>1.||qf.x<0.)F=vec3(1.);F=mix(vec3(1.),F,hf);
  // nui gan
  float dm=t-texture2D(TM,vec2(q.x,1.-q.y)).r-jit,hm,mm;loang(dm,5.6,hm,mm);
  vec2 qm=q+lech*.010*exp(-max(dm,0.)*2.4);
  vec3 M=texture2D(nui,vec2(qm.x,1.-qm.y),mm).rgb;float A=texture2D(nuiA,vec2(qm.x,1.-qm.y),mm).r;
  float ria=exp(-pow((dm-.10)/.10,2.));
  M=pow(M,vec3(1.+1.5*exp(-max(dm,0.)*2.2)+ria*1.4));M=mix(vec3(1.),M,hm);
  uot+=(.17*exp(-pow((dm-.16)/.17,2.))+.075*exp(-pow((dm-.55)/.5,2.)))*(.35+.65*A)*(.4+1.2*min_);
  F=mix(F,vec3(1.),A*hm);
  // net but
  float dl=t-texture2D(TL,vec2(q.x,1.-q.y)).r+(min_-.5)*.05,hl=smoothstep(0.,.10,dl);
  vec2 ql=q+lech*.0035*exp(-max(dl,0.)*5.);
  vec3 L=texture2D(net,vec2(ql.x,1.-ql.y),1.6*exp(-max(dl,0.)*4.)).rgb;L=mix(vec3(1.),L,hl);
  vec3 L2=texture2D(net,vec2(q.x,1.-q.y)+lech*.006,5.).rgb;              // quang muc tham quanh net
  L*=mix(vec3(1.),L2,smoothstep(.1,1.6,dl)*.34);
  // hoa mai: mau loang tu nhuy ra canh, phu len canh
  vec2 z0=(p-vec2(${f(D.hb[0])},${f(D.hb[1])}))/${f(D.hb[2])};if(z0.x>0.&&z0.x<1.&&z0.y>0.&&z0.y<1.){vec2 zh=vec2(z0.x,1.-z0.y);
    float dh=t-texture2D(TH,zh).r-(min_-.5)*.5,hh=smoothstep(0.,.5,dh);vec2 zl=zh+lech*.05*exp(-max(dh,0.)*3.);float k=texture2D(hoaA,zl).r*hh;
    vec3 hc=texture2D(hoa,zl,3.*exp(-max(dh,0.)*3.)).rgb;hc=mix(hc,hc*hc,.55*exp(-max(dh,0.)*1.6));L=mix(L,hc,k);M=mix(M,vec3(1.),k);F=mix(F,vec3(1.),k);}
  // giot muc roi va toe
  vec3 X=vec3(1.);
  vec2 g0=vec2(${f(D.giot[0])},${f(D.giot[1])});float hit=${f(D.roi)};
  if(t<hit+.1){float y=g0.y-pow(max(hit-t,0.)/hit,1.7)*1500.;vec2 g=(s-vec2(g0.x,y))/vec2(120.,302.)*vec2(.66)+vec2(.5,.95);
    if(g.x>0.&&g.x<1.&&g.y>0.&&g.y<1.){vec4 k=texture2D(giot,vec2(g.x,1.-g.y));X*=1.-k.a*(1.-k.rgb*.5)*(1.-smoothstep(hit,hit+.07,t));}}
  float e=t-hit;if(e>0.){vec2 v=(p-g0)+lech*70.;float r=length(v),k=430.*(1.-exp(-e*7.));vec2 g=v/(760.+260.*(1.-exp(-e*5.)))+.5;
    float in_=smoothstep(k,k-60.,r+jit*120.);if(g.x>0.&&g.x<1.&&g.y>0.&&g.y<1.){vec4 b=texture2D(toe,vec2(g.x,1.-g.y),2.6*exp(-e*3.)+min(e*.7,1.6));X*=1.-b.a*in_*mix(.95,.30,smoothstep(.2,2.2,e))*(1.-b.rgb*.4);}
    float rl=120.+250.*(1.-exp(-e*1.3))+jit*190.;X*=1.-(.20*smoothstep(rl,rl*.35,r)+.26*exp(-pow((r-rl)/9.,2.))*exp(-e*.6))*(.7+.6*min_)*vec3(.92,.95,1.)*exp(-e*.12);}
  // ngoi but uot
  float dt=length((p-tip)*vec2(1.,1.15));uot+=.22*exp(-dt*dt/3600.)*step(${f(D.t0)},t)*(1.-smoothstep(${f(D.t1-.1)},${f(D.t1+.5)},t));
  vec3 col=giay*F*M*L*X*(1.-uot*vec3(.80,.86,.92));
  // suong o chan nui
  float su=smoothstep(.40,.75,fb(vec2(p.x*.0021-t*.05,p.y*.0065+t*.012)))*exp(-pow((p.y-${f(1105+(D.dy||0))})/85.,2.))*.62*(1.-smoothstep(${f(D.suong)},${f(D.suong+350)},p.x));
  col=mix(col,giay*1.01,su*(1.-(1.-L.r)*.9));
  vec2 z=vu-.5;col*=1.-.20*smoothstep(.34,.80,length(z*vec2(.86,1.)));
  gl_FragColor=vec4(clamp(col+(h(s+t)-.5)*.012,0.,1.),1.);}`})));
const lay=(a,t)=>{const x=Math.max(0,Math.min(a.length-1.001,t*15)),i=Math.floor(x),k=x-i,u=a[i],v=a[i+1];return Array.isArray(u)?u.map((m,j)=>m+(v[j]-m)*k):u+(v-u)*k};
let cuoi=0,xong=false;
function ve(t){cuoi=t;if(!xong)return;U.t.value=t;U.cx.value=lay(D.cam,t);U.tip.value.set(...lay(D.tip,t));
  const e=Math.max(0,Math.min(1,(t-D.t1)/6));U.zm.value=1+.07*e*e*(3-2*e);R.render(scene,cam);}
window.addEventListener("hf-seek",e=>ve(e.detail.time));
const tai=(k,u,m=true)=>new THREE.TextureLoader().loadAsync("assets/"+u).then(x=>{x.colorSpace=THREE.NoColorSpace;x.generateMipmaps=m;x.minFilter=m?THREE.LinearMipmapLinearFilter:THREE.LinearFilter;U[k].value=x});
const so=(k,w,h)=>fetch("assets/"+k+".bin").then(r=>r.arrayBuffer()).then(b=>{const a=new Uint16Array(b),c=new Uint16Array(a.length);for(let y=0;y<h;y++)c.set(a.subarray(y*w,y*w+w),(h-1-y)*w);
  const x=new THREE.DataTexture(c,w,h,THREE.RedFormat,THREE.HalfFloatType);x.magFilter=x.minFilter=THREE.LinearFilter;x.needsUpdate=true;U[k].value=x});
window.__hf=window.__hf||{};window.__hf.buildReady=window.__hf.buildReady||{};
window.__hf.buildReady.scene=Promise.all([tai("net","net.jpg"),tai("nui","nui.jpg"),tai("nuiA","nuiA.jpg"),tai("xa","xa.jpg"),tai("giot","giot.png"),tai("toe","toe.png"),tai("hoa","hoa.jpg"),tai("hoaA","hoaA.jpg"),so("TH",D.hb[2],D.hb[2]),so("TL",D.W/2,D.H/2),so("TM",D.W/2,D.H/2),so("TF",D.WF/2,D.H/2)]).then(()=>{xong=true;ve(cuoi)});

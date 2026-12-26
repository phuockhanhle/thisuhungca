from may import *

def bia_hook():
    im=img('bia'); a=tm('Một chữ',SC,116,510,583); q=tm('?',SC,470,860)
    fr=Image.new('L',(SW,SH),0); d=ImageDraw.Draw(fr); d.rounded_rectangle((SCX-200,650,SCX+200,1070),18,outline=255,width=16); fr=np.asarray(fr,np.float32)/255; fr*=np.clip((noise(SW,SH,(9,3,1),5)-.22)*6,0,1)
    b=tm('chỉ vua',SC,82,1170); c=tm('phương Bắc',SC,82,1264); e=tm('được dùng',SC,82,1358); al=np.maximum(np.maximum(a,b),np.maximum(c,e))
    return stone_text(im,[(sh(np.maximum(al,q),10),(10,6,4),.75),(al,(252,240,212),1),(np.maximum(q,fr),(214,46,30),1)])
def bia_cho():
    im=img('bia'); a=tm('Chữ ấy là',SC,92,520)
    fr=Image.new('L',(SW,SH),0); ImageDraw.Draw(fr).rounded_rectangle((SCX-230,650,SCX+230,1110),18,outline=255,width=16); fr=np.asarray(fr,np.float32)/255; fr*=np.clip((noise(SW,SH,(9,3,1),5)-.22)*6,0,1)
    return stone_text(im,[(sh(a,9),(10,6,4),.7),(a,(252,240,212),1),(fr,(214,46,30),1)])
def khac():
    m=tm('帝',HAN,430,880); r=(slice(640,1120),slice(350,832)); m=m[r]; n=noise(482,480,(16,5,2),13); yy=np.linspace(0,1,480)[:,None]; o=.62*yy+.38*n; o=(o-o.min())/(o.max()-o.min())
    hl=np.clip(m-np.roll(m,(-5,-5),(0,1)),0,1); dk=np.clip(m-np.roll(m,(6,6),(0,1)),0,1); hl2=np.clip(np.roll(m,(5,5),(0,1))-m,0,1)
    return r,m,o,hl,dk,hl2
def bia_khac(p,g):
    im=S('cho',bia_cho).copy(); r,m,o,hl,dk,hl2=S('khac',khac); e=np.clip((p*1.15-o)/.08,0,1); M=(m*e)[...,None]; x=im[r].astype(np.float32); T=x.mean(2,keepdims=True)/120
    red=np.array((196,30,18),np.float32)*(.65+.45*T)*(1+.5*g); x=x*(1-M*.96)+red*M*.96; x*=1-.75*(dk*e)[...,None]; x+=(hl2*e)[...,None]*np.array((120,105,80)); im[r]=x.clip(0,255).astype(np.uint8)
    if p>=.6:
        k='DEm'; a=S(k,lambda:tm('ĐẾ',SC,190,1245)); q=sm(.6,1,p); rr=(slice(1120,1370),slice(300,890)); A=a[rr]; Sx=S('DEs',lambda:sh(tm('ĐẾ',SC,190,1245),10)[rr]); x=im[rr].astype(np.float32); x*=1-(Sx*.7*q)[...,None]; x=x*(1-(A*q)[...,None])+np.array((252,240,212),np.float32)*(A*q)[...,None]; im[rr]=x.clip(0,255).astype(np.uint8)
    return im
def c0(t):
    o,d=cam('bia',t,1.02+.11*eo(0,4.2,t)+.012*t,(.513,.46),.10*t/4,(10*math.sin(t*.6),0),src=S('hook',bia_hook)); o=fog(o,d,t,.5); return dust(o,t,60)
def c1(t):
    o,d=cam('trai',t,1.03+.035*(t-3.8),(.45,.5),.05*(t-3.8),(16*(t-5.4),0),flut=3); o=flick(o,t); o=dust(o,t,45,sp=40)
    text(o,'Năm 1428',CX,300,SC,64,VANG,sm(3.85,4.1,t),**D)
    B1=[(w,s) for w,s,_ in Bw if 5.0<s<6.9]; lines(o,t,[B1[:2],B1[2:]],385,96,KEM,3.9,7.2,dim=.0,**D); return o
def c2(t):
    o,d=cam('trai',t,1.74+.05*(t-6.95),(.36,.80),.04*(t-6.95),(0,-14),flut=3); o=flick(o,t); o=dust(o,t,45,sp=40); o=band(o,790,240,.62)
    B1=[(w,s) for w,s,_ in Bw if 6.95<s<9]; lines(o,t,[B1[:2],[('xem',B1[2][1])]+B1[3:4],B1[4:]],610,108,KEM,7.0,11,dim=.0,**D); return o
def head(o,t):
    a=sm(10.3,10.8,t)*(1-sm(14.6,15.1,t)); text(o,'Bình Ngô đại cáo  ·  Nguyễn Trãi',CX,262,SCR,38,SON,a,sh=.5,shc=(240,224,192),blur=8)
def c3(t):
    u=t-9.4; o,d=cam('vanhien',t,1.02+.016*u,(.5,.62),.02*u,(-9*(u-3),4*u),flut=2.5); o=fog(o,d,t,.55); o=dust(o,t,40,(255,210,150),sp=25,g=.5); head(o,t)
    lines(o,t,[tw(0,4),tw(4,7)],330,104,MUC,9.95,12.35,**L); lines(o,t,[tw(7,12),tw(12,14)],330,104,MUC,12.3,15.7,**L); return o
def c4(t):
    u=t-15.2; o,d=cam('nuisong',t,1.10-.02*u,(.5,.55),-.03*u,(0,30*(u-1.2))); o=fog(o,d,t,.8,v=60,far=.7); o=band(o,400,200,.62,(236,220,190)); lines(o,t,[tw(14,16),tw(16,20)],310,112,MUC,15.55,18.1,**L); return o
def c5(t):
    u=t-17.5; o,d=cam('phongtuc',t,1.02+.02*u,(.45,.7),.03*u,(20*(u-1.7),0),flut=2.5); o=fog(o,d,t,.5); lines(o,t,[tw(20,24),tw(24,26)],330,112,MUC,17.85,21.1,**L); return o
def c6(t):
    u=t-20.5; o,d=cam('bonvua',t,1.10-.012*u,(.5,.30),-.02*u,(12*(u-2.6),0),flut=5); o=fog(o,d,t,.7,v=40); o=dust(o,t,60,sp=60); o=band(o,1085,190,.70); lines(o,t,[tw(26,29),tw(29,31)],975,116,KEM,20.95,23.9,**D); lines(o,t,[tw(31,34),tw(34,37)],975,116,KEM,23.72,26.05,**D); return o
def c7(t):
    u=t-25.5; o,d=cam('bac',t,1.02+.028*u,(.5,.36),.05*u,(0,0),flut=4); o=fog(o,d,t,.45,(150,146,142),v=50); o=band(o,1085,190,.72); lines(o,t,[tw(37,40),tw(40,42)],975,116,KEM,25.95,28.9,**D); lines(o,t,[tw(42,44),tw(44,48)],965,124,KEM,28.72,31.6,**D); o=shift(o,shake(t,29.69,13)); return o
def c8(t):
    u=t-31.2; o,d=cam('haokiet',t,1.03+.022*u,(.36,.30),.035*u,(-14*(u-3),0),flut=6); o=fog(o,d,t,.6,v=80); o=dust(o,t,110,sp=130); o=band(o,1085,170,.68); lines(o,t,[tw(48,51),tw(51,55)],975,110,KEM,31.6,34.25,**D); lines(o,t,[tw(55,58),tw(58,62)],975,116,KEM,34.1,38.4,**D); return o
def c9(t):
    p=sm(39.5,40.2,t); g=math.exp(-max(0,t-40.0)*3) if t>=40 else 0; src=bia_khac(p,g) if t>=39.45 else S('cho',bia_cho)
    o,d=cam('bia',t,1.06+.02*(t-38)+.05*eo(39.9,40.5,t),(.513,.45),.03*(t-38),src=src); o=fog(o,d,t,.45); o=dust(o,t,60)
    if 39.5<t<41.6:
        r=np.random.default_rng(4)
        for q in r.random((90,5)):
            b=39.52+q[0]*.6; v=t-b
            if v>0: 
                x=int(330+q[1]*430+(q[2]-.5)*260*v); y=int(640+q[3]*420+90*v+900*v*v*(.4+q[4])); s=1+int(q[4]*4)
                if 0<x<W-9 and 0<y<H-9: cv2.circle(o,(x,y),s,(196,182,158) if q[2]>.4 else (88,78,66),-1,cv2.LINE_AA)
    if t>=40: o=mix(o,(255,238,205),.55*math.exp(-(t-40)*9))
    return shift(o,shake(t,39.98,24))
def c10(t):
    u=t-42.1; o,d=cam('bac',t,1.05+.012*u,(.5,.33),.03*u,flut=4); o=fog(o,d,t,.4,(150,146,142),v=40); o=mix(o,(18,12,10),.42); o=band(o,1225,75,.5)
    h=bt('hoàng',44); a=eo(h-.1,h+.35,t); text(o,'帝',CX,285,HAN,330,(226,56,36),a,1.25-.25*a,sh=.9,blur=14); text(o,'Hoàng đế: chỉ một',CX,640,SC,72,KEM,sm(h+.1,h+.5,t),**D)
    v=bt('vua',46); g=bt('vương',47)
    for i in range(5): text(o,'王',CX+(i-2)*150,820+abs(i-2)*12,HAN,118,(206,196,178),eo(v+i*.13,v+.3+i*.13,t),**D)
    text(o,'Vua nước nhỏ: chỉ là vương',CX,975,SC,fit('Vua nước nhỏ: chỉ là vương',SC,72,800),KEM,sm(v+.3,g,t),**D); return o
def nen_can():
    a,b=img('bonvua'),img('bac'); o=np.empty_like(a); o[:]=0; m=SW//2
    A=a[:, 60:60+m+60]; B=b[:, m//2-60:m//2+m]; x=np.arange(SW); w=np.clip((x-(m-60))/120,0,1)[None,:,None]
    LA=np.zeros((SH,SW,3),np.float32); LB=np.zeros((SH,SW,3),np.float32); LA[:, :m+60]=A; LB[:, m-60:]=B
    return ((LA*(1-w)+LB*w)*.40).astype(np.uint8)
NL=['Triệu','Đinh','Lý','Trần']
NR=['Hán','Đường','Tống','Nguyên']
TL=[bt(n,49) for n in NL]
TR=[bt(n,53) for n in NR]
def st(dt): return 0 if dt<=0 else 1-math.exp(-3.6*dt)*math.cos(8.5*dt)
def c11(t):
    u=t-48.7; o,d=cam('flat',t,1.02+.006*u,(.5,.5),src=S('can',nen_can)); o=dust(o,t,50,(255,190,110),sp=30,g=.6)
    a=sm(48.7,49.3,t); th=math.radians(3.3*(sum(st(t-x) for x in TL)-sum(st(t-x) for x in TR))); R=232; px,py=CX,370; swap=sm(62.3,62.8,t); lv=math.exp(-abs(t-59.4)*2.2) if t>59.35 else 0
    ex=[(px-R*math.cos(th),py+R*math.sin(th)),(px+R*math.cos(th),py-R*math.sin(th))]; col=tuple(int(c*a+20*(1-a)) for c in VANG); P=lambda q:(int(q[0]*16),int(q[1]*16))
    ov=o if a>=1 else o.copy()
    cv2.line(ov,P((px,300)),P((px,py)),col,5,cv2.LINE_AA,4); 
    n=24; pts=[(ex[0][0]+(ex[1][0]-ex[0][0])*i/n,ex[0][1]+(ex[1][1]-ex[0][1])*i/n) for i in range(n+1)]
    for i in range(n): cv2.line(ov,P(pts[i]),P(pts[i+1]),col,int(7+7*math.sin(math.pi*(i+.5)/n)),cv2.LINE_AA,4)
    cv2.circle(ov,P((px,py)),15*16,col,-1,cv2.LINE_AA,4); cv2.circle(ov,P((px,py)),7*16,SON,-1,cv2.LINE_AA,4)
    for k,(x,y) in enumerate(ex):
        yb=y+640; hw=172
        for s in (-1,1): cv2.line(ov,P((x,y)),P((x+s*hw,yb)),tuple(int(c*.62) for c in col),2,cv2.LINE_AA,4)
        cv2.ellipse(ov,P((x,yb)),(int(hw*16),20*16),0,0,360,tuple(int(c*.8) for c in col),-1,cv2.LINE_AA,4); cv2.ellipse(ov,P((x,yb-5)),(int((hw-6)*16),13*16),0,0,360,(60,38,22),-1,cv2.LINE_AA,4)
        for i,(nm,tt) in enumerate(zip((NL,NR)[k],(TL,TR)[k])):
            q=eo(tt-.08,tt+.22,t); text(o if a>=1 else ov,nm,x,yb-118-i*104-70*(1-q)-14,SC,80,KEM if k==0 else (214,206,196),q*(1-swap),sh=.95,blur=8)
        if swap>0: text(o if a>=1 else ov,'帝',x,yb-352,HAN,250,(228,58,38),swap,1.3-.3*eo(62.3,62.8,t),sh=.9,blur=14)
    o=ov
    if lv>.02: o=mix(o,(255,226,170),.16*lv)
    return shift(o,shake(t,59.36,10))
def c12(t):
    u=t-64; o,d=cam('trai',t,1.12+.02*u,(.42,.42),.03*u,(10*u,0),flut=3); o=flick(o,t); o=dust(o,t,45,sp=40); o=band(o,1225,75,.45); a=bt('không',64); text(o,'Không xưng suông',CX,340,SC,fit('Không xưng suông',SC,110,800),KEM,sm(a,a+.3,t),**D); return o
def big(o,w,t,t0,y=340,col=MUC): text(o,w,CX,y,SC,fit(w,SC,170,800),col,eo(t0-.05,t0+.15,t),1.14-.14*eo(t0-.05,t0+.25,t),**(L if col==MUC else D))
def c13(t): o,d=cam('vanhien',t,1.10+.05*(t-67),(.5,.55),.04*(t-67),flut=2); o=fog(o,d,t,.4); o=band(o,1225,75,.5); big(o,'Văn hiến',t,67.22); return o
def c14(t): o,d=cam('nuisong',t,1.10+.05*(t-68),(.5,.5),.04*(t-68)); o=fog(o,d,t,.6,v=60,far=.7); o=band(o,430,170,.6,(236,220,190)); o=band(o,1225,75,.5); big(o,'Núi sông',t,68.0); return o
def c15(t): 
    o,d=cam('phongtuc',t,1.06+.035*(t-68.7),(.45,.62),.03*(t-68.7),flut=2); o=fog(o,d,t,.4); o=band(o,1225,75,.55); big(o,'Phong tục',t,68.76); 
    r=bt('riêng',70); text(o,'cái nào cũng riêng',CX,560,SC,68,SON,sm(69.45,r,t),**L); return o
def xam():
    g=cv2.cvtColor(img('nuisong'),cv2.COLOR_RGB2GRAY).astype(np.float32); return np.stack([g*.60,g*.60,g*.62],2).clip(0,255).astype(np.uint8)
def c16(t):
    u=t-71.1; kw=dict(z=1.04+.012*u,foc=(.5,.45),k=.012*u,pan=(0,3*u)); o,d=cam('nuisong',t,src=S('xam',xam),**kw); o=fog(o,d,t,.6,(118,116,118),v=45,far=.7); p=sm(76.35,77.15,t)
    g=bt('giao',73); a=eo(g-.05,g+.25,t)
    if p<1:
        text(o,'Giao Chỉ',CX,410,SC,176,(232,228,220),a,1.12-.12*a,**D); text(o,'1407 – 1427',CX,660,SC,70,(210,204,196),sm(71.6,72.1,t),**D); strike(o,CX-440,425,sm(75.42,75.85,t))
    if p>0:
        c,d=cam('nuisong',t,**kw); c=fog(c,d,t,.7,v=45,far=.7); c=band(c,520,230,.62,(238,222,192)); o=loang(o,c,p)
    q=eo(76.84,77.1,t); 
    if q>0: text(o,'Đại Việt',CX,410,SC,186,MUC,q,1.3-.3*q,**L); trien(o,CX,760,190,eo(77.3,77.45,t),1.5-.5*eo(77.3,77.5,t))
    o=band(o,1225,75,.5*(1-sm(77.0,77.5,t))); 
    return shift(o,shake(t,76.9,14) if t<77.3 else shake(t,77.42,7))
def c17(t):
    u=t-78.5; o,d=cam('bia',t,1.45+.012*u,(.513,.42),.03*u); o=mix(o,(16,10,8),.58); o=dust(o,t,60); p=sm(81.5,81.9,t)
    q=eo(78.85,79.15,t)*(1-p); text(o,'Dựa vào đâu?',CX,560,SC,fit('Dựa vào đâu?',SC,150,800),KEM,q,1.2-.2*eo(78.85,79.15,t),**D)
    text(o,'Tập 2',CX,285,SC,84,VANG,sm(81.85,82.15,t),**D); a=bt('bốn',82); text(o,'Bốn cái tên',CX,400,SC,140,KEM,eo(a-.05,a+.2,t),**D)
    for i in range(4):
        k=eo(a+.1+i*.16,a+.5+i*.16,t); w=int(250*k); y=690+i*105
        if w>1: cv2.line(o,(CX-w,y),(CX+w,y),VANG,4,cv2.LINE_AA)
    return shift(band(o,1225,75,.5),shake(t,78.92,10))
_k=[w for w in Bw if w[1]>78.5]
CAP[:]=[c for c in CAP if c[0][1]<78.5]
_i=0
for _n in (4,6,2,3,3): CAP.append(_k[_i:_i+_n]); _i+=_n
assert _i==len(_k) and [w[0] for w in CAP[-3]]==['Tập','tới:']
SH_=[(0,c0),(3.8,c1),(6.95,c2),(9.7,c3),(15.5,c4),(17.8,c5),(20.8,c6),(25.8,c7),(31.5,c8),(38.0,c9),(42.1,c10),(48.7,c11),(64.0,c12),(67.12,c13),(67.92,c14),(68.7,c15),(71.1,c16),(78.5,c17),(85.25,lambda t: chu_ky(t,85.25)),(DUR,None)]
LOANG={9.7:.34,15.5:.3,17.8:.28,20.8:.3,25.8:.3,31.5:.33,38.0:.27,48.7:.3,71.1:.25,78.5:.3,85.25:.32}
PHU=[(42, 85.1)]
LOGO_HET=85.25
if __name__=='__main__': chay(globals())

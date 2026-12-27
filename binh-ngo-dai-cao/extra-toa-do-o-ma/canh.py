from may import *

def bia0():
    im=img('bia'); a=tm('Hai câu',SC,128,520); b=tm('ai cũng thuộc',SC,64,650); a=np.maximum(a,b)
    return stone_text(im,[(sh(a,10),(10,6,4),.75),(a,(252,240,212),1)])
def lat(t,t0,d=.5): # 180 -> 0 độ, có nảy
    u=(t-t0)/d
    if u<=0: return 180.
    return 180*math.exp(-4.2*u)*math.cos(5.2*u) if u<2.2 else 0.
def c0(t):
    o,d=cam('bia',t,1.03+.09*eo(0,5,t)+.008*t,(.513,.46),.02*t,(9*math.sin(t*.6),0),src=S('b0',bia0)); o=fog(o,d,t,.5); o=dust(o,t,60)
    a=eo(-.3,.1,t) if t<.2 else 1; text(o,'sử chép',CX+30,700,SC,92,KEM,1.,**D); xoay(o,'NGƯỢC',CX+30,900,SC,138,DO,180-4*math.sin(t*2.2),1.,**D); return shift(o,shake(t,4.38,14))
def c1(t):
    o,d=cam('trai',t,1.74+.05*(t-5.1),(.36,.80),.04*(t-5.1),(0,-14),flut=3); o=flick(o,t); o=dust(o,t,45,sp=40); o=band(o,760,230,.62)
    w=[(a,b) for a,b,_ in Bw if 5.1<b<7]; lines(o,t,[w[:2],w[2:4],w[4:]],590,112,KEM,5.12,9,dim=0,**D); return o
def c2(t):
    o,d=cam('trai',t,1.04+.03*(t-7.1),(.45,.5),.04*(t-7.1),(14*(t-8.5),0),flut=3); o=flick(o,t); o=dust(o,t,45,sp=40); text(o,'Đầu năm 1428',CX,330,SC,fit('Đầu năm 1428',SC,120,800),KEM,sm(7.3,7.8,t),**D); text(o,'quân Minh vừa rút',CX,500,SC,72,VANG,sm(9.2,9.6,t),**D); return cap(o)
def c3(t):
    u=t-10.4; o,d=cam('bac',t,1.03+.03*u,(.5,.36),.05*u,flut=4); o=fog(o,d,t,.5,(150,146,142),v=50); return cap(o)
def c4(t):
    u=t-13.4; o,d=cam('nuisong',t,1.12-.018*u,(.5,.55),-.03*u,(0,24*(u-1.7))); o=fog(o,d,t,.8,v=60,far=.7); o=band(o,420,220,.62,(236,220,190)); head(o,t,13.6,16.6); lines(o,t,[tw(0,4),tw(4,7)],330,112,MUC,13.9,17.0,**L); return o
def c5(t):
    u=t-16.8; o,d=cam('haokiet',t,1.05+.025*u,(.4,.34),.04*u,(-14*u,0),flut=6); o=fog(o,d,t,.6,v=80); o=dust(o,t,90,sp=110); o=band(o,1085,180,.7); lines(o,t,[tw(7,11),tw(11,14)],975,112,KEM,16.95,20.4,**D); return o
def c6(t):
    u=t-20.0; o,d=cam('ham-tu',t,1.04+.035*u,(.5,.56),.07*u,(0,10*u),flut=5); o=fog(o,d,t,.5,v=60); o=dust(o,t,60,sp=60); o=band(o,440,230,.25,(236,220,190)); lines(o,t,[tw(14,17),tw(17,21)],330,124,MUC,20.2,23.4,**L); return shift(o,shake(t,21.36,9))
def c7(t):
    u=t-23.15; o,d=cam('bach-dang',t,1.10-.02*u,(.5,.6),-.05*u,(16*(u-1.6),0),flut=5); o=fog(o,d,t,.55,v=60); o=dust(o,t,60,sp=60); o=band(o,440,230,.25,(236,220,190)); lines(o,t,[tw(21,24),tw(24,28)],330,124,MUC,23.3,26.9,**L); return shift(o,shake(t,24.32,16))
def c8(t):
    u=t-26.6; o,d=cam('bia',t,1.10+.02*u,(.513,.45),.03*u,src=None); o=fog(o,d,t,.5); o=dust(o,t,60); o=band(o,650,330,.34)
    lines(o,t,[tw(28,30),tw(30,32),tw(32,34),tw(34,36)],480,112,KEM,26.7,31.75,**D); return o
def c9(t):
    u=t-31.6; o,d=cam('bia',t,1.24+.035*u,(.513,.42),.04*u); o=fog(o,d,t,.4); o=mix(o,(18,11,8),.30); o=dust(o,t,60); w=[b for a,b,_ in Bw if 31.8<b<33.2]
    text(o,'Chứng cứ còn ghi',CX,420,SC,fit('Chứng cứ còn ghi',SC,110,780),KEM,sm(31.9,32.2,t),**D); a=eo(33.6,33.8,t); text(o,'nhưng ghi',CX,640,SC,92,KEM,a,**D)
    if t>34.2: xoay(o,'NGƯỢC',CX,885,SC,176,DO,180-(180 if False else 0),eo(34.2,34.35,t),**D)
    return shift(cap(o),shake(t,34.29,16))
def the(o,t,ten,y,cu,moi,t_ten,t_cu,t_gach,t_moi,phu,t_phu):
    text(o,ten,CX,y,SC,150,KEM,eo(t_ten-.05,t_ten+.2,t),**D)
    if cu: a=sm(t_cu,t_cu+.2,t)*(1-sm(t_moi-.1,t_moi+.1,t)); text(o,cu,CX,y+215,SC,112,(214,206,192),a,**D); strike(o,CX-440,y+190,sm(t_gach,t_gach+.35,t),1-sm(t_moi-.1,t_moi+.1,t))
    q=eo(t_moi-.03,t_moi+.2,t); text(o,moi,CX,y+205,SC,140,DO,q,1.3-.3*q,**D); text(o,phu,CX,y+405,SC,66,VANG,sm(t_phu,t_phu+.3,t),**D)
def c10(t):
    u=t-35.2; o,d=cam('ham-tu',t,1.30+.02*u,(.5,.50),.05*u,(12*(u-3),0),flut=5); o=fog(o,d,t,.4,(120,112,104),v=50); o=mix(o,(16,10,8),.52); o=dust(o,t,60); text(o,'Đại Việt sử ký toàn thư',CX,300,SCR,54,VANG,sm(35.6,36.1,t),**D)
    the(o,t,'Toa Đô',430,'bắt sống','bị chém',37.3,38.1,38.35,39.72,'Tây Kết, năm 1285',40.4); return shift(cap(o),shake(t,39.74,14))
def c11(t):
    u=t-41.9; o,d=cam('ao-ngu',t,1.03+.018*u,(.5,.58),.04*u,(6*u,0),flut=1.6); o=dust(o,t,35,sp=22,g=.7); q=sm(43.9,44.5,t)*(1-sm(47.6,48.1,t)); text(o,'cởi áo ngự',CX,330,SC,120,KEM,q,**D); text(o,'phủ lên kẻ thù',CX,490,SC,84,VANG,sm(44.5,45.1,t)*(1-sm(47.6,48.1,t)),**D); return cap(o,725,75,.35)
def c12(t):
    u=t-48.1; o,d=cam('bi-bat',t,1.03+.03*u,(.5,.42),.05*u,(-8*u,0),flut=3); o=fog(o,d,t,.5,v=45); text(o,'Ô Mã Nhi',CX,270,SC,130,MUC,eo(48.35,48.65,t),**L); q=eo(49.72,49.95,t); text(o,'bị bắt sống',CX,435,SC,104,SON,q,1.3-.3*q,**L); text(o,'Bạch Đằng, năm 1288',CX,585,SC,62,MUC,sm(50.6,50.9,t),**L); return cap(o)
def c13(t):
    u=t-52.05; o,d=cam('thuyen-dem',t,1.03+.02*u,(.5,.55),.05*u,(10*math.sin(u*.8),6*math.sin(u*1.1))); an=1-sm(55.45,56.6,t)
    if an>0:
        al=S('nuoc',lambda:np.repeat(np.clip((np.arange(H)-1062)/95,0,1)[:,None],W,1).astype(np.float32))*(.95*an); SOL.setdefault((9,12,10),solid((9,12,10))); o=cv2.blendLinear(o,SOL[(9,12,10)],1-al,al)
    k=sm(58.1,58.7,t); o=mix(o,(6,8,10),.45*k); a=sm(52.4,52.9,t)*(1-k); text(o,'Năm 1289',CX,310,SC,110,KEM,a,**D); return shift(o,shake(t,56.64,12))
def hang(o,t,y0,y1,p,ten,han,chu,a,col):
    text(o,ten,CX-215,y0+40,SC,92,KEM,a,**D); y=y0+(y1-y0)*p; dx=(170 if y1>y0 else -30)*math.sin(math.pi*p); text(o,han,CX+105+dx,y-20,HAN,200,col,a,**D); text(o,chu,CX+312+dx,y+48,SC,76,col,a,**D)
def c14(t):
    u=t-60.3; o,d=cam('bia',t,1.45+.015*u,(.513,.42),.03*u); o=mix(o,(16,10,8),.58); o=dust(o,t,60); a=sm(60.5,61.0,t); p=sm(66.35,67.1,t); g=.0
    hang(o,t,400,680,p,'Toa Đô','擒','bắt',a,(236,196,110)); hang(o,t,680,400,p,'Ô Mã','殪','giết',a,DO)
    text(o,'nhớ nhầm?  chép nhầm?',CX,985,SC,62,KEM,sm(61.2,61.6,t)*(1-sm(64.9,65.3,t)),**D); text(o,'Bản dịch Trần Trọng Kim',CX,960,SC,58,VANG,sm(65.4,65.8,t),**D); text(o,'đã đổi lại',CX,1040,SC,58,VANG,sm(66.4,66.8,t),**D); return cap(o)
def c15(t):
    u=t-68.6; o,d=cam('bach-dang',t,1.22+.02*u,(.5,.68),.05*u,(-12*u,0),flut=5); o=fog(o,d,t,.6,v=50); o=band(o,560,420,.62); o=dust(o,t,60); e=1-sm(71.8,72.15,t)
    text(o,'Chữ có thể',CX,350,SC,96,KEM,sm(69.0,69.2,t)*e,**D)
    if 69.6<t<72.2: xoay(o,'NGƯỢC',CX,560,SC,140,DO,180,eo(69.6,69.75,t)*e,**D)
    text(o,'Kết cục thì không',CX,740,SC,fit('Kết cục thì không',SC,96,780),KEM,sm(70.5,70.7,t)*e,**D)
    q=eo(72.2,72.45,t); text(o,'Họ đã sang.',CX,430,SC,120,KEM,q,**D); q=eo(73.2,73.4,t); text(o,'Họ đã thua.',CX,600,SC,140,DO,q,1.2-.2*q,**D); return shift(cap(o),shake(t,73.7,12))
def c16(t):
    u=t-75.3; o,d=cam('khong-dam-len',t,1.03+.014*u,(.5,.55),.03*u,(-7*u,0),flut=3); o=fog(o,d,t,.7,v=45); k=sm(81.7,82.2,t); o=mix(o,(14,10,9),.45*k); o=dust(o,t,40,sp=30)
    text(o,'137 năm sau',CX,320,SC,100,MUC,sm(77.6,78.0,t)*(1-k),**L); text(o,'không ai dám lên thuyền',CX,470,SC,fit('không ai dám lên thuyền',SC,72,780),SON,sm(79.9,80.3,t)*(1-k),**L)
    text(o,'Tập 3',CX,430,SC,96,VANG,k,**D); text(o,'500 chiếc thuyền',CX,570,SC,fit('500 chiếc thuyền',SC,130,800),KEM,sm(82.4,82.8,t),**D); e=sm(83.3,83.8,t); text(o,'Bình Ngô đại cáo  ·  Nguyễn Trãi',CX,960,SCR,48,KEM,e,**D); text(o,'Bản dịch: Ngô Tất Tố',CX,1024,SCR,44,(226,212,184),e,**D); return o if t<81.7 else cap(o)
def c17(t):
    u=t-85.3; o,d=cam('flat',t,1.02+.012*u,src=S('giay',nengiay)); n=560; p=sm(85.25,86.35,t); c,a=lgs(n)
    k='lgn'
    if k not in CACHE: yy,xx=np.mgrid[:n,:n]; q=noise(n,n,(38,15,5),31)*.55+.45*np.hypot(xx-n/2,yy-n/2)/(n/2); CACHE[k]=(q-q.min())/(q.max()-q.min())
    e=np.clip((p*1.2-CACHE[k])/.12,0,1).astype(np.float32); y0=430
    ha=np.clip(1-np.abs(np.hypot(*(np.mgrid[:n+60,:n+60]-(n+60)/2+.5))-n/2)/14,0,1)**2*.5*sm(85.9,86.5,t); hc=np.zeros((n+60,n+60,3),np.float32)+np.array((60,38,24),np.float32); paste(o,hc,ha.astype(np.float32),W/2-n/2-30,y0-30); paste(o,c,a*e,W/2-n/2,y0)
    q=sm(86.0,86.45,t); x=W/2; c,a,p_,l=spr('Thi Sử Hùng Ca',SC,fit('Thi Sử Hùng Ca',SC,118,860),MUC,**L); paste(o,c,a,x-l/2-p_,1075-p_,q)
    g=sm(86.3,86.7,t); c,a,p_,l=spr('@thi.s.hng.ca',VN,46,SON,sh=.5,shc=(240,224,192),blur=8); paste(o,c,a,x-l/2-p_,1250-p_,g); return o
SH_=[(0,c0),(5.1,c1),(7.1,c2),(10.4,c3),(13.4,c4),(16.8,c5),(20.0,c6),(23.15,c7),(26.6,c8),(31.6,c9),(35.2,c10),(41.9,c11),(48.1,c12),(52.05,c13),(60.3,c14),(68.6,c15),(75.3,c16),(85.3,c17),(DUR,None)]
LOANG={7.1:.2,10.4:.2,13.4:.33,16.8:.28,20.0:.2,26.6:.28,35.2:.28,41.9:.3,48.1:.3,52.05:.3,60.3:.35,68.6:.28,75.3:.35,85.3:.35}
phu_de("""Có hai câu trong Bình Ngô đại cáo,|ai cũng thuộc.|Nhưng sử lại chép ngược.|Nghe thử,|xem ngược ở đâu.|Đầu năm một nghìn bốn trăm hai mươi tám,|quân Minh vừa rút.|Nguyễn Trãi nhắc tên|những kẻ từng sang đây mà thua.|Chứng cứ thì còn ghi thật.|Nhưng ghi ngược.|Theo Đại Việt sử ký toàn thư,|Toa Đô không bị bắt sống.|Ông ta bị chém, ở Tây Kết.|Thấy thủ cấp,|vua Trần Nhân Tông|cởi áo ngự phủ lên,|rồi sai chôn cất tử tế.|Còn Ô Mã Nhi|mới là người bị bắt sống,|ở Bạch Đằng.|Năm sau,|nhà Trần cho thuyền|đưa về nước.|Nửa đêm,|thuyền bị đục.|Ông ta chết đuối.|Nguyễn Trãi nhớ nhầm,|hay người sau chép nhầm?|Chưa ai dám chắc.|Có bản dịch|đã lặng lẽ đổi lại,|cho đúng sử.|Chữ có thể ngược.|Kết cục thì không.|Họ đã sang,|và họ đã thua.|Nhưng chiếc thuyền bị đục ấy,|hơn trăm năm sau,|làm cả một đạo quân Minh|không dám về nước.|Tập tới,|mình kể tiếp.""",{5:(2,9,'1428,')})
def caption(o,t,y=1205):
    toi=75.3<=t<81.7
    for i,c in enumerate(CAP):
        a=c[0][1]-.08; b=min(c[-1][2]+.35,CAP[i+1][0][1]-.08 if i+1<len(CAP) else 1e9)
        if a<=t<b: words(o,[(w,s) for w,s,_ in c],525,y,VN,50,MUC if toi else KEM,t,a-.25,b+.25,dim=.55,**(L if toi else dict(sh=.95,blur=8)))
def ycap(t):
    if 41.9<=t<48.1: return 700
    if 52.05<=t<60.3: return 560
    if 75.3<=t<90: return 640 if t<81.7 else 1205
    return 1205
PHU=[(7.0, 13.4), (31.7, 83.5)]
LOGO_HET=85.3
if __name__=='__main__': chay(globals())

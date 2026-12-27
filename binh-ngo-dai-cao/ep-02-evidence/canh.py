from may import *

def bia0():
    im=img('bia'); a=tm('Hai câu',SC,128,520); b=tm('ai cũng thuộc',SC,64,650); a=np.maximum(a,b)
    return stone_text(im,[(sh(a,10),(10,6,4),.75),(a,(252,240,212),1)])
def lat(t,t0,d=.5): # 180 -> 0 độ, có nảy
    u=(t-t0)/d
    if u<=0: return 180.
    return 180*math.exp(-4.2*u)*math.cos(5.2*u) if u<2.2 else 0.
def c0(t):
    o,d=cam('bonvua',t,1.05+.02*t,(.5,.3),.05*t,(-10*(t-1.5),0),flut=5); o=fog(o,d,t,.5,v=40); o=band(o,1000,300,.72); o=dust(o,t,70,sp=60)
    text(o,'Nước nhỏ',CX,765,SC,120,KEM,1.,**D); text(o,'mà dám',CX,905,SC,84,KEM,1.,**D); text(o,'xưng ĐẾ?',CX,990,SC,168,DO,1.,**D); return shift(o,shake(t,1.37,14))
def c1(t):
    u=t-3.4; o,d=cam('bac',t,1.0+.09*u,(.5,.3),.08*u,flut=4); o=mix(o,(16,12,10),.25); hien(o,'Dựa vào đâu?',360,140,KEM,t,3.5,1.2); return cap(o)
def c2(t):
    u=t-4.55; o,d=cam('trai',t,1.05+.03*u,(.45,.5),.04*u,(12*u,0),flut=3); o=flick(o,t); o=dust(o,t,45,sp=40); hien(o,'Bốn cái tên',340,140,VANG,t,bw('bốn',5)); return cap(o)
def c3(t):
    u=t-8.1; o,d=cam('nuisong',t,1.12-.018*u,(.5,.55),-.03*u,(0,24*(u-1.5))); o=fog(o,d,t,.8,v=60,far=.7); o=band(o,420,220,.62,(236,220,190)); head(o,t,8.2,11.3); lines(o,t,[tw(0,5),tw(5,7)],330,108,MUC,8.35,11.35,**L); return o
def c4(t):
    u=t-11.1; o,d=cam('haokiet',t,1.05+.025*u,(.4,.34),.04*u,(-14*u,0),flut=6); o=fog(o,d,t,.6,v=80); o=dust(o,t,90,sp=110); o=band(o,1085,180,.7); lines(o,t,[tw(7,10),tw(10,14)],975,112,KEM,11.25,14.6,**D); return o
def chonen(o,t,t0,y=430,a=1.):
    q=eo(t0-.04,t0+.2,t)*a; text(o,'故',CX,y,HAN,330,DO,q,1.35-.35*q,sh=.95,blur=14); text(o,'Cho nên',CX,y+410,SC,150,KEM,q,1.2-.2*q,**D)
def c5(t): o=nen_da(t,t-14.3,1.35,.45); chonen(o,t,14.52,380); return shift(o,shake(t,14.55,22))
def c6(t):
    u=t-15.6; o,d=cam('bac',t,1.05+.03*u,(.5,.36),.05*u,flut=4); o=fog(o,d,t,.45,(150,146,142),v=50); o=band(o,1085,190,.72); lines(o,t,[tw(16,20),tw(20,23)],975,112,KEM,15.6,18.15,**D); return o
def c7(t):
    u=t-18.0; o,d=cam('khong-dam-len',t,1.28+.03*u,(.5,.75),.05*u,(-10*u,0),flut=3); o=fog(o,d,t,.6,v=60); o=mix(o,(24,16,12),.18); o=band(o,420,240,.55); lines(o,t,[tw(23,27),tw(27,30)],330,112,KEM,18.0,20.75,**D); return o
def c8(t):
    u=t-20.6; o,d=cam('ham-tu',t,1.04+.035*u,(.5,.56),.07*u,(0,10*u),flut=5); o=fog(o,d,t,.5,v=60); o=dust(o,t,60,sp=60); o=band(o,440,230,.25,(236,220,190)); lines(o,t,[tw(30,33),tw(33,37)],330,124,MUC,20.65,23.35,**L); return shift(o,shake(t,21.78,9))
def c9(t):
    u=t-23.2; o,d=cam('bach-dang',t,1.10-.02*u,(.5,.6),-.05*u,(16*(u-1.4),0),flut=5); o=fog(o,d,t,.55,v=60); o=dust(o,t,60,sp=60); o=band(o,440,230,.25,(236,220,190)); lines(o,t,[tw(37,40),tw(40,44)],330,124,MUC,23.25,26.1,**L); return shift(o,shake(t,24.27,16))
def c10(t):
    u=t-25.9; o,d=cam('bia',t,1.10+.02*u,(.513,.45),.03*u); o=fog(o,d,t,.5); o=dust(o,t,60); o=band(o,650,330,.34); lines(o,t,[tw(44,46),tw(46,48),tw(48,50),tw(50,52)],480,112,KEM,25.95,30.1,**D); return o
def c11(t):
    u=t-30.0; o=nen_da(t,u,1.35,.5); text(o,'Để ý hai chữ',CX,300,SC,64,VANG,sm(30.3,30.7,t),**D); chonen(o,t,31.56,400); return shift(cap(o),shake(t,31.58,16))
def c12(t):
    u=t-32.8; o,d=cam('bonvua',t,1.10-.01*u,(.5,.30),-.02*u,(12*(u-1.8),0),flut=5); o=fog(o,d,t,.6,v=40); o=band(o,985,230,.74); text(o,'Câu trước:',CX,800,SC,58,VANG,sm(33.1,33.5,t),**D); a=bw('mỗi',34); lines(o,t,[[(x,y) for x,y,_ in Bw if a-.05<=y<a+.95],[(x,y) for x,y,_ in Bw if a+.95<=y<a+1.7]],890,120,KEM,34.4,99,dim=0,**D); return cap(o)
def c13(t):
    u=t-36.5; o=nen_da(t,u,1.45,.6); text(o,'xưng đế một phương',CX,285,SC,fit('xưng đế một phương',SC,78,780),KEM,sm(36.6,36.9,t),**D); hien(o,'cho nên',400,150,DO,t,37.72,1.35)
    a=bw('bốn',38.8)
    for i,n in enumerate(('Lưu Cung','Triệu Tiết','Toa Đô','Ô Mã')): text(o,n,CX+(-215 if i%2==0 else 215),655+145*(i//2),SC,70,VANG,eo(a+i*.17-.05,a+i*.17+.2,t),**D)
    b=bw('bằng',40); hien(o,'bằng chứng',985,104,KEM,t,b,1.2); return shift(cap(o),shake(t,37.74,14))
def ho(o,t,ten,vai,t1,t2,do_,t3,phu,t4,y=290,col=KEM):
    hien(o,ten,y,146,col,t,t1); text(o,vai,CX,y+185,SC,66,VANG,sm(t2,t2+.25,t),**D); hien(o,do_,y+300,104,DO,t,t3,1.25); text(o,phu,CX,y+445,SC,62,KEM,sm(t4,t4+.25,t),**D)
def c14(t):
    u=t-41.5; o,d=cam('bach-dang',t,1.06+.022*u,(.5,.66),.05*u,(-10*u,0),flut=5); o=fog(o,d,t,.5,v=50); o=band(o,520,400,.66); o=dust(o,t,50); b=bw('thua',45); ho(o,t,'Lưu Cung','vua Nam Hán',41.98,42.65,'thua ở Bạch Đằng',b,'mất cả người con  ·  năm 938',bw('mất',46)); return shift(cap(o),shake(t,b,14))
def c15(t):
    u=t-48.2; o,d=cam('nuisong',t,1.25+.03*u,(.55,.5),.04*u,(0,14*(u-2))); o=fog(o,d,t,.6,v=60,far=.7); o=mix(o,(20,14,10),.30); o=band(o,520,400,.5); b=bw('chặn',50); ho(o,t,'Triệu Tiết','tướng nhà Tống',48.6,49.25,'bị chặn đứng',b,'sông Như Nguyệt, năm 1077',bw('sông',51)); return shift(cap(o),shake(t,b,12))
def c15b(t):
    u=t-52.1; o,d=cam('khong-dam-len',t,1.30+.04*u,(.5,.78),.05*u,(14*u,0),flut=3); o=fog(o,d,t,.8,v=70); o=band(o,440,260,.55); hien(o,'phải rút về',360,140,KEM,t,bw('rút',52)); return cap(o,1225,80,.6)
def c16(t):
    u=t-53.7; o,d=cam('ham-tu',t,1.25+.03*u,(.5,.5),.06*u,(12*(u-1.4),0),flut=5); o=mix(o,(16,10,8),.48); o=dust(o,t,60); hien(o,'Toa Đô',300,140,KEM,t,54.08); hien(o,'Ô Mã Nhi',470,140,KEM,t,54.66); text(o,'tướng nhà Nguyên',CX,660,SC,70,VANG,sm(55.4,55.7,t),**D); return cap(o)
def c17(t):
    u=t-56.6; o,d=cam('bac',t,1.04+.05*u,(.5,.36),.07*u,flut=4); o=fog(o,d,t,.45,(150,146,142),v=60); o=mix(o,(16,12,10),.25); o=band(o,460,260,.5); hien(o,'Nhà Nguyên',320,132,KEM,t,56.78); hien(o,'nuốt trọn Trung Hoa',500,88,DO,t,bw('nuốt',57),1.2); return cap(o)
def c18(t):
    u=t-59.3; o,d=cam('ao-ngu',t,1.08+.03*u,(.5,.6),.05*u,flut=1.6); hien(o,'Toa Đô',290,120,KEM,t,59.55); hien(o,'bỏ mạng',440,120,DO,t,bw('bỏ',60),1.25); text(o,'Tây Kết, năm 1285',CX,600,SC,56,VANG,sm(60.7,60.9,t),**D); return o
def c18b(t):
    u=t-61.05; o,d=cam('bi-bat',t,1.05+.04*u,(.5,.42),.05*u,(-10*u,0),flut=3); o=fog(o,d,t,.5,v=45); hien(o,'Ô Mã Nhi',285,120,MUC,t,61.1,1.,SC,1.,820,**L); hien(o,'bị bắt',435,120,SON,t,bw('bắt',61.5),1.25,SC,1.,820,**L); text(o,'Bạch Đằng, năm 1288',CX,600,SC,56,MUC,sm(61.95,62.15,t),**L); return cap(o)
TR=[('Nam Hán','938',63.36),('Tống','1077',64.56),('Nguyên','1285 · 1288',65.58)]
def bang(o,t,y,dy,gach,al=1.):
    for i,(n,nam,t0) in enumerate(TR):
        q=eo(t0-.05,t0+.2,t)*al; yy=y+i*dy; text(o,n,CX-150,yy,SC,116,KEM,q,1.2-.2*eo(t0-.05,t0+.2,t),**D); text(o,nam,CX+245,yy+44,SC,56,VANG,q,**D); strike(o,CX-455,yy-38,sm(gach[i],gach[i]+.3,t),.60*al)
def c19(t):
    u=t-62.8; o=nen_da(t,u,1.45,.58); bang(o,t,330,215,(68.85,69.3,69.75)); hien(o,'không ở lại được',1010,88,KEM,t,69.85,1.15); s_=(0,0)
    for x,g in ((63.4,8),(64.56,8),(65.58,8),(69.78,18)):
        if 0<=t-x<.7: s_=shake(t,x,g)
    return shift(cap(o),s_)
def biade():
    im=img('bia'); m=tm('帝',HAN,430,900); return stone_text(im,[(sh(m,12),(10,6,4),.8),(m,(200,34,20),1)])
def c20(t):
    u=t-71.0; o,d=cam('bia',t,1.08+.03*u,(.513,.44),.05*u,(8*math.sin(u),0),src=S('bd',biade)); o=fog(o,d,t,.5); o=dust(o,t,90); o=band(o,370,150,.55); text(o,'không phải xin mà có',CX,335,SC,fit('không phải xin mà có',SC,90,800),KEM,sm(72.3,72.7,t),**D); return shift(cap(o),shake(t,71.35,10))
def c20b(t):
    u=t-74.2; o,d=cam('haokiet',t,1.05+.03*u,(.36,.34),.05*u,(-12*u,0),flut=6); o=fog(o,d,t,.5,v=90); o=dust(o,t,120,sp=140); o=band(o,980,230,.72); hien(o,'viết bằng',840,96,KEM,t,74.65); hien(o,'những trận thắng',965,118,DO,t,bw('trận',75),1.15); return cap(o)
def c21(t):
    u=t-77.0; o=nen_da(t,u,1.45,.6); text(o,'Năm 1428',CX,262,SC,70,VANG,sm(77.7,78.1,t),**D); bang(o,t,385,165,(0,0,0),sm(77.0,77.4,t)*(1-.45*sm(82.5,82.8,t))); y=900; q=eo(82.72,82.95,t)
    if t<82.75: a=sm(80.4,80.8,t); w=int(300*a); cv2.line(o,(CX-w,y+115),(CX+w,y+115),VANG,4,cv2.LINE_AA)
    text(o,'Nhà Minh',CX,y,SC,170,KEM,q,1.45-.45*q,**D); strike(o,CX-440,y-8,sm(83.15,83.5,t),.66); return shift(cap(o),shake(t,82.76,24))
def xam():
    im=img('nuisong').astype(np.float32); g=im@np.array([.3,.59,.11],np.float32); r=cv2.GaussianBlur(np.clip((im[...,0]-im[...,1]-34)/26,0,1),(0,0),2.2)[...,None]
    a=np.stack([g*.46,g*.43,g*.43],2); b=np.stack([g*.92+18,g*.16,g*.12],2); return (a*(1-r)+b*r).clip(0,255).astype(np.uint8)
def c22(t):
    u=t-84.3; o,d=cam('nuisong',t,1.10+.018*u,(.55,.55),.04*u,(-6*u,8*u),src=S('xam',xam)); o=fog(o,d,t,.75,(92,80,76),v=60,far=.8); o=band(o,480,330,.55); o=dust(o,t,150,(255,120,50),sp=120)
    text(o,'Tập 3',CX,275,SC,84,VANG,sm(84.8,85.2,t),**D); a=bw('hai',87); hien(o,'20 năm',390,210,DO,t,a,1.35); text(o,'nhà Minh xâm lược',CX,650,SC,fit('nhà Minh xâm lược',SC,92,800),KEM,sm(bw('nhà',87.5),bw('nhà',87.5)+.3,t),**D); text(o,'1407 – 1427',CX,785,SC,62,(210,204,196),sm(88.5,88.8,t),**D)
    return shift(cap(o),shake(t,a,16))
def ycap(t):
    if t<3.4: return 1262
    if 59.3<=t<61.05: return 700
    return 1205
phu_de("""Nước nhỏ,|mà dám xưng đế,|ngang hàng với phương Bắc.|Dựa vào đâu?|Nguyễn Trãi trả lời,|bằng bốn cái tên.|Nghe nhé.|Để ý hai chữ:|cho nên.|Câu trước, ông vừa viết:|mỗi bên xưng đế một phương.|Câu sau là:|cho nên.|Bốn cái tên này,|chính là bằng chứng.|Lưu Cung, vua Nam Hán.|Sai con mang thuyền sang.|Thua ở Bạch Đằng,|mất luôn người con.|Triệu Tiết, tướng nhà Tống.|Bị Lý Thường Kiệt chặn|ở sông Như Nguyệt,|rồi phải rút về.|Toa Đô, Ô Mã Nhi,|tướng nhà Nguyên.|Nhà Nguyên khi ấy,|đã nuốt trọn Trung Hoa.|Sang đây,|một người bỏ mạng,|một người bị bắt.|Nam Hán.|Tống.|Nguyên.|Triều nào cũng từng sang.|Không triều nào ở lại được.|Nên chữ đế ấy,|không phải xin mà có.|Nó được viết,|bằng những trận thắng.|Và năm một nghìn bốn trăm hai mươi tám,|danh sách ấy,|vừa thêm một cái tên nữa.|Nhà Minh.|Ở phần đến,|chúng ta sẽ biết:|hai mươi năm|nhà Minh xâm lược,|thảm khốc như thế nào.""",{39:(2,9,'1428,')})
SH_=[(0,c0),(3.4,c1),(4.55,c2),(8.1,c3),(11.1,c4),(14.3,c5),(15.6,c6),(18.0,c7),(20.6,c8),(23.2,c9),(25.9,c10),(30.0,c11),(32.8,c12),(36.5,c13),(41.5,c14),(48.2,c15),(52.1,c15b),(53.7,c16),(56.6,c17),(59.3,c18),(61.05,c18b),(62.8,c19),(71.0,c20),(74.2,c20b),(77.0,c21),(84.3,c22),(91.0,lambda t: chu_ky(t,91.0)),(DUR,None)]
LOANG={8.1:.3,11.1:.25,18.0:.22,20.6:.22,25.9:.25,30.0:.2,32.8:.25,36.5:.22,41.5:.28,48.2:.28,53.7:.25,59.3:.2,62.8:.25,71.0:.28,77.0:.28,84.3:.3,91.0:.32}
PHU=[(2.0, 8.1), (30.0, 90.9)]
LOGO_HET=91.0
if __name__=='__main__': chay(globals())

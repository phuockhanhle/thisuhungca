"""Tập 7: hình là khung 3D vẽ sẵn (out/3d/khung), file này chỉ phủ chữ, phụ đề, logo."""
from may import *
import json
from tl import cue,T0,B0

BO=json.loads(Path("out/3d/canh.json").read_text())["canh"]; KHUNG=Path("out/3d/khung"); CUOI=round(json.loads(Path("out/3d/canh.json").read_text())["thoi_luong"]*FPS)-2; TAM=json.loads(Path("out/3d/tam.json").read_text())
def p3(t):
    """khung 3D ở giây t"""
    c=next((c for c in BO if t<c["den"]),BO[-1])
    import may
    if may.ANH_NK is not None: may.ANH_NK.add(c["anh"])
    im=cv2.imread(str(KHUNG/f"{min(int(t*FPS+.002),CUOI):05d}.jpg"))
    if im is None:
        assert sys.argv[1]!="xuat",f"thiếu khung 3D ở giây {t:.2f}: chạy ve3d.py het"
        return cv2.resize(cv2.imread(f"out/3d/images/{c['anh']}.jpg"),(W,H))[:,:,::-1].copy()
    # cảnh đêm: nâng trung độ theo độ sáng của chính khung hình, liền mạch qua chỗ chuyển cảnh; vùng đen vẫn đen
    m=cv2.resize(im,(27,48),interpolation=cv2.INTER_AREA).mean()/255; g=.70+.30*min(1.,m/.34)
    return cv2.LUT(im,(255*(np.arange(256)/255)**g).clip(0,255).astype(np.uint8))[:,:,::-1].copy()
if sys.argv[1:2]==["xuat"]: assert not TAM["thieu"],f"còn thiếu ảnh: {TAM['thieu']}"

H1=cue("Lê Lợi còn một"); H2=cue("Con ngựa ông")
B_KEP=cue("đánh kẹp"); B_VAY=cue("Bị vây bốn mặt"); B_NOI=cue("ông bảo quân sĩ"); B_CHET=cue("đất chết"); B_S=cue("Đánh nhanh thì sống"); B_C2=cue("Không đánh nhanh"); B_MAT=cue("ông rơi nước mắt",cuoi=True)
B_VE=cue("rút về núi"); B_LS=cue("Linh Sơn",B_VE); B_AN=cue("Hơn hai tháng",B_VE); B_VOI=cue("Ông cho giết"); B_4=cue("bốn con voi"); B_NGUA=cue("Rồi tới con ngựa"); B_CN=cue("con ngựa của mình",B_NGUA); B_MINH=cue("con ngựa của mình",B_NGUA,True); B_CHIA=cue("Chia cho quân sĩ")
B_TRON=cue("Vẫn có người"); B_BO=cue("bỏ trốn"); B_HOA=cue("Rồi ông giả"); B_GH=cue("giả làm hòa"); CH=cue("Những ngày đói"); CH_7=cue("đúng bảy chữ"); CH7=cue("Khi Linh Sơn",CH); MOC=cue("Bốn năm sau"); M_P=cue("chờ một tiếng pháo"); M_Q=cue("Để làm gì")
NGAY=dict(shc=(240,218,182),sh=.88,blur=11); DEM=dict(sh=.95,blur=12); SONB=(150,34,20)
def chu(o,t,txt,y,size,a,col=KEM,dem=True,big=1.12): hien(o,txt,y,size,col,t,a,big,**(DEM if dem else NGAY))

# ---------- hook
def h0(t):
    o=band(p3(t),440,230,.34); q=1.06-.06*eo(0,.5,t); al=1-sm(H1-.35,H1,t)
    text(o,"Hết lương",CX,300,SC,136,KEM,al,q,**DEM); text(o,"hơn hai tháng",CX,452,SC,104,VANG,al,q,**DEM)
    return cap(shift(o,shake(t,0,8)),a=.36*sm(H1-.3,H1,t))
def h1(t):
    o=band(p3(t),330,190,.30); hien(o,"Con ngựa ông vẫn cưỡi",300,92,VANG,t,H2,1.12,**DEM); return o

# ---------- xướng: (đêm?, dải nền, cụm nhấn, màu nhấn, y)
XUONG=[(1,.34,"quân thù ngang dọc,",VANG,352),(0,.36,None,None,318),(0,.36,"Linh Sơn",SONB,318),(1,.24,"quân không một đội.",VANG,318),(1,.24,"mệnh lớn,",VANG,318),(0,.32,"khắc phục gian nan.",SONB,318)]
def poem(i):
    dem,nen,cum,mau,y=XUONG[i]
    def f(t):
        a=T0[i]-(.1 if i else 0); b=T0[i+1]-.1 if i+1<len(T0) else B0-.25
        rows=[tw(*r) for r in DONG[i]]
        if cum: rows=to_mau(rows,cum,mau)
        o=band(p3(t),y+110,200,nen,(12,8,6) if dem else (238,214,178))
        lines(o,t,rows,y,106,KEM if dem else MUC,a,b+.05,gap=1.22,mw=820,dim=.34,**(DEM if dem else NGAY))
        if i==0: text(o,"Bình Ngô đại cáo  ·  Nguyễn Trãi",CX,280,SC,44,KEM,sm(a,a+.4,t)*(1-sm(b-.4,b,t)),**DEM)
        return o
    return f

# ---------- bình
def canh(*ds,rung=None,nen=.30,het=None,lx=0.):
    """ds: (chữ, y, cỡ, giây hiện, màu, đêm)"""
    dem=any(d[5] for d in ds) if ds else False; ys=[d[1] for d in ds]
    def f(t):
        o=p3(t); al=1-sm(het-.35,het,t) if het else 1.
        if ds and al>.01:
            o=band(o,(min(ys)+max(ys))/2+60,200,nen*al*sm(min(d[3] for d in ds)-.3,min(d[3] for d in ds),t),(12,8,6) if dem else (238,214,178))
            for x,y,s,a,col,d in ds: hien(o,x,y,s,col,t,a,1.12,al=al,**(DEM if d else NGAY))
        o=cap(o,a=lx if lx else .5); return shift(o,shake(t,rung,11)) if rung else o
    return f
b0=canh(("Mùa đông 1422",306,104,B0+.35,KEM,1),("Bị đánh kẹp hai đầu",436,84,B_KEP,VANG,1))
b1=canh(("Đất chết",312,150,B_CHET,VANG,1),rung=B_CHET,het=B_MAT-.6)
b2=canh(("Linh Sơn",312,128,B_LS,SONB,0))
b3=canh(("Hơn hai tháng",308,104,B_AN,KEM,1),("rễ rau và măng",436,88,cue("rễ rau"),VANG,1))
b4=canh(("Bốn con voi",312,116,B_4,SONB,0))
def b5(t):
    o=band(p3(t),330,180,.26*(1-sm(B_MINH+.5,B_MINH+1.,t))); hien(o,"Con ngựa của mình",304,100,VANG,t,B_CN,1.12,al=1-sm(B_MINH+.45,B_MINH+1.,t),**DEM)
    return cap(o,a=.5*(1-sm(B_MINH+.1,B_MINH+.5,t)))
b6=canh(); b7=canh(("Có người bỏ trốn",312,92,B_BO,KEM,1)); b8=canh(("Giả làm hòa",312,112,B_GH,SONB,0))

# ---------- chốt: đúng bảy chữ, từng chữ sáng lên như than hồng
i7=next(i for i,(w,s,_) in enumerate(Bw) if abs(s-CH7)<1e-6); BAY=[[(w,s) for w,s,_ in Bw[a:b]] for a,b in ((i7,i7+3),(i7+3,i7+7))]
def c0(t):
    o=p3(t); hien(o,"Đúng bảy chữ",300,84,KEM,t,CH_7,1.1,al=1-sm(CH7-.4,CH7-.1,t),**DEM)
    if t<CH7-.3: return cap(o)
    o=band(o,410,240,.40*sm(CH7-.3,CH7,t))
    for r,ws in enumerate(BAY):
        co=fit(" ".join(w for w,_ in ws),SC,(140,120)[r],840); f=F(SC,co); sp=f.getlength(" "); L=[f.getlength(w) for w,_ in ws]; x=CX-(sum(L)+sp*(len(ws)-1))/2; y=296+r*176
        for (w,s),l in zip(ws,L):
            q=eo(s-.05,s+.25,t); nong=math.exp(-max(0,t-s)*1.6); th=.93+.07*math.sin(t*6.+x*.02)
            col=tuple(int(v) for v in np.clip(np.array(VANG)*(1-nong)*th+np.array((255,236,196))*nong,0,255)); c,a,p,_=spr(w,SC,co,col,sh=.9,shc=(120,38,10) if nong>.03 else (20,10,6),blur=14); paste(o,c,a,x-p,y-p,q); x+=l+sp
    return o
def m0(t):
    o=band(p3(t),420,220,.34*sm(MOC-.3,MOC,t)); hien(o,"Bốn năm sau",306,104,KEM,t,MOC,1.1,al=1-sm(M_P-.4,M_P-.1,t),**DEM)
    hien(o,"Chờ một tiếng pháo",306,96,VANG,t,M_P,1.12,**DEM); hien(o,"Để làm gì?",436,112,KEM,t,M_Q,1.25,**DEM)
    return shift(cap(o,a=.5*(1-sm(M_Q-.2,M_Q+.1,t))),shake(t,M_Q,9))

SH_=[(0,h0),(H2-.25,h1)]+[(T0[i]-(.35 if i==0 else .1),poem(i)) for i in range(6)]+[(B0-.2,b0),(B_NOI-.15,b1),(B_MAT+.6,b2),(B_AN-.15,b3),(B_VOI-.15,b4),(B_NGUA-.2,b5),(B_CHIA-.2,b6),(B_TRON-.15,b7),(B_HOA-.15,b8),(CH-.2,c0),(MOC-.15,m0),(KET,lambda t:chu_ky(t,KET)),(DUR,None)]
assert all(a[0]<b[0] for a,b in zip(SH_,SH_[1:]))
LOANG={KET:.24}
PHU=[(H1-.1,H2-.1),(B0-.1,CH7-.1),(MOC-.1,M_Q-.05)]
LOGO_HET=KET
phu_de("""Quân hết lương,|đã hơn hai tháng.|Lê Lợi còn một con ngựa.|Con ngựa ông vẫn cưỡi.|Cuối năm một nghìn bốn trăm hai mươi hai.|Quân Minh, quân Ai Lao,|đánh kẹp hai đầu.|Bị vây bốn mặt,|ông bảo quân sĩ:|Đây là đất chết.|Đánh nhanh thì sống.|Không đánh nhanh, thì chết.|Nói xong,|ông rơi nước mắt.|Họ đánh lui được giặc,|rút về núi Linh Sơn.|Rồi lương cạn.|Hơn hai tháng,|cả đạo quân|ăn rễ rau, và măng.|Ông cho giết bốn con voi.|Rồi tới con ngựa của mình.|Chia cho quân sĩ.|Vẫn có người bỏ trốn.|Bắt được, ông chém.|Sử không giấu chuyện ấy.|Rồi ông giả làm hòa với giặc,|để quân được nghỉ.|Những ngày đói ấy,|Nguyễn Trãi gói lại,|trong đúng bảy chữ:|Khi Linh Sơn,|lương hết mấy tuần.|Bốn năm sau,|đạo quân từng đói ấy,|nằm im trong đêm,|chờ một tiếng pháo.|Để làm gì?""",sua={4:(2,9,"1422.")})
if __name__=="__main__": chay(globals())

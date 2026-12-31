"""Tập 8: hình là khung 3D vẽ sẵn (out/3d/khung), file này chỉ phủ chữ, phụ đề, logo."""
from may import *
import json
from tl import *

J=json.loads(Path("out/3d/canh.json").read_text()); BO=J["canh"]; KHUNG=Path("out/3d/khung"); CUOI=round(J["thoi_luong"]*FPS)-2
def p3(t):
    """khung 3D ở giây t"""
    c=next((c for c in BO if t<c["den"]),BO[-1])
    import may
    if may.ANH_NK is not None: may.ANH_NK.add(c["anh"])
    im=cv2.imread(str(KHUNG/f"{min(int(t*FPS+.002),CUOI):05d}.jpg"))
    if im is None:
        assert sys.argv[1]!="xuat",f"thiếu khung 3D ở giây {t:.2f}: chạy ve3d.py het"
        return cv2.resize(cv2.imread(f"out/3d/images/{c['anh']}.jpg"),(W,H))[:,:,::-1].copy()
    # cảnh đêm: nâng trung độ theo độ sáng của chính khung hình; vùng đen vẫn đen
    m=cv2.resize(im,(27,48),interpolation=cv2.INTER_AREA).mean()/255; g=.70+.30*min(1.,m/.34)
    return cv2.LUT(im,(255*(np.arange(256)/255)**g).clip(0,255).astype(np.uint8))[:,:,::-1].copy()

NGAY=dict(shc=(240,218,182),sh=.88,blur=11); DEM=dict(sh=.95,blur=12); SONB=(150,34,20); TOI=(12,8,6); SANG=(238,214,178)

def hoi(o,t,a,so,ten):
    """tên hồi: hiện 2,6 giây rồi lùi"""
    al=sm(a,a+.35,t)*(1-sm(a+2.3,a+2.7,t))
    if al>.01: o=band(o,330,170,.42*al,TOI); text(o,so,CX,262,SC,50,VANG,al,**DEM); text(o,ten,CX,346,SC,fit(ten,SC,112,840),KEM,al,1.06-.06*eo(a,a+.6,t),**DEM)
    return o
def canh(*ds,rung=None,nen=.30,lx=0.,truoc=None):
    """ds: (chữ, y, cỡ, giây hiện, màu, đêm[, giây tắt])"""
    def f(t):
        o=p3(t)
        if truoc: o=truoc(o,t)
        for d in ds:
            x,y,s,a,col,dem=d[:6]; al=1-sm(d[6]-.3,d[6],t) if len(d)>6 else 1.; q=al*sm(a-.25,a+.05,t)
            if q>.01: o=band(o,y+s*.62,s*1.15,nen*q,TOI if dem else SANG)
        for d in ds:
            x,y,s,a,col,dem=d[:6]; al=1-sm(d[6]-.3,d[6],t) if len(d)>6 else 1.
            if t>a-.06 and al>.01: hien(o,x,y,s,col,t,a,1.12,al=al,**(DEM if dem else NGAY))
        o=cap(o,a=lx if lx else .5); return shift(o,shake(t,rung,11)) if rung else o
    return f

# ---------- hook
def h0(t):
    o=band(p3(t),410,220,.36); q=1.05-.05*eo(0,.5,t); al=1-sm(H2-.4,H2-.05,t)
    text(o,"Mấy nghìn người",CX,300,SC,102,KEM,al,q,**DEM); text(o,"chờ một tiếng pháo",CX,428,SC,88,VANG,al,q,**DEM)
    return cap(shift(o,shake(t,0,8)),a=.36)
h1=canh(("Ám hiệu của giặc",308,108,cue("ám hiệu"),VANG,1),nen=.34)

# ---------- kể
def poem(i):
    dem,nen,cum,mau,y,s=XUONG[i]
    def f(t):
        a=T0[i]-(0 if i in (0,2) else .1); b=T0[i+1]-(0 if i==1 else .1) if i+1<len(T0) else TA+.45
        rows=[tw(*r) for r in DONG[i]]
        if cum: rows=to_mau(rows,cum,mau)
        o=band(p3(t),y+(110 if len(rows)<3 else 165),200 if len(rows)<3 else 260,nen,TOI if dem else SANG)
        lines(o,t,rows,y,s,KEM if dem else MUC,a,b+.05,gap=1.22,mw=840,dim=.34,**(DEM if dem else NGAY))
        if i==0: text(o,"Bình Ngô đại cáo  ·  Nguyễn Trãi",CX,968,SC,46,KEM,sm(a,a+.4,t)*(1-sm(b-.4,b,t)),**DEM)
        return shift(o,shake(t,T0[2]+1.05,8)) if i==2 else o
    return f
# (đêm?, dải nền, cụm nhấn, màu nhấn, y, cỡ)
XUONG=[(1,.46,"đại nghĩa",VANG,1040,108),(1,.46,"chí nhân",VANG,1040,108),(1,.42,"sấm vang chớp giật,",VANG,318,108),(0,.44,"trúc chẻ tro bay.",SONB,318,108),(0,.44,"đã hăng,",SONB,318,112),
 (1,.46,"mất vía,",VANG,318,104),(1,.50,"cầu thoát thân.",VANG,318,104),(0,.36,"Tây Kinh",SONB,296,100),(0,.36,"Đông Đô",SONB,296,100),(0,.36,"Ninh Kiều",SONB,296,112),(0,.36,"Tốt Động",SONB,296,112)]

k_10=canh(("Mười vạn quân",300,124,V_10+.75,SONB,0),truoc=lambda o,t:hoi(o,t,V1-.05,"Mùa đông 1426","Vương Thông"))
k_3=canh(("Ba đường cùng tiến",304,96,V_3+.1,KEM,1))
k_lt=canh(("Lý Triện",300,132,cue("Lý Triện",V_LT),VANG,1),("vài nghìn quân",448,84,cue("vài nghìn quân"),KEM,1))
e_1=canh(("Giấu voi trong đồng",304,92,cue("giấu voi"),KEM,1))
e_sa=canh(("Sa xuống ruộng lầy",304,96,cue("sa xuống"),KEM,1))
e_xo=canh(("Voi xông ra!",296,136,E_XO+.1,SONB,0,E_VO-.25),("Vỡ trận",290,160,E_VO,SONB,0),rung=E_XO)
e_2=canh(("Giặc dùng lại mẹo ấy",304,88,cue("dùng lại"),SONB,0,cue("Chúng vứt")-.1),("Vứt khiên, giả thua",304,92,cue("Chúng vứt"),SONB,0))
e_gi=canh(); e_ch=canh(("Chông sắt",296,146,E_CS,VANG,1),rung=E_CS)
e_lui=canh(("Lui về Cao Bộ",304,104,cue("lui về"),KEM,1))
d_1=canh(("Đinh Lễ  ·  Nguyễn Xí",304,88,D1+.05,KEM,1)); d_3=canh(("3.000 quân, 2 con voi",304,88,D_3,VANG,1),("đi ngay trong đêm",428,76,cue("đi ngay"),KEM,1))
d_dt=canh(("Bắt được do thám",304,92,cue("bắt được"),KEM,1,D_KH+.35),("Hai mặt cùng đánh",304,96,cue("hai mặt"),VANG,1))
d_kr=canh(("Không ai rút lui",985,104,D_KR,KEM,1),nen=.42); d_ng=canh(("Nghe pháo thì nằm im",304,88,D_NG,VANG,1))
def phao(t):
    o=p3(t); al=1-sm(NO-.3,NO-.05,t); o=band(o,370,170,.30*al*sm(P1+.3,P1+.6,t),TOI)
    if t<NO: hien(o,"Canh năm",300,124,KEM,t,cue("Canh năm",P1),1.1,al=al,**DEM)
    return shift(cap(o,a=.5*(1-sm(NO-.2,NO,t))),shake(t,NO,26))
def im(t):
    o=p3(t); hien(o,"Không một ai nhúc nhích",304,88,KEM,t,P_IM,1.04,**DEM); return cap(o,a=.5*sm(P_IM-.3,P_IM,t))
g_1=canh(("Vương Thông",300,116,G1+.1,SONB,0)); g_qs=canh(("Cả đại quân qua sông",304,90,G_QS+.1,KEM,1))
g_th=canh(("“E có phục binh”",975,108,cue("e có phục binh"),VANG,1),("Thượng thư Trần Hiệp",995,80,cue("Thượng thư"),KEM,1,cue("e có phục binh")-.1),nen=.42); g_kn=canh(("Không nghe",300,132,cue("không nghe",G_KN),VANG,1))
g_m=canh(("Trời mưa, đường lầy",304,96,cue("Trời mưa"),KEM,1)); g_ng=canh(("Hàng ngũ rối tung",304,96,cue("hàng ngũ"),KEM,1))
def g_co(t):
    o=p3(t); hien(o,"Cánh đồng cỏ lay động",330,86,KEM,t,cue("cánh đồng",G_CO),1.02,al=1-sm(X_T-.5,X_T-.2,t),**DEM); return cap(o,a=.5*(1-sm(X_T-.9,X_T-.6,t)))
DAP=(255*np.clip((np.arange(256)/255)**.80*1.14,0,1)).astype(np.uint8)      # bừng sáng lúc phục binh đứng dậy
def dap(ds,c,rg=16):
    """c: giây cắt cảnh (loé, rung); ds: (chữ, y, cỡ, giây đọc tới, màu)"""
    def f(t):
        o=cv2.LUT(p3(t),DAP); q=math.exp(-max(0,t-c)*7); o=cv2.addWeighted(o,1+.35*q,o,0,14*q)
        for chu,y,co,a,mau in ds: o=band(o,y+co*.6,170,.36*sm(a-.12,a+.05,t),TOI)
        for chu,y,co,a,mau in ds: hien(o,chu,y,co,mau,t,a,1.2,**DEM)
        return shift(o,shake(t,c,rg))
    return f
x_t=dap([("Tốt Động",300,150,cue("Tốt Động",X_T),VANG)],X_T,20); x_c=dap([("Tốt Động",300,150,cue("Tốt Động",X_T),VANG),("Chúc Động",470,150,cue("Chúc Động",X_T),VANG)],X_C,8); x_d=dap([("Phục binh bốn phía",300,92,cue("bốn phía",X_T),KEM),("tràn ra đánh giặc",424,104,X_TR,VANG)],X_D,14)

# ---------- bình, chốt, móc
s_1=canh(("Nước sông không chảy",304,88,cue("không chảy"),SONB,0,S_TT-.05),("Đại Việt sử ký toàn thư",304,80,cue("Toàn thư chép"),SONB,0))
s_m=canh(("Minh sử",290,84,S_M+.1,MUC,0),("2 đến 3 vạn người",404,100,cue("chết hai ba"),SONB,0))
s_vt=canh(("Đóng chặt cửa thành",304,92,cue("đóng chặt"),KEM,1)); s_ht=canh(("Hôm trước: đi tìm mà đánh",304,76,S_HT+.1,SONB,0)); s_hs=canh(("Hôm sau: ngồi đợi cứu",304,84,S_HS+.1,KEM,1))
c_1=canh(("Bốn năm trước",304,100,C1+.05,KEM,1),("bị vây giữa núi",432,84,cue("bị vây giữa"),VANG,1))
def c_2(t):
    o=band(p3(t),420,240,.30*sm(C2-.2,C2+.1,t),TOI); hien(o,"Từ sáng hôm ấy",288,76,KEM,t,C2,1.05,**DEM); hien(o,"kẻ bị vây",384,124,KEM,t,cue("kẻ bị vây",C2),1.1,**DEM); hien(o,"là giặc.",532,150,VANG,t,C_G,1.35,**DEM); return shift(cap(o,a=.5*(1-sm(C2-.4,C2-.2,t))),shake(t,C_G,16))
def m_1(t):
    o=p3(t); al=1-sm(M_M-.4,M_M-.1,t); o=band(o,380,200,.36,SANG)
    hien(o,"Không gọi là tướng",304,92,MUC,t,cue("không gọi"),1.08,al=al,**NGAY); hien(o,"Con mọt",292,168,SONB,t,M_M+.15,1.3,**NGAY); hien(o,"Xem tiếp ở tập 9",548,56,MUC,t,cue("của nước mình"),1.,**NGAY); return shift(cap(o),shake(t,M_M+.15,9))

SH_=[(0,h0),(H2-.2,h1),(V1-.3,k_10),(V_3-.2,k_3),(V_LT-.15,k_lt),(E1-.2,e_1),(E_SA-.12,e_sa),(E_XO-.1,e_xo),(E2-.2,e_2),(E_DU-.1,e_gi),(E_CH-.45,e_ch),(E_LUI-.2,e_lui),(D1-.15,d_1),(D_3-.1,d_3),(D_DT-.15,d_dt),(D_KR-.2,d_kr),(D_NG-.25,d_ng),
 (P1-.3,phao),(NO+2.0,im),(G1-.3,g_1),(G_QS-.1,g_qs),(G_TH-.15,g_th),(G_KN-.15,g_kn),(G_M-.25,g_m),(G_NG-.1,g_ng),(G_CO-.45,g_co),(X_T-.06,x_t),(X_C-.05,x_c),(X_D-.06,x_d)]
SH_+=[(T0[i]-(.3 if i==0 else -.02 if i==2 else .1),poem(i)) for i in range(11)]
SH_+=[(B0-.1,s_1),(S_M-.2,s_m),(S_VT-.2,s_vt),(S_HT-.15,s_ht),(S_HS-.2,s_hs),(C1-.2,c_1),(C2-.2,c_2),(M1-.3,m_1),(KET,lambda t:chu_ky(t,KET)),(DUR,None)]
assert all(a[0]<b[0] for a,b in zip(SH_,SH_[1:])),[(a[0],b[0]) for a,b in zip(SH_,SH_[1:]) if a[0]>=b[0]]
LOANG={KET:.24}
PHU=[(0,X_T-.15),(B0-.1,C2-.1),(M1-.1,KET-.05)]
LOGO_HET=KET
phu_de("""Canh năm,|mấy nghìn người|nằm im trong đêm,|chờ một tiếng pháo.|Tiếng pháo ấy|vốn là ám hiệu của giặc.|Mùa đông năm|một nghìn bốn trăm hai mươi sáu,|Vương Thông, tổng binh nhà Minh,|dẫn mười vạn quân|ra khỏi Đông Quan.|Quân chia ba đường,|trại nối trại mấy chục dặm.|Đứng chắn trước họ|là Lý Triện, với vài nghìn quân.|Trận đầu,|ông giấu voi trong đồng,|cho quân giả thua mà chạy.|Giặc đuổi theo,|sa xuống ruộng lầy.|Voi xông ra,|cánh quân thứ nhất vỡ trận.|Trận sau,|giặc dùng lại đúng mẹo ấy.|Chúng vứt khiên,|giả thua mà chạy.|Voi ta đuổi theo,|giẫm lên khiên,|mà trong khiên là chông sắt.|Lý Triện phải lui về Cao Bộ,|sai người đi gọi cứu.|Đinh Lễ và Nguyễn Xí|nhận được tin,|đem ba nghìn quân và hai con voi|đi ngay trong đêm.|Vừa tới nơi,|họ bắt được một tên do thám.|Hắn khai|quân Minh đang vòng ra sau lưng,|hễ pháo nổ|thì hai mặt cùng đánh.|Không ai rút lui.|Chỉ có một lệnh truyền xuống,|nghe pháo thì nằm im.|Canh năm,|Đinh Lễ tự cho nổ pháo.|Không một ai nhúc nhích.|Vương Thông nghe,|tưởng quân mình đã tới nơi,|thúc cả đại quân qua sông.|Thượng thư Trần Hiệp can rằng|đất này hiểm,|e có phục binh,|nhưng Vương Thông không nghe.|Trời mưa, đường lầy,|người ngựa lún trong bùn,|hàng ngũ rối tung.|Rồi cả cánh đồng cỏ|lay động.|Từ Tốt Động tới Chúc Động,|bốn phía phục binh|tràn ra đánh giặc.|Sông Ninh Kiều hôm ấy|nghẽn lại, không chảy được.|Đó không phải lời thơ,|Toàn thư chép như vậy.|Sử nhà Minh cũng ghi|quân vỡ,|chết hai ba vạn người.|Vương Thông bị thương,|chạy về Đông Quan,|đóng chặt cửa thành.|Hôm trước,|ông ta đi tìm nghĩa quân mà đánh.|Hôm sau,|ông ta ngồi trong thành|đợi người tới cứu.|Bốn năm trước,|nghĩa quân bị vây giữa núi,|ăn rễ rau mà sống.|Từ sáng hôm ấy,|kẻ bị vây là giặc.|Trong số giặc chết hôm ấy,|có một kẻ|Nguyễn Trãi không gọi là tướng.|Ông gọi hắn là con mọt.|Hắn đã gặm những gì|của nước mình?""",sua={7:(0,7,"1426.")})
if __name__=="__main__": chay(globals())

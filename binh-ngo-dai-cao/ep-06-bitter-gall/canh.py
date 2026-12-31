"""Bản dựng 2: hình là khung 3D vẽ sẵn từ canh3d.py (out/3d/khung), file này chỉ phủ chữ, phụ đề, logo."""
from may import *
import json
from tl import cue,T0,B0

BO=json.loads(Path("out/3d/canh.json").read_text())["canh"]; KHUNG=Path("out/3d/khung")
def p3(t):
    """khung 3D ở giây t"""
    c=next((c for c in BO if t<c["den"]),BO[-1])
    import may
    if may.ANH_NK is not None: may.ANH_NK.add(c["anh"])
    f=KHUNG/f"{int(t*FPS+.002):05d}.jpg"
    im=cv2.imread(str(f))
    if im is None:
        assert sys.argv[1]!="xuat",f"thiếu khung 3D {f}"
        return cv2.resize(img(c["anh"]),(W,H))
    return im[:,:,::-1].copy()

H_Q=cue("Nhưng người nếm mật"); H_LAST=cue("là vua nước nào",H_Q)
B_K=cue("Câu Tiễn"); B_C=cue("Thua vua Ngô",B_K); B_S=cue("Sử ký chép",B_C); B_N=cue("Mỗi bữa ăn",B_S); B_Q=cue("Ngươi đã quên",B_N)
B_V=cue("Vua tự cày ruộng",B_Q); B_W=cue("vợ tự dệt vải",B_V); B_Y=cue("Hai mươi mốt năm",B_W); B_WIN=cue("ông diệt nước Ngô",B_Y)
B_NT=cue("Nguyễn Trãi mượn",B_WIN); B_L=cue("để kể những năm",B_NT); B_T=cue("tìm đường cứu nước",B_L)
CH=cue("Nước Việt ấy",B_NT); CH_L=cue("Nhưng để ý mà xem",CH); CH_V=cue("Vua Việt nếm mật",CH_L); CH_N=cue("để diệt nước Ngô",CH_V)
CH_B=cue("Còn bài cáo này",CH_N); CH_T=cue("Bình Ngô đại cáo",CH_B); MOC=cue("Vua Việt nếm mật",CH_T); M_L=cue("Còn Lê Lợi",MOC); M_HL=cue("hết lương",M_L); M_Q=cue("Ông đã làm gì",M_L); M_N=cue("với con ngựa",M_Q)
NGAY=dict(shc=(240,218,182),sh=.88,blur=11); DEM=dict(sh=.95,blur=12)

def chu(o,t,txt,y,size,a,col=MUC,dem=False,big=1.12): hien(o,txt,y,size,col,t,a,big,**(DEM if dem else NGAY))

# ---------- hook
def h0(t):
    o=band(p3(t),440,230,.34); q=1.06-.06*eo(0,.5,t)
    text(o,"Nếm mật",CX,300,SC,118,KEM,1.,q,**DEM); text(o,"nằm gai",CX,438,SC,146,VANG,1.,q,**DEM)
    return shift(o,shake(t,0,9))
def h1(t):
    o=band(p3(t),420,190,.34)
    hien(o,"Vua nước nào?",330,122,VANG,t,H_LAST,1.3,**DEM)
    return cap(shift(o,shake(t,H_LAST,10)),a=.42 if t<H_LAST-.05 else 0.)

# ---------- xướng: (đêm?, dải nền, cụm nhấn, màu nhấn, y)
SONB=(150,34,20)
XUONG=[(0,.30,"Lam Sơn",SONB,322),(0,.34,None,None,318),(1,.46,"đội trời chung,",VANG,318),(1,.20,"không cùng sống.",VANG,318),(0,.30,"mười mấy năm trời,",SONB,318),
       (1,.26,"Nếm mật nằm gai,",VANG,318),(1,.20,None,None,318),(0,.50,"hưng phế",SONB,300),(1,.34,None,None,318),(0,.22,"đồ hồi.",SONB,330)]
LAT={0,4,5,6,7}      # câu dài: vế đầu hiện trước, sang vế sau thì lật trang, để chữ được to
def poem(i):
    dem,nen,cum,mau,y=XUONG[i]
    def f(t):
        a=T0[i]-(.1 if i else 0); b=T0[i+1]-.1 if i+1<len(T0) else B0-.25
        rows=[tw(*r) for r in DONG[i]]
        if cum: rows=to_mau(rows,cum,mau)
        trang=[(rows,a,b)]
        if i in LAT: g=rows[1][0][1]-.16; trang=[(rows[:1],a,g+.1),(rows[1:],g,b)]
        n=max(len(r) for r,_,_ in trang)
        o=band(p3(t),y+(110 if n>1 else 62),190,nen,(12,8,6) if dem else (238,214,178))
        for r,x,z in trang:
            if x-.35<=t<=z+.1: lines(o,t,r,y,100 if len(r)>1 else 112,KEM if dem else MUC,x,z+.05,gap=1.22,mw=800,dim=.34,**(DEM if dem else NGAY))
        if i==0: text(o,"Bình Ngô đại cáo  ·  Nguyễn Trãi",CX,256,SC,44,MUC,sm(T0[0],T0[0]+.4,t)*(1-sm(T0[1]-.5,T0[1]-.1,t)),**NGAY)
        return shift(o,shake(t,Tw[17][1],12)) if i==2 else o
    return f

# ---------- bình
def canh(*ds,rung=None,nen=.30):
    """ds: (chữ, y, cỡ, giây hiện, màu, đêm)"""
    dem=any(d[5] for d in ds) if ds else False; ys=[d[1] for d in ds]
    def f(t):
        o=p3(t)
        if ds: o=band(o,(min(ys)+max(ys))/2+60,200,nen*sm(min(d[3] for d in ds)-.3,min(d[3] for d in ds),t),(12,8,6) if dem else (238,214,178))
        for x,y,s,a,col,d in ds: chu(o,t,x,y,s,a,col,d)
        o=cap(o); return shift(o,shake(t,rung,11)) if rung else o
    return f
b1=canh(("Câu Tiễn",315,132,B_K,SONB,0),("vua nước Việt",470,78,cue("vua nước Việt thời",B_K),MUC,0),rung=B_K)
KE=cue("Cối Kê",B_C)
b2=canh(("Cối Kê",312,130,KE,SONB,0),("494 TCN",466,70,KE+.2,MUC,0),rung=KE)
b3=canh(("Sử ký",318,112,B_S,VANG,1))
b4=canh()
b5=canh(("“Quên rồi sao?”",312,112,cue("rồi sao",B_Q),VANG,1),rung=cue("rồi sao",B_Q))
b6=canh(); b7=canh()
b8=canh(("21 năm sau",312,122,B_Y,SONB,0),("473 TCN",458,74,B_WIN,MUC,0),rung=B_WIN)
b9=canh(); b10=canh(("Lam Sơn",318,112,cue("Lê Lợi",B_L),VANG,1)); b11=canh()

# ---------- chốt
c0=canh(("Việt thời Xuân Thu",314,84,CH+.2,MUC,0),("không phải Đại Việt",426,88,cue("Đại Việt ta",CH)-.5,SONB,0),nen=.52)
c1=canh()
def c2(t):
    o=band(p3(t),390,200,.44*sm(CH_V-.35,CH_V+.1,t))
    hien(o,"Vua Việt nếm mật",306,88,KEM,t,CH_V,1.1,**DEM); hien(o,"diệt nước",418,96,KEM,t,CH_N+.3,1.1,**DEM)
    return cap(o)
def c3(t): return cap(p3(t),a=.5*(1-sm(CH_T-.3,CH_T,t)))
def m0(t): return cap(p3(t))
def m1(t):
    o=p3(t); hien(o,"Hết lương",312,132,KEM,t,M_HL,1.2,**DEM); hien(o,"hơn hai tháng",460,84,VANG,t,cue("hơn hai tháng",M_HL),1.1,**DEM)
    return cap(o)
def m2(t):
    o=band(p3(t),420,230,.34*sm(M_Q-.1,M_Q+.2,t))
    hien(o,"Ông đã làm gì",300,112,KEM,t,M_Q,1.2,**DEM); hien(o,"với con ngựa của mình?",428,72,KEM,t,M_N,1.05,**DEM)
    hien(o,"Xem tiếp ở tập 7",560,52,VANG,t,M_N+.2,1.,**DEM)
    return shift(o,shake(t,M_Q,8))

SH_=[(0,h0),(H_Q-.12,h1)]+[(T0[i]-(.35 if i==0 else .1),poem(i)) for i in range(10)]+[(B0-.2,b1),(B_C-.12,b2),(B_S-.15,b3),(B_N-.12,b4),(B_Q-.12,b5),(B_V-.1,b6),(B_W-.08,b7),(B_Y-.12,b8),(B_NT-.12,b9),(B_L-.1,b10),(B_T-.12,b11),
     (CH-.16,c0),(CH_L-.12,c1),(CH_V-.1,c2),(CH_B-.12,c3),(MOC-.09,m0),(M_L-.12,m1),(M_Q-.12,m2),(KET,lambda t:chu_ky(t,KET)),(DUR,None)]
assert all(a[0]<b[0] for a,b in zip(SH_,SH_[1:]))
LOANG={KET:.24}
PHU=[(cue("Bốn chữ",.5)-.08,H_LAST-.08),(B0-.1,CH_T-.05),(MOC-.1,M_Q-.05)]
LOGO_HET=KET
phu_de("""Nếm mật nằm gai.|Bốn chữ ai cũng thuộc.|Nhưng người nếm mật ngày xưa,|là vua nước nào?|Câu Tiễn,|vua nước Việt thời Xuân Thu.|Thua vua Ngô,|bị vây ở Cối Kê,|ông phải xin hàng.|Sử ký chép,|khi được về nước,|ông đặt một túi mật|bên chỗ ngồi.|Mỗi bữa ăn đều nếm,|tự hỏi:|Ngươi đã quên|nỗi nhục Cối Kê rồi sao?|Vua tự cày ruộng,|vợ tự dệt vải.|Hai mươi mốt năm|sau trận thua ấy,|ông diệt nước Ngô.|Nguyễn Trãi mượn chuyện ấy,|để kể những năm|Lê Lợi gian khổ,|ngày đêm suy xét sách lược,|tìm đường cứu nước.|Nước Việt ấy,|không phải Đại Việt ta.|Không ai dám chắc|đây có phải dụng ý|của Nguyễn Trãi.|Nhưng để ý mà xem.|Vua Việt nếm mật,|để diệt nước Ngô.|Còn bài cáo này,|tên là…|Bình Ngô đại cáo.|Vua Việt nếm mật.|Còn Lê Lợi,|có mùa đông hết lương|hơn hai tháng.|Ông đã làm gì,|với con ngựa của mình?""")
if __name__=="__main__": chay(globals())

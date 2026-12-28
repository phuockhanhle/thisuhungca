"""Hình: 2.5D thật từ depth map, mực loang và nhịp chữ theo giọng, giữ palette của tập 5."""
from may import *
from tl import cue,T0,B0,G as BG

# Cues lấy từ lời đã khớp, kể cả pause của ba file riêng.
H_Q=cue("Nhưng người nếm mật")
H_LAST=cue("là vua nước nào",H_Q)
B_K=cue("Câu Tiễn")
B_C=cue("Thua vua Ngô",B_K)
B_S=cue("Sử ký chép",B_C)
B_N=cue("Mỗi bữa ăn",B_S)
B_Q=cue("Ngươi đã quên",B_N)
B_V=cue("Vua tự cày ruộng",B_Q)
B_W=cue("vợ tự dệt vải",B_V)
B_Y=cue("Hai mươi mốt năm",B_W)
B_WIN=cue("ông diệt nước Ngô",B_Y)
B_NT=cue("Nguyễn Trãi mượn",B_WIN)
CH=cue("Nước Việt ấy",B_NT)
CH_C=cue("Không ai dám chắc",CH)
CH_LOOK=cue("Nhưng để ý mà xem",CH_C)
CH_V=cue("Vua Việt nếm mật",CH_LOOK)
CH_N=cue("để diệt nước Ngô",CH_V)
CH_TITLE_PRE=cue("Còn bài cáo này",CH_N)
CH_TITLE=cue("Bình Ngô đại cáo",CH_TITLE_PRE)
MOC=cue("Trong bài cáo ấy",CH_TITLE)
MOC_Q=cue("Đó là hai chữ gì",MOC)

# Đêm nâng trung độ để màn hình điện thoại vẫn thấy chi tiết mà không làm mất đen.
LUT=np.array([255*(1-(1-x/255)**1.48) for x in range(256)],dtype=np.uint8)
def dem(n):return S("dem-"+n,lambda:cv2.LUT(img(n),LUT))
DAY=dict(shc=(240,216,179),sh=.82,blur=9)
NIGHT=dict(sh=.95,blur=10)
KHOI=(100,82,66)

def move(n,t,a,b,z0=1.03,z1=1.12,foc=(.5,.58),pan=(15,4),night=False,flut=0,mist=.12):
    p=sm(a,b,t)
    o,d=cam(n,t,z0+(z1-z0)*p,foc,.035+.09*p,(pan[0]*(p-.5),pan[1]*(p-.5)),src=dem(n) if night else None,flut=flut)
    if mist:o=fog(o,d,t,mist,KHOI if night else (232,214,182),v=24,far=1.)
    return o

def daytitle(o,txt,y,size,t,a,col=MUC):
    hien(o,txt,y,size,col,t,a,1.05,SC,1.,780,**DAY)
def nt(o,txt,y,size,t,a,col=KEM):
    hien(o,txt,y,size,col,t,a,1.10,SC,1.,780,**NIGHT)

def h0(t):
    o=move("tui-mat",t,0,H_Q,1.14,1.03,(.5,.48),(-12,10),True,mist=.08)
    o=band(o,420,210,.25)
    text(o,"Nếm mật",CX,310,SC,104,KEM,**NIGHT)
    text(o,"nằm gai",CX,444,SC,132,VANG,**NIGHT)
    return o
def h1(t):
    o=move("tui-mat",t,H_Q,T0[0],1.22,1.38,(.52,.62),(12,0),True,mist=.07)
    nt(o,"Vua nước nào?",330,110,t,H_Q,VANG)
    return o

# 10 dòng xướng, từng chữ của DONG sáng theo đúng lời đã thu.
# Mỗi cảnh giữ ít nhất một nhịp nhìn, đổi cỡ/góc cho các ảnh tái dùng.
POET=[
    ("nuisong",1.01,1.09,(.5,.49),(18,-6),False,.13),
    ("nuisong",1.19,1.33,(.55,.72),(-18,10),False,.14),
    ("haokiet",1.04,1.13,(.38,.55),(18,1),False,.13),
    ("haokiet",1.20,1.36,(.39,.67),(-14,6),False,.11),
    ("lan-vang",1.02,1.13,(.50,.66),(16,4),True,.06),
    ("tui-mat",1.05,1.15,(.50,.55),(-12,0),True,.06),
    ("com-nguoi",1.02,1.14,(.50,.69),(15,5),True,.06),
    ("com-nguoi",1.18,1.33,(.54,.69),(-14,1),True,.05),
    ("lan-vang",1.19,1.11,(.50,.66),(14,-6),True,.07),
    ("lan-vang",1.12,1.21,(.50,.66),(-14,8),True,.07),
]
def poem(i):
    def f(t):
        n,z0,z1,foc,pan,night,mist=POET[i]; a=T0[i]; b=T0[i+1] if i+1<len(T0) else B0
        o=move(n,t,a,b,z0,z1,foc,pan,night,flut=2.3 if n=="haokiet" else 0,mist=mist)
        # Ảnh sẵn đã có trời/vùng trống: ưu tiên ít lớp màu, chỉ đệm mỏng.
        if night:o=band(o,460,175,.21)
        else:o=band(o,435,185,.72 if i in (2,3) else .34,(235,210,177))
        rows=[tw(*r) for r in DONG[i]]
        if i==5:rows=to_mau(rows,"Nếm mật nằm gai,",VANG)
        lines(o,t,rows,325 if i else 375,84,KEM if night else MUC,a,b,gap=1.25,dim=.45,**(NIGHT if night else DAY))
        if i==0:
            o=band(o,285,45,.76,(241,218,180))
            text(o,BAI["ten"]+" · "+BAI["tac_gia"],CX,278,SCR,38,MUC,sm(a,a+.35,t)*(1-sm(b-.35,b,t)),**DAY)
        return o
    return f

# Bình: triển khai theo các khoảnh khắc trong chính kịch bản, không thêm nội dung.
def b1(t):
    o=move("cau-tien",t,B0,B_C,1.01,1.09,(.48,.65),(-14,2),mist=.12)
    daytitle(o,"Câu Tiễn",315,116,t,B_K,SON)
    daytitle(o,"Vua nước Việt",455,75,t,cue("vua nước Việt thời",B_K))
    return o
def b2(t):
    o=move("coi-ke",t,B_C,B_S,1.02,1.11,(.5,.69),(15,-4),flut=2.2,mist=.12)
    daytitle(o,"Cối Kê",320,106,t,cue("Cối Kê",B_C),SON)
    daytitle(o,"494 TCN",447,62,t,cue("Cối Kê",B_C))
    return o
def b3(t):
    o=move("nem-mat",t,B_S,B_N,1.02,1.13,(.47,.65),(-8,0),True,mist=.04)
    nt(o,"Sử ký",325,100,t,B_S,VANG)
    return o
def b4(t):
    o=move("nem-mat",t,B_N,B_V,1.19,1.37,(.49,.62),(10,0),True,mist=.04)
    o=band(o,370,180,.20)
    nt(o,"Nỗi nhục Cối Kê",335,92,t,B_Q,VANG)
    return o
def b5(t):
    return move("vua-cay-ruong",t,B_V,B_W,1.02,1.10,(.45,.71),(-8,3),mist=.10)
def b6(t):
    return move("vuong-hau-det-vai",t,B_W,B_Y,1.02,1.07,(.55,.68),(7,0),mist=.07)
def b7(t):
    o=move("cau-tien",t,B_Y,B_NT,1.23,1.40,(.47,.59),(-12,2),mist=.11)
    daytitle(o,"21 năm sau",320,110,t,B_Y,SON)
    daytitle(o,"473 TCN",448,65,t,B_WIN)
    return o
def b8(t):
    o=move("trai",t,B_NT,CH,1.02,1.20,(.48,.68),(13,6),True,mist=.04)
    nt(o,"Lam Sơn",320,110,t,cue("Lê Lợi",B_NT),VANG)
    return o

def c0(t):
    o=move("nuisong",t,CH,CH_LOOK,1.03,1.16,(.5,.51),(-10,6),mist=.12)
    o=band(o,460,260,.43,(232,210,175))
    daytitle(o,"Việt thời Xuân Thu",320,78,t,CH)
    daytitle(o,"không phải Đại Việt",450,82,t,cue("Đại Việt ta",CH),SON)
    return o
def c1(t):
    o=move("ngo-mat-nuoc",t,CH_LOOK,CH_TITLE_PRE,1.35,1.07,(.66,.74),(-15,0),flut=2.2,mist=.10)
    daytitle(o,"Việt",315,126,t,cue("Vua Việt",CH_V),SON)
    daytitle(o,"diệt Ngô",465,120,t,CH_N,SON)
    return o
def c2(t):
    o=move("ngo-mat-nuoc",t,CH_TITLE_PRE,MOC,1.04,1.08,(.50,.62),(7,0),flut=2.4,mist=.10)
    q=eo(CH_TITLE-.08,CH_TITLE+.3,t)
    o=band(o,435,210,.22,(231,209,176))
    text(o,"Bình Ngô",CX,318,SC,fit("Bình Ngô",SC,142,760),SON,q,1.10-.10*q,**DAY)
    text(o,"Đại cáo",CX,484,SC,112,MUC,sm(CH_TITLE+.18,CH_TITLE+.55,t),**DAY)
    return shift(o,shake(t,CH_TITLE,8))
def m0(t):
    o=move("trai",t,MOC,KET,1.02,1.10,(.45,.70),(-9,6),True,mist=.03)
    nt(o,"Tập 7",315,73,t,MOC,VANG)
    nt(o,"Hai chữ gì?",420,108,t,MOC_Q,KEM)
    return o

SH_=[(0,h0),(H_Q-.15,h1)]+[(T0[i],poem(i)) for i in range(10)]+[(B0,b1),(B_C-.12,b2),(B_S-.15,b3),(B_N-.12,b4),(B_V-.1,b5),(B_W-.08,b6),(B_Y-.12,b7),(B_NT-.12,b8),(CH-.16,c0),(CH_LOOK-.12,c1),(CH_TITLE_PRE-.12,c2),(MOC-.09,m0),(KET,lambda t:chu_ky(t,KET)),(DUR,None)]
# Dùng mực loang có chủ ý ở những thay đổi không gian; không loang mỗi câu.
LOANG={T0[0]:.24,T0[2]:.21,T0[4]:.24,T0[8]:.20,B0:.24,B_S-.15:.24,B_NT-.12:.24,CH-.16:.25,CH_LOOK-.12:.21,MOC-.09:.28,KET:.24}
assert all(a[0]<b[0] for a,b in zip(SH_,SH_[1:])),SH_
PHU=[(0,T0[0]-.08),(B0,KET-.1)]
LOGO_HET=KET

# Phụ đề theo từng cụm ý, không chắn khuôn mặt/túi mật/khung dệt.
# Màu chữ đổi theo nền; các vị trí tinh chỉnh bằng soi sau khi có mốc thật.
SANG=[(B0,B_S-.15),(B_V-.1,B_NT-.12),(CH-.16,MOC-.09)]
def ycap(t):
    if t< T0[0]:return 680 if t<H_Q else 660
    if B0<=t<B_S-.15:return 600
    if B_S-.15<=t<B_V-.1:return 520
    if B_V-.1<=t<B_NT-.12:return 605
    if B_NT-.12<=t<CH-.16:return 490
    if CH-.16<=t<MOC-.09:return 680
    return 610
# Tách phụ đề theo cụm nói, khớp danh sách chữ thực tế, không thay lời.
phu_de("""Nếm mật nằm gai.|Bốn chữ ai cũng thuộc.|Nhưng người nếm mật ngày xưa,|là vua nước nào?|Câu Tiễn,|vua nước Việt thời Xuân Thu.|Thua vua Ngô,|bị vây ở Cối Kê,|ông phải xin hàng.|Sử ký chép,|khi được về nước,|ông đặt một túi mật|bên chỗ ngồi.|Mỗi bữa ăn đều nếm,|tự hỏi:|Ngươi đã quên|nỗi nhục Cối Kê rồi sao?|Vua tự cày ruộng,|vợ tự dệt vải.|Hai mươi mốt năm|sau trận thua ấy,|ông diệt nước Ngô.|Nguyễn Trãi mượn chuyện ấy,|để kể những năm Lê Lợi gian khổ,|ngày đêm suy xét|sách lược,|tìm đường cứu nước.|Nước Việt ấy,|không phải Đại Việt ta.|Không ai dám chắc|đây có phải dụng ý của Nguyễn Trãi.|Nhưng để ý mà xem.|Vua Việt nếm mật,|để diệt nước Ngô.|Còn bài cáo này,|tên là,|Bình Ngô đại cáo.|Trong bài cáo ấy,|Nguyễn Trãi còn dùng hai chữ,|để gọi thẳng|hoàng đế nhà Minh.|Đó là hai chữ gì?""".replace("tên là,","tên là…"))
def caption(o,t,y):
    # Hai hook/hero title đã nói đúng lời, không chồng một bản phụ đề giống hệt.
    if t< BG(4)-.08 or H_LAST-.07<=t<T0[0] or CH_TITLE-.08<=t<MOC-.09:return
    day=any(a<=t<b for a,b in SANG)
    for i,c in enumerate(CAP):
        a=c[0][1]-.06;b=min(c[-1][2]+.32,CAP[i+1][0][1]-.06 if i+1<len(CAP) else DUR)
        if a<=t<b:
            if B0<=t<B_C-.12: o[:]=band(o,y+35,45,.74,(239,216,180))
            size=fit(" ".join(w for w,_,_ in c),VN,50,760)
            words(o,[(w,s) for w,s,_ in c],CX,y,VN,size,MUC if day else KEM,t,a-.18,b+.20,dim=.62,loai="phụ đề",**(DAY if day else NIGHT))
            break
if __name__=="__main__":chay(globals())

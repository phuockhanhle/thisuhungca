"""Trộn nhạc của kênh và âm FX theo cue. Không thu lại hoặc đổi giọng người dùng."""
from tieng import *
from tl import cue,T0,B0,SK,PREVIEW

MO=ST[0][2]; TA=sau(ST); BI=B0
COI=cue("Thua vua Ngô",BI); MAT=cue("Sử ký chép",COI)
NHUC=cue("Ngươi đã quên",MAT)
CV=cue("Vua tự cày ruộng",NHUC)
NAM=cue("Hai mươi mốt năm",CV)
NT=cue("Nguyễn Trãi mượn",NAM)
CH=cue("Nước Việt ấy",NT)
VIET=cue("Vua Việt nếm mật",CH)
NGO=cue("để diệt nước Ngô",VIET)
TITLE=cue("Bình Ngô đại cáo",NGO)
MOC=cue("Vua Việt nếm mật",TITLE)
MOI=cue("Ông đã làm gì",MOC); MOC2=cue("Còn Lê Lợi",MOC); H0=cue("là vua nước nào")
# Voice: source recordings are preserved at natural speed. Preview is never a final render.
tho=np.zeros((N,2)) if PREVIEW else seg("audio/tho.wav",ST,2.4)
v=giong(tho,seg("audio/binh.wav",SB,3.2)+seg("audio/ket.mp3",SK,3.7))
# Nhạc cùng series, do tài khoản ElevenLabs của kênh tạo và đã lưu trong repo.
mus(0,8.0,0,.42,.02,1.3)
mus(19.9,28.95,MO-.8,.36,.7,1.0)
mus(28.92,38.9,MO+8.1,.38,.35,1.60)
mus(38,46,min(T0[6],TA-7.5),.30,.9,2.1)
mus(19.9,28.9,TA-5.0,.29,1.0,2.0)
mus(19.9,28.9,MAT-.4,.16,1.0,1.7)
mus(38,46,NAM-.15,.28,.7,2.4)
mus(19.9,28.5,TITLE-.5,.25,.3,2.)
mus(38,46,MOC2-.2,.20,1.2,2.2)      # móc: nền căng dần dưới chuyện con ngựa
# Trầm nền duy trì nhịp chậm; gần như tắt ngay trước điểm chốt.
drone([0,MO,TA,BI,COI,MAT,NHUC,CV,NAM,NT,CH,VIET,NGO,TITLE-.25,TITLE,MOC,KET,DUR],
      [.65,.55,.65,.58,.75,.50,.40,.65,.60,.48,.42,.45,.48,.19,.82,.6,.70,0])
vuot(MO-.56)
dan([(MAT+.20,'D'),(NHUC+.05,'F'),(CV+.17,'A'),(NAM+.12,'D'),(NT+.18,'F'),(CH+.15,'D'),(VIET+.07,'A'),(TITLE+.05,'d'),(MOC+.10,'D'),(KET+.1,'D'),(KET+.36,'A'),(KET+.58,'d'),(KET+1.4,'D')],g=.24)
SET=Tw[17][1]                       # chữ "trời": sét đánh
VO=NGO+.94+.32                      # chữ "Ngô" vỡ
def sam(giay,g,d=3.4):
    """sấm: tiếng nổ rồi ầm ì lùi xa"""
    n=int(d*SR); u=np.arange(n)/SR; x=rng.standard_normal(n)
    r=sosfilt(butter(2,[38,190],"band",fs=SR,output="sos"),x)*np.exp(-u/1.05)*(.65+.35*np.sin(2*np.pi*2.3*u+1.)); k=sosfilt(butter(2,[300,2600],"band",fs=SR,output="sos"),x)*np.exp(-u/.09)*.35
    put(fx,np.tanh((r*4.2+k)*1.3),giay,g)
def mua(a,b,g):
    n=int((b-a)*SR); x=sosfilt(butter(2,[900,6500],"band",fs=SR,output="sos"),rng.standard_normal(n)); put(bed,x*np.sin(np.pi*np.linspace(0,1,n))**.6,a,g)
def lua(a,b,g):
    """lửa trại: nền ấm và tiếng nổ tí tách"""
    n=int((b-a)*SR); x=sosfilt(butter(2,[120,900],"band",fs=SR,output="sos"),rng.standard_normal(n))*np.sin(np.pi*np.linspace(0,1,n))**.5; put(bed,x,a,g)
    for _ in range(int((b-a)*7)): put(bed,chip()*rng.uniform(.2,1.),a+rng.uniform(.1,b-a-.2),g*2.2,rng.uniform(-.5,.5))
sam(SET+.03,.62); sam(SET+1.05,.26,2.6); mua(SET-.3,T0[3]+.2,.05); lua(T0[3]-.2,T0[4]+.2,.10); lua(MOC2-.3,KET+.4,.09)
gio([(T0[1]-.2,1.4,.09),(T0[7]-.1,2.2,.06),(T0[9]-.35,1.2,.12)])
put(fx,lap_lanh(2.4),VO,.42); put(fx,drum(46,1.6),VO,.62)
CT=TITLE                            # khắc bia: Bình / Ngô / đại cáo
duc_da(CT,8,.075,.42); duc_da(CT+.94,7,.075,.46); duc_da(CT+1.36,9,.075,.36)
for x in (CT+.06,CT+1.0): put(fx,keng(1350),x,.26)
put(fx,gong(5.),CT+.94,.42)
trong([(0,48,.60),(H0,52,.34),(MO-.35,46,.50),(T0[3]-.05,50,.30),(T0[5],47,.55),(T0[9],48,.42),(BI+.3,46,.42),(COI,45,.58),(NAM,49,.46),
       (NGO,50,.40),(TITLE,44,.60),(TITLE+.94,42,.95),(MOI,46,.55),(KET+.12,44,.62)])
gio([(MO-.75,.9,.13),(T0[4]-.3,1.0,.08),(BI-.35,.8,.09),(COI-.2,.65,.08),(NT-.25,.7,.07),(CH-.3,.9,.10),(TITLE-2.2,.8,.10),(MOC2-.35,.9,.10),(KET-.20,.7,.06)])
ranges=dict(hook=(0,MO-.4),binh=(BI,KET-.3))
if not PREVIEW:ranges["tho"]=(MO,TA)
xuat(v,ranges,ha=([0,MO,TA,BI,CH,TITLE,KET,DUR],[.50,.50,.55,.54,.56,.52,.52,.50]),nen=1.12,dong=.60,dong_ha=.48)

"""Trộn nhạc của kênh và âm FX theo cue. Không thu lại hoặc đổi giọng người dùng."""
from tieng import *
from tl import cue,T0,B0,PREVIEW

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
MOC=cue("Trong bài cáo ấy",TITLE)
MOI=cue("Đó là hai chữ gì",MOC)
# Voice: source recordings are preserved at natural speed. Preview is never a final render.
tho=np.zeros((N,2)) if PREVIEW else seg("audio/tho.wav",ST,2.4)
v=giong(tho,seg("audio/binh.wav",SB,3.2))
# Nhạc cùng series, do tài khoản ElevenLabs của kênh tạo và đã lưu trong repo.
mus(0,8.0,0,.42,.02,1.3)
mus(19.9,28.95,MO-.8,.36,.7,1.0)
mus(28.92,38.9,MO+8.1,.38,.35,1.60)
mus(38,46,min(T0[6],TA-7.5),.30,.9,2.1)
mus(19.9,28.9,TA-5.0,.29,1.0,2.0)
mus(19.9,28.9,MAT-.4,.16,1.0,1.7)
mus(38,46,NAM-.15,.28,.7,2.4)
mus(19.9,28.5,TITLE-.5,.25,.3,2.)
# Trầm nền duy trì nhịp chậm; gần như tắt ngay trước điểm chốt.
drone([0,MO,TA,BI,COI,MAT,NHUC,CV,NAM,NT,CH,VIET,NGO,TITLE-.25,TITLE,MOC,KET,DUR],
      [.65,.55,.65,.58,.75,.50,.40,.65,.60,.48,.42,.45,.48,.19,.82,.6,.70,0])
vuot(MO-.56)
dan([(MAT+.20,'D'),(NHUC+.05,'F'),(CV+.17,'A'),(NAM+.12,'D'),(NT+.18,'F'),(CH+.15,'D'),(VIET+.07,'A'),(TITLE+.05,'d'),(MOC+.10,'D'),(KET+.1,'D'),(KET+.36,'A'),(KET+.58,'d'),(KET+1.4,'D')],g=.24)
trong([(0,48,.58),(T0[5],47,.55),(COI,45,.60),(NAM,49,.46),
       (NGO,44,.68),(TITLE,42,.92),(MOI,48,.38),(KET+.12,44,.62)])
gio([(MO-.3,.65,.10),(T0[4]-.20,1.0,.07),(BI-.35,.7,.08),
     (COI-.2,.65,.08),(NT-.25,.7,.07),(CH-.25,.7,.09),(TITLE-.23,.48,.07),(KET-.20,.7,.06)])
ranges=dict(hook=(0,MO-.4),binh=(BI,KET-.3))
if not PREVIEW:ranges["tho"]=(MO,TA)
xuat(v,ranges,ha=([0,MO,TA,BI,CH,TITLE,KET,DUR],[.50,.50,.55,.54,.56,.52,.52,.50]),nen=1.12,dong=.60,dong_ha=.48)

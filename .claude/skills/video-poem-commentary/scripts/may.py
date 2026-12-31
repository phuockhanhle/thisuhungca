"""Bộ máy vẽ phim bình thơ. Mỗi tập có canh.py: `from may import *`, định nghĩa cảnh, rồi `chay(globals())`.
Chạy với thư mục hiện tại là thư mục của tập (dung.py tự lo)."""
import cv2,numpy as np,subprocess,sys,math,os
from pathlib import Path
TS=Path(__file__).resolve().parents[2]/'shared'/'assets'; TAP=Path.cwd()
KHO=[TAP/'img',TAP.parent/'images',TS/'images']   # tìm ảnh ở tập trước, rồi kho của series, rồi kho chung
from PIL import Image,ImageDraw,ImageFont
from tl import *
from tl import BAI   # dict(ten=, tac_gia=, dich=) của bài: thiếu thì dừng, để không hiện nhầm tên bài khác
NGUON=' · '.join(x for x in (BAI['ten'],BAI['tac_gia'],BAI.get('dich')) if x)
cv2.setNumThreads(1)
W,H=1080,1920; SW,SH=1152,2048
rng=np.random.default_rng(3)
F=lambda n,s:ImageFont.truetype(str(TS/'fonts'/f'{n}.ttf'),s)
SC,SCR,VN,VNB,HAN='BonaNovaSC-Bold','BonaNovaSC-Regular','BeVietnamPro-SemiBold','BeVietnamPro-Bold','MaShanZheng-Regular'
KEM=(247,234,206); MUC=(38,22,14); SON=(178,34,24); VANG=(236,190,104)
def sm(a,b,x): 
    u=min(1,max(0,(x-a)/(b-a))) if b!=a else float(x>=a); return u*u*(3-2*u)
def eo(a,b,x): u=min(1,max(0,(x-a)/(b-a))); return 1-(1-u)**3
def bt(w,after): return [b for a,b,c in Bw if a.strip('.,:!').lower()==w.lower() and b>=after-.05][0]
# ---------- ảnh nguồn
IM={};DP={}; ANH_NK=None
def tim(n,*duoi):
    for k in KHO:
        for d in duoi:
            if (k/(n+d)).exists(): return k/(n+d)
def img(n):
    """ảnh 1152x2048 RGB; độ sâu đọc từ n.sau.png cùng thư mục"""
    if n not in IM:
        f=tim(n,'.png','.jpg')
        if f is None:
            assert sys.argv[1]!='xuat',f'Không thấy ảnh {n} trong {[str(k) for k in KHO]}'
            print(f'! chưa có ảnh {n}, vẽ thử bằng giấy trống'); IM[n]=nengiay(); DP[n]=np.full((512,288),.35,np.float32); return IM[n]
        im=cv2.imread(str(f)); assert im.shape[:2]==(SH,SW),f'{f}: cỡ {im.shape[1]}x{im.shape[0]}, chạy "dung.py nhan" trước'
        IM[n]=im[:,:,::-1].copy(); s=tim(n,'.sau.png')
        if s is None: print(f'! {n} chưa có độ sâu, ảnh sẽ phẳng'); DP[n]=np.full((512,288),.35,np.float32)
        else: DP[n]=cv2.imread(str(s),cv2.IMREAD_UNCHANGED).astype(np.float32)/65535
    return IM[n]
QW,QH=270,480
gx,gy=np.meshgrid((np.arange(QW)+.5)*4,(np.arange(QH)+.5)*4); gx=gx.astype(np.float32);gy=gy.astype(np.float32)
RED={}
def redmask(n):
    if n not in RED:
        h=cv2.cvtColor(cv2.resize(img(n),(288,512),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2HSV)
        m=(((h[...,0]<9)|(h[...,0]>172))&(h[...,1]>95)&(h[...,2]>60)).astype(np.float32); RED[n]=cv2.GaussianBlur(m,(0,0),2.5)
    return RED[n]
def cam(n,t,z,foc=(.5,.5),k=0.,pan=(0,0),d0=.35,src=None,flut=0.):
    """t: giây trong cảnh; z: phóng; k: độ sâu; pan: lệch theo chiều sâu (px)"""
    im=img(n) if src is None else src; D=DP[n]; s=SW/W
    if ANH_NK is not None and n!='flat': ANH_NK.add(n)
    fx,fy=foc[0]*SW,foc[1]*SH
    X=gx*s;Y=gy*s
    # khung cắt: tâm nhìn chạy về tiêu điểm khi phóng
    bx=(X-fx)/z+fx; by=(Y-fy)/z+fy
    qx,qy=bx,by
    for _ in range(2):
        d=cv2.remap(D,(qx/4-.5).astype(np.float32),(qy/4-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)-d0
        qx=bx-(X-fx)/z*k*d-pan[0]*d; qy=by-(Y-fy)/z*k*d-pan[1]*d
    if flut:
        m=cv2.remap(redmask(n),(qx/4-.5).astype(np.float32),(qy/4-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        qx=qx+m*flut*np.sin(qx*.021+qy*.013-t*5.2); qy=qy+m*flut*.8*np.sin(qx*.027-qy*.01-t*6.1+1)
    mx=cv2.resize(qx.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR); my=cv2.resize(qy.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)
    o=cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    return o,d+d0
# ---------- sương, hạt, giấy
def noise(w,h,sig,seed):
    r=np.random.default_rng(seed); a=np.zeros((h,w),np.float32)
    for s,g in zip(sig,(1,.5,.3)):
        x=r.standard_normal((h,w)).astype(np.float32); p=int(s*3); x=np.pad(x,p,mode='wrap'); x=cv2.GaussianBlur(x,(0,0),s)[p:-p,p:-p]; a+=g*x/x.std()
    a=(a-a.min())/(a.max()-a.min()); return a
FOG=noise(1080,480,(46,20,8),1); FOG=np.concatenate([FOG,FOG[:,:QW+4]],1)
VIG=np.clip(1.07-.5*np.clip(np.hypot((gx-540)/760,(gy-930)/1230),0,1.3)**2.4,.25,1)
VIG=cv2.cvtColor((cv2.resize(VIG.astype(np.float32),(W,H))*255).clip(0,255).astype(np.uint8),cv2.COLOR_GRAY2RGB)
GR=[cv2.cvtColor(np.clip(128+cv2.GaussianBlur(np.random.default_rng(i).standard_normal((H,W)).astype(np.float32),(0,0),.8)*42,0,255).astype(np.uint8),cv2.COLOR_GRAY2RGB) for i in range(5)]
def solid(c): return np.full((H,W,3),c,np.uint8)
SOL={}
def fog(o,d,t,a,col=(232,214,182),v=26,far=1.):
    x=(t*v)%1080; i=int(x); f=x-i
    n=FOG[:,i:i+QW]*(1-f)+FOG[:,i+1:i+1+QW]*f
    al=np.clip((n-.42)*2.6,0,1)*np.clip(1.25-far*d*2.2,0,1)*a
    al=cv2.resize(al.astype(np.float32),(W,H)); SOL.setdefault(col,solid(col))
    return cv2.blendLinear(o,SOL[col],1-al,al)
def mix(o,col,a):
    if a<=0: return o
    SOL.setdefault(col,solid(col)); return cv2.addWeighted(o,1-a,SOL[col],a,0)
def glow(r):
    y,x=np.mgrid[-r:r+1,-r:r+1]; return np.exp(-(x*x+y*y)/(r*r/5.))
G={r:glow(r) for r in (3,4,6,9,14)}
PT=np.random.default_rng(11).random((160,6))
def dust(o,t,n,col=(255,150,60),up=1.,sp=70,g=1.):
    for p in PT[:n]:
        r=(3,4,6,9,14)[int(p[2]*p[2]*5)]; y=(p[1]*H-up*t*sp*(.4+p[3]))%(H+60)-30; x=(p[0]*W+math.sin(t*.9+p[4]*20)*40+t*14*(p[5]-.3))%W
        x,y=int(x),int(y); a=g*(.35+.65*math.sin(t*3*(.5+p[3])+p[4]*30)**2)*(.75 if r<9 else .3)
        if r<=x<W-r and r<=y<H-r:
            s=(G[r][...,None]*np.array(col)*a).astype(np.uint8); o[y-r:y+r+1,x-r:x+r+1]=cv2.add(o[y-r:y+r+1,x-r:x+r+1],s)
    return o
# ---------- chữ
CACHE={}
def spr(txt,font,size,col,sh=.8,shc=(0,0,0),blur=9,stroke=0,stc=None):
    k=(txt,font,size,col,sh,shc,blur,stroke,stc)
    if k not in CACHE:
        f=F(font,size); b=f.getbbox(txt,stroke_width=stroke); p=blur*3+4
        w,h=b[2]-b[0]+2*p,int(size*1.5)+2*p
        m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((p-b[0],p),txt,font=f,fill=255,stroke_width=stroke); m=np.asarray(m,np.float32)/255
        s=np.clip(cv2.GaussianBlur(m,(0,0),blur)*1.9,0,1)*sh
        a=m+s*(1-m); c=(np.array(col,np.float32)*m[...,None]+np.array(shc,np.float32)*(s*(1-m))[...,None])/np.maximum(a,1e-4)[...,None]
        CACHE[k]=(c,a,p,f.getlength(txt))
    return CACHE[k]
def paste(o,c,a,x,y,al=1.,sc=1.):
    if al<=.004: return
    h,w=a.shape
    if sc!=1.:
        nw,nh=max(2,int(w*sc)),max(2,int(h*sc)); c=cv2.resize(c,(nw,nh),interpolation=cv2.INTER_LINEAR);a=cv2.resize(a,(nw,nh),interpolation=cv2.INTER_LINEAR); x+=(w-nw)/2;y+=(h-nh)/2;h,w=nh,nw
    x,y=int(round(x)),int(round(y)); x0,y0,x1,y1=max(0,x),max(0,y),min(o.shape[1],x+w),min(o.shape[0],y+h)
    if x1<=x0 or y1<=y0: return
    A=(a[y0-y:y1-y,x0-x:x1-x]*al)[...,None]; r=o[y0:y1,x0:x1]; r[:]=(r*(1-A)+c[y0-y:y1-y,x0-x:x1-x]*A+.5).astype(np.uint8)
NK=None   # nhật ký chữ, chỉ bật khi chạy `dung.py soat`
def ghi(o,txt,x,y,font,size,col,al,loai='chữ'):
    if NK is None or al<.9: return
    f=F(font,size); b=f.getbbox(txt); w,h=b[2]-b[0]+12,b[3]-b[1]+12; x0,y0=int(x+b[0])-6,int(y+b[1])-6; m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((6-b[0],6-b[1]),txt,font=f,fill=255); m=np.asarray(m)
    X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0: return
    v=(np.power(o[Y0:Y1,X0:X1]/255.,2.2)@np.array([.2126,.7152,.0722])); g=m[Y0-y0:Y1-y0,X0-x0:X1-x0]; quanh=(cv2.dilate(g,np.ones((13,13),np.uint8))>60)&(g<20); trong=g>200
    if quanh.sum()<20 or trong.sum()<20: return
    A,B=float(np.median(v[trong])),float(np.median(v[quanh])); NK.append(dict(txt=txt,box=(X0,Y0,X1,Y1),tp=(max(A,B)+.05)/(min(A,B)+.05),loai=loai,size=size))
def text(o,txt,cx,y,font,size,col,al=1.,sc=1.,**k):
    c,a,p,l=spr(txt,font,size,col,**k); paste(o,c,a,cx-l/2-p,y-p,al,sc); ghi(o,txt,cx-l/2,y,font,size,col,al)
def words(o,ws,cx,y,font,size,col,t,t0,t1,dim=.20,**k):
    """ws: [(chữ, giây)] hoặc [(chữ, giây, màu riêng)] (xem to_mau); cả dòng hiện mờ rồi từng chữ đậm dần"""
    f=F(font,size); sp=f.getlength(' '); L=[f.getlength(w[0]) for w in ws]; x=cx-(sum(L)+sp*(len(ws)-1))/2
    ap=sm(t0,t0+.3,t)*(1-sm(t1-.28,t1,t)); x_=x; lo=k.pop('loai','thơ')
    for (w,tt,*m),l in zip(ws,L):
        c,a,p,_=spr(w,font,size,m[0] if m else col,**k); u=eo(tt-.06,tt+.28,t); paste(o,c,a,x-p,y-p,ap*(dim+(1-dim)*u)); x+=l+sp
    if NK is not None:
        x=x_
        for (w,tt,*m),l in zip(ws,L): ghi(o,w,x,y,font,size,col,ap*(dim+(1-dim)*eo(tt-.06,tt+.28,t)),lo); x+=l+sp
# phụ đề lời bình
CAP=[]
def _cap():
    cur=[];
    for i,(w,a,b) in enumerate(Bw):
        cur.append((w,a,b)); nx=Bw[i+1][1] if i+1<len(Bw) else 99
        if w[-1] in '.:' or (w[-1]==',' and len(cur)>=3) or len(cur)>=7 or nx-b>.6:
            CAP.append(cur);cur=[]
    if cur: CAP.append(cur)
_cap()
def caption(o,t,y=1205):
    for i,c in enumerate(CAP):
        a=c[0][1]-.08; b=min(c[-1][2]+.35,CAP[i+1][0][1]-.08 if i+1<len(CAP) else 1e9)
        if a<=t<b: words(o,[(w,s) for w,s,_ in c],525,y,VN,50,KEM,t,a-.25,b+.25,dim=.55,sh=.95,blur=8,loai='phụ đề')
# nét bút đỏ
def stroke(w,h,seed=5):
    r=np.random.default_rng(seed); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); u=xx/w
    def nz(sx,sy): n=cv2.GaussianBlur(r.standard_normal((h+200,w+400)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy)[100:100+h,200:200+w]; return n/n.std()
    n=nz(38,1.3)*.6+nz(110,4)*.6; g=nz(1.5,1.5)
    mid=h*(.60-.18*u)+h*.03*np.sin(u*6); half=h*(.23+.05*np.sin(u*3.1+.3)-.07*u**3); d=half-np.abs(yy-mid)+nz(14,14)*3.5
    ink=np.clip(1.9-2.3*u**2.2+n*(.25+.8*u)+g*.10*u,0,1); return np.clip(d/2.5,0,1)*ink*np.clip((xx+nz(6,10)*9-8)/6,0,1)*np.clip((w-xx+nz(20,3)*38-60)/20,0,1)
STR=stroke(880,230)
def strike(o,x,y,p,al=1.):
    if p<=0: return
    h,w=STR.shape; e=np.clip((p*(w+60)-np.arange(w))/40,0,1)[None]; c=np.empty((h,w,3),np.float32); c[:]=SON; paste(o,c,STR*e,x,y,al*.96)
# dấu triện
def trien(o,x,y,s,al,sc=1.,ch='帝'):
    k=('tr',s,ch)
    if k not in CACHE:
        m=Image.new('L',(s,s),0); d=ImageDraw.Draw(m); d.rounded_rectangle((3,3,s-4,s-4),int(s*.12),fill=255); f=F(HAN,int(s*.8)); b=f.getbbox(ch); d.text((s/2-(b[0]+b[2])/2,s/2-(b[1]+b[3])/2),ch,font=f,fill=0); m=np.asarray(m,np.float32)/255
        n=noise(s,s,(5,2,1),9); m*=np.clip((n-.18)*7,0,1); c=np.empty((s,s,3),np.float32); c[:]=SON; CACHE[k]=(c,m)
    c,m=CACHE[k]; paste(o,c,m,x-s/2,y-s/2,al,sc)
# mực loang chuyển cảnh
INK=noise(QW,QH,(34,14,5),21); INK=INK*.62+.38*(np.hypot((gx-540)/900,(gy-1000)/1200)/1.25); INK=(INK-INK.min())/(INK.max()-INK.min())
INKF=cv2.resize(INK.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
def loang(a,b,p):
    p=p*1.25-.02; al=np.clip((p-INKF)/.10,0,1); ed=np.clip(1-np.abs(p-.05-INKF)/.07,0,1)*.75
    o=cv2.blendLinear(a,b,1-al,al); SOL.setdefault((24,14,9),solid((24,14,9))); return cv2.blendLinear(o,SOL[(24,14,9)],1-ed,ed)
# ---------- tiện ích cảnh
DP['flat']=np.full((512,288),.35,np.float32)
def fit(txt,font,size,mw):
    while F(font,size).getlength(txt)>mw: size-=2
    return size
def band(o,yc,h,a,col=(16,9,6)):
    k=('band',yc,h)
    if k not in CACHE: CACHE[k]=np.repeat(np.exp(-((np.arange(H)-yc)/h)**4)[:,None],W,1).astype(np.float32)
    al=CACHE[k]*a; SOL.setdefault(col,solid(col)); return cv2.blendLinear(o,SOL[col],1-al,al)
def fin(o,i,v=True):
    if v: o=cv2.multiply(o,VIG,scale=1/255.)
    return cv2.addWeighted(o,1,GR[i%5],.09,-11.5)
CX=525
# ---- bia đá: sơn chữ thẳng lên ảnh nguồn
SCX=591
def stone_text(im,items):
    o=im.astype(np.float32); T=im.mean(2,keepdims=True)/im.mean()
    for m,col,a in items: o=o*(1-m[...,None]*a)+np.array(col,np.float32)*np.clip(T*.35+.68,.7,1.2)*m[...,None]*a
    return o.clip(0,255).astype(np.uint8)
def tm(txt,font,size,cy,cx=SCX):
    f=F(font,size); m=Image.new('L',(SW,SH),0); b=f.getbbox(txt)
    if font==SC and txt!='?': ImageDraw.Draw(m).text((cx,cy+size*.25),txt,font=f,fill=255,anchor='ms')
    else: ImageDraw.Draw(m).text((cx-(b[0]+b[2])/2,cy-(b[1]+b[3])/2),txt,font=f,fill=255)
    return np.asarray(m,np.float32)/255
def sh(m,s=7): return np.clip(cv2.GaussianBlur(m,(0,0),s)*1.8,0,1)
SRC={}
def S(n,f):
    if n not in SRC: SRC[n]=f()
    return SRC[n]
def shake(t,t0,a): 
    u=t-t0; return (0,0) if u<0 or u>.7 else (a*math.exp(-u*7)*math.sin(u*70),a*math.exp(-u*7)*math.cos(u*61),.02*min(1,math.exp(-u*7)/.3))   # số thứ ba: độ phóng che mép, thu êm về 0 cùng cú rung
def shift(o,s): 
    if abs(s[0])+abs(s[1])<.3 and len(s)<3: return o
    z=s[2] if len(s)>2 else .02
    return cv2.warpAffine(o,np.float32([[1+z,0,s[0]-W*z/2],[0,1+z,s[1]-H*z/2]]),(W,H),borderMode=cv2.BORDER_REFLECT_101)
def lines(o,t,rows,y,size,col,t0,t1,gap=1.22,mw=800,dim=.2,**k):
    size=min(fit(' '.join(w[0] for w in r),SC,size,mw) for r in rows)
    for i,r in enumerate(rows): words(o,r,CX,y+i*size*gap,SC,size,col,t,t0,t1,dim=dim,**k)
def tw(a,b): return [(w,s) for w,s,_ in Tw[a:b]]
def to_mau(rows,cum,mau=None):
    """tô màu một cụm chữ trong các dòng thơ: to_mau(rows,'con đỏ'). Cụm phải nằm trọn trên một dòng, không thì báo lỗi để ngắt dòng lại"""
    g=lambda x:x.lower().strip('.,:;!?…'); c=[g(x) for x in cum.split()]
    for r in rows:
        for i in range(len(r)-len(c)+1):
            if [g(w[0]) for w in r[i:i+len(c)]]==c: return [[(w[0],w[1],mau or DO) if q is r and i<=j<i+len(c) else w for j,w in enumerate(q)] for q in rows]
    raise ValueError(f"'{cum}' bị ngắt giữa hai dòng hoặc không có trong câu: sửa chỗ đặt dấu | trong THO")
L=dict(shc=(240,224,192),sh=.75,blur=12)   # chữ mực trên giấy
D=dict(sh=.95,blur=10)

# ---------- mảnh ghép cảnh hay dùng
bw=lambda w,a: bt(w,a)      # giây phim của chữ w trong lời bình, tìm từ giây a trở đi
DO=(226,52,32)
def cap(o,y=1225,h=80,a=.5):
    """dải tối sau phụ đề; gọi ở cuối mỗi cảnh có lời bình"""
    return band(o,y,h,a)
def head(o,t,a,b,ten=None):
    ten=ten or BAI['ten']+'  ·  '+BAI['tac_gia']; text(o,ten,CX,262,SCR,38,SON,sm(a,a+.4,t)*(1-sm(b-.4,b,t)),sh=.5,shc=(240,224,192),blur=8)
def xoay(o,txt,cx,cy,font,size,col,deg,al=1.,**k):
    c,a,p,l=spr(txt,font,size,col,**k); h,w=a.shape; s=int(math.hypot(w,h))+4; M=cv2.getRotationMatrix2D((w/2,p+size*.62),deg,1.); M[0,2]+=s/2-w/2; M[1,2]+=s/2-(p+size*.62)
    a2=cv2.warpAffine(a.astype(np.float32),M,(s,s)); c2=cv2.warpAffine(c.astype(np.float32),M,(s,s),borderMode=cv2.BORDER_REPLICATE); paste(o,c2,a2,cx-s/2,cy-s/2,al)
def flick(o,t):
    if 'lamp' not in CACHE: CACHE['lamp']=(np.exp(-(((gx-930)/430)**2+((gy-1330)/420)**2))).astype(np.float32)
    a=CACHE['lamp']*(.20+.05*math.sin(t*11)+.04*math.sin(t*17.3+1)); a=cv2.resize(a,(W,H)); SOL.setdefault((255,170,80),solid((255,170,80))); return cv2.blendLinear(o,SOL[(255,170,80)],np.ones_like(a),a)
def nen_da(t,u,z=1.45,toi=.55):
    o,d=cam('bia',t,z+.012*u,(.513,.42),.03*u); o=mix(o,(16,10,8),toi); return dust(o,t,60)
def hien(o,txt,y,size,col,t,t0,big=1.,font=SC,al=1.,mw=820,**k):
    q=eo(t0-.05,t0+.22,t); text(o,txt,CX,y,font,fit(txt,font,size,mw),col,q*al,big+(1-big)*q,**(k or D))
def phu_de(M,sua=None):
    """Ngắt phụ đề theo ý. M: cả lời bình, dấu | giữa các dòng; phải khớp từng chữ với lời đọc.
    sua: {số thứ tự dòng: (từ đầu, từ cuối, chữ thay)} để đổi số đọc thành số viết, vd {39:(2,9,'1428,')}"""
    CAP.clear(); i=0
    for k,c in enumerate(M.split('|')):
        w=c.split(); that=[a for a,_,_ in Bw[i:i+len(w)]]; assert w==that,f'Phụ đề lệch lời đọc: {w} / {that}'
        d=list(Bw[i:i+len(w)]); i+=len(w)
        if sua and k in sua: a,b,x=sua[k]; d=d[:a]+[(x,d[a][1],d[b-1][2])]+d[b:]
        CAP.append(d)
    assert i==len(Bw),f'Còn {len(Bw)-i} chữ chưa có phụ đề'
# ---------- logo và chữ ký kênh
LG=cv2.imread(str(TS/'logo.png'),cv2.IMREAD_UNCHANGED)
def lgs(n):
    k=('lg',n)
    if k not in CACHE:
        q=cv2.resize(LG,(n,n),interpolation=cv2.INTER_AREA if n<LG.shape[0] else cv2.INTER_CUBIC); CACHE[k]=(q[...,2::-1].astype(np.float32),q[...,3].astype(np.float32)/255)
    return CACHE[k]
def goc(o,t,het=1e9):
    """logo góc trên trái, tắt trước giây `het`"""
    al=.92*(1-sm(het-.3,het,t))
    if al<=0: return o
    n=92; x,y=56,140; c,a=lgs(n)
    k='gv'
    if k not in CACHE:
        p=26; w=n+2*p; yy,xx=np.mgrid[:w,:w]; r=np.hypot(xx-w/2+.5,yy-w/2+.5); sh_=np.exp(-np.clip(r-n/2,0,99)**2/120)*.55; ring=np.clip(2.2-np.abs(r-n/2-1),0,1)
        cc=np.zeros((w,w,3),np.float32)+np.array(KEM,np.float32)*ring[...,None]; aa=np.maximum(sh_*(r>n/2-1),ring); CACHE[k]=(cc,aa.astype(np.float32),p)
    cc,aa,p=CACHE[k]; paste(o,cc,aa,x-p,y-p,al); paste(o,c,a,x,y,al)
    c,a,p,l=spr('Thi Sử Hùng Ca',SC,34,KEM,sh=.95,blur=6,shc=(20,12,8)); paste(o,c,a,x+n+16-p,y+27-p,al); return o
def nengiay(): return cv2.GaussianBlur(cv2.resize(cv2.imread(str(TS/'giay.jpg'))[:,:,::-1],(SW,SH),interpolation=cv2.INTER_CUBIC),(0,0),1.2)
def chu_ky(t,t0,nguon=NGUON):
    """cảnh cuối dài khoảng 3 giây, bắt đầu ở giây t0"""
    u=t-t0; o,d=cam('flat',t,1.02+.012*u,src=S('giay',nengiay)); n=560; p=sm(t0-.05,t0+1.05,t); c,a=lgs(n)
    k='lgn'
    if k not in CACHE: yy,xx=np.mgrid[:n,:n]; q=noise(n,n,(38,15,5),31)*.55+.45*np.hypot(xx-n/2,yy-n/2)/(n/2); CACHE[k]=(q-q.min())/(q.max()-q.min())
    e=np.clip((p*1.2-CACHE[k])/.12,0,1).astype(np.float32); y0=430
    ha=np.clip(1-np.abs(np.hypot(*(np.mgrid[:n+60,:n+60]-(n+60)/2+.5))-n/2)/14,0,1)**2*.5*sm(t0+.6,t0+1.2,t); hc=np.zeros((n+60,n+60,3),np.float32)+np.array((60,38,24),np.float32); paste(o,hc,ha.astype(np.float32),W/2-n/2-30,y0-30); paste(o,c,a*e,W/2-n/2,y0)
    q=sm(t0+.7,t0+1.15,t); x=W/2; c,a,p_,l=spr('Thi Sử Hùng Ca',SC,fit('Thi Sử Hùng Ca',SC,118,860),MUC,**L); paste(o,c,a,x-l/2-p_,1075-p_,q)
    g=sm(t0+1.,t0+1.4,t); c,a,p_,l=spr('@thi.s.hng.ca',VN,46,SON,sh=.5,shc=(240,224,192),blur=8); paste(o,c,a,x-l/2-p_,1250-p_,g); text(o,nguon,W/2,1420,SCR,fit(nguon,SCR,36,1000),(92,66,44),g,sh=.4,shc=(240,224,192),blur=8); return o

# ---------- tự soát trước khi xuất
def soat(SH_,frame,g,buoc=.4):
    """đi qua cả phim, tìm lỗi mà máy thấy được: chữ khó đọc, chữ đè chữ, ra ngoài vùng an toàn, thơ quá nhiều dòng, ảnh lặp, cảnh tối, cảnh đứng lâu"""
    global NK,ANH_NK
    loi={}; dung={}; bang=[]; het=g.get('LOGO_HET',1e9)
    def them(k,t,nang=1): a=loi.setdefault(k,[t,t,nang]); a[1]=t
    for k in range(len(SH_)-1):
        a,b=SH_[k][0],SH_[k+1][0]; ANH_NK=set(); sang=[]
        if a>=min(g.get('KET',1e9),het)-.01: break                 # chữ ký cuối: cố định, không cần soát
        for t in np.arange(a+.12,b,buoc):
            NK=[]; f=frame(int(t*FPS)); v=[q for q in NK if q['txt']!='Thi Sử Hùng Ca']; sang.append(float(f[::16,::16].mean())/255)
            for q in v:
                x0,y0,x1,y1=q['box']; ten=q['txt'] if q['loai']!='phụ đề' else 'phụ đề'
                if q['tp']<(3. if q['size']>=60 else 4.): them("câu thơ khó đọc: chữ gần bằng màu nền (tương phản dưới 3)" if q['loai']=='thơ' else f"chữ khó đọc: '{ten}'",t)
                if q['size']>=34 and (x0<60 or x1>1000 or y0<250 or y1>1330): them(f"ra ngoài vùng an toàn: '{ten}'",t)
            hang=sorted({(q['box'][1]//40,q['loai']) for q in v if q['loai']=='thơ'}); so=0; tr=-9
            for y,_ in hang:
                if y-tr>1: so+=1
                tr=y
            if so>3: them(f"thơ dài {so} dòng một lúc: tách thành hai cảnh",t)
            for i,p in enumerate(v):
                for q in v[i+1:]:
                    if p['loai']==q['loai']=='thơ' or p['loai']==q['loai']=='phụ đề': continue
                    A,B=p['box'],q['box']; w,h=min(A[2],B[2])-max(A[0],B[0]),min(A[3],B[3])-max(A[1],B[1])
                    if w>14 and h>14: them(f"chữ đè chữ: '{p['txt']}' và '{q['txt']}'",t)
        NK=None; s=float(np.median(sang)) if sang else 1.; bang.append((a,b,sorted(ANH_NK),s))
        for n in ANH_NK: dung.setdefault(n,[]).append(k)
        if s<.10 and b-a>1.2: them("cảnh gần như đen: ngoài nắng nhìn điện thoại không thấy gì",a+.01)
        if b-a>9: them(f"một cảnh dài {b-a:.1f} giây: đổi khung hoặc thêm chuyển động",a+.01)
        if not ANH_NK and b-a>2.5: them("cảnh không có ảnh, chỉ có nền và chữ",a+.01,0)
    ANH_NK=None
    print("CẢNH"); [print(f"  {a:5.1f}-{b:5.1f}  sáng {s:.2f}  {', '.join(n) or '-'}") for a,b,n,s in bang]
    print("\nLỖI MÁY THẤY ĐƯỢC"); [print(f"  {a:5.1f}-{b:5.1f}s  {k}") for k,(a,b,_) in sorted(loi.items(),key=lambda z:z[1][0])] or print("  không có")
    for n,ks in dung.items():
        dot=1+sum(y-x>1 for x,y in zip(ks,ks[1:]))        # các cảnh liền nhau tính là một lần
        if dot>2 and n!='bia': print(f"  ảnh '{n}' quay lại {dot} lần: người xem thấy lặp")
    print("\nMáy không thấy được chữ đè mặt người, hình có đúng lời hay không, ảnh có chữ giả. Chụp `soi` ở giữa mỗi cảnh rồi tự nhìn theo references/tu-xem-lai.md")
# ---------- chạy
def chay(g):
    """g=globals() của canh.py. Cần: SH_ (danh sách cảnh), LOANG (giây loang mực ở chỗ chuyển), PHU ([(từ giây, tới giây)] có phụ đề).
    Tuỳ chọn: ycap(t) dời phụ đề, caption(o,t,y) thay kiểu phụ đề, LOGO_HET giây tắt logo góc."""
    SH_,LO=g['SH_'],g['LOANG']; PHU=g.get('PHU',[]); yc=g.get('ycap',lambda t:1205); capt=g.get('caption',caption); het=g.get('LOGO_HET',1e9)
    def frame(i):
        t=i/FPS
        for k in range(len(SH_)-1):
            if SH_[k][0]<=t<SH_[k+1][0]: break
        a,b=SH_[k][0],SH_[k+1][0]
        if a in LO and t<a+LO[a]: o=loang(SH_[k-1][1](t),SH_[k][1](t),(t-a+LO[a])/(2*LO[a]))
        elif b in LO and t>b-LO[b]: o=loang(SH_[k][1](t),SH_[k+1][1](t),(t-b+LO[b])/(2*LO[b]))
        else: o=SH_[k][1](t)
        o=fin(o,i)
        if any(x<=t<y for x,y in PHU): capt(o,t,yc(t))
        return goc(o,t,het)
    if sys.argv[1]=='so': print(round(DUR*FPS)); return
    if sys.argv[1]=='soat': return soat(SH_,frame,g)
    if sys.argv[1]=='soi':
        ims=[]
        for x in sys.argv[2].split(','):
            f=frame(min(int(float(x)*FPS),round(DUR*FPS)-1)); cv2.putText(f,x,(20,1890),0,1.6,(255,255,0),3); ims.append(cv2.resize(f,(360,640),interpolation=cv2.INTER_AREA))
        while len(ims)%5: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(sys.argv[3],np.vstack([np.hstack(ims[i:i+5]) for i in range(0,len(ims),5)])[:,:,::-1],[1,88])
    elif sys.argv[1]=='khung': cv2.imwrite(sys.argv[3],frame(int(float(sys.argv[2])*FPS))[:,:,::-1])
    elif sys.argv[1]=='xuat':
        a,b,f=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',f+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); assert p.wait()==0; os.replace(f+'.tmp.mp4',f)

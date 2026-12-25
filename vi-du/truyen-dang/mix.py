# Trộn tiếng: giọng đặt theo mốc phim, nhạc cắt theo đoạn, tiếng động tổng hợp
import subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; T=45.5; N=int(T*SR); rng=np.random.default_rng(7)
def rd(f,ch): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
seg=[(0.0,3.33,2.29),(3.52,6.85,2.57),(6.98,10.1,2.93),(10.2,13.62,2.95),(13.74,16.45,3.63),(16.55,19.25,4.03),(19.34,22.04,5.73),(22.08,24.8,6.01),(24.86,27.62,7.01),(27.70,28.60,7.23),(28.60,30.51,8.15)]
v=rd('src/v1.mp3',1)[:,0]; V=np.zeros(N,np.float32)
for a,b,o in seg:
    c=v[int(a*SR):int(b*SR)].copy(); k=int(.012*SR); c[:k]*=np.linspace(0,1,k); c[-k:]*=np.linspace(1,0,k)
    i=int((a+o)*SR); V[i:i+len(c)]+=c
def fir(n,dec,lo,hi):
    x=rng.standard_normal((int(n*SR),2)); t=np.arange(len(x))/SR; x*=np.exp(-t/dec)[:,None]
    x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x,axis=0); return x/np.sqrt((x**2).sum())
ir=fir(3.,.7,150,6000); irv=fir(1.6,.32,250,5000)
def rev(x,i,w):
    x=x if x.ndim==2 else np.repeat(x[:,None],2,1)
    return x+w*np.stack([fftconvolve(x[:,c],i[:,c])[:len(x)] for c in(0,1)],1)
Vs=rev(V,irv,.5)
# --- nhạc: (từ giây nhạc, đến, đặt tại giây phim, hệ số, vào, ra)
M=rd('src/nhac.mp3',2); mu=np.zeros((N,2))
def put(a,b,at,g,fi,fo,lift=0):
    c=M[int(a*SR):int(b*SR)].astype(float).copy(); n=len(c); t=np.arange(n)/SR
    c*=(g*10**(lift*t/20))[:,None]; f=int(fi*SR); c[:f]*=np.sin(np.linspace(0,np.pi/2,f))[:,None]
    f=int(fo*SR); c[-f:]*=np.cos(np.linspace(0,np.pi/2,f))[:,None]
    i=int(at*SR); c=c[:N-i]; mu[i:i+len(c)]+=c
put(0,17.9,.15,.85,.01,1.2,.75)
put(18,23.6,17.35,.95,.01,1.3,.8)
put(26,33.4,25.05,.8,.01,1.0,.8)
put(34,39.5,31.7,.6,.01,1.2,.6)
put(61.9,66.6,36.7,.8,.05,.7)
put(72.4,80,40.75,1.25,.7,1.5)
# --- tiếng động
fx=np.zeros((N,2))
def add(x,at,g,pan=0.):
    i=int(at*SR); x=np.asarray(x)[:max(0,N-i)]
    fx[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.2; fx[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
def tt(d): return np.arange(int(d*SR))/SR
def drum(f=52,d=1.6):
    t=tt(d); ph=2*np.pi*np.cumsum(f*(1+1.6*np.exp(-t*38)))/SR
    s=np.sin(ph)*np.exp(-t*3.4)+.35*np.sin(ph*1.59)*np.exp(-t*7)
    n=sosfilt(butter(2,[200,1800],'band',fs=SR,output='sos'),rng.standard_normal(len(t)))*np.exp(-t*45)*.5
    return np.tanh(1.5*(s+n))
def gong(d=5):
    t=tt(d); s=0
    for f,a,q in((98,1,.6),(147.3,.7,.7),(211,.6,.9),(263.7,.4,1.1),(392,.3,1.6),(531,.22,2.2),(688,.12,3)): s=s+a*np.sin(2*np.pi*f*t+.8*np.sin(2*np.pi*.7*t))*np.exp(-t*q)
    return s*(1-np.exp(-t*60))*.4
def clink(f):
    t=tt(.5); s=sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*q) for r,a,q in((1,1,24),(2.76,.6,34),(5.4,.35,50)))
    n=sosfilt(butter(2,[1500,9000],'band',fs=SR,output='sos'),rng.standard_normal(len(t)))*np.exp(-t*70)
    grit=sosfilt(butter(2,[700,4000],'band',fs=SR,output='sos'),rng.standard_normal(len(t)))*np.exp(-((t-.12)/.07)**2)*.25
    return s*.35+n*.8+grit
def whoosh(d,lo,hi,pk=.6):
    t=tt(d); n=rng.standard_normal(len(t)); out=np.zeros(len(t)); K=24
    for k in range(K):
        a,b=int(k*len(t)/K),int((k+1)*len(t)/K); fc=lo*(hi/lo)**(k/K)
        sos=butter(2,[fc*.6,min(fc*1.7,20000)],'band',fs=SR,output='sos'); out[a:b]=sosfilt(sos,n[max(0,a-2000):b])[-(b-a):]
    u=t/d; env=np.where(u<pk,(u/pk)**2,((1-u)/(1-pk)).clip(0)**1.5); return out*env
def shimmer(d,seed):
    r=np.random.default_rng(seed); x=np.zeros(int(d*SR)); sc=[1046.5,1174.7,1396.9,1568,1760,2093,2349,2793.8]
    for _ in range(int(d*16)):
        s=r.uniform(0,d-.6); f=sc[r.integers(8)]*(1+r.integers(2)); t=tt(.6); i=int(s*SR); x[i:i+len(t)]+=np.sin(2*np.pi*f*t)*np.exp(-t*9)*r.uniform(.2,1)
    return x*.12
# sóng biển
t=np.arange(N)/SR
for c,p in((0,0.),(1,1.3)):
    n=rng.standard_normal(N); w=sosfilt(butter(2,[180,2600],'band',fs=SR,output='sos'),n); b=sosfilt(butter(2,320,fs=SR,output='sos'),n)
    e=.45+.55*np.sin(2*np.pi*t/5.3+p)**2
    calm=np.interp(t,[0,16,22,24,31,36,45],[1,.8,.8,1.25,.7,1,1.1])
    fx[:,c]+=(w*.028+b*.022)*e*calm
fire=sosfilt(butter(2,900,'high',fs=SR,output='sos'),rng.standard_normal(N))*(rng.random(N)>.9996); fire=np.convolve(fire,np.exp(-np.arange(500)/60),'same')
fx+=(fire*np.interp(t,[0,2,4,20.6,21,22.6],[.12,.12,.0,.0,.09,0]))[:,None]
add(drum(),.15,.8);add(gong(),.15,.35)
for x,g in((3.9,.22),(6.15,.4),(9.9,.5),(13.2,.3),(14.95,.75),(17.4,.9),(18.0,.35),(18.4,.5),(19.0,.35),(19.4,.6),(20.2,.35),(25.0,.95),(28.1,.7),(35.1,.9),(38.42,1.)): add(drum(52 if g>.45 else 66),x,g*.75)
add(gong(6),22.4,.32);add(gong(6),38.42,.4)
han=[25.198,25.438,25.838,26.158,26.558,26.878,27.158,28.198,28.438,28.918,29.158,29.558,29.878,30.118]
for i,h in enumerate(han): add(clink(1500+90*((i*5)%7)),h-.02,.42,(-.25 if i>6 else .25))
add(whoosh(1.2,300,2500),9.0,.16);add(whoosh(1.3,250,1800),14.2,.22);add(whoosh(1.1,400,3000),16.2,.16);add(whoosh(1.6,2500,250,.2),22.0,.14);add(whoosh(1.1,300,2200),24.1,.18)
add(whoosh(2.2,400,4200,.8),32.6,.16);t2=tt(1.6);add(sum(np.sin(2*np.pi*f*t2)*np.exp(-t2*q) for f,q in((2240,2.6),(3390,3.4),(5210,5)))*.12,34.2,.32)
add(whoosh(1.3,3000,500,.35),35.3,.2);add(whoosh(1.0,500,5000,.85),37.45,.2)
add(shimmer(2.2,3),35.8,.6);add(shimmer(4.5,4),38.4,.7)
fx=rev(fx,ir,.55)
# --- hạ nền khi có giọng
e=np.abs(V); k=int(.05*SR); e=np.sqrt(np.convolve(V**2,np.ones(k)/k,'same'))
g=np.where(e>.012,1.,0.); att=int(.12*SR);rel=int(.5*SR); g=np.convolve(g,np.ones(int(.35*SR))/int(.35*SR),'same').clip(0,1); g=np.minimum(1,g*2)
duck=(1-.52*g)[:,None]
def lufs(x,a=None):
    y=x if a is None else x[a]; p=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=framelog=quiet','-f','null','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stderr.decode()
    return float([l for l in p.splitlines() if ' I:' in l][-1].split()[1])
Vs*=10**((-15-lufs(Vs))/20)
bed=mu*.8+fx*.9; bed*=10**((-17.5-lufs(bed))/20); bd=bed*duck; m=g>.9
print('giọng',lufs(Vs,m),'nền khi có giọng',lufs(bd,m),'nền',lufs(bed))
mix=Vs+bd; mix*=np.interp(t,[0,.02,44.2,45.5],[0,1,1,0])[:,None]
mix.astype(np.float32).tofile('/tmp/mix.f32')
subprocess.run(f'ffmpeg -v error -y -f f32le -ar {SR} -ac 2 -i /tmp/mix.f32 -af alimiter=limit=0.84:level=false,loudnorm=I=-14:TP=-1.2:LRA=11 -ar {SR} -c:a pcm_s16le assets/mix.wav',shell=True,check=True)
print(subprocess.run("ffmpeg -hide_banner -nostats -i assets/mix.wav -af ebur128=framelog=quiet:peak=true -f null - 2>&1 | grep -E ' I:|LRA:|Peak:'; ffprobe -v error -of csv=p=0 -show_entries format=duration assets/mix.wav",shell=True,capture_output=True,text=True).stdout)

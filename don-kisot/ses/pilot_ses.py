"""Pilotun müziği ve sesleri: baştan sona hesapla üretilir (Karplus-Strong gitar, kajon, kâğıt sesleri). Dış varlık yok."""
import numpy as np, sys, wave
SR=48000; T=56.0; N=int(SR*T); L=np.zeros(N+SR*4); R=np.zeros(N+SR*4); YL=np.zeros_like(L); YR=np.zeros_like(L); rg=np.random.default_rng(1605)
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
def koy(x,t,g=1,p=0,y=.25):
    i=int(t*SR)
    if i<0 or i>=N: return
    x=x[:len(L)-i]; a=(p+1)*np.pi/4; L[i:i+len(x)]+=x*g*np.cos(a)*1.2; R[i:i+len(x)]+=x*g*np.sin(a)*1.2; YL[i:i+len(x)]+=x*g*y; YR[i:i+len(x)]+=x*g*y
def bant(x,a,b,o=2): return sosfilt(butter(o,[a/(SR/2),min(b/(SR/2),.98)],'band',output='sos'),x)
_b={}
def tel(m,sure=2.2,sert=.55,par=.5):
    k=(m,round(sure,1),round(sert,2))
    if k in _b: return _b[k]
    f=440*2**((m-69)/12); P=SR/f-.5; n=int(P); fr=P-n; M=int(sure*SR); e=rg.uniform(-1,1,n); e=lfilter([sert],[1,-(1-sert)],e); q=int(n*.18); e=e-np.roll(e,q)
    buf=np.zeros(M+n); x=np.zeros(M); x[:n]=e; ro=.5**(1/(f*(.9 if m<52 else .55 if m<67 else .32)*1.35)); a=np.zeros(n+3); a[0]=1; c=[.5*(1-fr),.5,.5*fr]; a[n]-=ro*c[0]; a[n+1]-=ro*c[1]; a[n+2]-=ro*c[2]
    y=lfilter([1],a,x); g=y+.5*bant(y,85,125)+.35*bant(y,190,260); g*=np.exp(-np.arange(M)/SR*.7); g[-600:]*=np.linspace(1,0,600); g/=np.abs(g).max()+1e-9; _b[k]=g; return g
nt=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def m(s): a=nt[s[0]]; i=1; 
def mid(s):
    a=nt[s[0]]; i=1
    if s[1] in '#b': a+=1 if s[1]=='#' else -1; i=2
    return a+12*(int(s[i:])+1)
def gur(sure,a,b,atk=.02,bir=2.0):
    n=int(sure*SR); t=np.arange(n)/SR; x=bant(rg.normal(0,1,n),a,b); return x*np.minimum(1,t/atk)*np.exp(-t/sure*bir*2)/3
def kajon(g=1,k=0):
    n=int(.35*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*(62+50*np.exp(-t*40))*t)*np.exp(-t*16) if not k else 0)+ (gur(.12,900,5200,.001,3)[:n].tolist()+[0]*(n-int(.12*SR)) and np.pad(gur(.12,900,5200,.001,3),(0,n-int(.12*SR))))*(.9 if k else .12)
def alkis(): 
    x=np.zeros(int(.16*SR)); 
    for d in (0,.009,.021): b=gur(.07,1100,3400,.0008,3); i=int(d*SR); x[i:i+len(b)]+=b
    return x
def hisirti(s=.5,a=1500,b=9000,g=1): # kâğıt
    n=int(s*SR); t=np.linspace(0,1,n); x=bant(rg.normal(0,1,n),a,b); z=np.interp(t,np.linspace(0,1,26),rg.uniform(.2,1,26)); return x*z*np.sin(np.pi*t)**1.3*g/3
def tok(f=170,s=.16): n=int(s*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*f*(1+.5*np.exp(-t*60))*t)*np.exp(-t*34)+.35*np.pad(gur(.05,700,4000,.001,3),(0,n-int(.05*SR)))
def vuv(s=.4,a=300,b=2400): n=int(s*SR); t=np.linspace(0,1,n); return bant(rg.normal(0,1,n),a,b)*np.sin(np.pi*t)**2/3
AK={'Am':('A2','E3','A3','C4','E4','A4'),'G':('G2','D3','G3','B3','D4','G4'),'F':('F2','C3','F3','A3','C4','F4'),'E':('E2','B2','E3','G#3','B3','E4'),'Dm':('D3','A3','D4','F4','A4','D5'),'C':('C3','G3','C4','E4','G4','C5'),'A':('A2','E3','A3','C#4','E4','A4'),'E7':('E2','B2','D3','G#3','B3','E4')}
def arp(ak,t0,olc,g=.3,yon=(0,2,3,4,5,4,3,2),s=1.0,ek=None):
    v=AK[ak]; h=olc/len(yon)
    for i,k in enumerate(yon): koy(tel(mid(v[k]),2.0 if k else 2.8,.5 if k else .4),t0+i*h+rg.normal(0,.004),g*(1.15 if i==0 else .7+.2*rg.random())*s,(k-2.5)*.14)
def rasg(ak,t0,g=.3,ters=0,ar=.012):
    v=AK[ak]; v=v[::-1] if ters else v
    for i,n in enumerate(v): koy(tel(mid(n),1.6,.75),t0+i*ar,g*(.8+.2*rg.random()),(i-2.5)*.1)
def ezgi(ns,t0,dt,g=.4,p=.1):
    for i,(n,b,u) in enumerate(ns): koy(tel(mid(n),max(1.2,u*dt*1.6),.7),t0+b*dt,g,p,.4)
def bas(n,t,g=.5): koy(tel(mid(n),2.4,.28),t,g,0,.1)
def yayli(ns,t0,s,g=.05):
    n=int(s*SR); t=np.arange(n)/SR; z=np.minimum(1,t/(s*.4))*np.minimum(1,(s-t)/(s*.35))
    for k in ns:
        f=440*2**((mid(k)-69)/12); x=sum(np.sin(2*np.pi*f*h*t*(1+.0009*d)+3*h+.25*np.sin(2*np.pi*5.1*t+d))/h**1.5 for h in range(1,7) for d in (-1,1)); koy(x*z,t0,g/len(ns),rg.uniform(-.4,.4),.8)
# 0–2.5 kapak: tek sesler
for n,t,g in (('E3',.35,.30),('B3',.95,.22),('E4',1.55,.24),('F4',2.05,.26)): koy(tel(mid(n),3,.45),t,g,.1,.6)
koy(hisirti(1.9,700,7000,1.5),2.55,1,-.2); koy(vuv(1.5,150,900),2.9,1.2); 
for i in range(3): koy(hisirti(.7,2000,10000,1.1),3.1+i*.32,1,-.4+i*.3)
koy(tok(75,.4),4.75,.9); rasg('Am',4.78,.22,0,.03)
# 4.6–7.4 oda: yükselen kırık akor
for i,n in enumerate(['A3','C4','E4','A4','B4','C5','E5']): koy(tel(mid(n),2,.6),5.05+i*.30,.22+.01*i,-.3+.1*i,.4)
for t,f in ((5.35,120),(5.75,140),(5.98,150),(6.4,210),(6.62,230),(6.82,260)): koy(tok(f),t,.55,rg.uniform(-.5,.5)); koy(hisirti(.35,1400,8000,.9),t-.25,1,rg.uniform(-.5,.5))
# 7.6–14.4 tarlalar: 4 ölçü × 1.7
O=1.7
for i,a in enumerate(('Am','G','F','E')): arp(a,7.6+i*O,O,.30); 
ezgi([('E5',0,1.5),('D5',1.5,.5),('C5',2,1.5),('B4',3.5,.5),('A4',4,1.5),('G4',5.5,.5),('F4',6,1),('G#4',7,1)],7.6,O/2,.26)
for i,a in enumerate([7.9,9.7,10.5,11.2,11.8,12.3]):
    s=[3.5,2.7,2.6,2.5,2.4,2.4][i]; koy(hisirti(.5,1200,7000,.8),a+.16*s,1,.5); koy(hisirti(.4,1800,9000,.9),a+.36*s,1,.35); koy(tok(190,.12),a+.55*s,.4,.2); koy(vuv(.5,400,2600),a+.72*s,.5,-.1); koy(tok(140),a+s-.08,.6,-.5)
# 14.4–21.2 gün gece: 6 ölçü, giderek hızlanır; kajon
t=14.4; 
for i,(a,o) in enumerate((('Am',1.45),('G',1.3),('F',1.15),('E',1.0),('Am',.85),('F',.55),('E',.5))):
    arp(a,t,o,.28,(0,3,4,5,4,3,4,3)); 
    for k in range(4): koy(kajon(1,k%2),t+k*o/4,.20+.03*i,.1)
    t+=o
for i in range(64):
    u=14.2+4.9*(i/64)+np.sin(i*127.1+311.7)%1*.3
    for k in range(2): koy(gur(.018,3200,9000,.0006,3),u+.35+k*rg.uniform(.2,.5),.20,rg.uniform(-.4,.1),.1)
# 21.2–27.2 gece ve gölge: seyrek, alçak
rasg('E',21.25,.24,0,.05); yayli(('E3','B3','E4'),21.6,5.6,.10); koy(tok(110,.3),22.0,.5,.3); koy(hisirti(.5,900,5000,.6),21.7,1,.3)
for n,t,g in (('E2',22.6,.5),('F2',23.9,.5),('E2',25.3,.5)): bas(n,t,g); koy(kajon(),t,.30)
ezgi([('B4',0,1),('C5',1,.5),('B4',1.5,.5),('A4',2,.5),('G#4',2.5,1.5),('F4',4,.5),('E4',4.5,2)],23.3,.62,.26,.2)
koy(vuv(1.6,90,500),23.0,1.4,.3)
# 27–31.8 atölye: palmas, makas
koy(hisirti(.5,900,6000,1),26.7,1,-.4); koy(vuv(.5,300,1800),27.65,.8,.2); koy(tok(150,.25),28.12,.8,.2); B=.42
for i in range(9):
    tt=28.2+i*B; koy(alkis(),tt+B/2,.30,.4 if i%2 else -.4); koy(kajon(),tt,.26)
for i,a in enumerate(('Am','Am','G','G','F','F','E','E','E7')): rasg(a,28.2+i*B,.13,i%2,.008)
for i in range(6): koy(gur(.10,3500,12000,.002,2.2),28.3+i*.30,.34,.25,.1); koy(gur(.03,5000,14000,.0005,3),28.38+i*.30,.35,.25,.1)
koy(hisirti(.6,800,6000,1),30.0,1,.2); koy(tok(140,.2),30.95,.5,.2)
# 32.0 vuruş; sessizlik
koy(vuv(.30,700,5000),31.78,1.5,.2); koy(tok(95,.35),32.0,1.3,.2); koy(hisirti(.35,600,7000,2.2),31.98,1.1,.2)
for i,t in enumerate((32.18,32.38,32.55,32.78,33.0)): koy(tok(200+40*i,.12),t,.5-.07*i,.1+.15*i)
# 33.4 yeniden
for i,n in enumerate(['E4','G#4','B4','D5','E5']): koy(tel(mid(n),1.6,.7),33.45+i*.2,.24,-.2+.1*i,.4)
koy(hisirti(.7,1000,7000,.8),33.4,1,.2)
for i in range(4): koy(gur(.25,1800,5200,.001,2.4),34.25+i*.2,.45,.2,.3); koy(tok(420,.08),34.25+i*.2,.3,.2)
koy(vuv(.4,600,3500),35.0,.9,.1)
# 35.6–36.6 kılıç havada: titreme
for i in range(15): koy(tel(mid('E5'),.5,.6),35.55+i*.075,.05+.011*i if i<11 else .17-.02*(i-11),.15,.5)
for n,t in (('B3',36.85),('G#3',37.15),('E3',37.5)): koy(tel(mid(n),2,.5),t,.28,0,.4)
koy(vuv(.35,500,3200),37.38,1.3); koy(vuv(.7,250,1600),37.55,.8); koy(tok(150,.3),38.35,1.1); koy(hisirti(.45,900,7000,.9),37.95,1); koy(tok(110,.25),38.36,.6)
# 38.9 yol: tam tema, 3'lü tartı (ölçü 1.26 sn)
O=1.26; t0=38.92; ak=['Am','Am','G','G','F','F','E','E','Am','G','F','E']
for i,a in enumerate(ak):
    t=t0+i*O; g=.17 if i<2 else .21; rasg(a,t,g,0,.010); rasg(a,t+O*.5,g*.55,1,.007); rasg(a,t+O*2/3,g*.7,0,.007); rasg(a,t+O*5/6,g*.5,1,.007); bas(AK[a][0],t,.36); koy(kajon(),t,.36); koy(kajon(1,1),t+O*.5,.22); koy(kajon(),t+O*2/3,.20); koy(alkis(),t+O/3,.16,-.4); koy(alkis(),t+O*5/6,.14,.4)
ez=[('A4',2,.5),('B4',2.5,.5),('C5',3,.67),('D5',3.67,.33),('E5',4,1.5),('D5',5.5,.5),('C5',6,.5),('B4',6.5,.5),('E5',7,.6),('F5',8,.67),('E5',8.67,.33),('D5',9,.5),('C5',9.5,.5),('C5',10,.67),('D5',10.67,.33),('B4',11,1),('A4',12,2)]
ezgi(ez,t0,O,.36,.12)
koy(vuv(.6,300,2000),38.95,.7,.3); koy(vuv(1.2,120,900),39.5,1.5); koy(hisirti(1.0,700,6000,1.4),39.6,1); koy(tok(80,.4),40.7,.8)
koy(hisirti(4.5,1500,6500,.5),41.4,1,.5)
for t in (42.9,45.3,49.9): koy(tok(330,.1),t+.12,.5); koy(hisirti(.25,2000,9000,.8),t,1)
# nal: kâğıt tıkırtı
t=41.3
while t<54.8:
    s=1 if t<50 else kis if False else max(.2,1-(t-50)/7); koy(tok(260+rg.uniform(-20,20),.09),t,.17*s,.1,.15); koy(gur(.03,1200,5000,.001,3),t,.12*s,.1,.1)
    if t>48.4: koy(tok(360+rg.uniform(-20,20),.07),t+.17,.10*s,-.35,.15)
    t+=.3506
# 56.5'e kapanış
tE=t0+12*O
for i,a in enumerate(('F','E7')): arp(a,tE-0+i*.0,0.01,0) if False else None
yayli(('A3','C4','E4','A4'),47.6,8.4,.09); arp('Am',tE,1.0,.24,(0,2,3,4,5,4)); 
son=min(tE,56.56)
# oda sesi ve karışım
n=int(2.2*SR); tt=np.arange(n)/SR; ir=lambda s: sosfilt(butter(2,[180/(SR/2),5200/(SR/2)],'band',output='sos'),np.random.default_rng(s).normal(0,1,n))*np.exp(-tt*3.1)*np.minimum(1,tt/.012)
def yan(y,s): i=ir(s); i/=np.sqrt((i**2).sum()); return fftconvolve(y,i)[:len(y)]
A=np.stack([L+yan(YL,3)*.9,R+yan(YR,4)*.9])[:, :N]; A[:, -int(1.4*SR):]*=np.cos(np.linspace(0,np.pi/2,int(1.4*SR)))**1.2
A=np.tanh(A*1.5); A*=.80/np.abs(A).max(); w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((A.T*32767).astype('<i2').tobytes()); w.close(); print('rms',np.sqrt((A**2).mean()), [round(float(np.sqrt((A[:,int(i*SR*4):int((i+1)*SR*4)]**2).mean())),3) for i in range(14)])

"""Don Kişot'un müziği, sesleri ve miksi: baştan sona hesapla üretilir (Karplus-Strong gitar, kajon, el çırpma, yaylı, rüzgâr, dalga, kâğıt). Dış varlık yok, ezgi özgün.
python muzik.py -> VERI/ana.wav (sözlü, -14 LUFS) ve VERI/ana_sozsuz.wav"""
import numpy as np, sys, os, json, wave, subprocess
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
from scipy.ndimage import maximum_filter1d
S_=os.environ.get('DK','/tmp/claude-0/s/591165240433/scratchpad/dk'); VERI=S_+'/veri'; J=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../film/zaman.json')); W=J['W']; Z=J['Z']; B=J['B']; D=J['D']
SR=48000; T=D; N=int(SR*T); K_=N+SR*5; yeni=lambda: [np.zeros(K_) for _ in range(4)]; MZ=yeni(); EF=yeni(); BUS=MZ; rg=np.random.default_rng(1605)
def z(q,s=None,n=0,son=0): # sözün saati; s sözcüğün başı ("kapı" → kapısını da olur)
    if s is None: return Z[q][son]
    e=[w for w in W[q] if w[0].lower().startswith(s.lower())]; assert e,(q,s); return e[n][1+son]
def koy(x,t,g=1,p=0,y=.25,bus=None):
    L,R,YL,YR=bus or BUS; i=int(t*SR)
    if i>=N or i+len(x)<=0: return
    if i<0: x=x[-i:]; i=0
    x=x[:len(L)-i]; a=(p+1)*np.pi/4; L[i:i+len(x)]+=x*g*np.cos(a)*1.2; R[i:i+len(x)]+=x*g*np.sin(a)*1.2; YL[i:i+len(x)]+=x*g*y; YR[i:i+len(x)]+=x*g*y
def ef(x,t,g=1,p=0,y=.25): koy(x,t,g,p,y,EF)
def bant(x,a,b,o=2): return sosfilt(butter(o,[a/(SR/2),min(b/(SR/2),.98)],'band',output='sos'),x)
_b={}
def tel(m,sure=2.2,sert=.55,par=.5):
    k=(m,round(sure,1),round(sert,2))
    if k in _b: return _b[k]
    f=440*2**((m-69)/12); P=SR/f-.5; n=int(P); fr=P-n; M=int(sure*SR); e=rg.uniform(-1,1,n); e=lfilter([sert],[1,-(1-sert)],e); q=int(n*.18); e=e-np.roll(e,q)
    buf=np.zeros(M+n); x=np.zeros(M); x[:n]=e; ro=.5**(1/(f*(.9 if m<52 else .55 if m<67 else .32)*1.35)); a=np.zeros(n+3); a[0]=1; c=[.5*(1-fr),.5,.5*fr]; a[n]-=ro*c[0]; a[n+1]-=ro*c[1]; a[n+2]-=ro*c[2]
    y=lfilter([1],a,x); g=y+.5*bant(y,85,125)+.35*bant(y,190,260); g*=np.exp(-np.arange(M)/SR*.7); g[-600:]*=np.linspace(1,0,600); g/=np.abs(g).max()+1e-9; _b[k]=g; return g
nt=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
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
def tok(f=170,s=.16): n=int(max(s,.06)*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*f*(1+.5*np.exp(-t*60))*t)*np.exp(-t*34)+.35*np.pad(gur(.05,700,4000,.001,3),(0,n-int(.05*SR)))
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

AK.update({'Bb':('Bb2','F3','Bb3','D4','F4','Bb4'),'Em':('E2','B2','E3','G3','B3','E4'),'D':('D3','A3','D4','F#4','A4','D5')})
kagit=lambda t,s=.6,g=1,p=0,a=900,b=7500: ef(hisirti(s,a,b,1.2),t,g,p)
vur=lambda t,f=150,g=.6,p=0,s=.22: ef(tok(f,s),t,g,p)
esin=lambda t,s=.6,g=1,p=0,a=250,b=2200: ef(vuv(s,a,b),t,g,p)
def ruzgar(t0,s,g=.5,a=140,b=900,hiz=.23,ac=.25,ka=.25):
    n=int(s*SR); t=np.arange(n)/SR; r=np.random.default_rng(int(abs(t0)*7)); zz=np.minimum(1,t/(s*ac+.01))*np.minimum(1,(s-t)/(s*ka+.01))
    for p in (-.7,.7): x=bant(r.normal(0,1,n),a,b); d=.62+.38*np.sin(2*np.pi*hiz*t+p*2+r.uniform(0,6))*np.sin(2*np.pi*hiz*.37*t+1); ef(x*zz*d/3,t0,g,p,.15)
def kanat(t,g=.6,p=0,s=1.5): n=int(s*SR); u=np.linspace(0,1,n); ef(bant(rg.normal(0,1,n),70,420)*np.sin(np.pi*u)**2.4/2.4,t,g,p,.3) # dev kanat havayı süpürür
def gicir(t,g=.12,p=0,s=.8,f=210):
    n=int(s*SR); u=np.arange(n)/SR; fr=f*(1+.10*np.sin(2*np.pi*1.3*u)+.03*np.interp(u,np.linspace(0,s,20),rg.uniform(-1,1,20))); ph=np.cumsum(fr)/SR; x=(np.mod(ph,1)<.10).astype(float)-.10; ef(bant(x,300,2600)*np.sin(np.pi*u/s)**.7,t,g,p,.4)
def ugultu(ns,t0,s,g=.12,ac=.3,ka=.3,bus=None): # devlerin kalın sesi: yaylı + dip
    n=int(s*SR); t=np.arange(n)/SR; zz=np.minimum(1,t/(s*ac+.01))*np.minimum(1,(s-t)/(s*ka+.01))
    for q in ns:
        f=440*2**((mid(q)-69)/12); x=sum(np.sin(2*np.pi*f*h*t*(1+.0012*d)+h*1.7+.18*np.sin(2*np.pi*.31*t+d*h))/h**1.15 for h in range(1,9) for d in (-1,1)); x*=.80+.20*np.sin(2*np.pi*.62/2*t); koy(x*zz,t0,g/len(ns)/2.2,0,.5,bus)
def dalga(t0,s,g=.5):
    n=int(s*SR); u=np.linspace(0,1,n); r=np.random.default_rng(int(abs(t0)*13)); e=np.where(u<.38,(u/.38)**1.7,(1-(u-.38)/.62)**1.5)
    for p in (-.6,.6): ef(bant(r.normal(0,1,n),160,1100)*e/3+.7*bant(r.normal(0,1,n),1800,8500)*np.roll(e,int(.08*n))**2/3,t0,g,p,.12)
def cin(t,m='A5',g=.2,s=1.6,p=.1,sert=1.): # pirinç leğen, ayna, kalkan
    n=int(s*SR); u=np.arange(n)/SR; f=440*2**((mid(m)-69)/12); x=sum(a*np.sin(2*np.pi*f*r*u+i)*np.exp(-u*(1.6+i*1.5)*1.6/s) for i,(r,a) in enumerate(((1,1),(2.02,.6),(2.94,.45*sert),(4.21,.30*sert),(5.43,.2*sert)))); x*=np.minimum(1,u/.002); koy(x/2.4,t,g,p,.7,EF)
def ates(t0,s,g=.5):
    n=int(s*SR); u=np.linspace(0,1,n); e=np.minimum(1,u*5)*np.minimum(1,(1-u)*4); ef(bant(rg.normal(0,1,n),110,700)*e/3.2,t0,g,0,.2)
    for _ in range(int(s*11)): ef(gur(.012,1800,8000,.0005,3),t0+.1*s+rg.random()*s*.85,g*rg.uniform(.2,1.),rg.uniform(-.6,.6),.15)
def nal(t0,t1,hiz=.34,g=.3,kos=0,art=0,p=0): # kos: üçlü dörtnala; art: giderek açılır
    t=t0
    while t<t1:
        u=(t-t0)/(t1-t0); a=g*(1-art+art*u)
        for d,q in (((0,1),(.33,.7),(.62,.85)) if kos else ((0,1),(.5,.72))): f=rg.uniform(-14,14); ef(tok((128 if kos else 240)+f,.13),t+d*hiz,a*q,p,.2); ef(gur(.03,900,4200,.001,3),t+d*hiz,a*q*.6,p,.12)
        t+=hiz*(1-.18*kos*u)
def esekn(t0,t1,hiz=.42,g=.12,p=-.2):
    t=t0
    while t<t1: ef(tok(360+rg.uniform(-25,25),.08),t,g,p,.15); ef(tok(330+rg.uniform(-25,25),.07),t+hiz*.55,g*.75,p,.15); t+=hiz
def titre(n_,t0,s,g=.12,hiz=.075,tep=.5,p=.1): # tremolo
    k=int(s/hiz)
    for i in range(k): u=i/k; a=u/tep if u<tep else (1-u)/(1-tep); koy(tel(mid(n_),.55,.55),t0+i*hiz,g*(.25+.75*a),p,.5)
def yol(t0,ak,O=1.26,g=.19,palmas=1,davul=1,bg=.32): # yol temasının eşliği, üçlü tartı
    for i,a in enumerate(ak):
        t=t0+i*O; rasg(a,t,g,0,.010); rasg(a,t+O*.5,g*.55,1,.007); rasg(a,t+O*2/3,g*.7,0,.007); rasg(a,t+O*5/6,g*.5,1,.007); bas(AK[a][0],t,bg)
        if davul: koy(kajon(),t,.32*davul); koy(kajon(1,1),t+O*.5,.20*davul); koy(kajon(),t+O*2/3,.18*davul)
        if palmas: koy(alkis(),t+O/3,.15*palmas,-.4); koy(alkis(),t+O*5/6,.13*palmas,.4)
    return t0+len(ak)*O
TEMA=[('A4',0,.5),('B4',.5,.5),('C5',1,.67),('D5',1.67,.33),('E5',2,1.5),('D5',3.5,.5),('C5',4,.5),('B4',4.5,.5),('E5',5,.6),('F5',6,.67),('E5',6.67,.33),('D5',7,.5),('C5',7.5,.5),('C5',8,.67),('D5',8.67,.33),('B4',9,1),('A4',10,2)]
DUL=[('E5',0,1.5),('F5',1.5,.5),('E5',2,1),('C5',3,1),('D5',4,1.5),('E5',5.5,.5),('D5',6,1),('B4',7,1),('C5',8,1.5),('D5',9.5,.5),('C5',10,1),('A4',11,1),('B4',12,3)] # Dulsinea: köylü kızı
kay=lambda e,d: [( (lambda m_: ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'][m_%12]+str(m_//12-1))(mid(n)+d),b,u) for n,b,u in e]
ark=lambda aks,t0,O,g=.2,yon=(0,2,3,4,5,4,3,2),s=1: [arp(a,t0+i*O,O,g,yon,s) for i,a in enumerate(aks)]
def yuks(t0,ns=('E3','A3','B3','C#4','E4','A4','C#5','E5'),dt=.13,g=.24): [koy(tel(mid(n),2.4,.6),t0+i*dt,g+.01*i,-.35+.1*i,.5) for i,n in enumerate(ns)]
def duse(t,g=1.): vur(t,72,1.0*g,0,.5); vur(t+.02,120,.8*g,.2,.3); kagit(t-.02,.5,1.1*g,.1,500,7000)
def cirlak(t0,s,g=.02): # gece böcekleri: iki yanda, birbirine cevap verir
    n=int(s*SR); u=np.arange(n)/SR; z_=np.minimum(1,u/2.)*np.minimum(1,(s-u)/2.)
    for p,f,h,k in ((-.7,4150,1.35,0),(.75,4520,1.72,.6),(.2,3900,2.3,1.1)): v=np.mod(u+k,h); a=(v<.42)*(.5-.5*np.cos(2*np.pi*np.minimum(v,.42)/.42*7)); ef(np.sin(2*np.pi*f*u)*a*z_,t0,g*(.5 if p==.2 else 1),p,.5)
# yataklar: söz ve müzik arasında ses hiç "ölmez"; açık havada hafif yel, gecede böcek
for a_,b_,g_ in ((z('B08'),B['C']+14,.13),(z('E01')-1,z('E05')+3,.13),(z('E05')+3,B['F']-2,.16),(z('F01',son=1),z('F03')+.5,.10)): ruzgar(a_,b_-a_,g_,260,1500,.17,.12,.12)
for a_,b_,g_ in ((z('C02'),z('C03')-1.5,.016),(z('D02')-1.2,z('D02','Karşılarına'),.030),(z('F03')-.8,B['G']-1.0,.020),(B['H']+3.,z('H11',son=1)+.6,.0085)): cirlak(a_,b_-a_,g_)
# ---- A ve I'nın ortak açılışı: aynı çekim, aynı ses. s: çekimin kendi saati
def acilis(t0,son):
    ruzgar(t0-.6,son+2,.62,110,760,ac=.08,ka=.15); ugultu(('E2','B2'),t0+.2,min(son,9.2),.15,.25,.35); ugultu(('F2','C3'),t0+6.6,min(son-6.2,7.),.12,.3,.4)
    for i,(s,g) in enumerate(((.9,.55),(3.4,.65),(5.9,.75),(8.4,.80),(10.9,.8))):
        if s<son: kanat(t0+s,g*1.6,(-1)**i*.35,1.9); gicir(t0+s+.3,.10,(-1)**i*.3,1.1,150+20*i); koy(kajon(),t0+s+.9,.42)
    for s,n,g in ((1.2,'E3',.22),(1.9,'F3',.18),(4.2,'E3',.22),(4.9,'F3',.20),(5.6,'G#3',.2),(7.4,'F3',.2),(8.1,'E3',.22),(9.6,'B2',.26)):
        if s<son: koy(tel(mid(n),3,.42),t0+s,g,.1,.7)
acilis(0,12.0)
# A: hücum, "yel değirmeni", bilinen hikâye, susan rüzgâr, kapanan dünya
t=z('A02','Mızrağını'); nal(t-2.25,t-.45,.60,.24,0,.4,-.5); esin(t-.1,.7,1.2,.3); cin(t+.55,'E6',.05,.8,.3); titre('E4',t+.4,z('A03')-t-.5,.13,.07,.9); nal(z('A02','atını')-.1,z('A03')-.15,.36,.62,1,.75); [koy(kajon(),z('A02','atını')+i*.36,.24+.03*i) for i in range(8)]; rasg('E',z('A02','sürdü')+.3,.24,0,.014); vur(z('A03')-.1,110,.6); kagit(z('A03')-.15,.4,.7)
yuks(z('A03','Onlar')-.05); ruzgar(z('A03','Onlar'),13.2,.22,300,1800,ac=.1,ka=.5); t=z('A04')-.15; O=1.72
ark(('Am','G','F','E','Am'),t,O,.22); ezgi(TEMA[:9],t+O*1.0,O/2,.20,.15); rasg('Am',z('A04','Don')-.02,.22,0,.022); bas('A2',z('A04','Don'),.4)
for i,n in enumerate(('E4','F4','E4','C4')): koy(tel(mid(n),3,.45),z('A05')+.1+i*.95,.17,.1,.7)
yayli(('A2','E3','C4'),z('A05','Don')-.8,8.2,.10); [koy(tel(mid(n),2.6,.4),z('A05','Yatağının')+i*.9,.15,.2,.7) for i,n in enumerate(('A3','C4','E4','D4','C4'))]
t=z('A05',son=1); esin(t-3.6,1.6,.9,0,120,900); kagit(t-1.4,1.9,1.3,0,600,6500); esin(t-.6,1.6,1.4,0,110,700); duse(t+1.0,.9); koy(tel(mid('E3'),4,.35),z('A06')+.05,.26,0,.8)
# B: kitap açılır, oda kalkar
t=B['B']; koy(hisirti(1.9,700,7000,1.5),t+.15,1,-.2,bus=EF); esin(t+.5,1.5,1.2,0,150,900); [kagit(t+.7+i*.32,.7,1,-.4+i*.3,2000,10000) for i in range(3)]; vur(t+2.35,75,.9,0,.4); rasg('Am',t+2.4,.20,0,.03)
for i,n in enumerate(('A3','C4','E4','A4','B4','C5','E5')): koy(tel(mid(n),2,.6),t+2.75+i*.30,.20+.01*i,-.3+.1*i,.4)
for q,f in ((2.8,120),(3.3,140),(3.9,150),(4.5,210),(5.3,230),(6.0,260)): vur(t+q,f,.42,rg.uniform(-.5,.5),.16); kagit(t+q-.25,.35,.7,rg.uniform(-.5,.5),1400,8000)
O=1.75; t1=z('B01','yaşlarında'); ark(('Am','G','F','E'),t1,O,.21); ezgi([(n,b,u) for n,b,u in DUL[:8]],t1+O,O/2,.17,.2)
for w,f in (('yeğeni',260),('kâhya',220),('kitapları',180)): vur(z('B01',w)-.05,f,.4,.3,.14); kagit(z('B01',w)-.2,.3,.6,.3)
t=z('B02')-.2; ark(('Am','Dm','G','C','F','E','Am'),t,1.36,.20); [koy(tel(mid(n),2.4,.6),z('B02',w)-.05,.24,.2,.8) for w,n in (('Devler','E3'),('büyücüler','F3'),('kurtarılacak','E5'))]
for i,(w,d) in enumerate((('Yeni',-.5),('kitap',.9),('tarlalarını',.3),('satmaya',-.1),('başladı',.1),('başladı',.6))):
    a=z('B02',w)+d; s=(3.3,2.7,2.6,2.5,2.4,2.4)[i]; kagit(a+.16*s,.5,.8,.5,1200); kagit(a+.36*s,.4,.7,.35,1800,9000); vur(a+.55*s,190,.35,.2,.12); esin(a+.72*s,.5,.45,-.1,400,2600); vur(a+s-.08,140,.5,-.5)
t=z('B03')+.05
for i,(a,o) in enumerate((('Am',1.7),('G',1.5),('F',1.3),('E',1.1),('Am',1.0),('F',.75),('E',.65),('Am',.5),('F',.45),('E',.42))):
    arp(a,t,o,.24,(0,3,4,5,4,3,4,3)); [koy(kajon(1,k%2),t+k*o/4,.13+.02*i,.1) for k in range(4)]; t+=o
rasg('E',t,.26,0,.03); [ef(gur(.018,3200,9000,.0006,3),z('B03')+.6+8.4*i/90+rg.random()*.3,.16,rg.uniform(-.4,.1),.1) for i in range(90)]
t=z('B04')-.1; yayli(('E3','B3','E4'),t,5.8,.09); esin(t+1.9,1.6,1.1,.3,90,500); kagit(t,.5,.8,.3,900,5000)
for n,d,g in (('E2',1.4,.42),('F2',2.9,.42),('E2',4.4,.42)): bas(n,t+d,g); koy(kajon(),t+d,.24)
ezgi([('B4',0,1),('C5',1,.5),('B4',1.5,.5),('A4',2,.5),('G#4',2.5,1.5),('F4',4,.5),('E4',4.5,2)],t+1.9,.62,.21,.2)
t=z('B05')-.2; Q=.44; n=int((z('B06')-t-.2)/Q); [ef(gur(.10,2600,9000,.01,2),t+.3+i*.36,.30,.25,.12) for i in range(6)]; cin(z('B05','parlattı')+.3,'A5',.045,1.2,.3)
for i in range(n): koy(alkis(),t+i*Q+Q/2,.21,.4 if i%2 else -.4); koy(kajon(),t+i*Q,.20); rasg(('Am','Am','G','G','F','F','E','E')[i%8],t+i*Q,.105,i%2,.008)
for i in range(6): d=z('B05','Kartondan')+i*.30; ef(gur(.10,3500,12000,.002,2.2),d,.34,.25,.1); ef(gur(.03,5000,14000,.0005,3),d+.08,.35,.25,.1)
t=z('B06','vurdu')+.15; esin(t-.30,.32,1.5,.2,700,5000); vur(t,95,1.3,.2,.35); kagit(t-.02,.35,2.2,.2,600); [vur(t+.18+.21*i,200+40*i,.45-.06*i,.1+.15*i,.12) for i in range(5)]; koy(tel(mid('E3'),3,.4),z('B06','tek')-.1,.18,0,.7)
t=z('B07'); [koy(tel(mid(n),1.6,.7),t+i*.2,.20,-.2+.1*i,.4) for i,n in enumerate(('E4','G#4','B4','D5','E5'))]; kagit(t,.7,.9,.2)
for i in range(4): d=z('B07','demir')+i*.22; ef(gur(.25,1800,5200,.001,2.4),d,.40,.2,.3); vur(d,420,.3,.2,.08)
titre('E5',z('B07','denemedi')-.1,1.5,.13,.075,.75,.15); [koy(tel(mid(n),2,.5),z('B07','Sağlam')+d,.22,0,.4) for n,d in (('B3',0),('G#3',.4),('E3',.9))]; vur(z('B07',son=1)+.2,150,1.,0,.3)
# yol: tema ilk kez bütün
t=z('B07',son=1)+1.7; O=1.26; vur(t+1.0,80,.7,0,.4); esin(t,.9,1.2,0,120,1000); t2=yol(t,('Am','Am','G','G','F','E','E'),O); ezgi(TEMA[:13],t+O*.0,O,.27,.12); nal(t+1.8,t2,.70,.16,0,0,.1); [vur(z('B08',w),330,.4,.2,.1) for w in ('Rosinante','Don')]
t=z('B09')-.9; yayli(('F3','A3','C4'),t,4.6,.10); yayli(('E3','G3','C4'),t+4.2,4.8,.10); ark(('F','C','Dm','E','F'),t+.3,2.05,.15,(0,2,3,4,5,3)); ezgi(DUL,t+.3,.68,.23,-.15)
# C: rulo geri sarılır; tek başına yolculuk, dayak, eşek
t=z('B09',son=1)+.1; esin(t,2.4,1.5,.4,140,1200); kagit(t+.1,2.2,1.3,.2,500,5000); t=z('C01')-.1; t2=yol(t,('Am','G','F','E'),1.3,.15,.6,.7,.26); ezgi(TEMA[:9],t,1.3,.20,.12); nal(t,z('C01','Tüccarların')-.2,.7,.15)
[koy(tel(mid(n),1.4,.6),z('C01','Dulsinea')+i*.35,.15,.2,.4) for i,n in enumerate(('E5','F5','E5','C5','B4'))]; t=z('C01','Dayağı')-.92; [(vur(t+d,f,.8,p,.2),kagit(t+d-.05,.3,.9,p)) for d,f,p in ((0,110,-.2),(.36,150,.3),(.74,95,0),(1.10,130,.2),(1.46,105,-.1))]
esekn(z('C01','köyüne')-.3,z('C02')+.3,.52,.20); [koy(tel(mid(n),2.4,.42),z('C01','köyüne')+i*.62,.17,-.1,.6) for i,n in enumerate(('A3','G3','F3','E3'))]
# ateş ve tuğla
t=z('C02')-.1; [(bas(n,t+i*1.55,.30),koy(tel(mid(m_),2.4,.45),t+.78+i*1.55,.15,.2,.5)) for i,(n,m_) in enumerate((('E2','G#3'),('F2','A3'),('E2','B3'),('F2','C4'),('E2','G#3')))]
t=z('C02','Avluda')-.2; ates(t,z('C03')-t-.6,.55); esin(t-.1,.8,1.1,0,150,1500); [vur(z('C02','duvarla')-.15+i*.17,170+30*(i%3),.55,-.3+.12*(i%5),.13) for i in range(11)]; kagit(z('C02',son=1)+.2,.9,.8,-.2,500,3500)
# iki gün sonra: neredeyse sessiz
t=z('C03'); [koy(tel(mid(n),3.4,.38),t+d,.17,-.1,.8) for n,d in (('A3',.1),('E4',1.7),('C4',3.0),('B3',4.4),('E3',5.9))]; t=z('C03','Duvarı')-.1; [ef(bant(hisirti(1.1,500,3800,1.),400,4200),t+i*1.25,.75,-.4+.2*i,.2) for i in range(4)]; koy(tel(mid('F3'),4,.35),t+2.0,.15,0,.9)
t=z('C04')-.3; ugultu(('E3','F3'),t+2.2,7.0,.055,.4,.4); titre('B4',z('C04','gece')-.2,3.4,.065,.085,.5,.3); [koy(tel(mid(n),2.6,.5),t+3.0+i*.72,.14,.2-.08*i,.8) for i,n in enumerate(('E4','F4','G#4','B4','C5','B4','G#4','F4'))]; esin(z('C04','bulutun')-.4,2.2,.8,.3,400,3000)
t=z('C05')-.1; rasg('E',t,.13,0,.05); rasg('F',z('C05','Biliyorum'),.13,0,.05); [bas(n,z('C05',w),.32) for n,w in (('E2','O'),('F2','düşmanım'))]; koy(kajon(),z('C05','düşmanım'),.25)
t=z('C06')-.2; yayli(('A2','E3','C4'),t,3.4,.12); yayli(('F2','C3','A3'),t+3.0,3.6,.12); koy(tel(mid('E3'),4,.36),z('C06',son=1)+.35,.22,0,.9)
# D: uslu günler, gel benimle, gece, değirmenler
t=B['D']+1.2; [vur(z('D01','On')+i*.105,900,.05,.3,.04) for i in range(15)]; ark(('C','G','Am','E'),t+1.1,1.75,.18,(0,3,4,5,4,3)); t=z('D01','Gel')-.1; ark(('F','G'),t,1.3,.2,(0,3,4,5,4,3)); ezgi([('C5',0,.5),('D5',.5,.5),('E5',1,1),('G5',2,1),('E5',3,1.5)],t,.52,.20,.2)
t=z('D02')-.3; nal(t,z('D02','Karşılarına')-.2,.66,.10); esekn(t+.1,z('D02','Karşılarına'),.44,.09,-.4); [koy(tel(mid(n),2.6,.4),t+i*.62,.15,.1,.7) for i,n in enumerate(('A3','E4','B3','C4','A3','E4'))]
t=z('D02','Karşılarına')-.2; ruzgar(t,z('D05')-t,.60,120,900,.4,.10,.3); ugultu(('E2','B2'),t+.1,6.4,.17,.25,.15); [(kanat(t+.8+i*1.35,1.0+.12*i,(-1)**i*.35,1.6),gicir(t+1.0+i*1.35,.10,(-1)**i*.3,.9,150+15*i)) for i in range(4)]
a=z('D03')-1.05; b=z('D03','sapladı')+.12; nal(a,b,.35,.75,1,.6); titre('E4',a,b-a,.16,.068,.95); [koy(kajon(),a+i*.33,.24+.03*i) for i in range(int((b-a)/.33))]; rasg('E',b-.02,.30,0,.006); vur(b,120,1.2,.1,.3); ef(gur(.25,900,6500,.001,2.6),b,1.1,.1,.3)
t=z('D03','Rüzgâr')-.1; [kanat(t+i*.78,1.7,(-1)**i*.4,1.1) for i in range(4)]; titre('F4',t,2.6,.15,.062,.95,-.1); k=z('D03','paramparça')+.05; [(ef(gur(.09,900,8000,.0008,3),k+i*.13,.9,-.3+.2*i,.3),vur(k+i*.13,300-40*i,.5,-.3+.2*i,.1)) for i in range(4)]; y=z('D03','yere'); duse(y+.05,1.1); duse(y+.62,.7); [vur(y+.9+i*.24,240+30*i,.3-.05*i,.2*i,.1) for i in range(4)]
t=z('D05','Artık')-.2; yayli(('C3','G3','E4'),t,4.8,.13); [koy(tel(mid(n),3,.5),t+.4+i*.62,.17,.1*i-.2,.8) for i,n in enumerate(('C4','E4','G4','C5','E5'))]
t=z('D06')-.2; ugultu(('E3','F3'),t+.8,6.2,.06,.4,.3); [(bas(n,t+i*1.22,.30),koy(kajon(),t+i*1.22,.18)) for i,n in enumerate(('E2','F2','E2','F2','E2'))]; titre('G#4',z('D06','Zaferimi')-.1,2.2,.07,.08,.7,.2); kanat(z('D06','devleri')-.2,1.5,0,1.5); ugultu(('E2',),z('D06','devleri')-.2,1.5,.16,.3,.4)
t=z('D07')-.1; rasg('Am',t,.16,0,.02); rasg('F',t+1.45,.16,0,.02); rasg('E',t+2.75,.20,0,.03); [vur(z('D07',son=1)+.35+.12*i,300+25*i,.35,-.2+.2*i,.1) for i in range(4)]
# E: yol, han, koyun, leğen; dört düşüş; mektup; üç eşek
t=z('E01')-.55; O=1.235; t2=yol(t,('Am','G','F','E','Am','G','F','E'),O,.15,.8,.8,.27); ezgi(TEMA[:16],t,O*.98,.20,.12); nal(t,z('E01','başına')-.6,.62,.13); esekn(t+.1,z('E01','başına')-.6,.42,.08,-.4)
for w,k_ in (('kale',0),('ordu',0),('altın',0)): a=z('E01',w)-.3; ugultu(('A2','E3','A3'),a,1.3,.14,.2,.5); cin(a+.25,('E5','A5','E6')[('kale','ordu','altın').index(w)],.05,1.4,.1); esin(a-.1,.9,.8,0,150,1200)
[ef(bant(np.sin(2*np.pi*(300+40*i)*np.arange(int(.35*SR))/SR+6*np.sin(2*np.pi*24*np.arange(int(.35*SR))/SR))*np.hanning(int(.35*SR)),250,2400),z('E01','Koyun')+.1+i*.42,.10,-.3+.3*i,.4) for i in range(3)]
t=z('E01',son=1); cin(t+.02,'C6',.16,1.6,.1); vur(t+.02,300,.4,.1,.1); d0=z('E02')-.05
for i,a in enumerate((d0,z('E02','taşladılar')+.05,z('E02','Her')+.05,z('E02',son=1)+.55)):
    vur(a+.02,150-12*i,.9,.1,.25); [vur(a-.05+.06*k,420+60*k,.4,.4,.07) for k in range(4)]; duse(a+.26,.65); cin(a+.28,('B5','A5','G5','F5')[i],.10,1.0,.1); c_=a+(.5 if i<3 else 1.1); [koy(tel(mid(n),1.2,.65),c_+k*(.07 if i<3 else .2),.20,.1,.4) for k,n in enumerate((('E4','A4','C5'),('E4','G4','B4'),('D4','F4','A4'),('C4','E4','G#4'))[i])]
t=z('E03')-.2; ark(('Am','F','C','G'),t,2.0,.15,(0,2,3,4,5,4)); ezgi(kay(DUL[:9],-12),t+.6,.86,.16,.15); t=z('E03','başı')-.5; [koy(tel(mid(n),2.6,.42),t+i*.92,.14,.1,.7) for i,n in enumerate(('E4','D4','C4','B3','A3','G#3','E3'))]; kagit(z('E03','mektubunu')-.25,.4,.8,.1,1500,9000)
t=z('E04')-.1; esekn(t,z('E05'),.46,.13,.4); [(koy(tel(mid(n),.9,.75),t+i*.46,.17,.2,.3),koy(kajon(1,1),t+i*.46+.23,.08)) for i,n in enumerate(('A3','E4','C4','E4','G3','D4','B3','D4','F3','C4','A3','C4'))]
t=z('E05')-.15; t2=yol(t,('Am','G','E'),1.24,.15,.8,.7,.25); ezgi([('A4',0,.5),('C5',.5,.5),('E5',1,.5),('A5',1.5,.5),('G5',2,.5),('F5',2.5,.5),('E5',3,1.5)],t,.62,.2,.2)
t=z('E06'); ruzgar(t-.6,7.6,.16,300,1600); [koy(tel(mid(n),3.6,.4),t+d,.17,0,.8) for n,d in (('E4',.3),('A3',2.0),('E4',3.6),('C4',4.6),('B3',5.6))]; [gicir(t+d,.03,.5,.5,420) for d in (1.4,4.9)]
t=z('E07','Ama')-.1; yayli(('D3','A3','F4'),t,3.6,.10); yayli(('E3','B3','G#4'),t+3.2,3.6,.10); [koy(tel(mid(n),2.4,.45),t+i*.62,.13,.1,.6) for i,n in enumerate(('A4','F4','D4','A4','G#4','E4','B3','E4'))]; t=z('E07','Büyücü')-.6; esin(t,2.4,1.1,.2,300,2500); ugultu(('E3','F3'),t+.2,5.0,.06,.4,.4)
t=z('E07',son=1)+.4; nal(t,t+2.6,.30,.36,1,-.6,.2); esin(t+.2,2.4,.9,-.3,200,1500)
t=z('E08')-.2; yayli(('A2','E3','C4'),t,3.6,.13); yayli(('F2','C3','A3'),t+3.0,3.4,.12); ezgi(kay(DUL[:6],-5),t+.3,.72,.19,.1); cin(z('E08',son=1)+.2,'A5',.07,2.6,0)
# F: ayna, kâğıt zırh, maket, inat eden at
cin(B['F']+.2,'E6',.05,2.2,0); t=z('F01')-.1; Q=.46
for i in range(int((z('F01','karşısına')-t)/Q)): koy(alkis(),t+i*Q+Q/2,.10,.4 if i%2 else -.4); koy(tel(mid(('A3','C4','E4','C4','G3','B3','D4','B3','F3','A3','C4','A3','E3','G#3','B3','G#3')[i%16]),1.0,.7),t+i*Q,.17,.1,.3)
a=z('F01','yenmeye')-.3; [(kagit(a+i*.17,.35,.6,-.3+.08*i,1400,9000),vur(a+i*.17+.7,300+25*i,.25,-.2,.07)) for i in range(8)]
t=z('F01','karşısına')-.5; ezgi(kay(TEMA[:9],12),t+.2,.52,.11,.15); [vur(t+.6+i*.17,700+40*(i%2),.12,.2,.05) for i in range(9)]; vur(z('F01','yenince')+.3,420,.4,-.1,.12); esin(z('F01',son=1)-.2,1.0,1.1,0,200,2000)
t=z('F02')-.2; ugultu(('E2','B2','E3'),t,4.4,.10,.3,.3); [cin(t+.5+i*.27,('E6','G#6','B6','A6')[i%4],.020,1.0,-.4+.09*i) for i in range(10)]; [bas(n,t+.2+i*1.1,.3) for i,n in enumerate(('E2','F2','E2','F2'))]
a=z('F02','yolun'); b=z('F02','Yenilen')+.1; nal(a+.2,b,.34,.58,1,.8,-.2); titre('E4',a+.2,b-a-.3,.15,.068,.95); [koy(kajon(),a+.3+i*.33,.2+.03*i) for i in range(int((b-a-.3)/.33))]; [vur(z('F02','inat')+i*.24,190,.4,.3,.12) for i in range(4)]
rasg('E',b-.02,.28,0,.006); vur(b,110,1.2,.1,.3); [cin(b+.05+i*.11+rg.random()*.08,('E6','B5','G#6','F6','A6','C6')[i%6],.045*(1-i/22),1.1,rg.uniform(-.7,.7)) for i in range(18)]; duse(b+.82,1.)
t=z('F03')-.5; ezgi([('E4',0,1),('F4',1,.5),('E4',1.5,.5),('D4',2,.5),('C4',2.5,1),('B3',3.5,.5),('A3',4,1.5),('C4',6,.5),('B3',6.5,.5),('A3',7,.5),('G#3',7.5,1.5),('E3',9,2)],t,.92,.20,.1); [bas(n,t+i*2.3,.26) for i,n in enumerate(('A2','F2','E2','E2'))]; [ef(tok(120+20*(i%2),.12),t+.2+i*.60,.13*(1 if i%2 else .6),.1,.2) for i in range(12)]
cin(z('F04')-.1,'B5',.04,1.6,.1); t=z('F05')-.2; ugultu(('E2','F2'),t+1.5,6.2,.13,.6,.12); [cin(z('F05','Artık')+.75+i*.22,('E5','F5','G#5','B5','C6','B5','E6','F6')[i],.045,1.0,-.3+.08*i) for i in range(8)]; titre('B3',z('F05','öcünü')-.3,1.9,.12,.07,.8); cin(B['G']+.1,'A5',.09,3.2,0)
# G: deniz
a=B['G']+.2; t=a
while t<z('G06')-1.6: dalga(t,4.4,.42+.06*np.sin(t)); t+=3.3
t=z('G01')-1.0; yayli(('A2','E3','B3','C4'),t,9.5,.10); [koy(tel(mid(n),3,.42),t+.8+i*1.15,.15,.1,.7) for i,n in enumerate(('A3','E4','B4','C5','B4','E4','A3'))]; cin(z('G01','parlak')-.1,'E6',.09,2.6,.2)
t=z('G02')-.1; [(bas(n,t+i*2.0,.34),koy(tel(mid(m_),2.4,.45),t+1.0+i*2.0,.16,.2,.6)) for i,(n,m_) in enumerate((('E2','B3'),('F2','C4'),('E2','G#3'),('F2','A3'),('E2','B3')))]; nal(z('G02','Yenilirsen')+.2,z('G03')-.3,.60,.12)
a=z('G03')+.15; b=z('G03','yere')-.12; nal(a,b,.36,.80,1,.65); titre('E4',a,b-a,.18,.068,.97); titre('F3',a+1.6,b-a-1.6,.16,.068,.97,-.2); [koy(kajon(),a+i*.33,.20+.03*i) for i in range(int((b-a)/.33))]; ugultu(('E2','F2'),a+1.,b-a-.95,.14,.9,.02); vur(b,68,1.7,0,.6); ef(gur(.3,700,6500,.001,2.4),b,1.3,0,.3); duse(b+.55,1.)
yayli(('E2','B2'),z('G04')+2.2,10.5,.055); koy(tel(mid('E3'),4,.35),z('G04','Bastır')-.2,.16,0,.9); t=z('G05','Siperliğin')-.2; vur(t+.15,520,.4,.1,.07); kagit(t,.6,.7,.1,1200,7000); [koy(tel(mid(n),3.4,.42),t+.3+i*.85,.19,.1,.8) for i,n in enumerate(('F3','E3'))]
t=z('G06')-.4; ark(('Dm','Am','Dm','E','F'),t,2.0,.13,(0,2,3,4,5,4)); [(kagit(z('G06')+.5+i*.36,.4,.6,.2-.08*i,1300,8500),vur(z('G06')+1.35+i*.36,200+18*i,.28,-.1,.1)) for i in range(8)]; vur(z('G06',son=1)+.0,110,.8,-.1,.3); esin(z('G07')-.9,1.3,1.4,0,120,1100); duse(z('G07')+.1,.45)
t=z('G07')-.1; dalga(t,4.4,.34); dalga(t+3.0,5.0,.40); ezgi(kay(TEMA[:10],-12),t,.80,.21,.05); nal(t,B['H']-.3,.80,.10); esekn(t+.2,B['H']-.5,.52,.08,-.4); [(kagit(z('G07','Zırhını')+.8+i*.3,.8,.7,-.5+.2*i,500,5000),vur(z('G07','Zırhını')+1.9+i*.3,120,.4,-.4+.2*i,.25)) for i in range(3)]
# H: yatak; ninni; dökülen harfler; sessizlikler
t=B['H']+.2; kagit(t,1.6,.6,0,500,4000); t=z('H01')-.3; ark(('Am','F','Dm','E'),t,2.0,.12,(0,2,3,4,3,2)); [vur(t+1.6+i*.35,900,.04,.4,.04) for i in range(6)]
t=z('H02')-.2; yayli(('A2','E3','C4'),t,5.0,.09); a=z('H02','uykuya'); b=z('H02',son=1)+.3; [koy(tel(mid(n),1.5,.6),a+(b-a)*i/22+rg.random()*.08,.075,rg.uniform(-.5,.5),.8) for i,n in enumerate(('E6','C6','B5','A5','G5','E5','C6','B5','A5','E5','D5','C5','B4','A4','G4','E4','D4','C4','B3','A3','G3','E3'))]; [ef(gur(.02,2500,8000,.0006,3),a+(b-a)*i/50,.12,rg.uniform(-.5,.5),.2) for i in range(60)]
t=z('H03')-.2; [koy(tel(mid(n),3.6,.45),t+d,.16,.1,.8) for n,d in (('C4',.2),('G4',1.0),('E4',2.0),('D4',3.3),('G3',4.2),('C4',5.0),('E4',5.8),('C5',6.7))]; yayli(('C3','G3','E4'),t+4.6,3.8,.09)
t=z('H04')-.2; [(kagit(t+.05+i*.2,.35,.55,-.5+.2*i,1000,7000),vur(t+.45+i*.2,150+20*i,.28,-.5+.2*i,.12)) for i in range(6)]; yayli(('A2','E3','C4','E4'),t,8.6,.12); [koy(tel(mid(n),2.8,.42),t+1+i*1.1,.13,.1,.7) for i,n in enumerate(('A3','C4','E4','D4','C4','B3','A3'))]
t=z('H05')-.1; ugultu(('E3','F3'),t+.8,7.2,.055,.4,.3); [bas(n,t+i*1.9,.26) for i,n in enumerate(('E2','F2','E2','F2'))]; a=z('H05','Şimdi'); [ef(gur(.03,1800,7500,.0006,3),a+.7+i*.10,.22,rg.uniform(-.1,.5),.2) for i in range(32)]
t=z('H06')-.1; ezgi(kay(DUL[:6],-12),t+.2,.55,.15,.1); t=z('H07')-.1; ark(('Am','F','C'),t,1.95,.11,(0,2,3,4,3,2)); [ef(gur(.02,2200,8000,.0006,3),t+.6+i*.13,.12,.2,.2) for i in range(38)]
t=z('H08')-.1; ark(('F','C','Dm','E'),t,1.6,.15,(0,2,3,4,5,3)); ezgi(DUL[:9],t+.5,.60,.22,.15)
t=z('H09')-.4; yayli(('F2','C3','A3','C4'),t,3.2,.13); yayli(('E2','B2','G#3','B3'),t+2.8,3.4,.12); t=z('H10'); [koy(tel(mid(n),4,.38),t+d,.19,0,.9) for n,d in (('A3',.0),('E4',1.1),('C4',2.3),('B3',3.6),('E3',4.9))]
t=z('H11',son=1); koy(tel(mid('A2'),5,.28),z('H11')-.7,.22,0,.9); kagit(t-.7,2.0,.45,0,400,3000); ef(gur(.02,1500,6000,.0006,3),t-.70,.5,-.4,.3); [kagit(t-1.97+i*.665,.34,.42,-.3+.3*i,250,2200) for i in range(3)]; ruzgar(t+1.6,10.4,.22,300,1700,.2,.35,.35)
# I: boş ova, tek eşek; sonra aynı açılış
t=B['I']+2.8; esekn(t,z('I02')+1.6,.46,.09,.1); ezgi(kay(TEMA[:13],-12),t+.8,1.0,.20,0); [kagit(t+.4+i*.12,.6,.35,-.5+.12*i,700,5000) for i in range(8)]
T0=z('I02',son=1)+.25; ruzgar(T0-4.6,4.8,.5,110,760,ac=.8,ka=.05); ugultu(('E2',),T0-3.4,3.8,.10,.7,.2); acilis(T0,11.6)
t=T0+11.0; ruzgar(t,z('I07')-t+.2,.55,110,760,ac=.12,ka=.10); ugultu(('E2','B2'),t+.6,7.4,.12,.3,.3); ugultu(('F2','C3'),t+5.6,5.0,.11,.4,.4); [(kanat(t+.9+i*2.5,1.25,(-1)**i*.35,1.9),gicir(t+1.2+i*2.5,.09,(-1)**i*.3,1.1,150+20*i)) for i in range(4)]; [koy(tel(mid(n),3.4,.42),z('I04',w)-.05,.22,.1,.8) for w,n in (('Kol','E3'),('kanat','F3'),('Göz','E3'),('pencere','B2'))]
yuks(z('I06')+.2,dt=.24,g=.22); a=z('I07'); ruzgar(z('I06')+.3,a-z('I06')+2.6,.22,300,1800,ac=.2,ka=.6); [koy(tel(mid(n),4,.45),a+d,.17,.1,.8) for n,d in (('A3',.1),('E4',1.5),('C#5',2.9))]; gicir(a+2.2,.05,0,1.4,130)
t=z('I08',son=1)+.7; ruzgar(t,T-t+1.5,.70,110,760,ac=.45,ka=.12); ugultu(('E2','B2'),t+1.2,T-t-1.2,.15,.45,.12); [(kanat(t+1.4+i*2.3,1.0+.3*i,(-1)**i*.35,1.9),gicir(t+1.7+i*2.3,.09,(-1)**i*.3,1.1,150+20*i)) for i in range(3)]; [koy(tel(mid(n),4,.42),t+d,.22,.1,.9) for n,d in (('E3',2.0),('F3',4.2),('E3',6.4))]

# ---- oda sesi ve miks
db=lambda x: 10**(np.asarray(x)/20)
nn=int(2.2*SR); tt=np.arange(nn)/SR; ir=lambda s: sosfilt(butter(2,[180/(SR/2),5200/(SR/2)],'band',output='sos'),np.random.default_rng(s).normal(0,1,nn))*np.exp(-tt*3.1)*np.minimum(1,tt/.012)
def yan(y,s): i=ir(s); i/=np.sqrt((i**2).sum()); return fftconvolve(y,i)[:len(y)]
def topla(b): return np.stack([b[0]+yan(b[2],3)*.9,b[1]+yan(b[3],4)*.9],1)[:N]
M_=topla(MZ); E_=topla(EF); kap=np.ones(N); q=int(1.2*SR); kap[-q:]=np.cos(np.linspace(0,np.pi/2,q)); M_*=kap[:,None]; E_*=kap[:,None]
# nefes yerleri: ses bütünüyle çekilir. Sönen lamba, ışık açıldıktan sonraki sessizlik
def sus(a,c,k=.5,b=.6,dip=0.):
    i,j,k,b=int(a*SR),int(c*SR),int(k*SR),int(b*SR); e=np.ones(N); e[i:i+k]=np.linspace(1,dip,k); e[i+k:j]=dip; e[j:j+b]=np.linspace(dip,1,b); M_[:]*=e[:,None]; E_[:]*=e[:,None]
sus(z('A06',son=1)+.05,B['B']+.12,.25,.05); sus(z('B06','vurdu')+1.4,z('B06','Bir')-.15,.3,.1); sus(z('H11',son=1)+.75,B['I']+1.6,.5,.4); sus(z('I07',son=1)+.9,z('I08',son=1)+.6,1.6,.8)
def yaz(f,x): w=wave.open(f,'wb'); w.setnchannels(x.shape[1] if x.ndim>1 else 1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
w=wave.open(VERI+'/vo.wav'); v=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768; f_=VERI+'/_vo.wav'; yaz(f_,v)
subprocess.run(['ffmpeg','-v','error','-y','-i',f_,'-af','highpass=f=75,equalizer=f=230:t=q:w=1.1:g=-1.5,equalizer=f=3400:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.4:attack=12:release=160:makeup=1','-c:a','pcm_f32le',f_+'2.wav'],check=True)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f_+'2.wav','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float); v=np.pad(v,(0,max(0,N-len(v))))[:N]
KA=butter(2,[60/(SR/2),.9],'band',output='sos')
for i,(a,c) in Z.items():
    s=slice(int(max(0,a-.12)*SR),int((c+.25)*SR)); k=sosfilt(KA,v[s]); m=maximum_filter1d((np.abs(k)>.01).astype(np.uint8),4801)>0; v[s]*=db(np.clip(-15-10*np.log10((k[m]**2).mean()+1e-12),-8,18)) if m.any() else 1.
env=np.sqrt(np.convolve(v[::48]**2,np.ones(120)/120,'same')); so=maximum_filter1d((env>.012).astype(float),260); k1=np.exp(-1/(1000*.10)); so=lfilter([1-k1],[1,-k1],so); so=lfilter([1-k1],[1,-k1],so[::-1])[::-1]; so=np.repeat(so,48)[:N]; so=np.pad(so,(0,N-len(so)))
guc=lambda x: np.sqrt((x**2).mean()); print('ham rms',guc(M_),guc(E_))
GM,GE,DM,DE=[float(x) for x in os.environ.get('MIKS','6,3,-6.5,-6').split(',')]
m,e=M_*db(GM)*db(DM*so)[:,None],E_*db(GE)*db(DE*so)[:,None]; kv=np.stack([yan(v,7),yan(v,8)],1)*db(-21); alt=m+e
ze=lambda x,p: np.sqrt(np.convolve((x[:N//48*48].reshape(-1,48)**2).mean(1),np.ones(p)/p,'same')+1e-12); sv=maximum_filter1d(ze(v,60),280); sa=maximum_filter1d(ze(alt.mean(1),24),30); gk=np.where(sv>.02,np.minimum(1.,db(-9.)*sv/sa),1.); gk=np.minimum(gk,np.convolve(gk,np.ones(40)/40,'same')); gk=np.convolve(np.pad(gk,40,'edge'),np.hanning(81)/np.hanning(81).sum(),'valid'); print('en çok kısılan',round(20*np.log10(gk.min()),1),'dB; 3 dB üstü',round(float((gk<.708).sum())/1000,1),'sn'); alt=alt*np.interp(np.arange(N)/48.,np.arange(len(gk))+.5,gk)[:,None]
i=int((z('I08',son=1)+.5)*SR); alt[i:]*=db(-4.3*np.clip(np.arange(N-i)/(1.2*SR),0,1))[:,None] # kapanış: son soru söylendikten sonra müzik sözün üstüne çıkmaz
vs=v[:,None]+kv
for ad,x in (('ana',vs+alt),('ana_sozsuz',alt)):
    x=np.tanh(x*.9)/.9; yaz(VERI+f'/_{ad}.wav',x); r=subprocess.run(['ffmpeg','-hide_banner','-i',VERI+f'/_{ad}.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):]); g=-14-float(j['input_i']) if ad=='ana' else g
    subprocess.run(['ffmpeg','-v','error','-y','-i',VERI+f'/_{ad}.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.68:level=false:attack=3:release=60:asc=1','-ar','48000','-c:a','pcm_s16le',VERI+f'/{ad}.wav'],check=True); print(ad,j['input_i'],j['input_tp'],round(g,2))
q_=lambda x,a: round(10*np.log10((x[a]**2).mean()+1e-12),1); t=np.arange(N)/SR
for ad,a in B.items(): c=min([k for k in B.values() if k>a]+[D]); p=(t>=a)&(t<c); print(ad,'söz',q_(vs,p&(so>.9)),'| altında müzik, efekt',*[q_(x,p&(so>.9)) for x in (m,e)],'| boşlukta',*[q_(x,p&(so<.1)) for x in (m,e)])

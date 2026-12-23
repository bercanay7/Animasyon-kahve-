# karakter seslerini anlatıcının tonuna getirir: geniş bant spektrum eşleme (yarım pay), aynı gürlük, aynı küçük oda
import subprocess,numpy as np
SR=48000
def oku(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
B=np.geomspace(90,14000,22)
def bant(x):
    n=4096; F=[np.abs(np.fft.rfft(x[i:i+n]*np.hanning(n)))**2 for i in range(0,len(x)-n,n//2) if np.sqrt((x[i:i+n]**2).mean())>.012]; S=np.mean(F,0); f=np.fft.rfftfreq(n,1/SR)
    b=np.array([10*np.log10(S[(f>=c/1.18)&(f<c*1.18)].mean()+1e-9) for c in B]); return b-b.mean()
def gur(x):
    n=9600; r=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,max(1,len(x)-n),n//4)]); return 20*np.log10(np.sqrt((r[r>r.max()*.25]**2).mean())+1e-9)
def esle(x,hedef,pay=.5,sinir=5):
    d=np.clip((hedef-bant(x))*pay,-sinir,sinir); d=np.convolve(np.pad(d,1,'edge'),[.25,.5,.25],'valid'); d[B<200]=np.minimum(d[B<200],0)   # kadın sesinde olmayan bas açılmaz
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X*10**(np.interp(np.log(f+1),np.log(B),d)/20),len(x)),d
def oda(x,sn,pay,koyu=3500,seed=3):
    n=int(sn*SR); g=np.random.default_rng(seed).normal(size=n)*np.exp(-np.arange(n)/n*6.9); G=np.fft.rfft(g); f=np.fft.rfftfreq(n,1/SR); g=np.fft.irfft(G/(1+(f/koyu)**2),n); g/=np.sqrt((g**2).sum()); m=len(x)+n; N=2**int(np.ceil(np.log2(m))); w=np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(g,N),N)[:m]; y=np.zeros(m); y[:len(x)]=x; return y+pay*w

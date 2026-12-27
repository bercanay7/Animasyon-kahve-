# dik.py ESKI_KLASOR YENI_KLASOR YAMA1 [YAMA2..] : 300 karelik parçalarda yalnız yama karelerini değiştirir (yamasız parça aynen kopyalanır; sonraki klasör öncekini ezer)
# kareler yuv420p olarak taşınır: bgr'ye çevirip dönmek her karede 2 basamak koyulaştırıyordu
import sys,os,re,subprocess as sp,shutil
from multiprocessing import Pool
E,Y,B=sys.argv[1],sys.argv[2],sys.argv[3:]; os.makedirs(Y,exist_ok=True); H={}; N=1920*1080*3//2
for b in B:
    for f in sorted(os.listdir(b)):
        m=re.fullmatch(r'g(\d+)_(\d+)\.mp4',f)
        if m: H.update({i:(f'{b}/{f}',i-int(m[1])) for i in range(int(m[1]),int(m[2]))})
P=sorted(f for f in os.listdir(E) if re.fullmatch(r'p\d{6}\.mp4',f))
ac=lambda f: sp.Popen(['ffmpeg','-v','error','-threads','1','-i',f,'-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=sp.PIPE,bufsize=N)
def oku(p): k=p.stdout.read(N); assert len(k)==N,'kare bitti'; return k
def yap(f):
    a=int(f[1:7]); y=f'{Y}/{f}'; n=int(sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f'{E}/{f}'],capture_output=True,text=True).stdout); d=sum(i in H for i in range(a,a+n))
    if os.path.exists(y): return d
    if not d: shutil.copyfile(f'{E}/{f}',y+'.tmp'); os.replace(y+'.tmp',y); return 0
    p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','11','-threads','1','-pix_fmt','yuv420p',y+'.tmp.mp4'],stdin=sp.PIPE); c=ac(f'{E}/{f}'); g,v,q=None,None,0
    for i in range(a,a+n):
        k=oku(c)
        if i in H:
            s,j=H[i]
            if s!=g:
                if v: v.kill()
                g,v,q=s,ac(s),0
            while q<=j: k=oku(v); q+=1
        p.stdin.write(k)
    if v: v.kill()
    c.kill(); p.stdin.close(); assert p.wait()==0; os.replace(y+'.tmp.mp4',y); return d
if __name__=='__main__':
    with Pool(4) as p: r=p.map(yap,P,chunksize=1)
    print(len(P),'parça',sum(1 for q in r if q),'yamalı',sum(r),'kare')

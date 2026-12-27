# dik.py ESKI_KLASOR YENI_KLASOR YAMA1 [YAMA2..] : 300 karelik parçalarda yalnız yama karelerini değiştirir (yamasız parça aynen kopyalanır)
import sys,os,re,subprocess,shutil,cv2
from multiprocessing import Pool
E,Y,B=sys.argv[1],sys.argv[2],sys.argv[3:]; os.makedirs(Y,exist_ok=True); H={}
for b in B:
    for f in sorted(os.listdir(b)):
        m=re.fullmatch(r'g(\d+)_(\d+)\.mp4',f)
        if m: H.update({i:(f'{b}/{f}',i-int(m[1])) for i in range(int(m[1]),int(m[2]))})
P=sorted(f for f in os.listdir(E) if re.fullmatch(r'p\d{6}\.mp4',f))
def yap(f):
    cv2.setNumThreads(1); a=int(f[1:7]); c=cv2.VideoCapture(f'{E}/{f}'); n=int(c.get(7)); d=[i for i in range(a,a+n) if i in H]; y=f'{Y}/{f}'
    if os.path.exists(y): return 0
    if not d: shutil.copyfile(f'{E}/{f}',y); return 0
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','11','-threads','1','-pix_fmt','yuv420p',y+'.tmp.mp4'],stdin=subprocess.PIPE); src=(None,None,-1)
    for i in range(a,a+n):
        ok,k=c.read(); assert ok,(f,i)
        if i in H:
            g,j=H[i]
            if src[0]!=g: src=(g,cv2.VideoCapture(g),0)
            v,q=src[1],src[2]
            while q<j: assert v.grab(); q+=1
            ok,k=v.read(); assert ok,(g,j); src=(g,v,j+1)
        p.stdin.write(k.tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(y+'.tmp.mp4',y); return len(d)
if __name__=='__main__':
    with Pool(4) as p: r=p.map(yap,P,chunksize=1)
    print(len(P),'parça',sum(1 for q in r if q),'yamalı',sum(r),'kare')

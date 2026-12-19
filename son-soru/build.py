import json,sys,subprocess,math
from pathlib import Path
import numpy as np
import film as f
from sound import consonant,design,mix,lines,old
data=json.loads(Path('timing.json').read_text())
t=np.array(data['timeline'])
spans=data['speech']
assert len(old)==len(t)==len(spans)+3 and np.all(np.diff(t)>0)
def run(*args):
 subprocess.run(['ffmpeg','-v','error','-y',*args],check=True)
def subs():
 with open('Son-Soru-Final-TR.srt','w') as out:
  for j,((a,b),s) in enumerate(zip(spans,lines)):
   end=min(b+.21,spans[j+1][0]-.015 if j+1<len(spans) else t[-3])
   assert end>a
   print(j+1,f.stamp(a)+' --> '+f.stamp(end),*f.wrap(s),'',sep='\n',file=out)
 with open('Bolumler.txt','w') as out:
  for anchor,name in [(0,'Son yıldız'),(17,'Fotoğrafın arkasındaki söz'),(68,'Bir fincan çay ve evrenin sonu'),(131,'Makinenin sorusu'),(186,'Biz derken kimi kastediyoruz?'),(253,'Notu kim yazdı?')]:
   m,s=divmod(int(np.interp(anchor,old,t)),60)
   print(f'{m:02}:{s:02} {name}',file=out)
def sound():
 consonant();design()
 args,g=mix(t)
 run('-i','edit.wav',*args,'-filter_complex',g,'-map','[out]','-c:a','aac','-b:a','192k','mix.m4a')
def picture():
 n=math.ceil(t[-1]*24)
 with subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-filter_complex','[0:v]format=yuv420p,split[a][b];[a]scale=1920:1080:flags=lanczos[h];[b]fps=12,scale=640:360[m]','-map','[h]','-c:v','libx264','-threads','3','-crf','16','-preset','veryfast','main.mp4','-map','[m]','-c:v','libx264','-threads','2','-b:v','490k','-maxrate','620k','-bufsize','980k','-preset','veryfast','mobile.mp4'],stdin=subprocess.PIPE) as p:
  for k in range(n):
   x=k/24
   u=float(np.interp(x,t,old))
   if k%2==0 or u<30 or 166<=u<195 or 253<=u<261 or 215<=u<236:
    a=f.render(u)
    if x>t[-1]-.65:a=f.Image.blend(a,f.Image.new('RGB',a.size,'black'),(x-t[-1]+.65)/.65)
    raw=a.tobytes()
   p.stdin.write(raw)
   if k%480==0:print(x,flush=True)
  p.stdin.close();assert p.wait()==0
def finish():
 for src,dst,opt in [('main','1080p',['-c:a','copy']),('mobile','Mobil',['-c:a','aac','-b:a','96k','-af','volume=-1.5dB','-ac','2'])]:
  run('-i',src+'.mp4','-i','mix.m4a','-map','0:v','-map','1:a','-c:v','copy',*opt,'-movflags','+faststart','Son-Soru-Final-'+dst+'.mp4')
if __name__=='__main__':
 for job in (sys.argv[1:] or ['subs','sound','picture','finish']):
  {'subs':subs,'sound':sound,'picture':picture,'finish':finish}[job]()

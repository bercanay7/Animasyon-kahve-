from pathlib import Path
import subprocess,json,re
s=Path('Son-Soru-Final-TR.srt').read_text().strip().split('\n\n')
assert len(s)==62
assert ' '.join(' '.join(i.splitlines()[2:]) for i in s).split()==Path('Son-Soru-V3-Okuma.txt').read_text().split()
def seconds(x):
 h,m,s,ms=map(int,re.split('[:,]',x));return 3600*h+60*m+s+ms/1000
end=0
for i in s:
 a,b=map(seconds,i.splitlines()[1].split(' --> '))
 assert end<=a<b<214.13
 end=b
print(len(s),end)
for name,width,count in [('1080p',1920,5428),('Mobil',640,2714)]:
 file='Son-Soru-Final-'+name+'.mp4'
 streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',file]))['streams']
 v,a=streams
 assert v['width']==width and v['height']==width*9/16 and int(v['nb_frames'])==count and a['channels']==2
 assert abs(float(v['duration'])-float(a['duration']))<.05
 if width==640:assert Path(file).stat().st_size<20*1024**2
 subprocess.run(['ffmpeg','-v','error','-xerror','-i',file,'-f','null','-'],check=True)
 print(file,v['duration'],a['duration'])

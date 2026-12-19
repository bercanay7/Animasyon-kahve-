import numpy as np, re, difflib,json,sys,subprocess
from pathlib import Path
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
rows=[r.split(' ',2) for r in Path('score.txt').read_text().splitlines()]
old=np.array([float(x[0]) for x in rows])
lines=[r[2] for r in rows[:-3]]
words=' '.join(lines).split()
assert words==Path('Son-Soru-V3-Okuma.txt').read_text().split()
def norm(w):return re.sub(r'[^a-z0-9çğıöşü]','',w.lower().replace('â','a'))
def align(w,dur):
 a=list(map(norm,words));w=[k for k in w if norm(k['text'])]
 b=[norm(k['text']) for k in w]
 m=difflib.SequenceMatcher(None,a,b,autojunk=False);idx={}
 print('word similarity',round(m.ratio(),4))
 for op,i,j,k,l in m.get_opcodes():
  if op!='equal':print('review',i,a[i:j],b[k:l])
  for h in range(i,j):idx[h]=min(len(b)-1,k+int((h-i)*(l-k)/(j-i)))
 n=0;times=[]
 for line in lines:
  u=w[idx[n]]['start_time'];n+=len(line.split());v=w[idx[n-1]]['end_time']
  times.append((u,v))
 assert all(0<=u<v<=dur+.1 for u,v in times)
 assert all(x[1]<=y[0]+.01 for x,y in zip(times,times[1:]))
 t=np.array([0]+[max(u-.105,prev) for (_,prev),(u,_) in zip(times,times[1:])]+[dur,dur+6,dur+12])
 assert len(t)==len(old) and min(np.diff(t))>.1
 print('hook end',times[2][1],'last word',times[-1][1])
 return t,times
sr=48000
def tone(name,dur,notes,air=0):
 x=np.arange(round(dur*sr))/sr
 y=np.zeros((len(x),2))
 for at,hz,level,decay,attack,pan in notes:
  t=np.maximum(x-at,0)
  env=np.exp(-t/decay)*(1-np.exp(-t/attack))
  for ch in range(2):
   p=2*np.pi*hz*t*(1+.0007*(ch-.5))
   y[:,ch]+=level*(1+pan*(ch-.5))*env*(np.sin(p)+.14*np.sin(2.003*p)+.04*np.sin(3.98*p))
 if air:
  rng=np.random.default_rng(49)
  z=sosfilt(butter(3,[240,1700],fs=sr,btype='bandpass',output='sos'),rng.normal(size=y.shape),axis=0)
  y+=air*z*np.sin(np.pi*x/dur)[:,None]**3
 y*=np.minimum(1,(dur-x)/min(.8,dur/3))[:,None]
 assert abs(y).max()<.2
 write(name+'.wav',sr,np.int16(y*32767))
def design():
 tone('star',2.1,[(0,110,.038,.63,.12,0),(.1,329.63,.013,.58,.06,-.3)])
 tone('glint',2.5,[(0,440,.014,1,.32,.25),(.49,493.88,.009,1,.18,-.3)])
 tone('paper',.38,[],.038)
 tone('merge',4.5,[(0,146.83,.026,1.9,.64,-.3),(.55,220,.023,2,.82,.3)])
 tone('dawn',6,[(0,110,.035,3,.52,0),(.4,329.63,.016,2,.35,-.5),(1,440,.015,1.8,.4,.5)],.003)
 tone('shore',8,[(.2,220,.024,2.7,.3,0),(1.4,329.63,.019,2.3,.52,-.3),(3.3,493.88,.011,2.1,.36,.38)],.005)
def mix(t):
 cues=[('star',.08),('glint',5.18),('paper',26.55),('merge',166.6),('dawn',182),('shore',298)]
 args=[];graph=[]
 for i,(name,anchor) in enumerate(cues,1):
  args+=['-i',name+'.wav']
  graph.append(f'[{i}:a]adelay={round(1000*np.interp(anchor,old,t))}:all=1[m{i}]')
 graph+=[''.join('[m%d]'%i for i in range(1,7))+'amix=inputs=6:normalize=0,volume=2dB[bed]',f'[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0,apad=whole_dur={t[-1]},asplit=2[v][key]','[bed][key]sidechaincompress=threshold=0.044:ratio=1.8:attack=18:release=290[soft]','[v][soft]amix=inputs=2:duration=first:normalize=0,volume=6.7dB,alimiter=limit=0.68:level=0:latency=1[out]']
 return args,';'.join(graph)

def consonant():
 # Same performance, 57 ms of the nasal in 'yeni', crossfaded over 'yeniden'.
 rate=44100
 x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice.mp3','-ar','44100','-ac','1','-f','f32le','-']),'<f4').copy()
 if abs(len(x)/rate-214.125688)>.04:raise ValueError('Expected the original V3 narration')
 i=round(134.305*rate)
 z=x[round(174.225*rate):round(174.282*rate)]
 k=len(z)
 h=np.sin(np.pi/2*np.clip(np.minimum(np.arange(k),np.arange(k)[::-1])/470,0,1))**2
 x[i:i+k]=x[i:i+k]*(1-h)+z*h*.8
 write('edit.wav',rate,x)

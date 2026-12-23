# Görselsiz kaba okuma: senaryo.md -> yerel taslak ses (Piper), bölüm süreleri. Kredi harcamaz; Emrullah değildir, yayına girmez.
# PIPER_VENV/bin/python taslak_oku.py senaryo.md CIKTI_KLASORU MODEL.onnx
import re,sys,os,wave
from piper import PiperVoice, SynthesisConfig
md,out,model=sys.argv[1:4]; V=PiperVoice.load(model); C=SynthesisConfig(length_scale=1.12); os.makedirs(out,exist_ok=True); B=[]
for l in open(md).read().split('## ',1)[1].join(['## ','']).split('\n'):
    if l.startswith('## '): B.append((l[3:],[])); continue
    if re.match(r'^\*[^(].*\*$',l): B[-1][1].append(('dur',1.4)); continue   # görüntü notu: kısa nefes
    t=re.sub(r'\*\([^)]*\)\*','',l).strip()
    if t: B[-1][1].append(('soz',t))
    else: B[-1][1].append(('dur',.55))
isler=[(i,j,x[1]) for i,(a,L) in enumerate(B) for j,x in enumerate(L) if x[0]=='soz']
for i,j,t in isler:      # cümleler arası .35 sn
    with wave.open(f'{out}/{i}_{j:03d}.wav','wb') as w:
        for n,c in enumerate(re.split(r'(?<=[.?!])\s+',t)):
            if n: w.writeframes(b'\0\0'*int(.35*V.config.sample_rate))
            V.synthesize_wav(c,w,syn_config=C,set_wav_format=not n)
w=wave.open(f'{out}/{isler[0][0]}_{isler[0][1]:03d}.wav'); P=w.getparams(); T=0; son=wave.open(f'{out}/okuma.wav','wb'); son.setparams(P); srt=[]
sn=lambda x:f'{int(x//60)}:{x%60:04.1f}'
for i,(a,L) in enumerate(B):
    t0=T
    for j,(tur,v) in enumerate(L):
        if tur=='dur':
            if j and L[j-1][0]=='dur': continue
            d=b'\0\0'*int(v*P.framerate)
        else:
            d=wave.open(f'{out}/{i}_{j:03d}.wav').readframes(10**9); srt.append((T,T+len(d)/2/P.framerate,v))
        son.writeframes(d); T+=len(d)/2/P.framerate
    print(f'{sn(t0)}–{sn(T)}  {T-t0:5.0f} sn  {a}')
f=lambda x:f'{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{int(x%1*1000):03d}'
open(f'{out}/okuma.srt','w').write('\n'.join(f'{n}\n{f(a)} --> {f(b)}\n{t}\n' for n,(a,b,t) in enumerate(srt,1)))

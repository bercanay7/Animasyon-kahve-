"""Anlatım + müzik/efekt → ana ses. python karistir.py VO.wav MUZIK.wav CIKTI.wav [müzik_dB]  hedef −14 LUFS, tepe −1,5 dBTP"""
import sys, subprocess, json, re
V, M, C = sys.argv[1:4]; g = float(sys.argv[4]) if len(sys.argv) > 4 else -7.
def olc(f, a='anull'): s = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', a+',ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; k = s[s.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)', k)[1]), float(re.search(r'Peak:\s+(-?[\d.]+)', k)[1])
vz = 'highpass=f=75,equalizer=f=230:t=q:w=1.1:g=-1.5,equalizer=f=3600:t=q:w=1.2:g=1.8,acompressor=threshold=-22dB:ratio=2.6:attack=8:release=160:makeup=2,deesser=i=0.25'
v, _ = olc(V, vz); m, _ = olc(M); print('anlatım', v, 'müzik', m); f = f"[0:a]{vz},volume={-16.0-v}dB,aresample=48000,pan=stereo|c0=c0|c1=c0[v0];[v0]asplit=2[v][k];[1:a]volume={g}dB,aresample=48000[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=2.2:attack=25:release=380:knee=4[m];[v][m]amix=inputs=2:normalize=0:duration=longest"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V, '-i', M, '-filter_complex', f+'[o]', '-map', '[o]', '-c:a', 'pcm_f32le', C+'.h.wav'], check=True); i, p = olc(C+'.h.wav'); k = -14.0-i
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', C+'.h.wav', '-af', f'volume={k}dB,aresample=192000,alimiter=limit=0.82:attack=4:release=60:level=false,aresample=48000', '-c:a', 'pcm_s16le', C], check=True); print('son', olc(C)); subprocess.run(['rm', C+'.h.wav'])

#!/usr/bin/env python3
"""Animatik sesi: cikti/anlatim_kaba.wav (tools/anlatim.py) + film/plan.json'daki sessiz planlar kadar boşluk → cikti/animatik_ses.m4a.
Çalıştırma (seri-2/odysseia içinden): python3 tools/anlatim.py && python3 tools/animatik_ses.py
Videoya ekleme: ffmpeg -i animatik_sessiz.mp4 -i cikti/animatik_ses.m4a -map 0:v -map 1:a -c copy -metadata:s:a:0 language=tur animatik.mp4"""
import json, subprocess
p = json.load(open('film/plan.json')); cuts = []; kay = 0
for q in p['planlar']:
    if q.get('sessiz'): cuts.append((round(q['bas'] - kay, 3), round(q['bit'] - q['bas'], 3))); kay += q['bit'] - q['bas']
f, lab, a = [], [], 0
for i, (t, d) in enumerate(cuts):
    f.append(f"[0:a]atrim={a}:{t},asetpts=PTS-STARTPTS[p{i}];anullsrc=r=44100:cl=mono,atrim=0:{d}[s{i}]"); lab += [f"[p{i}]", f"[s{i}]"]; a = t
f.append(f"[0:a]atrim={a},asetpts=PTS-STARTPTS[pz]"); lab.append("[pz]")
fc = ";".join(f) + ";" + "".join(lab) + f"concat=n={len(lab)}:v=0:a=1,loudnorm=I=-16:TP=-1.5[o]"
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'cikti/anlatim_kaba.wav', '-filter_complex', fc, '-map', '[o]', '-ar', '48000', '-c:a', 'aac', '-b:a', '128k', 'cikti/animatik_ses.m4a'], check=True)
import re
o = subprocess.run(['ffmpeg', '-v', 'info', '-i', 'cikti/anlatim_kaba.wav', '-af', 'silencedetect=noise=-35dB:d=0.15', '-f', 'null', '-'], capture_output=True, text=True).stderr
sus = list(zip(map(float, re.findall(r'silence_start: ([\d.]+)', o)), map(float, re.findall(r'silence_end: ([\d.]+)', o))))
for t, d in cuts:  # her kesme gerçek bir sessizliğin içinde mi
    ic = [(a, b) for a, b in sus if a <= t <= b]
    print('%.2f sn kesme: %s' % (t, 'sessizlikte (kenara %.2f sn)' % min(t - ic[0][0], ic[0][1] - t) if ic else 'KELİMENİN İÇİNDE'))
print('cikti/animatik_ses.m4a')

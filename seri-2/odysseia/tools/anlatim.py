#!/usr/bin/env python3
"""Seçilen çekimleri sırayla birleştirir: cikti/anlatim_kaba.wav (animatik için; miks değil, yama ve düzey işlemi yok).
Bölüm arası boşluk yok (zaman.json'daki film_* ile aynı zaman çizgisi). Kullanım: python3 tools/anlatim.py"""
import json, os, subprocess
B = json.load(open('vo/bolumler.json')); SEC = json.load(open('vo/secim.json'))['secim']
os.makedirs('cikti', exist_ok=True)
open('cikti/liste.txt', 'w').write(''.join(f"file '{os.path.abspath('vo/%s_%s.mp3' % (x['ad'], SEC[x['ad']]))}'\n" for x in B))
D = [x for x in B]; giris = sum((['-i', 'vo/%s_%s.mp3' % (x['ad'], SEC[x['ad']])] for x in D), [])
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', *giris, '-filter_complex', ''.join(f'[{i}:a]' for i in range(len(D))) + f'concat=n={len(D)}:v=0:a=1', '-ac', '1', '-ar', '44100', 'cikti/anlatim_kaba.wav'])  # çözülmüş örnekle birleştirme: zaman.json ile aynı çizgi
print(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'cikti/anlatim_kaba.wav']).decode().strip())

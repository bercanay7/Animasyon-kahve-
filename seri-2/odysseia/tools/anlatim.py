#!/usr/bin/env python3
"""Seçilen çekimleri sırayla birleştirir: cikti/anlatim_kaba.mp3 (animatik için; miks değil, yama ve düzey işlemi yok).
Bölüm arası boşluk yok (zaman.json'daki film_* ile aynı zaman çizgisi). Kullanım: python3 tools/anlatim.py"""
import json, os, subprocess
B = json.load(open('vo/bolumler.json')); SEC = json.load(open('vo/secim.json'))['secim']
os.makedirs('cikti', exist_ok=True)
open('cikti/liste.txt', 'w').write(''.join(f"file '{os.path.abspath('vo/%s_%s.mp3' % (x['ad'], SEC[x['ad']]))}'\n" for x in B))
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'cikti/liste.txt', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '128k', 'cikti/anlatim_kaba.mp3'])
print(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'cikti/anlatim_kaba.mp3']).decode().strip())

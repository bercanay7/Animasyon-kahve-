"""Sözcük zamanlarını ElevenLabs'in kendi dökümünden alır (Whisper yalnız doğruluk denetimi içindir): python zamanla.py DURUM.json [DURUM2.json..]
DURUM: creative_get_flow_run_status çıktısı (depoya girmez; imzalı adres taşır). Çıktı: VO/AD_k.w.json"""
import sys, json, re
from dinle import B, VO, dalga, esle
sys.path.insert(0, VO+'/..'); import importlib.util
S = json.load(open(VO+'/../oturumlar.json'))                 # {ad: [a oturumu, b oturumu]}
M = {}
for f in sys.argv[1:]:
    for m in json.load(open(f)).get('media', []): M[m['url'].split('/content_generation/')[1].split('/')[0]] = m
for ad, L in S.items():
    H = re.sub(r'\[[^\]]*\]\s*', '', B[ad]['metin']).split()
    for k, s in zip('ab', L):
        if s not in M or not M[s].get('words'): print(ad, k, 'döküm yok'); continue
        W = [dict(w=w['text'], s=w['start'], e=w['end']) for w in M[s]['words'] if w['type'] == 'word' and not re.match(r'^\[.*\]$', w['text'])]; x = dalga(f'{VO}/{ad}_{k}.mp3'); Z, F, bos = esle(H, W, x); assert not bos, (ad, k, bos)
        if F: print(ad, k, 'fark', F)
        json.dump(dict(sure=len(x)/16000, soz=[[H[i], round(z[0], 3), round(z[1], 3)] for i, z in enumerate(Z)], fark=[]), open(f'{VO}/{ad}_{k}.el.json', 'w'), ensure_ascii=False)
    print(ad, 'tamam', len(H))

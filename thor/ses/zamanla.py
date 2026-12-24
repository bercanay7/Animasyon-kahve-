"""Çekimleri indirir ve sözcük zamanlarını ElevenLabs dökümünden alır: python zamanla.py DURUM.json  (DURUM depoya girmez, imzalı adres taşır) -> VO/sN_a.mp3, sN_a.json"""
import sys, os, json, re, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.append(os.path.dirname(os.path.abspath(__file__))+'/../../truva/ses')
from bolumler import BOL, metin, idler; from dinle import esle, dalga, n
VO = '/tmp/claude-0/s/168265060195/scratchpad/thor/vo'
if __name__ == '__main__':
    J = dict(media=[m for f in sys.argv[1:] for m in json.load(open(f)).get('media', [])]); G = {}
    for m in J['media']:
        for k in BOL:
            if n(re.sub(r'\[[^\]]*\]', '', m['prompt'])) == n(re.sub(r'\[[^\]]*\]', '', metin(k))): G.setdefault(k, {})[m['url'].split('/content_generation/')[1].split('/')[0]] = m
    SIRA = json.load(open(VO+'/oturumlar.json')); print({k: len(v) for k, v in G.items()})
    for k, L in G.items():
        H = re.sub(r'\[[^\]]*\]\s*', '', metin(k)).split()
        for c, m in [('abcd'[SIRA[k].index(q)], m) for q, m in L.items()]:
            f = f'{VO}/{k}_{c}.mp3'
            if not os.path.exists(f): subprocess.run(['curl', '-sSf', '-o', f, m['url']], check=True)
            W = [dict(w=w['text'], s=w['start'], e=w['end']) for w in m['words'] if w['type'] == 'word' and not re.match(r'^\[.*\]$', w['text'])]; x = dalga(f); Z, F, bos = esle(H, W, x); assert not bos, (k, c, bos)
            json.dump(dict(sure=len(x)/16000, soz=[[H[i], round(z[0], 3), round(z[1], 3)] for i, z in enumerate(Z)], fark=F), open(f'{VO}/{k}_{c}.json', 'w'), ensure_ascii=False); print(k, c, round(len(x)/16000, 1), F)

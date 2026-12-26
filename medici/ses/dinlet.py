"""Whisper: çekim metinle aynı mı, sözcük zamanları. python dinlet.py m01 m02 .. -> MED/vo/e1_a.json"""
import sys, os, re, json; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.append(D+'/../../truva/ses')
from bolumler import BOL, metin; from dinle import dalga, esle; from faster_whisper import WhisperModel
VO = os.environ.get('MED', '/tmp/claude-0/s/591165240433/scratchpad/med')+'/vo'; M = WhisperModel('/root/modeller/turbo', device='cpu', compute_type='int8', cpu_threads=int(os.environ.get('IP', 4)))
import time
BEKLE = '--bekle' in sys.argv; IS = [(k, c) for k in ([a for a in sys.argv[1:] if a[0] != '-'] or BOL) for c in ('ab' if BEKLE else 'abcd')]     # --bekle: dosyalar indikçe denetler
for k, c in IS:
    if 1:
        while BEKLE and not os.path.exists(f'{VO}/{k}_{c}.mp3'): time.sleep(2)
        f = f'{VO}/{k}_{c}.mp3'
        if not os.path.exists(f): continue
        x = dalga(f); H = re.sub(r'\[[^\]]*\]\s*', '', metin(k)).split(); G, _ = M.transcribe(x.copy(), language='tr', word_timestamps=True, beam_size=5, condition_on_previous_text=False, initial_prompt='Mediçi, Kozimo, Lorenzo, Floransa, Fatih Sultan Mehmed, Cem Sultan, Mikelanjelo, Galileo, Leonardo da Vinçi, Bellini, papa, kardinal, florin.'); W = [dict(w=w.word.strip(), s=w.start, e=w.end) for s in G for w in s.words]
        Z, F, bos = esle(H, W, x); json.dump(dict(sure=len(x)/16000, soz=[[H[i], round(float(z[0]), 3), round(float(z[1]), 3)] for i, z in enumerate(Z)], fark=F, ham=' '.join(w['w'] for w in W)), open(f'{VO}/{k}_{c}.json', 'w'), ensure_ascii=False); print(k, c, round(len(x)/16000, 1), 'sn boş', bos, 'fark', F, flush=True)

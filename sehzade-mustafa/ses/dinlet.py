"""Whisper: çekim metinle aynı mı, sözcük zamanları. /root/.venv-ses/bin/python dinlet.py [a b1 ..] -> SES/vo/a_a.json. SES: ham çekimlerin klasörü (depoya girmez)."""
import sys, os, re, json; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.append(D+'/../../truva/ses')
from bolumler import BOL, metin; from dinle import dalga, esle; from faster_whisper import WhisperModel
VO = os.environ['SES']+'/vo'; M = WhisperModel('/root/modeller/turbo', device='cpu', compute_type='int8', cpu_threads=int(os.environ.get('IP', 2)))
for k in sys.argv[1:] or BOL:
    for c in 'abcd':
        f = f'{VO}/{k}_{c}.mp3'
        if not os.path.exists(f): continue
        x = dalga(f); H = re.sub(r'\[[^\]]*\]\s*', '', metin(k)).split(); G, _ = M.transcribe(x.copy(), language='tr', word_timestamps=True, beam_size=5, condition_on_previous_text=False, initial_prompt='Şehzade Mustafa, Sultan Süleyman, İbrahim Paşa, Rüstem Paşa, Mahidevran, Hürrem, Yahya, Amasya, Manisa, Sivas, Ereğli, Halep, Venedik, hâşâ, meded.'); W = [dict(w=w.word.strip(), s=w.start, e=w.end) for s in G for w in s.words]
        Z, F, bos = esle(H, W, x); json.dump(dict(sure=len(x)/16000, soz=[[H[i], round(float(z[0]), 3), round(float(z[1]), 3)] for i, z in enumerate(Z)], fark=F), open(f'{VO}/{k}_{c}.json', 'w'), ensure_ascii=False); print(k, c, round(len(x)/16000, 1), 'sn boş', bos, 'fark', F, flush=True)

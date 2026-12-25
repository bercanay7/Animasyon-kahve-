"""Whisper ile bağımsız doğrulama: çekim metinle aynı mı? python denetle.py s1 s2 .."""
import sys, os, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.append(os.path.dirname(os.path.abspath(__file__))+'/../../truva/ses')
from bolumler import metin; from dinle import dalga, esle; from faster_whisper import WhisperModel
VO = '/tmp/claude-0/s/168265060195/scratchpad/thor/vo'; M = WhisperModel('/root/modeller/turbo', device='cpu', compute_type='int8', cpu_threads=2)
for k in sys.argv[1:]:
    for c in 'abcd':
        if not os.path.exists(f'{VO}/{k}_{c}.mp3'): print(k, c, 'yok'); continue
        x = dalga(f'{VO}/{k}_{c}.mp3'); H = re.sub(r'\[[^\]]*\]\s*', '', metin(k)).split(); S, _ = M.transcribe(x.copy(), language='tr', word_timestamps=True, beam_size=5, condition_on_previous_text=False, initial_prompt='Tor, Loki, Freya, Heymdal, Trim, Odin.'); W = [dict(w=w.word.strip(), s=w.start, e=w.end) for s in S for w in s.words]; Z, F, bos = esle(H, W, x); print(k, c, 'boş', bos, 'fark', F, flush=True)

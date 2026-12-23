"""Çekimleri yazıya döker ve metinle eşler: python dinle.py [ad ...]  -> VO/AD_k.w.json (sözcük zamanları, metnin kendi yazımıyla) ve farklar.
Whisper sınırı 0,1-0,2 sn şaşabildiği için cümle uçları sesin zarfına oturtulur."""
import sys, os, json, re, difflib, subprocess, glob, numpy as np
VO = '/tmp/claude-0/s/168265060195/scratchpad/truva/ses/vo'; K = os.path.dirname(os.path.abspath(__file__)); B = {r['ad']: r for r in json.load(open(f'{K}/bolumler.json'))}; T = str.maketrans('âîû', 'aiu')
n = lambda s: re.sub(r'[^\wçğıöşü]', '', s.replace('İ', 'i').replace('I', 'ı').lower().translate(T))
def dalga(f, sr=16000): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def esle(H, W, x):
    h, w = [n(q) for q in H], [n(q['w']) for q in W]; Z = [None]*len(H); F = []
    for op, a, b, c, d in difflib.SequenceMatcher(None, h, w, autojunk=False).get_opcodes():
        if op == 'equal':
            for q in range(b-a): Z[a+q] = [W[c+q]['s'], W[c+q]['e']]
        else:
            F.append((' '.join(H[a:b]), ' '.join(q['w'] for q in W[c:d]), round(W[min(c, len(W)-1)]['s'], 1)))
            if d > c and b > a:
                t0, t1 = W[c]['s'], W[d-1]['e']; L = [len(q)+1 for q in h[a:b]]; p = 0
                for q, l in enumerate(L): Z[a+q] = [t0+(t1-t0)*p/sum(L), t0+(t1-t0)*(p+l)/sum(L)]; p += l
    bos = [H[i] for i, z in enumerate(Z) if z is None]
    for i, z in enumerate(Z):
        if z is None: e = Z[i-1][1] if i else 0.; Z[i] = [e, e+.05]
    e = np.array([np.sqrt((x[q:q+320]**2).mean()) for q in range(0, len(x)-320, 160)]); es = max(.004, float(np.percentile(e, 95))*.045); ses = e > es
    for i in range(len(Z)):
        if H[i][-1] in '.?!:…':
            a = max(0, int(Z[i][1]*100)-10); b = int((Z[i+1][0] if i+1 < len(Z) else len(x)/16000)*100)+12; son = a; bo = 0
            for q, v in enumerate(ses[a:b]):
                if v: son = a+q; bo = 0
                else:
                    bo += 1
                    if bo > 14: break
            Z[i][1] = son/100+.03
            if i+1 < len(Z):
                g = [q for q in range(son+12, min(len(ses), b+30)) if ses[q]]
                if g: Z[i+1][0] = min(Z[i+1][1]-.05, g[0]/100)
    return Z, F, bos
if __name__ == '__main__':
    from faster_whisper import WhisperModel
    M = WhisperModel('/root/modeller/turbo', device='cpu', compute_type='int8', cpu_threads=3); A = sys.argv[1:] or [os.path.basename(f)[:-4] for f in sorted(glob.glob(VO+'/*_?.mp3'))]
    for a in A:
        f = f'{VO}/{a}.mp3'; r = B[a[:-2]]; H = re.sub(r'\[[^\]]*\]\s*', '', r['metin']).split(); x = dalga(f); S, _ = M.transcribe(x.copy(), language='tr', word_timestamps=True, beam_size=5, condition_on_previous_text=False, initial_prompt='Truva, Priyamos, Laokon, Odisseus, Aşil, Kassandra, Apollon, Atena, Sinon.'); W = [dict(w=w.word.strip(), s=w.start, e=w.end) for s in S for w in s.words]; Z, F, bos = esle(H, W, x)
        json.dump(dict(sure=len(x)/16000, soz=[[H[i], round(z[0], 3), round(z[1], 3)] for i, z in enumerate(Z)], fark=F), open(f'{VO}/{a}.w.json', 'w'), ensure_ascii=False); print(a, f'{len(x)/16000:.1f} sn', 'boş:', bos, 'fark:', F, flush=True)

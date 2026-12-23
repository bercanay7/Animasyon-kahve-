"""Whisper çıktısını (sX.w.json) senaryonun sözcükleriyle eşler. Serviste sözcük zamanı yoksa sX.json'u üretir; her durumda okuma farklarını yazar. python hizala_whisper.py VO_KLASORU"""
import json, re, sys, os, difflib, subprocess, numpy as np
V = sys.argv[1]; R = json.load(open('vo/bolumler.json')); K = str.maketrans('âîû', 'aiu')
S = {'yedi': '7', 'bin dört yüz seksen iki': '1482'}
n = lambda s: re.sub(r'[^\wçğıöşü]', '', s.replace('İ', 'i').replace('I', 'ı').lower().translate(K))
for r in R:
    H = r['metin'].split('] ', 1)[1].split(); h = [n(x) for x in H]
    for k in 'ab':
        f = f"{V}/s{r['i']}{k}"
        if not os.path.exists(f+'.w.json'): continue
        W = json.load(open(f+'.w.json')); w = [n(x['text']) for x in W]; sm = difflib.SequenceMatcher(None, h, w, autojunk=False); Z = [None]*len(H); fark = []
        for op, a, b, c, d in sm.get_opcodes():
            if op == 'equal':
                for q in range(b-a): Z[a+q] = (W[c+q]['start'], W[c+q]['end'])
            else:
                fark.append((' '.join(H[a:b]), ' '.join(x['text'] for x in W[c:d]), round(W[min(c, len(W)-1)]['start'], 1)))
                if d > c and b > a:
                    t0, t1 = W[c]['start'], W[d-1]['end']; L = [len(x)+1 for x in h[a:b]]; T = sum(L); p = 0
                    for q, l in enumerate(L): Z[a+q] = (t0+(t1-t0)*p/T, t0+(t1-t0)*(p+l)/T); p += l
        bos = [H[i] for i, z in enumerate(Z) if z is None]
        for i, z in enumerate(Z):
            if z is None: e = Z[i-1][1] if i else 0.; Z[i] = (e, e+.05)
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f+'.mp3', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); e = np.array([np.sqrt((x[q:q+320]**2).mean()) for q in range(0, len(x)-320, 160)]); ses = e > .006
        for i in range(len(Z)):                      # cümle sonu ve başı sesin kendi zarfına oturur (whisper sınırı 0,1–0,2 sn şaşabiliyor)
            if H[i][-1] in '.?!:' :
                a = int(Z[i][1]*100)-8; b = int((Z[i+1][0] if i+1 < len(Z) else len(x)/16000)*100)+12; d = ses[a:b]; bos = 0; son = a
                for q, v in enumerate(d):
                    if v: son = a+q; bos = 0
                    else:
                        bos += 1
                        if bos > 14: break
                Z[i] = (Z[i][0], son/100+.02)
                if i+1 < len(Z): g = [q for q in range(son+12, min(len(ses), b+30)) if ses[q]]; Z[i+1] = (min(Z[i+1][1]-.05, g[0]/100) if g else Z[i+1][0], Z[i+1][1])
        print(f"s{r['i']}{k} {'servis' if os.path.exists(f+'.json') and not json.load(open(f+'.json'))[0].get('whisper') else 'whisper'}  boş: {bos}"); [print('   ', x) for x in fark]
        if not os.path.exists(f+'.json') or json.load(open(f+'.json'))[0].get('whisper'): json.dump([dict(text=H[i], start=round(z[0], 3), end=round(z[1], 3), whisper=1) for i, z in enumerate(Z)], open(f+'.json', 'w'), ensure_ascii=False)

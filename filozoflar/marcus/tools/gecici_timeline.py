"""Seslendirmeden önce K3 için geçici timeline.js: alt metninden 1,9 kelime/sn, cümle arası 0,6 sn, bölüm arası 1,2 sn.
Seslendirmeden sonra build_vo.py'nin gerçek timeline.js'i bunun yerine geçer. Kullanım: python3 tools/gecici_timeline.py"""
import json, os, re, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, 'senaryo.json')))['segments']
def norm(w):
    w = w.lower().replace('ı', 'i').replace("'", '').replace('’', '')
    w = unicodedata.normalize('NFKD', w); return re.sub(r'[^a-z0-9]', '', ''.join(c for c in w if not unicodedata.combining(c)))
t, cues, words, sec, prev = 0.5, {}, [], -1, None
for s in S:
    if prev is not None and s['bolum'] != prev: sec += 1; t += 1.2
    elif prev is None: sec = 0
    prev = s['bolum']; st = t
    for w in s['alt'].split():
        d = 0.18 + 0.065 * len(w)
        words.append({'id': s['id'], 'w': norm(w), 'd': w.strip('.,;:?!"'), 's': round(t, 3), 'e': round(t + d, 3)}); t += d + 0.06
    cues[s['id']] = {'s': round(st, 3), 'e': round(t, 3), 'sec': sec}; t += 0.6
open(os.path.join(ROOT, 'timeline.js'), 'w').write('// GEÇİCİ: tools/gecici_timeline.py (seslendirmeden önce, K3 için)\nwindow.CUES = ' + json.dumps(cues) + ';\nwindow.WORDS = ' + json.dumps(words, ensure_ascii=False) + ';\nwindow.DUR = ' + str(round(t + 20, 3)) + ';\n')
print('süre', round(t, 1), 'sn')

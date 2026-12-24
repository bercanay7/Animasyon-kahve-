"""Met açık API'sinde kamu malı baskı ara: python masal_son_met.py CIKTI.jpg ADET 'sorgu' ['sorgu'..]   (isteklerin arası 0,15 sn; önbellek VERI/masal_son/met)
   python masal_son_met.py indir 359805 ...   -> kaynak/masal/met_ID.jpg tam boy + kaynak_son.json künyesi"""
import json, urllib.request, urllib.parse, sys, time, os, cv2, numpy as np
cv2.setNumThreads(1); V = '/tmp/claude-0/s/168265060195/scratchpad/truva/'; B = 'https://collectionapi.metmuseum.org/public/collection/'; OB = V+'masal_son/met/'; ESKI = V+'masal/met/'; os.makedirs(OB, exist_ok=True)
def al(u, s=15): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=s).read()
def g(u):
    for _ in range(2):
        try: time.sleep(.15); return json.loads(al(u))
        except Exception as e: s = e
    return {'hata': str(s)}
def nesne(i):
    for d in (OB, ESKI):
        if os.path.exists(d+f'{i}.json'): return json.load(open(d+f'{i}.json'))
    q = g(B+f'v1/objects/{i}'); 'hata' in q or json.dump(q, open(OB+f'{i}.json', 'w')); return q
if sys.argv[1] == 'indir':
    kj = V+'kaynak/masal/kaynak_son.json'; K = json.load(open(kj)) if os.path.exists(kj) else {}
    for i in sys.argv[2:]:
        q = nesne(i); f = V+f'kaynak/masal/met_{i}.jpg'
        if not q.get('isPublicDomain') or not q.get('primaryImage'): print(i, 'KAMU MALI DEĞİL ya da görsel yok'); continue
        if not os.path.exists(f): open(f, 'wb').write(al(q['primaryImage'], 50)); time.sleep(.3)
        K[f'met_{i}'] = dict(eser=q['title'], usta=q['artistDisplayName'], tarih=q['objectDate'], muze='The Met', sayfa=q['objectURL'], gorsel=q['primaryImage'], lisans='CC0 (Met API isPublicDomain=true)'); print(i, q['title'][:60], q['artistDisplayName'], cv2.imread(f).shape)
    json.dump(K, open(kj, 'w'), ensure_ascii=False, indent=1); sys.exit()
o, n, T, t0, gor = sys.argv[1], int(sys.argv[2]), [], time.time(), set()
for s in sys.argv[3:]:
    r = g(B+'v1.1/search?hasImages=true&limit=%d&q='%(n*3)+urllib.parse.quote(s)); L = r.get('objectIDs') or []; say = 0
    if not L: print('BOS', s, str(r)[:160])
    for i in L[:n*4]:
        if say >= n or i in gor or time.time()-t0 > 50: continue
        gor.add(i); q = nesne(i)
        if not q.get('isPublicDomain') or not q.get('primaryImageSmall') or q.get('classification', '')[:5] not in ('Print', 'Drawi', 'Books', 'Album'): continue
        p = next((d+f'{i}.jpg' for d in (OB, ESKI) if os.path.exists(d+f'{i}.jpg')), OB+f'{i}.jpg')
        if not os.path.exists(p):
            try: time.sleep(.1); open(p, 'wb').write(al(q['primaryImageSmall']))
            except Exception as e: continue
        im = cv2.imread(p)
        if im is None: continue
        say += 1; k = min(320/im.shape[1], 300/im.shape[0]); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); c = np.zeros((300, 320, 3), np.uint8); c[:im.shape[0], :im.shape[1]] = im; cv2.rectangle(c, (0, 0), (74, 20), (0, 0, 0), -1); cv2.putText(c, str(i), (4, 15), 0, .5, (80, 255, 255), 1, cv2.LINE_AA); T.append(c); print(i, '|', q['title'][:66], '|', q['artistDisplayName'][:26], '|', q['objectDate'][:16], '|', s)
print(len(T), round(time.time()-t0, 1))
if T:
    while len(T) % 6: T.append(np.zeros((300, 320, 3), np.uint8))
    cv2.imwrite(o, np.vstack([np.hstack(T[i:i+6]) for i in range(0, len(T), 6)]), [1, 86])

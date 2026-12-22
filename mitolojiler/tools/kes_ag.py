"""Eserden nesne keser (IS-Net, Apache-2.0 ağırlık): kes_ag.py MODEL.onnx IS.json CIKTI  |  IS.json: [{"ad","dosya","kirp":[x,y,w,h],"gen":genişlik,"pay":px,"kagit":[r,g,b],"cikar":[[çokgen]...],"ekle":[[çokgen]...],"yalniz":çokgen,"maske":"yok"}]"""
import cv2, numpy as np, json, sys, os, onnxruntime as ort
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); M, IS, C = sys.argv[1:4]; os.makedirs(C, exist_ok=True); se = ort.InferenceSession(M, providers=['CPUExecutionProvider']); gi = se.get_inputs()[0].name
def maske(im):
    h, w = im.shape[:2]; x = cv2.resize(im, (1024, 1024), interpolation=cv2.INTER_AREA)[..., ::-1].astype(np.float32); x = (x/255.-.5); o = se.run(None, {gi: x.transpose(2, 0, 1)[None]})[0][0, 0]; o = (o-o.min())/(np.ptp(o)+1e-6); return cv2.resize(o, (w, h), interpolation=cv2.INTER_CUBIC).clip(0, 1)
def rehber(g, p, r, e):                            # kılavuzlu süzgeç: maskenin kenarını görüntünün kenarına oturtur
    b = lambda q: cv2.boxFilter(q, -1, (r, r)); mg, mp = b(g), b(p); a = (b(g*p)-mg*mp)/(b(g*g)-mg*mg+e); return b(a)*g+b(mp-a*mg)
def yaz(ad, im, al, pay, kagit, gen):
    P = pay*3+4; im = cv2.copyMakeBorder(im, P, P, P, P, cv2.BORDER_REPLICATE); al = cv2.copyMakeBorder(al, P, P, P, P, cv2.BORDER_CONSTANT)
    if gen: s = gen/(im.shape[1]-2*P); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); al = cv2.resize(al, im.shape[1::-1], interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    if pay: dm = cv2.distanceTransform(255-(al > .5).astype(np.uint8)*255, cv2.DIST_L2, 5); rs = np.random.RandomState(len(ad)*7+3); g = cv2.resize(rs.rand(max(2, im.shape[0]//26), max(2, im.shape[1]//26)).astype(np.float32), im.shape[1::-1], interpolation=cv2.INTER_CUBIC); dis = np.clip(pay*(.55+.9*g)-dm+.5, 0, 1); k = np.array(kagit[::-1], np.float32)*(.94+.08*rs.rand(*al.shape, 1).astype(np.float32)); r = im*al[..., None]+k*(1-al[..., None]); al = np.maximum(dis, al)
    else: r = im.astype(np.float32)
    ys, xs = np.where(al > .03); x0, x1, y0, y1 = xs.min(), xs.max()+1, ys.min(), ys.max()+1; o = np.dstack([r, al*255])[y0:y1, x0:x1].clip(0, 255).astype(np.uint8); cv2.imwrite(f'{C}/{ad}.webp', o, [cv2.IMWRITE_WEBP_QUALITY, 92]); print(ad, o.shape[1], o.shape[0], 'baş', x0-P, y0-P); return o
L = []
for j in json.load(open(IS)):
    im = cv2.imread(j['dosya']); 
    if im is None: print('yok', j['dosya']); continue
    x, y, w, h = j.get('kirp') or (0, 0, im.shape[1], im.shape[0]); im = im[y:y+h, x:x+w]; m = np.ones(im.shape[:2], np.float32) if j.get('maske') == 'yok' else maske(im)
    pol = lambda P: (lambda z: (cv2.fillPoly(z, [np.round((np.array(P, float)-[x, y])).astype(np.int32)], 1), z)[1])(np.zeros(im.shape[:2], np.uint8)).astype(np.float32)
    for P in j.get('ekle', []): m = np.maximum(m, pol(P))
    for P in j.get('cikar', []): m = m*(1-pol(P))
    if j.get('yalniz'): m = m*cv2.GaussianBlur(pol(j['yalniz']), (0, 0), 2)
    if j.get('maske') != 'yok' and not j.get('sert'): g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)/255; m = np.clip((rehber(g, m, j.get('r', 9), 1e-3)-.35)/.3, 0, 1)
    nc, lb, st, _ = cv2.connectedComponentsWithStats((m > .4).astype(np.uint8))
    if nc > 2 and not j.get('hepsi'): b = 1+np.argmax(st[1:, 4]); m = m*cv2.GaussianBlur(cv2.dilate((lb == b).astype(np.uint8), np.ones((5, 5)))*1., (0, 0), 1).astype(np.float32)
    if j.get('ters'): im = 255-im
    o = yaz(j['ad'], im, m.astype(np.float32), j.get('pay', 4), j.get('kagit', [236, 228, 214]), j.get('gen')); al = o[..., 3:]/255.; q = (o[..., :3]*al+np.array([120, 90, 70])*(1-al)).astype(np.uint8); s = min(430/q.shape[1], 430/q.shape[0]); q = cv2.resize(q, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); z = np.full((450, 440, 3), 40, np.uint8); z[:q.shape[0], :q.shape[1]] = q; cv2.putText(z, j['ad'], (6, 446), 0, .6, (0, 220, 255), 1); L.append(z)
while len(L) % 5: L.append(np.full((450, 440, 3), 40, np.uint8))
cv2.imwrite(f'{C}/_pano.jpg', np.vstack([np.hstack(L[i:i+5]) for i in range(0, len(L), 5)]))

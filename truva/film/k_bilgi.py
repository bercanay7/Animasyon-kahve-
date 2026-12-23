"""156v parçalarının yüz bilgisini (rapor için) çıkarır: python k_bilgi.py -> ../parca/k_yuzler.json  {parça: {"yuz":[x,y,en], "goz":[[x,y,en],..], "bakis":[bx,by], "mil":[x,y], "kutu":[x0,y0,x1,y1]}} baskı birimi"""
import json, os, glob, numpy as np, cv2
from k_yuz import YUZ
from motor import KLASOR
SAHIP = dict(t1_yuz='k_truvali_1', t2_yuz='k_truvali_2', t3_yuz='k_truvali_3', t4_yuz='k_truvali_4', t5_yuz='k_truvali_5', t6_yuz='k_truvali_6', t7_yuz='k_truvali_7', t8_yuz='k_truvali_8', t9_yuz='k_truvali_9', s2_yuz='k_asker_2', s4_yuz='k_asker_4', s5_yuz='k_asker_5', s6_yuz='k_asker_6', s7_yuz='k_asker_7', s8_yuz='k_asker_8', at_boyun='k_at_acik')
R = {}
for y, p in SAHIP.items():
    f = YUZ[y]; G = [[round(float(v), 1) for v in q[:3]] for q in f.get('goz', ())]; E = np.load(f"{os.path.dirname(KLASOR)}/parca/{p}.json") if 0 else json.load(open(f'{KLASOR}/{p}.json')); xs, ys = [q[0] for q in f['sinir']], [q[1] for q in f['sinir']]
    R[p] = dict(yuz=[round((min(xs)+max(xs))/2, 1), round((min(ys)+max(ys))/2, 1), round(max(xs)-min(xs), 1)], goz=G, bakis=list(f['goz'][0][5]) if f.get('goz') else None, mil=E['mil'])
R['k_at_acik']['yuz'] = [375, 745, 112]
for a in ('k_at_kapali', 'k_at_kapaksiz'): R[a] = dict(R['k_at_acik'])
for p in sorted(glob.glob(f'{KLASOR}/k_*.json')):
    n = os.path.basename(p)[:-5]
    if n == 'k_yuzler': continue
    j = json.load(open(p)); im = cv2.imread(p[:-5]+'.png', -1); a = im[..., 3] > 40; ys, xs = np.where(a); k = j['olcek']; R.setdefault(n, {}); R[n].update(mil=j['mil'], kutu=[round(float(v), 1) for v in (j['x0']+xs.min()/k, j['y0']+ys.min()/k, j['x0']+xs.max()/k, j['y0']+ys.max()/k)])
json.dump(R, open(f'{KLASOR}/k_yuzler.json', 'w'), indent=1); [print(k, v) for k, v in sorted(R.items())]

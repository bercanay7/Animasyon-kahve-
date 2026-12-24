"""Kesiklerin json'una göz yerlerini yazar: "goz": [[x, y, en], ...] (dünya birimi, motor.goz için; ilk göz yakın göz). python g166_goz.py"""
import json, os, numpy as np
from g166_ciz import yuz_donusum, GOZ1, GOZ2
from g166_yuz import YUZ
PK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca')
SAHIP = dict(g_genc=['genc_yuz'], g_inen=['in_yuz'], g_kral_1=['k1_yuz'], g_kral_2=['k2_yuz'], g_kral_3=['k3_yuz'], g_kral_4=['k4_yuz'], g_kral_5=['k5_yuz'], g_asker_1=['ba_yuz'], g_asker_2=['eg_yuz'], g_asker_4=['ms_yuz'], g_askerler=['ba_yuz', 'ka_yuz1', 'ka_yuz2', 'ka_sakal_yuz', 'ms_yuz'], g_gemi=['gemi_adam1_yuz', 'gemi_adam2_yuz', 'gemi_sag_yuz'], g_kadin=['kadin_yuz'])
def gozler(n):
    Y = YUZ[n]; T = yuz_donusum(Y); return [[round(float(v), 1) for v in T([g])[0]]+[round(2*e*Y['en'], 1)] for g, e in ((GOZ1, .235), (GOZ2, .165))]
def yaz(adlar=None):
    for p, L in SAHIP.items():
        f = f'{PK}/{p}.json'
        if (adlar and p not in adlar) or not os.path.exists(f): continue
        j = json.load(open(f)); j['goz'] = [g for n in L for g in gozler(n)]; j['bakis_yonu'] = ['sag' if YUZ[n].get('yon', 1) > 0 else 'sol' for n in L]; json.dump(j, open(f, 'w'))
if __name__ == '__main__': yaz()

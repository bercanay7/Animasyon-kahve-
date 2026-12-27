"""Film: sahne listesi, geçişler, kare. Zaman ../ses/zaman.json (satır → [baş, son, kelimeler]) ya da zaman_kaba.json'dan."""
import json, sys, re, os
from kisi import *
import gecis
SES = os.path.join(YER, '..', 'ses')
SOZ = {a: c for a, b, c in re.findall(r'^- ([A-I]\d\d) ([ER]) (.+)$', open(os.path.join(YER, '..', 'senaryo.md'), encoding='utf-8').read(), re.M)}
Z, KEL = {}, {}
def zaman_yukle(p):
    Z.clear(); KEL.clear(); d = json.load(open(p, encoding='utf-8'))
    for k, v in d.items(): Z[k] = (v[0], v[1]); KEL[k] = v[2] if len(v) > 2 else None
def film_saati(p=os.path.join(SES, 'zaman.json')):
    """gerçek ses: {id: [baş, son, [[söz başı, söz sonu], ..]]}"""
    zaman_yukle(p); return Z.pop('_D')[0]
def kel(id_, soz, n=0):
    """satırdaki sözün başladığı an; kelime zamanı yoksa harf oranından"""
    a, b = Z[id_]; s = SOZ[id_]; i = -1
    for _ in range(n+1): i = s.index(soz, i+1)
    if KEL.get(id_): w = s[:i].count(' '); K = KEL[id_]; return K[min(w, len(K)-1)][0]
    return a+(b-a)*i/len(s)
class Sahne:
    def __init__(s, ad, ciz_, t0, t1, gec=None, sure=1.6, su=('su', 'kum', .35), golge=.42, par=.13, isik=(255, 252, 240), **gk): s.ad, s.ciz, s.t0, s.t1, s.gec, s.sure, s.su, s.golge, s.par, s.isik, s.gk = ad, ciz_, t0, t1, gec, sure, su, golge, par, isik, gk   # gec: bu sahneye giriş geçişi
FILM = []; HALKA = []
def resim(sc, t, S):
    k = Kat(S); r = sc.ciz(k, t); U = k.al()
    if isinstance(r, np.ndarray): return r
    return taban(U, S, sc.su, sc.golge)
def kare(t, S=1.):
    n = len(FILM); i = max([j for j in range(n) if FILM[j].t0 <= t] or [0]); sc = FILM[i]; A = B = None; u = None
    if i and sc.gec and t < sc.t0+sc.sure/2: A, B, u = FILM[i-1], sc, .5+(t-sc.t0)/sc.sure
    elif i+1 < n and FILM[i+1].gec and t > FILM[i+1].t0-FILM[i+1].sure/2: A, B, u = sc, FILM[i+1], .5+(t-FILM[i+1].t0)/FILM[i+1].sure
    if A is None: I, par, isik = resim(sc, t, S), sc.par, sc.isik
    else: I = gecis.GEC[B.gec](np.ascontiguousarray(resim(A, t, S)), np.ascontiguousarray(resim(B, t, S)), u, S, t, **B.gk); par = A.par+(B.par-A.par)*u; isik = tuple(np.array(A.isik)*(1-u)+np.array(B.isik)*u)
    return parla(I, t, S, par, isik, [h for h in HALKA if -.1 < t-h[2] < 6])

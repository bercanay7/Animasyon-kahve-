"""EL: camın arkasından yazılan sessiz yazı. Tek çizgi harfler (fırça ya da parmak), kutu 100x100, taban y=100."""
from figur import *
_o = [(50, 0), (18, 10), (4, 50), (18, 90), (50, 100), (82, 90), (96, 50), (82, 10), (52, 0)]
H_ = dict(A=[[(2, 100), (46, 0), (54, 0), (98, 100)], [(20, 66), (80, 64)]], B=[[(8, 0), (8, 100)], [(8, 2), (60, 4), (74, 24), (56, 46), (10, 48)], [(10, 48), (66, 52), (84, 76), (62, 98), (8, 99)]], C=[[(90, 16), (62, 0), (24, 8), (4, 50), (24, 92), (62, 100), (92, 84)]], D=[[(8, 0), (8, 100)], [(8, 1), (56, 6), (92, 48), (56, 94), (8, 99)]], E=[[(82, 2), (10, 2), (8, 50), (10, 98), (84, 97)], [(10, 49), (68, 48)]],
 G=[[(90, 18), (62, 0), (24, 8), (4, 50), (24, 92), (62, 100), (90, 84), (92, 56), (58, 55)]], H=[[(8, 0), (9, 100)], [(90, 0), (89, 100)], [(9, 50), (89, 49)]], I=[[(50, 0), (50, 100)]], K=[[(8, 0), (9, 100)], [(84, 2), (12, 56)], [(34, 42), (88, 100)]], L=[[(10, 0), (9, 98), (80, 98)]], M=[[(4, 100), (12, 2), (50, 62), (88, 2), (96, 100)]], N=[[(8, 100), (9, 2), (90, 98), (91, 0)]], O=[_o], R=[[(8, 100), (8, 1), (60, 3), (80, 26), (58, 50), (10, 52)], [(42, 52), (86, 100)]], S=[[(84, 14), (54, 0), (20, 8), (14, 32), (48, 48), (82, 66), (80, 90), (46, 101), (8, 88)]], T=[[(2, 2), (98, 1)], [(50, 2), (50, 100)]], U=[[(8, 0), (9, 62), (26, 94), (52, 100), (78, 92), (91, 60), (92, 0)]], V=[[(2, 0), (50, 100), (98, 0)]], Y=[[(4, 0), (50, 50)], [(96, 0), (50, 50), (50, 100)]], Z=[[(6, 2), (92, 2), (6, 98), (94, 98)]], J=[[(78, 0), (78, 74), (52, 100), (18, 86)]], P=[[(8, 100), (8, 1), (62, 4), (80, 28), (60, 54), (10, 56)]])
H_['İ'] = H_['I']+[[(50, -26), (51, -23)]]; H_['Ö'] = H_['O']+[[(30, -24), (31, -21)], [(70, -24), (71, -21)]]; H_['Ü'] = H_['U']+[[(32, -24), (33, -21)], [(68, -24), (69, -21)]]; H_['Ç'] = H_['C']+[[(54, 102), (60, 116), (42, 126)]]; H_['Ş'] = H_['S']+[[(48, 103), (56, 116), (38, 126)]]; H_['Ğ'] = H_['G']+[[(32, -28), (50, -16), (68, -28)]]; H_['.'] = [[(12, 94), (14, 97)]]; H_["'"] = [[(50, 0), (46, 24)]]
EN = dict(I=.34, L=.72, E=.74, T=.86, M=1.12, S=.76, R=.80, B=.80, J=.74, K=.82, P=.78, Z=.84); EN.update({'İ': .34, 'Ş': .76, '.': .34, "'": .26, ' ': .55})
KOSE = set('AEHIİKLMNTVYZF')
def dizgi(yazi, x, y, boy=120, ara=24, orta=True, tohum=1):
    """satır -> [(noktalar, köşeli mi)] çizgi listesi; (x, y) taban orta"""
    k = boy/100; g = np.random.default_rng(tohum); en = [EN.get(h, .86)*100*.74 for h in yazi]; top = sum(en)*k+ara*k*(len(yazi)-1); X = x-top/2 if orta else x; O = []
    for h, e in zip(yazi, en):
        dy, ro = g.uniform(-3, 3)*k, g.uniform(-.03, .03)
        for S in H_.get(h, []):
            P = []; o = 50 if EN.get(h, .86) < .4 else 0
            for a, b in S: a = (a-o)*(e/100 if o == 0 else .74)+(e/2 if o else 0); P.append((X+(a-(b-50)*ro)*k, y-boy+dy+(b+(a-50)*ro)*k))
            O.append((P, h in KOSE))
        X += (e+ara)*k
    return O
def yolu(P, kose): return cok(P, False) if kose and len(P) > 2 or len(P) == 2 else egri(P, False, .9)
def el_yaz(c, satirlar, u, w=15., tur='kazi', ton=ALTIN, renk=AK, uc_goster=False):
    """satirlar: dizgi listeleri toplamı, u 0..1 yazılma. tur: kazi (boya kazınır, folyo görünür), boya, bugu (buğuda parmak izi)"""
    Q = [(yolu(*s), s) for s in satirlar]; L = [max(18., skia.PathMeasure(q, False).getLength()) for q, _ in Q]; T = sum(L)+26*len(L); kal = u*T; son = None
    for (q, _), l in zip(Q, L):
        if kal <= 0: break
        p = min(1., kal/l); kal -= l+26; m = skia.PathMeasure(q, False); d = skia.Path(); m.getSegment(0, max(1., m.getLength()*p), d, True); n = max(6, int(l*p/7)); e = m.getPosTan(m.getLength()*p)[0]; son = (e.x(), e.y())
        P = ornekle(d, n)
        if len(P) < 2 or not np.isfinite(P).all(): continue
        d = cok(P, False); kn = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w+9, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join); o = skia.Path(); kn.getFillPath(d, o)
        if tur != 'bugu': c.dol(o, R('0A070A', 235))
        kn.setStrokeWidth(w); i = skia.Path(); kn.getFillPath(d, i); (c.yal(i, ton) if tur == 'kazi' else c.dol(i, renk))
    return son
def el_sure(satirlar): return sum(max(18., skia.PathMeasure(yolu(*s), False).getLength())+26 for s in satirlar)

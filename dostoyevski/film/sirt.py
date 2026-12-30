"""Arkadan baş ve sırt; kucaklaşma. Yüzler birbirine değmez: başlar yanından geçer ya da biri arkadan görülür."""
from meydan import *
def bas_arka(b, k, tohum=5):
    """Başın arkası, (0,0) başın ortası: tepeden enseye dökülen saç, iki kulak, ense."""
    K = KISI[k]; T0, T1, T2, T3 = K['ten']; S0, S1, S2, S3 = K['sac']; uz_ = K['stil'] == 'uzun'
    for y in (-1, 1): p = egri([(y*84, -26), (y*98, -34), (y*105, -14), (y*99, 14), (y*88, 30), (y*80, 10)]); b.boya(p, kar(T1, T2, .30), doku=None, h=4, kab=9, yum=True); b.sis(egri([(y*90, -18), (y*98, -20), (y*96, 6), (y*88, 14)]), T0, .5, 3); cz(b, [(y*84, -26), (y*98, -34), (y*105, -14), (y*99, 14), (y*88, 30)], 2.8, kar(T0, (16, 8, 10), .45))
    n = egri([(-56, 50), (-50, 100), (-64, 160), (0, 190), (64, 160), (50, 100), (56, 50)]); b.boya(n, kar(T1, T2, .35), h=7, kab=40, doku=None, yum=True); b.save(); b.kirp(n); b.sis(egri([(-60, 60), (60, 60), (54, 100), (0, 116), (-54, 100)]), T0, .55, 10); b.sis(egri([(-80, 60), (-40, 60), (-38, 180), (-80, 180)]), T0, .45, 12); [cz(b, [(q*14, 108), (q*12, 140), (q*20, 170)], 2.6, T0, .4) for q in (-1, 1)]; b.restore()
    g = egri([(-90, -14), (-90, -78), (-58, -130), (0, -150), (58, -130), (90, -78), (90, -14), (84, 34), (66, 74), (40, 92), (0, 98), (-40, 92), (-66, 74), (-84, 34)] if not uz_ else [(-94, -14), (-90, -78), (-58, -130), (0, -150), (58, -130), (90, -78), (94, -14), (104, 60), (96, 130), (50, 146), (0, 140), (-50, 146), (-96, 130), (-104, 60)]); b.boya(g, kar(S0, S1, .5), doku=None, h=10, kab=60, yum=True)
    r = rg(tohum, 3); b.save(); cx, cy = 14, -104
    for i in range(34):
        u = (i+.5)/34; an = math.pi*(1.02-1.04*u); ex, ey = 92*math.cos(an), 26+76*math.sin(an) if not uz_ else 60+90*math.sin(an); ex *= (1. if not uz_ else 1.08); mx, my = cx+(ex-cx)*.62+34*math.cos(an), cy+(ey-cy)*.42-6; tutam(b, [(cx+r.uniform(-5, 5), cy+r.uniform(-4, 4)), (mx, my), (ex, ey+r.uniform(-3, 8))], 26, K['sac'], int(r.uniform(0, 999)), .96, 3)
    for i in range(13): u = (i+.5)/13; an = math.pi*(1+u); ex, ey = 88*math.cos(an), -60+90*math.sin(an)*.98; tutam(b, [(cx, cy), ((cx+ex)/2+4, (cy+ey)/2-10), (ex, ey)], 24, K['sac'], 40+i, .9, 3)
    b.restore(); b.save(); b.kirp(g); b.sis(egri([(-100, -120), (-60, -120), (-66, 0), (-50, 100), (-110, 100)]), (8, 4, 8), .45, 16); b.sis(egri([(20, -120), (60, -110), (76, -40), (50, -20), (30, -70)]), S3, .35, 14); b.restore()
_AON = {}
def ense(b, x, y, s=1., a=0., k='dos', yon=1):
    z = b.olcek()*b.S*s; z = max(.08, round(z*24)/24*1.04) if z < 1.2 else round(z*8)/8+.125; an = (k, z)
    if an not in _AON: l = Lake(z, 400, 460, saydam=True); l.tasi(200, 200); bas_arka(l, k); _AON[an] = l.resim()
    b.save(); b.tasi(x, y); b.don(a); b.olc(s*yon, s); b.tasi(-200, -200); b.koy(_AON[an], 0, 0, z); b.restore()
SIRT = lambda uz=760, e=0: [(-60, 140, 's'), (-120, 182), (-204-e, 226), (-246-e, 310), (-256-e, 440), (-262-e, uz, 's'), (262+e, uz, 's'), (256+e, 440), (246+e, 310), (204+e, 226), (120, 182), (60, 140, 's'), (0, 156)]
def sirt(b, x, y, s, col, a=0., yaka='devrik', uz=760, keten=False, boyun=None):
    """Arkadan gövde: omuz, orta dikiş, kürek kemiklerinin altında katlar, enseyi saran yaka."""
    b.save(); b.tasi(x, y); b.olc(s); b.don(a); ak = keten or acikmi(col); (kapson_arka(b) if keten else None)
    p = egri(SIRT(uz)); b.boya(p, col, h=11, kab=110, doku='duz' if ak else 'kumas', aci=0 if ak else 1.5, ol=1 if ak else .8)
    b.save(); b.kirp(p); b.sis(egri([(-280, 240), (-196, 236), (-190, 460), (-210, uz+20), (-300, uz+20)]), kar(col, (52, 46, 88), .6) if ak else (6, 4, 6), .55, 30); b.sis(egri([(60, 200), (180, 236), (196, 330), (96, 300)]), kar(col, (255, 240, 215), .35), .5, 24); b.sis(egri([(-90, 150), (0, 176), (90, 150), (80, 210), (0, 226), (-80, 210)]), kar(col, (52, 46, 88), .6) if ak else (6, 4, 6), .40, 14); b.restore()
    for P, w, sl in (([(-150, 250), (-110, 360), (-128, uz)], 26, 1), ([(150, 250), (110, 360), (128, uz)], 26, -1), ([(-96, 300), (-40, 400), (-52, uz)], 20, 1), ([(96, 300), (44, 400), (52, uz)], 20, -1), ([(-190, 330), (-150, 372), (-90, 380)], 18, 1), ([(190, 330), (150, 372), (90, 380)], 18, -1)): kivrim(b, P, w, col, p, 3, sol=sl, a=.6)
    if not ak: b.cizgi(egri([(0, 200), (3, 400), (0, uz)], False), kar(col, (8, 4, 10), .7), 3., .8); b.altin(egri([(7, 206), (10, 400), (7, uz)], False), 1.6, .5)
    y_ = egri([(-74, 112, 's'), (-40, 146), (0, 156), (40, 146), (74, 112, 's'), (92, 168), (50, 208), (0, 218), (-50, 208), (-92, 168)]) if yaka != 'halat' else egri([(-70, 126, 's'), (0, 160), (70, 126, 's'), (82, 166), (0, 200), (-82, 166)])
    b.boya(y_, boyun or (kar(col, (255, 255, 255), .15) if ak else kar(col, (255, 236, 210), .13)), h=8, kab=18, doku='duz' if ak else 'kumas', aci=.1); b.altin(egri([(-92, 168), (-50, 208), (0, 218), (50, 208), (92, 168)], False), 2.2, .8)
    b.altin(egri([(-62, 142), (-120, 183), (-204, 227), (-246, 311)], False), 1.6, .5); b.altin(egri([(62, 142), (120, 183), (204, 227), (246, 311)], False), 1.6, .65); b.restore()
def sirt_kol(b, x, y, s, u, col, ten, kup=None, tohum=4, a=0., om=None, k=1.):
    """Karşıdakinin kolları iki yandan sırta dolanır; u 0-1. Kol gövdenin kenarından çıkar, gerisi gövdenin arkasındadır. kup: elini örten boş yen. om, k: kolun sahibinin o anki omzu ve ölçüsü (kol omuzdan kopmadan uzanır)."""
    b.save(); b.tasi(x, y); b.olc(s); b.don(a); e = 1-u
    for yn, P in ((-1, [(-470, 372), (-310, 366), (-170, 346), (-62, 306)]), (1, [(470, 276), (310, 300), (170, 338), (58, 374)])):
        dx = yn*330*e; ac = kup and yn > 0; P = [(372, 268), (318, 408), (176, 372), (64, 384)] if ac else P; b.save(); (None if ac else b.kirp(egri(SIRT(900, 2)))); Q = [(lerp(om[0]+p[0]*k, q[0], u), lerp(om[1]+p[1]*k, q[1], u)) for p, q in zip(((0, 0), (26, 150), (-26, 238), (-96, 300)), P)] if ac and om else [(q[0]+dx, q[1]+30*e) for q in P]; b.sis(kalem([(q[0], q[1]+26) for q in Q], 100, 84), (10, 8, 18), .50 if ac else .40, 16)
        e_, an = kol(b, Q, lerp(128*k, 128, u) if ac else 112, lerp(92*k, 92, u) if ac else 92, col, None if kup else 'acik', .95, yon=-yn, ten=ten, tohum=tohum+yn, manset=None if kup else SUT)
        if kup: kup(b, Q, an)
        b.restore()
    b.restore()
def gecer(b, x, y, s, t, u, A, B, kolA=None, elB=None, iz=0., ba=560, bb=560):
    """Yandan kucak: A soldan (önde), B sağdan (arkada); başlar birbirinin yanından geçer, iki yüz de açıkta kalır.
    A, B: (govde(x, y, s, a), bas(x, y, s, a))."""
    q = 4*math.sin(t*1.7+iz); xa, xb = lerp(x-ba*s, x+86*s, u), lerp(x+bb*s, x-92*s, u); aa, ab = .16*u, -.16*u
    B[0](xb, y-6*s+q, s, ab); B[1](xb-6*s, y-2*s+q, s, ab); (b.sis(daire(xa-74*s, y+70*s, 90*s, 200*s), (8, 6, 14), .50*sm(u, .7, 1), 30*s) if u > .7 else None)
    A[0](xa, y+14*s-q, s, aa); A[1](xa+6*s, y+18*s-q, s, aa)
    if elB and u > .7: elB(xa, y+14*s-q, s, sm(u, .7, 1))
    if kolA: kolA(xa, y+14*s-q, s, u)
__all__ = [n for n in globals() if not n.startswith('__')]

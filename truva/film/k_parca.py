"""156v kesikleri (k_*). python k_parca.py [ad ...] -> ../parca/AD.png + .json (4x, x0/y0/mil baskı birimi) · python k_parca.py -t CIKTI [ad ...] : mor zeminde bakış
At ve merdiven kendi çizgisinden (adam, merdiven, askerler silinip arkaları tamamlanarak) boyanır; figürler 156v boyasından kesilir. Arkada kalan figür, öndekinin altına koyu bir payla uzar."""
import sys, os, json, hashlib, numpy as np, cv2
cv2.setNumThreads(1)
from k_mine import Boya, bula, yum, ell, f32, GB, GH, IS, SIYAH, etiketle
from k_rotus import cizgi
from k_temiz import P_, poli, Cizer
from boya import bolge
from motor import KLASOR
KATI = dict(kati=True)
# ---------- at: tam gövde
ARKA_SAG = '572,1098 600,1070 640,1050 648,1030 645,1055 639,1080 632,1105 627,1130 624,1160 622,1190 622,1220 624,1250 634,1268 638,1280 652,1286 665,1300 672,1314 664,1326 645,1333 625,1322 612,1300 593,1287 591,1264 597,1246 594,1215 588,1195 579,1178 573,1158 575,1138 581,1118'
ARKA_SOL = '500,1060 560,1040 604,1052 590,1086 577,1101 570,1112 563,1126 567,1142 571,1165 572,1190 568,1226 570,1250 577,1278 556,1290 553,1306 535,1322 512,1326 498,1314 500,1300 512,1290 526,1280 531,1264 541,1240 542,1206 539,1178 533,1150 517,1118 504,1098 506,1082'
GOVDE = '428,815 436,804 455,795 470,782 500,775 530,770 560,770 592,775 622,787 642,801 657,817 668,835 676,856 681,880 683,900 683,930 680,955 674,980 666,998 656,1013 649,1030 640,1056 604,1080 580,1096 560,1100 520,1110 505,1098 496,1076 478,1081 452,1086 430,1080 420,1000 420,900'
BOSLUK = '499,922.5 510,914 522,908.5 545,903.6 570,901 599.4,899.8 600.6,930 602.4,962 604.4,989 580,993.6 545,998.6 515,1002.4 497.4,1004 494.4,985 494,952 496,934'
def at_boya(kapak=True):
    """adam, merdiven ve askerler olmadan at"""
    kapali = kapak == 'kapali'; kapak = kapak is True; p = f'{IS}/atL_{int(kapak)+2*kapali}_'+hashlib.md5(open(os.path.abspath(__file__), 'rb').read()+open('k_rotus.py', 'rb').read()).hexdigest()[:10]+'.png'; B0 = bolge('156v')
    if not os.path.exists(p):
        b = Boya(cizgi(), B0); L = b.L4.copy(); fig = [i+1 for i, q in enumerate(B0) if q.get('figur') in ('k_inen', 'k_merdiven', 'k_kapak_ic')+tuple(f'k_asker_{j}' for j in range(1, 9))]; m = cv2.dilate(np.isin(b.etiket2, fig).astype(np.uint8), ell(5)); m = cv2.resize(m, (GB*4, GH*4), interpolation=cv2.INTER_NEAREST); m = np.maximum(m, poli(P_('520,985 606,980 640,985 668,1000 660,1020 648,1060 640,1100 628,1140 590,1156 570,1140 560,1110 548,1070 530,1040 522,1010'))); m = np.maximum(m, poli(P_('598,921 610,926 622,932 636,940 648,948 656,958 663,972 668,986 670,1002 600,1002')))
        if not kapak: m = np.maximum(m, poli(P_('489,856 505,852 626,829 650,843 634,853 636,864 612,884 603,899 600,903 560,903 520,911 498,925 492,915')))
        L[m > 0] = 255; z = Cizer(9)
        if kapali:                                          # kapak yerinde: ince aralık, iki menteşe, sürgü; tarama gövdeninkiyle sürer
            z.firca(1.3, P_('498,926 507,914.6 522,908.5 545,903.6 570,901 600,899.6'), (1, 1), .1); z.firca(1.3, P_('600,899.6 601,930 602.6,962 604.6,990'), (1, 1), .1); z.firca(1.3, P_('604.6,990 580,994.6 545,999.6 515,1003.4 497,1005'), (1, 1), .1); z.firca(.7, P_('602.8,903 603.8,930 605.2,962 607,992.6'), (.5, .5), .1); z.firca(.7, P_('607,993 580,997.6 545,1002.6 515,1006.2'), (.5, .5), .1)
            for x, y in ((528, 906.4), (577, 900.6)): z.firca(1.1, [(x-7, y-6), (x+7, y-7.6), (x+8, y+1), (x+2, y+13), (x-2, y+13.4), (x-7, y+2.4), (x-7, y-6)], (1, 1), .05); z.firca(.9, [(x-1.4, y+5), (x+1.2, y+4.8)], (1, 1), 0); z.firca(.9, [(x-3, y-2.4), (x-1.6, y-2.5)], (1, 1), 0); z.firca(.9, [(x+3, y-3), (x+4.4, y-3.1)], (1, 1), 0)
            z.firca(1.2, [(582, 944), (612, 942.6), (612.4, 949.6), (582.4, 951), (582, 944)], (1, 1), .05); z.firca(.9, [(590, 943.6), (590.4, 950.6)], (1, 1), 0); z.firca(.9, [(605, 943), (605.4, 950)], (1, 1), 0); z.firca(1.5, [(596, 942.6), (594.6, 938), (598.6, 936.4), (600.4, 941.6)], (1, 1), 0)
            r = np.random.default_rng(12)
            for x in np.arange(505, 598, 4.9): y1 = 1000-(x-497)*.115; e = r.uniform(16, 38); z.firca(1.1*r.uniform(.75, 1.15), [(x+2.4, y1-e), (x+1, y1-e*.45), (x-1.6, y1-1)], (.1, .8), .3)
            for x in np.arange(502, 542, 4.6): z.firca(1.05, [(x+1.5, 916-(x-500)*.2+3), (x+.6, 930), (x+1.6, 940+r.uniform(0, 14)-(x-502)*.35)], (.8, .1), .3)
        # delik ve tahta kalınlığı
        if kapali: pass
        else:
            z.firca(1.7, P_('499,922 510,914 522,908.5 545,903.6 570,901 600,899.6'), (1, 1), .1); z.firca(1.6, P_('600,899.6 601,930 602.6,962 604.6,989.4'), (1, 1), .1); z.firca(1.7, P_('604.6,989.4 580,994 545,999 515,1002.8 496,1004.6'), (1, 1), .1); z.firca(1.5, P_('607.4,899 608,930 609.4,962 611.8,996.6'), (.6, 1), .15); z.firca(1.7, P_('611.8,996.6 580,1001.6 545,1006.8 515,1010.6 494,1012.4'), (1, .6), .15); z.firca(1.1, P_('604.6,989.4 611.8,996.6'), (1, 1), 0)
            for y in (916, 934, 953, 972): z.firca(.8, [(602.4+(y-900)*.04, y), (606.6+(y-900)*.04, y+1.4)], tit=0)
            for x in (508, 522, 537, 552, 567, 582, 595): z.firca(.8, [(x, 1003.6-(x-497)*.135), (x+1.4, 1009.8-(x-497)*.135)], tit=0)
        # sağrının ve bacakların kenarı
        z.firca(1.9, P_('680.6,952 674.6,980 666,998 656.4,1013 649.4,1030 645.4,1055 639.4,1080 632.4,1105 627.4,1130 624.4,1160 622.4,1190 622.4,1222'), (.8, .8), .3)
        z.firca(1.7, P_('577,1101 581.4,1118 575.4,1138 573.4,1158 579.4,1178 588.4,1195 594.4,1216'), (.8, .8), .3); z.firca(1.7, P_('577,1101 570,1112 563,1126 566.6,1142 570.6,1165 571.6,1190'), (.8, .8), .3)
        # karın altı, but ve bacak taraması
        r = np.random.default_rng(4)
        for x in np.arange(614, 676, 4.6):                    # sağrı: üstteki taramanın devamı, kenara doğru içe kıvrılır
            y0 = 924+(x-606)*.52+r.uniform(-9, 3); e = (1002+r.uniform(-16, 8)-y0)*(1-.12*(x-614)/62); s_ = (x-614)/62.; z.firca(1.25*r.uniform(.85, 1.15), [(x, y0), (x-.6-3*s_, y0+e*.5), (x-4-11*s_, y0+e)], (.4, .15), .3)
        for x in np.arange(504, 662, 5.1):                    # karnın ve butun alt yarısı: düzensiz başlar, içe kıvrılır
            u = (x-504)/158.; y0 = 1018-(min(x, 612)-497)*.13+r.uniform(0, 15); e = r.uniform(30, 66)*(1.25 if x > 606 else .9); q_ = 3+9*u; z.firca(1.2*r.uniform(.75, 1.2), [(x, y0), (x-q_*.25, y0+e*.35), (x-q_*1.0, y0+e*.72), (x-q_*2.1, y0+e)], (.6, .1), .45)
            if r.random() < .8: y1 = y0+e*r.uniform(.55, .85); e2 = r.uniform(26, 52); z.firca(1.25*r.uniform(.75, 1.2), [(x-q_*.5+r.uniform(-2, 2), y1), (x-q_*1.3, y1+e2*.5), (x-q_*2.7, y1+e2)], (.3, .1), .45)
        for x in np.arange(586, 632, 5.): y0 = 1090+r.uniform(-9, 9); e = r.uniform(24, 50)*(1.1 if x < 604 else .6); z.firca(1.2*r.uniform(.75, 1.2), [(x, y0), (x-2.2, y0+e*.5), (x-6.4, y0+e)], (.4, .1), .4)
        for y in np.arange(1128, 1180, 4.4): z.firca(1.3, [(575+abs(y-1158)*.12, y), (583, y+4), (591+r.uniform(-3, 4), y+10)], (.9, .1), .2)      # diz arkası
        for x in np.arange(546, 578, 4.2): z.firca(1.3, [(x+12, 1072+r.uniform(-3, 3)), (x+7, 1086), (x+1, 1101)], (.4, .1), .2)
        for i in range(7): z.firca(1.7, [(520+i*9, 1050+i*3.4), (530+i*9, 1057+i*3.6), (541+i*8, 1062+i*4.4)], (.3, .3), .3)      # karın altının koyusu
        if not kapak:
            z.firca(1.8, P_('483,856 488.6,872 494,896 498,922'), (.8, .8), .2)
            for i, (a, c) in enumerate(((26, 36), (20, 30), (27, 24), (15, 18), (19, 12))): z.firca(1.05, [(501+i*4.6, 914-i*1.6-a-c*.2), (503.6+i*4.6, 914-i*1.6-a*.45), (503.4+i*4.8, 912-i*1.7)], (.1, .6), .3)
        D = np.where(m > 0, z.D, 0).astype(np.uint8); L = np.minimum(L, 255-D); g = poli(P_('492,896 500,896 498,925 492,925')); cv2.imwrite(p, L, [cv2.IMWRITE_PNG_COMPRESSION, 2])
    L = cv2.imread(p, 0); O = []
    for q in B0:
        if q.get('figur') == 'k_at' or (kapak and q.get('figur') == 'k_kapak'):
            q = dict(q); d = dict(at_sag_arka=ARKA_SAG, at_sol_arka=ARKA_SOL, at_govde=GOVDE).get(q['ad'])
            if d: q['cokgen'] = P_(d); q['oyna'] = 2
            if q['ad'] == 'at_kalca': continue
            O.append(q)
    i = next(j for j, q in enumerate(O) if q['ad'] == 'at_boyun'); O += [] if kapali else [dict(ad='bosluk', sinif='kara', cokgen=P_(BOSLUK), figur='k_at', kati=True)]; return Boya(L, O, cicek=False)
def merdiven_boya():
    B0 = bolge('156v'); b = ana(); L = b.L4.copy(); fig = [i+1 for i, q in enumerate(B0) if q.get('figur') not in ('k_merdiven', None)]; m = cv2.dilate(np.isin(b.etiket2, fig).astype(np.uint8), ell(5)); m = cv2.resize(m, (GB*4, GH*4), interpolation=cv2.INTER_NEAREST); pl = P_('529,1012 534,1004 540,1005 549,1018 577,1066 607,1119 642,1181 682,1253 717,1316 741,1360 766,1404 733,1404 704,1350 669,1290 639,1235 609,1175 579,1112 554,1062'); ic = poli(pl); m = m & ic; L[m > 0] = 255; z = Cizer(4)
    z.firca(1.6, P_('549,1018 577,1066 607,1119 642,1181 682,1253 717,1316 741,1360'), (1, 1), .15); z.firca(1.6, P_('554,1062 579,1112 609,1175 639,1235 669,1290 704,1350'), (1, 1), .15); z.firca(1.3, P_('541,1030 566,1078 596,1138 624,1195 656,1256 690,1318 716,1366'), (1, 1), .15)
    for x, y in ((597, 1143), (701, 1333)): z.firca(1.2, [(x-5, y-6), (x+2, y-8), (x+4, y+2), (x-3, y+4), (x-5, y-6)], (1, 1), 0)
    L = np.minimum(L, 255-np.where(m > 0, z.D, 0).astype(np.uint8)); return Boya(L, [dict(ad='merdiven', sinif='altin', cokgen=pl, figur='k_merdiven', kati=True)], cicek=False)
_A = {}
def ana():
    if 'a' not in _A: _A['a'] = Boya(cizgi(), bolge('156v'))
    return _A['a']
def kes(ad, b, sec, mil, on=(), pay=7, kir=None, olcek=4, delik=60):
    """sec(bölge) -> bu parçanın bölgesi mi. on(bölge) -> önünde duran figür mü (altına koyu pay uzar). kir: çokgen dışını atar"""
    E, B = b.etiket2, b.B; m = np.isin(E, [i+1 for i, q in enumerate(B) if sec(q)]).astype(np.uint8)
    if kir is not None: k = np.zeros_like(m); cv2.fillPoly(k, [np.round(np.array(kir, f32)*2).astype(np.int32)], 1); m &= k
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, ell(1)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); iyi = st[:, 4] > 90; iyi[0] = False; m = iyi[lab].astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(1-m, connectivity=4); d = st[:, 4] < delik; d[0] = False; m |= d[lab].astype(np.uint8); ek = np.zeros_like(m)
    if on: u = np.isin(E, [i+1 for i, q in enumerate(B) if on(q)]).astype(np.uint8); ek = cv2.dilate(m, ell(pay*2)) & cv2.dilate(u, ell(2)) & (1-m)
    t = m | ek; ys, xs = np.where(t); x0, y0, x1, y1 = max(0, xs.min()//2-6), max(0, ys.min()//2-6), min(GB, xs.max()//2+7), min(GH, ys.max()//2+7); O = b.pencere(x0, y0, x1, y1); h, w = O.shape[:2]; sl = (slice(y0*2, y1*2), slice(x0*2, x1*2)); kb = lambda q: cv2.resize(q[sl].astype(f32), (w, h), interpolation=cv2.INTER_LINEAR)
    tt = (bula(kb(t), 2.2) > .5).astype(np.uint8); ic = cv2.distanceTransform(cv2.copyMakeBorder(tt, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0), cv2.DIST_L2, 5)[1:-1, 1:-1]/4; dis = cv2.distanceTransform(1-tt, cv2.DIST_L2, 5)/4; sd = bula(ic-dis, 1.2); al = np.clip(sd/.55+.5, 0, 1); rim = yum(bula(ic, .8), 1.15, .35)[..., None]; e = np.clip((bula(kb(ek), 2.)-.35)*3, 0, 1)[..., None]; koyu = SIYAH*.92+np.array((.062, .055, .060), f32)      # kenar hep siyah, altına uzayan pay koyu
    O = O*(1-e)+koyu*e; O = O*(1-rim)+koyu*rim; O = np.where(al[..., None] > 0, O, koyu)
    if olcek != 4: O = cv2.resize(O, None, fx=olcek/4, fy=olcek/4, interpolation=cv2.INTER_AREA); al = cv2.resize(al, (O.shape[1], O.shape[0]), interpolation=cv2.INTER_AREA)
    os.makedirs(KLASOR, exist_ok=True); cv2.imwrite(f'{KLASOR}/{ad}.png', np.dstack([(np.clip(O, 0, 1)*255+.5).astype(np.uint8), (al*255+.5).astype(np.uint8)]), [cv2.IMWRITE_PNG_COMPRESSION, 7]); json.dump(dict(olcek=olcek, x0=float(x0), y0=float(y0), mil=[float(v) for v in mil], kaynak='156v'), open(f'{KLASOR}/{ad}.json', 'w')); print(ad, O.shape[:2], f'{os.path.getsize(f"{KLASOR}/{ad}.png")/1e6:.1f} MB', flush=True)
def tam_boya(k, yalniz=None):
    """figür tek başına: komşular silinir, gizli yerler k_tamam.EK ile tamamlanır"""
    from k_tamam import EK; from motor import egri
    b = ana(); B0 = b.B; ben = [i for i, q in enumerate(B0) if q.get('figur') == k and (not yalniz or q['ad'] in yalniz)]; e = dict(EK.get(k, dict(b=[])))
    if yalniz: e['b'] = [q for q in e['b'] if q[0] in yalniz]
    E = np.zeros_like(b.etiket2); B = [B0[i] for i in ben]; own = np.isin(b.etiket2, [i+1 for i in ben])
    if e.get('kir'): kz = np.zeros(E.shape, np.uint8); cv2.fillPoly(kz, [np.round(np.array(e['kir'], f32)*2).astype(np.int32)], 1); own &= kz > 0
    for j, (ad, sn, P) in enumerate(e['b']): cv2.fillPoly(E, [np.round(egri(list(P)+[P[0]], 90)*2).astype(np.int32)] if len(P) > 6 else [np.round(np.array(P, f32)*2).astype(np.int32)], len(B)+j+1)
    at = e.get('at', ()); own &= ~np.isin(b.etiket2, [i+1 for i in ben if B0[i]['ad'] in at])
    for j, i in enumerate(ben):
        if B0[i]['ad'] not in at: E[(b.etiket2 == i+1) & own] = j+1
    dig = np.isin(b.etiket2, [i+1 for i, q in enumerate(B0) if q.get('figur') and i not in ben]).astype(np.uint8); yak = cv2.dilate(dig, ell(4)) > 0; yeni = np.isin(E, range(len(B)+1, len(B)+len(e['b'])+1)); sil = (~own) | (yak & (cv2.dilate(yeni.astype(np.uint8), ell(6)) > 0)); m = cv2.resize(sil.astype(np.uint8), (GB*4, GH*4), interpolation=cv2.INTER_NEAREST); L = b.L4.copy(); L[m > 0] = 255; z = Cizer(sum(map(ord, k)) % 97); r = z.r
    for P, Q, n in e.get('k', ()):                        # kıvrım: üstten alta, dalgalı; bazısı yarıda biter
        u = np.linspace(0, 1, 200); a, c = egri(P, 200), egri(Q, 200); a, c = [np.stack([np.interp(u, np.linspace(0, 1, len(w)), w[:, i]) for i in (0, 1)], 1) for w in (a, c)]
        for i in range(n):
            t_ = (i+.5)/n+r.uniform(-.25, .25)/n; p, q = a[int(t_*199)], c[int(t_*199)]; f0 = r.uniform(0, .22); f1 = 1 if i % 2 else r.uniform(.62, .92); d = q-p; s_ = r.uniform(-3, 3)*min(1, np.hypot(*d)/80); z.firca(r.uniform(1.2, 1.9), [p+d*f0, p+d*(f0+(f1-f0)*.35)+(s_, 0), p+d*(f0+(f1-f0)*.7)-(s_*.7, 0), p+d*f1], (.3, .8), .4)
            if i % 3 == 0: z.firca(1.0, [p+d*.55+(3.2, 0), p+d*.8+(4.4, 0), p+d*.97+(4., 0)], (.2, .6), .3)
        z.firca(1.6, [(v[0], v[1]-2.2+1.9*np.sin(i*2.1+n)) for i, v in enumerate(c[::14])], (.6, .6), .8)      # etek ucu
    for w, P in e.get('c', ()): z.firca(w, P, (.6, .2), .3)
    for (a0, c0, a1, c1), (p0, q0, p1, q1) in e.get('kopya', ()): z.D[q0*4:q1*4, p0*4:p1*4] = np.maximum(z.D[q0*4:q1*4, p0*4:p1*4], 255-cv2.resize(b.L4[c0*4:c1*4, a0*4:a1*4], ((p1-p0)*4, (q1-q0)*4), interpolation=cv2.INTER_AREA))      # baskının başka yerinden çizgi
    for P, aci, boy in e.get('t', ()): z.egik(P, aci, (boy*.6, boy*1.25), 3.8, 1.05, .12, .08)
    L = np.minimum(L, 255-np.where(m > 0, z.D, 0).astype(np.uint8)); return Boya(L, B+[dict(ad=ad, sinif=sn, cokgen=[], figur=k) for ad, sn, P in e['b']], cicek=False, etiket=E)
F = lambda *a: (lambda q: q.get('figur') in a)
def onde(*a, haric=()): return lambda q: q.get('figur') in a and q['ad'] not in haric
T = [f'k_truvali_{i}' for i in range(1, 10)]; A = [f'k_asker_{i}' for i in range(1, 9)]
ONDE = {'k_truvali_8': ('k_truvali_9', 'k_truvali_4', 'k_truvali_5', 'k_truvali_6'), 'k_truvali_9': ('k_truvali_4', 'k_truvali_5', 'k_truvali_6', 'k_truvali_7'), 'k_truvali_3': ('k_truvali_4', 'k_truvali_1', 'k_truvali_2'), 'k_truvali_4': ('k_truvali_2', 'k_truvali_5'), 'k_truvali_1': ('k_truvali_2', 'k_at'), 'k_truvali_2': ('k_truvali_5', 'k_at'), 'k_truvali_6': ('k_truvali_7', 'k_truvali_5'), 'k_truvali_7': (), 'k_truvali_5': (),
        'k_asker_3': ('k_asker_2', 'k_asker_4', 'k_asker_5'), 'k_asker_6': ('k_asker_5', 'k_asker_7'), 'k_asker_8': ('k_asker_7',), 'k_asker_7': ('k_asker_5',), 'k_asker_2': ('k_asker_1', 'k_asker_4'), 'k_asker_1': ('k_asker_4', 'k_merdiven'), 'k_asker_4': ('k_asker_5',), 'k_asker_5': (), 'k_inen': ('k_merdiven',)}
MIL = dict(k_truvali_1=(520, 772), k_truvali_2=(588, 764), k_truvali_3=(594, 776), k_truvali_4=(650, 762), k_truvali_5=(735, 790), k_truvali_6=(772, 752), k_truvali_7=(808, 780), k_truvali_8=(716, 592), k_truvali_9=(760, 592), k_asker_1=(735, 1330), k_asker_2=(790, 1330), k_asker_3=(886, 1380), k_asker_4=(866, 1400), k_asker_5=(935, 1385), k_asker_6=(980, 1380), k_asker_7=(1026, 1390), k_asker_8=(1060, 1160), k_inen=(560, 930))
IS_ = {}
for _k in T+A+['k_inen']: IS_[_k] = (lambda k=_k: kes(k, tam_boya(k), lambda q: True, MIL[k]))
IS_['k_at_acik'] = lambda: kes('k_at_acik', at_boya(True), lambda q: True, (395, 1395))
IS_['k_at_kapaksiz'] = lambda: kes('k_at_kapaksiz', at_boya(False), lambda q: True, (395, 1395))
IS_['k_at_kapali'] = lambda: kes('k_at_kapali', at_boya('kapali'), lambda q: True, (395, 1395))
IS_['k_kapak_acik'] = lambda: kes('k_kapak_acik', at_boya(True), F('k_kapak'), (549, 910))
IS_['k_merdiven'] = lambda: kes('k_merdiven', merdiven_boya(), F('k_merdiven'), (749, 1404))
IS_['k_cadir_1'] = lambda: kes('k_cadir_1', ana(), F('k_cadir_1'), (868, 862), delik=900); IS_['k_cadir_2'] = lambda: kes('k_cadir_2', tam_boya('k_cadir_2'), lambda q: q['ad'] != 'cc_golge', (1010, 850), delik=400); IS_['k_cadir_3'] = lambda: kes('k_cadir_3', ana(), F('k_cadir_3'), (1015, 640), delik=400)
IS_['k_ada'] = lambda: kes('k_ada', ana(), F('k_ada_kara', 'k_direk'), (160, 560), delik=30); IS_['k_ada_kara'] = lambda: kes('k_ada_kara', ana(), F('k_ada_kara'), (160, 560), delik=30); IS_['k_direk'] = lambda: kes('k_direk', tam_boya('k_direk'), lambda q: True, (170, 484), delik=30)
def ufuk():
    """direklerin arkası (deniz, uzak dağ): 156v_z üstüne konur, direkler ayrı oynasın diye"""
    b = ana(); B0 = b.B; dm = np.isin(b.etiket2, [i+1 for i, q in enumerate(B0) if q.get('figur') == 'k_direk']).astype(np.uint8); cv2.fillPoly(dm, [np.int32([(0, 722), (56, 722), (56, 748), (0, 748)])], 1); m = cv2.resize(cv2.dilate(dm, ell(6)), (GB*4, GH*4), interpolation=cv2.INTER_NEAREST); kasaba = np.isin(b.etiket2, [i+1 for i, q in enumerate(B0) if q.get('figur') == 'k_ada_kara']).astype(np.uint8)
    L = b.L4.copy(); L[m > 0] = 255; z = Cizer(8); z.kontur(P_('0,316 9,319 17,309 34,307 56,303 78,296 100,297 128,301'), 1.5); z.kontur(P_('126,342 180,341.4 240,341 322,341'), 1.1); L = np.minimum(L, 255-np.where(m > 0, z.D, 0).astype(np.uint8)); E = b.etiket2.copy(); ad = {q['ad']: i+1 for i, q in enumerate(B0)}; y = np.arange(GH*2)[:, None]/2.*np.ones((1, GB*2)); x = np.arange(GB*2)[None]/2.*np.ones((GH*2, 1)); dag = np.interp(np.arange(GB*2)/2., [0, 9, 17, 34, 56, 78, 100, 128, 200, 330], [316, 319, 309, 307, 303, 296, 297, 301, 252, 230])[None]
    hed = cv2.dilate(dm, ell(6)) > 0; E[hed & (y >= 341)] = ad['deniz_uzak']; E[hed & (y < 341) & (y >= dag)] = ad['dag']; E[hed & (y < dag)] = ad['gok']; bu = Boya(L, B0, cicek=False, yuz=False, etiket=E); x0, y0, x1, y1 = 0, 292, 334, 456; O = bu.pencere(x0, y0, x1, y1); a = np.clip(bula(cv2.resize(cv2.dilate(dm, ell(4))[y0*2:y1*2, x0*2:x1*2].astype(f32), (O.shape[1], O.shape[0]), interpolation=cv2.INTER_LINEAR), 3.)*2-.5, 0, 1)
    cv2.imwrite(f'{KLASOR}/k_ufuk_yama.png', np.dstack([(np.clip(O, 0, 1)*255+.5).astype(np.uint8), (a*255+.5).astype(np.uint8)]), [cv2.IMWRITE_PNG_COMPRESSION, 7]); json.dump(dict(olcek=4, x0=float(x0), y0=float(y0), mil=[167., 374.], kaynak='156v'), open(f'{KLASOR}/k_ufuk_yama.json', 'w')); print('k_ufuk_yama', O.shape[:2])
GEMI = {1: (('d1_cubuk', 'd1_yelken', 'd1_canak', 'd1_carmik', 'e1', 'g0'), (48, 486)), 2: (('d2_mizrak', 'd2_canak', 'd2_carmik', 'e2', 'g1'), (168, 482)), 3: (('d3', 'd4_canak', 'd4_carmik', 'd5', 'e3', 'g2'), (246, 485)), 4: (('d6_mizrak', 'd6_canak', 'd6_carmik', 'e4', 'g3'), (306, 482))}
for _i, (_a, _m) in GEMI.items(): IS_[f'k_gemi_{_i}'] = (lambda i=_i, a=_a, m=_m: kes(f'k_gemi_{i}', tam_boya('k_direk', a), lambda q: True, m, delik=30))
IS_['k_ufuk_yama'] = ufuk; IS_['k_kiyi_agac'] = lambda: kes('k_kiyi_agac', ana(), lambda q: q['ad'] in ('servi', 'palmiye', 'koca_agac'), (380, 520), delik=200)
IS_['k_agac'] = lambda: kes('k_agac', ana(), lambda q: q['ad'] == 'koca_agac', (412, 498))
IS_['k_truvali_9_govde'] = lambda: kes('k_truvali_9_govde', tam_boya('k_truvali_9'), lambda q: q['ad'] not in ('t9_kol', 't9_el'), (760, 590)); IS_['k_truvali_9_kol'] = lambda: kes('k_truvali_9_kol', ana(), lambda q: q['ad'] in ('t9_kol', 't9_el'), (763, 444), lambda q: q['ad'] in ('t9_giysi', 't9_baslik'), 5)
IS_['k_serit_tenedos'] = lambda: kes('k_serit_tenedos', ana(), F('serit_tenedos'), (95, 222)); IS_['k_serit_troia'] = lambda: kes('k_serit_troia', ana(), F('serit_troia'), (705, 38))
def tabaka(o, adlar, w=520, zemin=(120, 40, 200), n=3):
    T_ = []
    for a in adlar: i = cv2.imread(f'{KLASOR}/{a}.png', -1).astype(f32); f = w/max(i.shape[:2]); i = np.dstack([i[..., :3]*i[..., 3:]/255, i[..., 3]]); i = cv2.resize(i, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); q = np.zeros((w, w, 3), f32)+np.array(zemin, f32); s = q[:i.shape[0], :i.shape[1]]; s[:] = i[..., :3]+s*(1-i[..., 3:]/255); q = np.ascontiguousarray(q.astype(np.uint8)); cv2.putText(q, a, (4, w-8), 0, .5, (255, 255, 255), 1, cv2.LINE_AA); T_.append(q)
    while len(T_) % n: T_.append(np.zeros((w, w, 3), np.uint8))
    cv2.imwrite(o, np.vstack([np.hstack(T_[i:i+n]) for i in range(0, len(T_), n)]), [1, 90])
if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '-t': tabaka(a[1], a[2:], int(os.environ.get('EN', 520)), n=int(os.environ.get('SUT', 3)))
    else:
        for k in a or IS_: IS_[k]()

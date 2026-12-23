"""166r'nin kesikleri: python g166_parca.py AD [AD...] | hepsi   -> ../parca/AD.png + json
Her parça kendi bölgeleriyle, 8x (at ve gemi 4x) yeniden boyanır; başka figürün örttüğü yer çizilip tamamlanır; dış çizgi kapalı siyah banttır."""
import sys, json, os, time
from g166_levha import *
from g166_temiz import cimen
PK = os.path.join(KOK, 'parca'); os.makedirs(PK, exist_ok=True)
def bol(ad, sinif, cokgen, **k): return dict(ad=ad, sinif=sinif, cokgen=[list(p) for p in cokgen], oyna=k.pop('oyna', .8), **k)
def temizle_maske(m, k, r=.35, delik=3., parca_=.02):
    """tırtık, delik ve kopuk kırıntı alır; m: k ölçeğinde 0/1"""
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (max(3, int(.9*k)) | 1,)*2)); n, lab, st, _ = cv2.connectedComponentsWithStats(1-m, connectivity=4); kucuk = st[:, 4] < delik*k*k; kucuk[0] = False; m[kucuk[lab]] = 1; n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8); kucuk = st[:, 4] < max(st[1:, 4])*parca_; kucuk[0] = False; m[kucuk[lab]] = 0; return (G(m.astype(f32), r*k) > .5).astype(np.uint8)
def yap(ad, fig=None, k=8, mil=None, pen=None, ciz=None, ek=(), cik=(), bas=None, kenar=.65, L4=None, r=.6, parca_=.02, ince=None, ac=1.25, yazdir=True, duz_alt=None):
    """fig: figür adı (ya da adları) · ciz(t): 4x çizgiye el atar (silme/ekleme) · ek: ek bölgeler (öne biner) · bas: ek bölgeler (arkaya) · cik: çıkarılacak bölge adları · kenar: siyah bandın eni (birim) · ince(t): k ölçeğinde ek çizgi · duz_alt: bu y'den altı düz kesilir"""
    T0 = time.time(); fig = [fig] if isinstance(fig, str) else list(fig or []); B0 = [b for b in bolgeler() if b.get('figur') in fig and b['ad'] not in cik]; B = list(bas or [])+B0+list(ek); L0 = cizgi4() if L4 is None else L4; P = np.concatenate([np.array(b['cokgen'], f32) for b in B]); pen = pen or (int(P[:, 0].min())-10, int(P[:, 1].min())-10, int(P[:, 0].max())+11, int(P[:, 1].max())+11); x0, y0, x1, y1 = pen
    L = np.full(((y1-y0)*4, (x1-x0)*4), 255, np.uint8); a0, b0, a1, b1 = max(0, x0), max(0, y0), min(L0.shape[1]//4, x1), min(L0.shape[0]//4, y1); L[(b0-y0)*4:(b1-y0)*4, (a0-x0)*4:(a1-x0)*4] = L0[b0*4:b1*4, a0*4:a1*4]; t = Tuval(L, 4, (x0, y0), 3)
    if ciz: ciz(t)
    S = [dict(b, cokgen=[[p[0]-x0, p[1]-y0] for p in b['cokgen']]) for b in B]; E0 = kati_kirp(BY.etiketle('', S, L), S); L2 = cv2.resize(L, (L.shape[1]//2, L.shape[0]//2), interpolation=cv2.INTER_AREA); E = sahiplik(E0, B, cizgi_ayir(L2), 1.35); q = int(round(2*ac))      # taramanın dışarı taşan uçları (tırtık) alınır
    if q > 0: g1 = (E > 0).astype(np.uint8); acik = cv2.morphologyEx(np.pad(g1, q+2), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*q+1,)*2))[q+2:-q-2, q+2:-q-2]; E = np.where((acik > 0) | (E0 > 0), E, 0)
    Lk = cizgi_buyut(L, k); e = buyut_etiket(E, *Lk.shape)
    if ince: ince(Tuval(Lk, k, (x0, y0), 5))
    B2 = yuzle(Lk, e, B, k, (x0, y0)); m = temizle_maske((e > 0).astype(np.uint8), k, r, parca_=parca_); e2 = np.where(e > 0, e, -1).astype(np.int32); O = ressam(Lk, np.where(e2 < 0, 0, e2), [dict(b) for b in B2], k, (x0, y0), zemin='kara'); kr = np.isin(e, [i+1 for i, b in enumerate(B) if b['sinif'] == 'kara']); ic = O.copy(); tozla(O, k, (x0, y0)); O[kr] = ic[kr]
    R_ = max(1, int(kenar*k)); mb = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*R_+1,)*2)); mb = (G(mb.astype(f32), .3*k) > .5).astype(np.uint8)
    if duz_alt is not None: mb[int((duz_alt-y0)*k):] = 0
    ico = np.clip((G(m.astype(f32), .16*k)-.5)*3+.5, 0, 1)[..., None]; bos = (e <= 0)[..., None]; O = np.where(bos, SIYAH, O); O = O*ico+SIYAH*(1-ico); al = np.clip((G(mb.astype(f32), .14*k)-.5)*2.4+.5, 0, 1); ys, xs = np.where(al > .01); p = 6; c = (max(0, ys.min()-p), min(al.shape[0], ys.max()+p), max(0, xs.min()-p), min(al.shape[1], xs.max()+p))
    im = np.dstack([u8(O), (al*255+.5).astype(np.uint8)])[c[0]:c[1], c[2]:c[3]]; X0, Y0 = x0+c[2]/k, y0+c[0]/k
    if yazdir: cv2.imwrite(f'{PK}/{ad}.png', im, [cv2.IMWRITE_PNG_COMPRESSION, 9]); json.dump(dict(olcek=k, x0=float(X0), y0=float(Y0), mil=[float(v) for v in (mil or ((X0+im.shape[1]/k/2), Y0+im.shape[0]/k))], kaynak='166r'), open(f'{PK}/{ad}.json', 'w')); print(ad, im.shape, f'x {X0:.0f}..{X0+im.shape[1]/k:.0f} y {Y0:.0f}..{Y0+im.shape[0]/k:.0f}', f'{os.path.getsize(f"{PK}/{ad}.png")/1e6:.1f} MB', f'{time.time()-T0:.1f}s', flush=True)
    return im, X0, Y0
# ---------------------------------------------------------------- at
def at_ciz(t, kapali=False):
    t.sil([(503, 997), (586, 995), (586.5, 1012), (584, 1032), (583.5, 1055), (588, 1076), (580, 1110), (560, 1130), (506, 1130), (506, 1030)]); t.cizgi([(507, 1016.5), (530, 1020), (558, 1019), (586, 1011)], [2.2, 2.0, 1.9, 2.2], (1, 1)); t.cizgi([(586.3, 1008), (585, 1034), (584.8, 1055), (590, 1076), (594, 1101)], 1.9, (1, 1)); t.cizgi([(505.6, 1012), (505.4, 1040), (501, 1066), (499, 1090)], 1.9, (1, 1))
    for x in np.arange(512, 584, 5.2): t.cizgi([(x, 1015.5+t.r.normal(0, .5)), (x+1.4, 1010), (x+3.6, 1005.5+t.r.uniform(0, 3))], .8, (.9, .1))
    t.sil([(404, 1100), (427, 1100), (431, 1108), (436, 1119), (440, 1131), (441, 1142), (440, 1150), (404, 1150)]); t.sil([(427, 1104), (436, 1108), (440, 1122), (443, 1134), (439, 1136), (430, 1118)]); t.cizgi([(425.5, 1092), (428, 1104), (433, 1117), (438.5, 1130), (440.5, 1142), (441, 1156)], 1.9, (1, 1))
    for y in np.arange(1106, 1134, 4.6): x = 429+(y-1104)*.36; t.cizgi([(x, y), (x+5, y+1.2), (x+10, y+3.4)], .75, (.9, .1))
    t.cizgi([(505, 1233.5), (516, 1239.5), (524, 1249.5), (527, 1262), (521.5, 1274.5), (510, 1281)], 2.2, (.6, .6)); t.cizgi([(664, 900), (658.5, 918), (652.5, 936), (646.5, 954), (640.5, 970), (632.5, 985)], 2., (1, 1))
    if kapali:
        t.sil([(536, 884), (556, 868), (578, 852), (574.5, 880), (573, 918), (577, 930), (578, 950), (585, 965), (584, 985), (585, 998), (546, 1004), (507, 1000), (519, 991), (532, 973), (540, 951), (539, 915)]); t.cizgi([(533.5, 878), (538, 905), (540.5, 935), (537, 958), (526, 980), (511, 996), (504, 1006)], 2.0, (1, 1)); t.cizgi([(579, 852), (574.5, 880), (573, 915), (576, 940), (583, 966), (586, 1000)], 1.7, (.3, 1))
        t.tara([(541, 885), (572, 862), (571, 900), (574, 935), (581, 966), (583, 1000), (512, 1002), (532, 975), (543, 940)], 4, 5.4, .85, kavis=-3, bas=1, uz=.62); K = [(546, 903), (567, 890), (566, 915), (568, 944), (549, 953), (547, 930)]; t.sil(K); t.cizgi(K+[K[0]], 1.25, (1, 1), duz=True); t.cizgi([(548.5, 905.5), (565, 894), (564, 915), (566, 942), (551, 949.5), (549.5, 930), (548.5, 905.5)], .7, (1, 1), duz=True)
        for y in (912, 924, 936): t.cizgi([(551, y+3), (558, y), (563, y-1.5)], .7, (.3, .3))
        t.dolu([(556, 921), (566, 917.5), (566.5, 921), (556.4, 924.4)]); t.dolu([(560+1.9*np.cos(q), 921+1.9*np.sin(q)) for q in np.linspace(0, 6.3, 14)])
DELIK = [(536.5, 882), (556, 867), (578, 852), (574, 880), (572.5, 918), (576.5, 930), (577.5, 950), (584.5, 965), (583.5, 985), (585, 998), (546, 1003.5), (509, 1000.5), (520, 990.5), (533, 972), (541, 950), (540, 915)]
def at(ad, kapali=False, **k):
    B = {b['ad']: b for b in bolgeler()}; ek = [bol('kar', 'beyaz', [(504, 1000), (586, 998), (587, 1012), (558, 1019), (530, 1020), (505, 1016)]), bol('kar2', 'beyaz', [(424, 1098), (440, 1098), (444, 1140), (440, 1140), (432, 1118)])]; ek += [] if kapali else [bol('acik', 'kara', DELIK, kati=True), dict(B['at_kapak'], figur=None)]
    return yap(ad, 'at', cik=('at_acik', 'at_kapak'), ek=[] if kapali else ek[2:], bas=ek[:2], ciz=lambda t: at_ciz(t, kapali), k=k.pop('k', 6), mil=(520, 1275), kenar=.7, **k)
# ---------------------------------------------------------------- parçalar
def k2_ciz(t): t.sil([(180.5, 1050), (193, 1050), (196, 1078), (190, 1100), (181, 1098)]); t.cizgi([(179, 1048), (187, 1053), (192, 1064), (192, 1080), (187, 1093), (179, 1099)], 1.7, (1, 1)); [t.cizgi([(181, y), (186, y+2), (191, y+1)], .8, (.4, .2)) for y in (1060, 1068, 1076, 1084)]
def genc_ciz(t): t.dolu([(676, 1056), (683, 1054), (684, 1066), (678, 1068)]); t.sil([(691, 966), (740, 966), (740, 1000), (693.5, 1000), (692, 988), (690.5, 984)]); t.cizgi([(679, 970), (686, 973), (692, 977), (695, 983), (694, 990), (692, 997)], 1.5, (1, 1))
def mes_ciz(t): t.sil([(676, 962), (684, 966), (684, 996), (676, 996)]); t.cizgi([(686, 973.5), (683, 979), (685, 986), (690, 989.5)], 1.4, (1, 1)); t.sil([(696, 870), (735, 870), (735, 926), (721, 928), (712, 928), (704, 905)]); t.cizgi([(712.6, 930), (711.6, 925.5), (716.5, 923.5), (721.6, 925.5), (720.6, 930)], 1.3, (1, 1)); t.cizgi([(712.5, 929.5), (716.5, 931), (720.5, 929.5)], .8, (.5, .5))
def inen_ciz(t):
    t.sil([(505, 960), (545, 960), (545, 1004), (530, 1008), (518, 1008), (505, 1004)]); t.sil([(522.5, 1000), (530, 1000), (530, 1013), (522.5, 1013)]); t.cizgi([(523.4, 973), (523, 1013)], 1.0, (1, 1), duz=True); t.cizgi([(528.8, 973), (528.4, 1012)], 1.1, (1, 1), duz=True); t.cizgi([(523, 973), (529, 973)], 1., (1, 1), duz=True)
    for y in np.arange(976, 1010, 3.4): t.cizgi([(523.6, y+2.4), (526, y+1.1), (528.6, y-.6)], .75, (.8, .8))
    t.sil([(566, 1062), (571.5, 1048), (581, 1050), (578, 1072), (568, 1072)]); t.cizgi([(571.5, 1044), (571.8, 1051), (568.5, 1059), (563.5, 1066)], 1.1, (1, 1)); t.cizgi([(578.5, 1046), (577.8, 1055), (574, 1064), (568.5, 1070.5)], 1.7, (1, 1))
A = dict(g_at_acik=lambda: at('g_at_acik'), g_at_kapali=lambda: at('g_at_kapali', True),
    g_genc=lambda: yap('g_genc', 'g_genc', mil=(672, 1130), ciz=genc_ciz, ek=[bol('omuz', 'bordo', [(682, 973), (688, 975), (694, 981), (694, 990), (690, 998), (684, 990)], yon=160)]),
    g_mesale=lambda: yap('g_mesale', 'g_mesale', mil=(690, 981), cik=('mes_alev',), ciz=mes_ciz, ek=[bol('mes_uc', 'kahve', [(712, 925.5), (716.5, 924), (721, 925.5), (720, 932), (713, 932)])]),
    g_kral_1=lambda: yap('g_kral_1', 'g_kral_1', mil=(80, 1255)), g_kral_2=lambda: yap('g_kral_2', 'g_kral_2', mil=(152, 1246), ciz=k2_ciz, bas=[bol('k2_kolek', 'bordo', [(176, 1050), (187, 1053.5), (191.5, 1064), (191.5, 1080), (186.5, 1093), (177, 1098)])]),
    g_kral_3=lambda: yap('g_kral_3', 'g_kral_3', mil=(214, 1252)), g_kral_4=lambda: yap('g_kral_4', 'g_kral_4', mil=(282, 1246)), g_kral_5=lambda: yap('g_kral_5', 'g_kral_5', mil=(354, 1240)), g_inen=lambda: yap('g_inen', 'g_inen', mil=(545, 1292), ciz=inen_ciz, ek=[bol('ip2', 'altin', [(523.5, 974), (528.5, 974), (528.2, 1012), (523.2, 1012)], kati=True), bol('in_kayis', 'altin', [(572, 1046), (577.5, 1050), (575, 1060), (568.5, 1069.5), (564, 1066), (569.5, 1057)])]),
    g_asker_1=lambda: yap('g_asker_1', 'g_asker_1', mil=(820, 1419), duz_alt=1418.6), g_asker_2=lambda: yap('g_asker_2', 'g_asker_2', mil=(350, 800)), g_asker_3=lambda: yap('g_asker_3', 'g_asker_3', mil=(692, 838)), g_asker_4=lambda: yap('g_asker_4', 'g_asker_4', mil=(1145, 1419), duz_alt=1418.6), g_asker_5=lambda: yap('g_asker_5', 'g_asker_5', mil=(540, 772), cik=('pe_degnek',)),
    g_askerler=lambda: yap('g_askerler', ('kalabalik', 'g_asker_4', 'g_asker_1', 'g_kalkan'), k=6, mil=(1010, 1419), duz_alt=1418.6), g_kadin=lambda: yap('g_kadin', 'kadin', mil=(888, 1185)))
for i in range(1, 9): A[f'g_alev_{i}'] = (lambda n: lambda: yap(n, n, kenar=.25, parca_=.006))(f'g_alev_{i}')
A['g_alev_9'] = lambda: yap('g_alev_9', 'g_mesale', cik=('mes_kol', 'mes_el', 'mes_sap'), kenar=.25, mil=(717, 927))
if __name__ == '__main__':
    for n in (list(A) if sys.argv[1] == 'hepsi' else sys.argv[1:]): A[n]()

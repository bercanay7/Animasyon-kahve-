"""Pilotun müziği, sesleri ve altyazısı: python pilot_ses.py KLASOR → pilot.wav, pilot.ass"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film'))
from calgi import *; import pilot, s_a, s_c, s_d; from saat import Z, kel, SOZ, SON
K = sys.argv[1]; T = SON['t']; kur(T); z = lambda i: Z[i][0]; s = lambda i: Z[i][1]
# A: gece karo karo iner, tüy süzülür
dem(('D2', 'A2'), .2, 11.5, .13, .3, .25); tikirti(.45, 1.7, 46, .10); a = z('A01')-.7; y = kel('A02', 'ortasına')+.1
for n, d, u, k in (('A4', .2, 1.7, 'G4'), ('B4-40', 1.9, .8, None), ('A4', 2.6, 1.5, None), ('G4', 4.0, .7, 'A4'), ('F4', 4.6, .7, None), ('E4-40', 5.2, 1.5, 'F4')): ney(n, a+d, u, .10, .1, k)
for i in range(4): supur(a+.5+i*1.35, 1.2, .10, 900, 5200, 1 if i % 2 else -1)
cin('A5', y+.05, .10, 4.5); cin('D6', y+.12, .06, 4.); [tel_(n, y+.1+i*.07, .22, -.3+.15*i) for i, n in enumerate(('D3', 'A3', 'D4', 'E4-40', 'A4'))]; tikirti(y+.1, 1.6, 34, .09, us=.6); g_ = kel('A02', 'Kuşu')-.2; supur(g_, 1.8, .55, 110, 700); kanat(g_+.35, .55, -.3, .5, 90, 520); kanat(g_+1.15, .5, .4, .5, 90, 520); ney('D4', y+1.4, 2.2, .07, .1, 'E4-40')
# A03: kopyalar çoğalır; her katta bir ses daha
t0 = z('A03'); t1 = kel('A03', 'Bütün')+1.4; dt = .1625; M1 = ['D4', 'E4-40', 'F4', 'A4', 'G4', 'F4', 'E4-40', 'D4']; M2 = ['A4', 'B4-40', 'C5', 'D5', 'C5', 'B4-40', 'A4', 'G4']; n = int((t1-t0+1.0)/(8*dt))
for r in range(n):
    kanun(M1 if r % 2 == 0 else ['D4', 'E4-40', 'F4', 'G4', 'A4', 'G4', 'F4', 'E4-40'], t0+r*8*dt, dt, .13+.012*r); r > 1 and kanun([M2[i] if i % 2 == 0 or r > 3 else None for i in range(8)], t0+r*8*dt, dt, .05+.012*r, .4); kudum(t0+r*8*dt, dt, 'D...t...' if r < 3 else 'D.k.t.kt', .14+.018*r); tel_(('D2', 'D2', 'G2', 'A2')[r % 4], t0+r*8*dt, .26, 0)
[cizik(t0+.1+i*.22+rg.random()*.1, rg.uniform(.06, .16), .10, rg.uniform(-.6, .6)) for i in range(int((t1-t0)/.22))]; tikirti(t0+.2, t1-t0, 90, .075, us=.62)
# A04: tüyler kanat olur, uçar
t = z('A04'); kanatlar(t+.2, 2.0, 12, .10, 6.5); kanatlar(t+1.2, 2.6, 26, .15, 7.5); supur(t+1.3, 2.6, .5, 200, 3000); civilti(t+1.0, 3.4, 60, .09); dem(('D2', 'A2', 'D3'), t-.2, 5.2, .15, .3, .4); [tel_(n, t+.1+i*.11, .20, -.4+.08*i) for i, n in enumerate(('D3', 'A3', 'D4', 'F4', 'A4', 'D5', 'F5', 'A5'))]; ney('D5', t+1.5, 2.1, .10, 0, 'A4')
# C: dallar, toplantı. Aksak: 7 zamanlı
c1, c2, c3, c4, c5 = (z(i) for i in ('C01', 'C02', 'C03', 'C04', 'C05')); dt = .19; O7 = 'D..t.k.'; t = c1-1.4
E1 = [['D4', None, 'F4', 'G4', None, 'A4', None], ['G4', None, 'F4', 'E4-40', None, 'D4', None], ['A4', None, 'C5', 'B4-40', None, 'A4', None], ['G4', 'F4', None, 'E4-40', None, 'D4', None]]
r = 0
while t < s('C01')+.4: kanun(E1[r % 4], t, dt, .17); kudum(t, dt, O7 if r > 0 else 'D......', .17); tel_(('D3', 'C3', 'A2', 'D3')[r % 4], t, .22); t += 7*dt; r += 1
civilti(c1-1.6, 8.6, 74, .085); [kanat(s_c.gelis(i)+.6+j*.12, .13, rg.uniform(-.7, .7)) for i in range(19) for j in range(4)]; ku = kel('C01', 'Her ülkenin'); [(tik(ku+.28*i, .22, -.4+.2*i, 1700+220*i, .5), tel_(n, ku+.28*i, .2, -.4+.2*i)) for i, n in enumerate(('D4', 'F4', 'A4', 'C5'))]; tik(kel('C01', 'kuşların'), .26, .5, 1300, .6); tel_('E4-40', kel('C01', 'kuşların')+.02, .26, .4)
huthut(c2-1.05, 3, .34); kanat(c2-1.1, .24); kanat(c2-.9, .24); zz = kel('C02', 'İbiği'); [cin(n, zz+i*.05, .035, 1.8, -.2+.1*i) for i, n in enumerate(('D5', 'F5', 'A5', 'D6'))]
dem(('D3', 'A3'), c2-.2, 11.8, .07, .2, .3); k_ = kel('C02', 'Kaf'); [tel_(n, c2+.3+d, .18, p) for n, d, p in (('D3', 0, -.2), ('A3', .6, .2), ('F3', 1.6, -.2), ('A3', 2.4, .1), ('D4', 3.2, 0), ('C4', 4.0, .2), ('A3', 4.8, -.2), ('G3', 5.6, 0), ('A3', 6.4, .1))]; dem(('D1', 'D2', 'A2'), k_-.7, 6.8, .22, .25, .5); supur(k_-.6, 1.6, .5, 90, 900); ney('D4', k_+.2, 2.6, .10, .2, 'A3'); y_ = kel('C02', 'O bize'); supur(y_-.45, 1.7, .5, 600, 6500, -1); ney('A4', y_+.7, 2.4, .09, 0, 'G4')
tikirti(c3-.1, 1.8, 40, .11, 900, 2200); ruzgar(c3+.1, 4.4, .42, 140, 600); ney('E4-40', c3+.8, 2.2, .06, -.2, 'F4')
kanatlar(c4+.0, kel('C04', 'Yıllar')-c4-.4, 22, .13, 7); civilti(c4, 3.6, 70, .11); t = c4; dt = .145; r = 0
while t < kel('C04', 'Sonra')-.1: kanun([E1[(r) % 4][i] for i in range(7)], t, dt, .20); kudum(t, dt, 'D.kt.kt', .22); tel_(('D3', 'G2', 'A2', 'D3')[r % 4], t, .24); t += 7*dt; r += 1
ys = kel('C04', 'Sonra')-.2; ye = kel('C04', 'Yıllar')+1.0; N_ = 26
for i in range(N_): u = (i/N_)**.78; tel_(('D4', 'E4-40', 'F4', 'E4-40', 'D4', 'C4', 'D4', 'A3', 'C4', 'B3-40', 'A3', 'G3', 'A3')[i % 13], ys+(ye-ys)*u, .20-.003*i, .5*np.sin(i*.8), 1.6, .5)
civilti(ys, 2.4, 10, .05); dem(('G2', 'D3'), ye-.6, 1.8, .08, .3, .5); [tel_(n, c5+d, .24, p, 1.3, .6) for n, d, p in (('A3', .1, -.3), ('G#3', .5, .3), ('A3', .9, -.1), ('D3', 1.55, .2))]; [civ(c5+1.2+i*.23, 2600-300*i, 1900-250*i, .12, .08, (-.6, .6, 0)[i]) for i in range(3)]
# D01 bülbül
a, b = Z['D01']; dem(('A2', 'E3'), a-.4, 7.6, .08, .2, .3); bulbul(kel('D01', '"Ben')+.1, 3.4, .10); bulbul(kel('D01', '"O gül')+.4, 2.2, .055, .3)
[ney(n, a+d, u, .085, -.1, k) for n, d, u, k in (('A4', .3, 1.2, 'G4'), ('C5', 1.4, .8, None), ('B4-40', 2.1, 1.3, 'C5'))]; [tel_(n, a+.2+i*.42, .15, -.3) for i, n in enumerate(('A2', 'E3', 'A3', 'C4', 'E4', 'C4', 'A3', 'E3', 'G2', 'D3', 'G3', 'B3-40'))]
kanat(s_d.hut_kalk()+.1, .22, -.4); kanat(s_d.hut_kalk()+.32, .22, -.3); df = kel('D01', 'haftaya')-.1; dd = (b-.35-df)/20; IN = ['E5', 'D5', 'C5', 'B4-40', 'A4', 'G4', 'F4', 'E4-40', 'D4', 'C4', 'B3-40', 'A3', 'G3', 'F3', 'E3', 'D3', 'C3', 'A2', 'G2']; [tel_(n, df+dd*i, .17, .3*np.sin(i), 1.6, .5) for i, n in enumerate(IN)]; supur(b-.1, 1.5, .22, 400, 3000, -1)
# D02 ördek
tl, tp = s_d.tl(), s_d.tp(); damla(tl, .55, 0, 460, .3); damla(tl+.22, .7, .1, 300, .36); akinti(tl+.1, tp-tl+1, .16, 300, 1600); a, b = Z['D02']; dt = .21; PZ = ['D3', None, 'A3', None, 'D3', 'F3', None, 'A3', 'G3', None, 'B3-40', None, 'G3', 'F3', None, 'E3-40']; [tel_(n, a+i*dt, .22, -.1, 1.1, .62) for i, n in enumerate(PZ*2) if n and a+i*dt < b-.2]; kudum(a, dt, 'D.t.D.tk'*3, .13); vak(a+.35, .16); vak(a+.62, .13); vak(kel('D02', 'ama')-.1, .13); vak(b+.02, .2); vak(b+.2, .16)
for i in range(4): kanat(tp-.6+i*.13, .22, .2)
damla(tp, 1., 0, 240, .5); ef(bant(rg.normal(0, 1, int(.9*SR)), 300, 5000)*np.exp(-np.linspace(0, 6, int(.9*SR))), tp, .30, 0, .3); yagmur(tp+.35, 1.0, 12, .3, 500, 1300)
# halkalar doğrulur
dem(('D2', 'A2', 'D3', 'F3'), tp+.3, 6.0, .17, .3, .3); supur(tp+.4, 1.6, .4, 90, 900); [(def_(tp+.95+i*.17, .15+.02*i, 0, -.4+.2*i), tik(tp+1.0+i*.17, .2, -.4+.2*i, 700+60*i)) for i in range(5)]; [ney(n, tp+.8+i*.55, 1.3, .06, .2) for i, n in enumerate(('D4', 'E4-40', 'F4'))]
# D03 baykuş ve mevsimler
a, b = Z['D03']; baykus(a-.55, .25); baykus(kel('D03', 'Bekliyorum')+.5, .2, .1); h0 = kel('D03', '"Hazine')-.1; h1 = b-.2; W = (h1-h0)/8; AK_ = [('D3', 'A3', 'D4', 'F4'), ('G2', 'D3', 'G3', 'B3-40'), ('A2', 'E3', 'G3', 'C4'), ('D2', 'A2', 'D3', 'A3')]
for i in range(8):
    t = h0+W*i; akor(AK_[i % 4], t+.1, .17, .05); i and tikirti(t+.15, .7, 16, .085); e = i % 4
    if e == 0: [civ(t+.3+j*.17, 3300, 3900, .08, .06, .4) for j in range(3)]
    elif e == 1: titret('E6', t+.25, .8, .016, .4, 26)
    elif e == 2: ruzgar(t, 1.1, .28, 500, 2600)
    else: cin('A6', t+.3, .028, 2., .3); cin('E6', t+.55, .024, 2., -.3)
hu = kel('D03', '"Diyelim'); huthut(hu-.75, 2, .2, .4); kanat(hu-1.0, .2, .5); kanat(hu-.8, .2, .4); ney('A3', b-1.4, 2.6, .08, 0, 'Bb3'); [cizik(hu+.3+i*.16, .1, .06, rg.uniform(-.6, .6)) for i in range(18)]
# D04 saray: ağır, tok
t4 = s_d.T4(); a, b = Z['D04']; tikirti(t4-1.0, .9, 24, .10); supur(t4-.2, 1.8, .35, 250, 2600); dt = .23; t = t4+.1; r = 0; E4 = [['D4', None, 'E4-40', 'F4', None, 'G4', 'A4', None], ['A4', 'B4-40', 'A4', 'G4', None, 'F4', 'E4-40', None], ['F4', None, 'G4', 'A4', 'G4', 'F4', 'E4-40', 'D4'], ['E4-40', None, 'D4', 'C4', None, 'D4', None, None]]
while t < b+.2: kanun(E4[r % 4], t, dt, .16, -.1, .55); kudum(t, dt, 'D.tkD.t.', .25); [tel_(n, t, .2, q) for n, q in ((('D2', 'G2', 'A2', 'D2')[r % 4], -.1), (('D3', 'D3', 'E3-40', 'D3')[r % 4], .1))]; t += 8*dt; r += 1
dem(('D2', 'A2', 'D3'), t4, b-t4+.6, .11, .15, .2); [ney(n, a+d, u, .07, .25, k) for n, d, u, k in (('D5', .2, 1.7, 'C5'), ('C5', 1.9, .8, None), ('A4', 2.7, 2.2, 'B4-40'))]; zil(t4+1.6, .045, .3); zil(kel('D04', 'Gözünde')+.1, .035, .3); zil(kel('D04', 'eliyle')+.3, .045, .3); ye = kel('D04', 'eliyle')+.1; [tik(ye+.02+i*.1, .12, .2, 900, .2) for i in range(4)]
# D05 deniz
t5 = s_d.T5(); a, b = Z['D05']; [dalga(t5-1.2+i*2.7, 4.6, .55+.06*(i % 2)) for i in range(5)]; supur(t5-.9, 2.2, .4, 200, 2600); yagmur(t5+.3, .9, 14, .22, 600, 1500); dem(('D2', 'A2'), t5+.2, b-t5+1.6, .09, .2, .3)
[ney(n, a+d, u, .10, -.2, k) for n, d, u, k in (('D4', -.9, 1.6, 'C4'), ('F4', .8, .9, None), ('E4-40', 1.6, 1.4, 'F4'), ('D4', 3.0, 2.0, 'E4-40'), ('C4', 5.2, .8, None), ('A3', 6.0, 2.3, 'B3-40'))]; damla(kel('D05', 'damla')+.15, .75, -.3, 620, .34, .9); tel_('A4', kel('D05', 'damla')+.17, .16, -.3)
# ad: karolar döner, tüy iner
t0 = b+1.7; tikirti(t0-.05, 1.6, 90, .15, us=.8); supur(t0, 1.7, .35, 300, 4200); t = t0+1.0; dem(('D2', 'A2', 'D3', 'A3'), t, T-t, .17, .15, .5); [tel_(n, t+.1+i*.13, .22, -.4+.13*i) for i, n in enumerate(('D3', 'A3', 'D4', 'E4-40', 'F4', 'A4', 'D5'))]; [ney(n, t+d, u, .095, .1, k) for n, d, u, k in (('A4', .3, 1.3, 'G4'), ('F4', 1.5, .6, None), ('E4-40', 2.0, .6, None), ('D4', 2.5, 2.2, 'E4-40'))]; cin('D6', t+.15, .07, 4.5); cin('A5', t+.3, .06, 4.5, .3)
bitir(K+'/pilot.wav')
PR = dict(A01=['Bir gece yarısı,|gökten bir tüy düştü.'], A02=["Çin'in ortasına.", 'Tek bir tüy.', 'Kuşu gören olmadı.'], A03=['Ama tüyü gören,|resmini çizdi.', 'Elden ele, ülkeden ülkeye.', 'Bütün dünya o tüyü konuştu.'], A04=['Yüz binlerce kuş, o tüyün|sahibini aramaya çıktı.'],
 C01=['Bir gün dünyanın bütün kuşları|bir araya geldi.', 'Her ülkenin bir kralı vardı,', 'kuşların yoktu.'], C02=['Öne hüthüt çıktı.', 'İbiği taç gibi.', '"Bizim de kralımız var," dedi.', '"O tüy onun.', "Adı Simurg,|Kaf Dağı'nın ardında yaşar.", 'O bize yakın,|biz ona uzağız."'], C03=['Kaf Dağı, masallarda|dünyanın bittiği yer.'], C04=['Kuşlar kanat çırptı.', 'Hemen gidelim, dediler.', 'Sonra yolu öğrendiler.', 'Yıllar sürecekti.'], C05=['Ve herkesin bir işi çıktı.'],
 D01=['Bülbül, "Ben bir güle|âşığım," dedi.', '"O bana yeter."', '"O gül bir haftaya solar,"|dedi hüthüt.'], D02=['Ördek sudan çıkıp geldi,|ama aklı suda kaldı.', '"Ben karada yapamam," dedi.'], D03=['Baykuş bir harabede|oturuyordu.', '"Hazine harabede olur," dedi.', '"Bekliyorum."', '"Diyelim buldun," dedi hüthüt.', '"Ömrün de orada geçti."'], D04=['Şahin bir padişahın|kolundaydı.', 'Gözünde deri bir başlık.', '"Benim kralım var zaten," dedi.', '"Beni eliyle besliyor."'], D05=['Balıkçıl deniz kıyısında|susuzluktan ölüyordu.', 'Ama içmiyordu.', '"Bir damla içsem," dedi,|"deniz eksilir."'])
O = []
for i, P_ in PR.items():
    assert ' '.join(P_).replace('|', ' ') == SOZ[i], (i, SOZ[i]); B_ = [kel(i, p.replace('|', ' ')) for p in P_]+[Z[i][1]+.45]; O += [(B_[j], B_[j+1]-.05, p) for j, p in enumerate(P_)]
z_ = lambda t: f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
open(K+'/pilot.ass', 'w', encoding='utf-8').write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: A,EB Garamond Medium,98,&H00F6FBFF,&H00FFFFFF,&H003A1A0C,&H60000000,0,0,0,0,100,100,0.6,0,1,5.2,0,2,120,120,40,1
Style: G,EB Garamond Medium,98,&H30461E0E,&H30461E0E,&H30461E0E,&HFF000000,0,0,0,0,100,100,0.6,0,1,24,0,2,120,120,40,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""+''.join(f"Dialogue: {j},{z_(a)},{z_(b)},{s_},,0,0,0,,{{\\fad(150,120){e}}}{m.replace('|', chr(92)+'N')}\n" for a, b, m in O for j, s_, e in ((0, 'G', chr(92)+'blur13'), (1, 'A', ''))))
print('tamam', round(T, 2), len(O), 'altyazı')

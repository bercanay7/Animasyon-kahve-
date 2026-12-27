"""Pilotun müziği, su sesleri ve altyazısı: python pilot_ses.py KLASOR → pilot.wav, pilot.ass"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film'))
from calgi import *; import pilot; from film import Z, kel, FILM, SOZ; from s_a import a_zaman
K = sys.argv[1]; T = pilot.SON['t']; kur(T); q = a_zaman(); G = {s.ad: s.t0 for s in FILM}
# açılış: iki damla, iki ses
dem(('D2', 'A2'), 0, 6.5, .10, .3, .3); damla(q['d1'], .75, -.5, 520, .34); tel_ = lambda n, t, g=.3, p=0: koy(tel(n, 3.6, .42), t, g, p, .55); tel_('D3', q['d1'], .42, -.4); tel_('A3', q['d1']+.35, .22, -.3); damla(q['d2'], .75, .5, 690, .32); tel_('F3', q['d2'], .40, .4); tel_('C4', q['d2']+.35, .22, .3)
# birinci şehir: sade, ağır, beşliler
t0, t1 = Z['A02'][0], Z['A02'][1]; dt = .43; E1 = [('D3', 0), ('A3', 1), ('D4', 2), ('E4', 3), ('F4', 4), ('E4', 5), ('D4', 6), ('A3', 7), ('C3', 8), ('G3', 9), ('C4', 10), ('D4', 11), ('E4', 12), ('D4', 13), ('C4', 14), ('G3', 15), ('D3', 16), ('A3', 17), ('D4', 18), ('F4', 19), ('G4', 20), ('F4', 21), ('E4', 22), ('C4', 23), ('G2', 24), ('D3', 25), ('G3', 26), ('A3', 27), ('B3', 28), ('A3', 29), ('G3', 30), ('D3', 31), ('D3', 32), ('A3', 33), ('D4', 34), ('A3', 35)]
lir(E1, t0+.1, dt, .27, -.15); [def_(t0+.1+b*dt, .13 if b % 8 else .2) for b in range(0, 34, 4)]; akinti(kel('A02', 'suyu bol')-.2, 11, .16); [damla(t0+.3+i*.16, .10, -.4+.1*i, 700+60*i, .14) for i in range(7)]; [damla(kel('A02', 'Askerleri')+.1+i*.14, .12, -.3+.07*i, 480+40*i, .13) for i in range(9)]
a_ = kel('A02', 'Altını'); supur(a_+1.0, 1.7, .16, 700, 4200); tel_('A4', a_+.2, .2, -.2)
# ikinci şehir: parlak, katman katman
t0, t1 = Z['A03'][0], Z['A03'][1]; dt = .232; AK = [('F2', 'C3', 'F3', 'A3', 'C4', 'E4'), ('G2', 'D3', 'G3', 'B3', 'D4', 'F4'), ('A2', 'E3', 'A3', 'C4', 'E4', 'G4'), ('F2', 'C3', 'F3', 'A3', 'C4', 'G4'), ('Bb2', 'F3', 'Bb3', 'D4', 'F4', 'A4'), ('C3', 'G3', 'C4', 'E4', 'G4', 'B4')]
b = 0; t = t0+.1; yon = (0, 2, 3, 4, 5, 4, 3, 2)
while t < t1-.2:
    v = AK[(b//8) % 6]; koy(tel(v[yon[b % 8]], 2.0, .55), t+rg.normal(0, .003), (.26 if b % 8 == 0 else .16)*(.8+.4*min(1, (t-t0)/12)), .3*np.sin(b*.9), .5)
    if b % 4 == 0: def_(t, .14 if b % 8 else .24)
    if b % 4 == 2 and t > t0+5: def_(t, .09, 1, .3)
    b += 1; t += dt
dem(('F3', 'C4', 'A4'), t0+8, 10.5, .07, .4, .25); dalga(t0-.2, 3.4, .5); damla(t0+.15, .6, .3, 430, .36); [damla(t0+.6+i*.5, .2, .3, 560+90*i, .2) for i in range(4)]
for w_, n in (('biri tunç', 'D5'), ('biri kalay', 'F5'), ('En içteki', 'A5')): cin(n, kel('A03', w_)+.35, .07, 3.4, .2)
for i, n in enumerate(('C5', 'E5', 'G5', 'C6', 'E6')): cin(n, kel('A03', 'tepesi altın')+.1+i*.09, .055, 3.6, .1*i)
akinti(kel('A03', 'Yerden'), 3.4, .22, 500, 2600); [def_(kel('A03', 'filler')+.1+i*.52, .26, 0, .3) for i in range(5)]
# soru: su durur
t = Z['A04'][0]; akor(('D3', 'A3', 'D4', 'E4', 'A4'), t+.1, .24, .09); dem(('D2', 'A2', 'E3'), t-.4, 9.2, .10, .25, .4); [tel_(n, t+d, .19, p) for n, d, p in (('F4', 1.6, -.3), ('E4', 2.5, .3), ('A3', 3.6, -.2), ('D4', 4.4, .2), ('E4', 5.6, 0), ('D4', 6.6, 0), ('A3', 7.6, 0))]; dalga(t+.5, 5, .16, .4)
# Solon'un kapısı: tapınağın içinden
g_ = G['kapi']; damla(g_-1.2, .7, .4, 400, .4); supur(g_-1.1, 2.2, .3, 200, 2200); t0 = Z['B02'][0]; dt = .30; E2 = [('A3', 0), ('C4', 1), ('D4', 2), ('E4', 3), ('G4', 4), ('E4', 5), ('D4', 6), ('C4', 7), ('A3', 8), ('G3', 9), ('A3', 10), ('C4', 11), ('D4', 12), ('C4', 13), ('A3', 14), ('E3', 15)]
for r in range(2): lir([(n, b_+16*r) for n, b_ in E2], t0+.1, dt, .20, .1); [tel_(n, t0+.1+(b_+16*r)*dt, .24, -.2) for n, b_ in (('A2', 0), ('G2', 8))]
t = g_+.6
while t < kel('B02', 'Her gün'): cizik(t, rg.uniform(.08, .2), .13); t += rg.uniform(.13, .30)
a_ = kel('B02', 'Her gün'); [(vur_ := def_(a_+.2+i*.42, .16+.025*i, i % 2, -.5+.1*i)) for i in range(9)]; [ef(bant(rg.normal(0, 1, int(.3*SR)), 220+40*i, 1200+130*i)*zarf(int(.3*SR), .3, .5)/2, a_+.3+i*.42, .16, -.7, .2) for i in range(8)]
# tarak → deniz
g_ = G['gemi']; supur(g_-1.15, 2.3, .55, 260, 5200); dalga(g_-.4, 4.2, .55); dalga(g_+1.9, 4.2, .5); ruzgar(g_, 4.6, .3); dt = .2; [koy(tel(n, 2.4, .5), g_+.2+i*dt, .19, .3*np.sin(i), .5) for i, n in enumerate(('D3', 'A3', 'D4', 'F4', 'A4', 'F4', 'D4', 'A3', 'C3', 'G3', 'C4', 'E4', 'G4', 'E4', 'C4', 'G3'))]; ney('A4', g_+.6, 1.7, .085, .1, 'G4'); ney('D5', g_+2.2, 1.5, .08)
# Nil
g_ = G['nil']; damla(g_-.9, .8, 0, 360, .42); yagmur(g_-.8, 1.6, 9, .4, 380, 900); akinti(g_, 3.6, .24); ney('A4', g_+.4, 1.0, .085, .1, 'Bb4'); ney('G4', g_+1.3, .8, .08); ney('F4', g_+2.0, .7, .08); ney('E4', g_+2.6, 1.3, .085, .1, 'F4'); [def_(g_+.4+i*.36, .15 if i % 4 else .24, i % 2) for i in range(8)]
# Sais
g_ = G['sais']; supur(g_-1.2, 2.4, .55, 160, 2600); dem(('E2', 'B2', 'E3'), g_-.2, 15.6, .14, .15, .2); t = g_+1.2
for n, d, s, k in (('E4', 0, 1.9, None), ('F4', 1.8, .7, None), ('G#4', 2.4, 1.6, 'F4'), ('A4', 4.0, 1.2, None), ('G#4', 5.1, .6, None), ('F4', 5.6, .7, None), ('E4', 6.2, 2.4, 'F4')): ney(n, t+d, s, .07, .15, k)
[tel_(n, t+d, .2, p) for n, d, p in (('E3', 0, -.3), ('B3', .9, .2), ('E4', 1.8, -.2), ('E3', 3.6, .3), ('G#3', 4.5, -.3), ('B3', 5.4, .2), ('E3', 7.2, 0), ('F3', 9.0, .2), ('E3', 10.8, 0))]; [def_(t+i*.9, .12 if i % 2 else .2) for i in range(13)]
a_ = kel('B03', 'Büyük tufanı'); dalga(a_-.3, 3.2, .4); akinti(a_-.2, 4, .2, 260, 1300); yagmur(a_-.6, 1.2, 6, .3, 600, 1200)
# rahip konuşur
a_ = Z['B05'][0]; dem(('A1', 'E2', 'A2'), a_-1, 9.4, .15, .2, .25); [(def_(a_+d, .3), tel_('A2', a_+d, .34)) for d in (0, .75)]; b_ = kel('B05', 'çocuksunuz')-.25; supur(b_, 1.3, .5, 500, 6000); [cin(n, b_+.75+i*.08, .06, 3.2, -.3+.12*i) for i, n in enumerate(('A5', 'C6', 'E6', 'A6'))]
lir([('A4', 0), ('C5', 1), ('E5', 2), ('D5', 3), ('C5', 4), ('A4', 5), ('G4', 6), ('A4', 8)], b_+1.3, .27, .17, -.2); ney('A4', b_+3.6, 2.4, .075, .1, 'G4'); supur(Z['B05'][1]+.9, 1.2, .32, 400, 3000, -1); damla(G['su']-1, .85, .3, 420, .42); akor(('D3', 'A3', 'D4', 'A4'), G['su']-.6, .22, .12); dalga(G['su']-.6, 2.6, .3)
bitir(K+'/pilot.wav')
# altyazı: senaryonun kendisi, kısa parçalar
PR = dict(A01=['İki şehir çizeceğim.', 'Birini seçeceksin.'], A02=['Birincisi sade bir şehir.', 'Toprağı bereketli, suyu bol.', 'Askerleri tepede, dededen kalma|sade evlerde, bir arada oturuyor.', 'Altını, gümüşü|hiçbir işte kullanmıyorlar.', 'Kendilerine ait|bir şeyleri bile yok.'], A03=['İkincisi halka halka.', 'Bir halka deniz, bir halka kara.', 'Surlarından biri tunç kaplı,|biri kalay.', 'En içteki ateş gibi parlıyor.', 'Tapınağı gümüş, tepesi altın.', 'Yerden sıcak su da çıkıyor,|soğuk su da.', 'Adada filler dolaşıyor.'], A04=['Hangisinde yaşamak isterdin?'], A05=['Aklında tut.', 'Sonunda soracağım.'],
 B02=["Platon'a göre hikâyeyi|Mısır'dan Solon getirmiş.", "Solon, Atina'nın|kanunlarını yazan adamdı.", 'Her gün biri gelip şunu değiştir,|bunu açıkla deyince', 'bir gemi aldı,|on yıllığına çekip gitti.'], B03=['Nil deltasında, Sais şehrinde,|rahiplerle oturdu.', 'Eskilerden söz açılsın diye|Yunanların bildiği en eski şeyleri anlattı.', 'Büyük tufanı anlattı.'], B04=['Çok yaşlı bir rahip dinledi,|dinledi, sonunda konuştu.'], B05=['Solon, Solon!', 'Siz Yunanlar hep çocuksunuz.', 'Aranızda bir tane bile|yaşlı yok.'])
O = []
for i, P_ in PR.items():
    assert ' '.join(P_).replace('|', ' ') == SOZ[i], (i, SOZ[i]); B_ = [kel(i, p.replace('|', ' ')) for p in P_]+[Z[i][1]+.55]; O += [(B_[j], B_[j+1]-.06, p) for j, p in enumerate(P_)]
z = lambda t: f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
open(K+'/pilot.ass', 'w', encoding='utf-8').write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: A,EB Garamond Medium,86,&H00F4FBFF,&H00FFFFFF,&H10101820,&H60000000,0,0,0,0,100,100,0.6,0,1,4.4,0,2,120,120,44,1
Style: G,EB Garamond Medium,86,&H48101418,&H48101418,&H48101418,&HFF000000,0,0,0,0,100,100,0.6,0,1,26,0,2,120,120,44,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""+''.join(f"Dialogue: {j},{z(a)},{z(b)},{s},,0,0,0,,{{\\fad(150,120){e}}}{m.replace('|', chr(92)+'N')}\n" for a, b, m in O for j, s, e in ((0, 'G', chr(92)+'blur14'), (1, 'A', ''))))
print('tamam', round(T, 2), len(O), 'altyazı')

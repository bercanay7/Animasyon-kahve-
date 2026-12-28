"""Pilotun müziği, sesleri ve altyazısı: python pilot_ses.py KLASOR → pilot.wav, pilot.ass"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film'))
from calgi import *; import pilot, s_a, s_c, s_d; from saat import Z, kel, SOZ, SON
K = sys.argv[1]; T = SON['t']; kur(T); z = lambda i: Z[i][0]; s = lambda i: Z[i][1]; Q = .44
# A: deniz, kızın ezgisi; masal çifti süslü bir kutu müziği, esinti onu alır götürür
[dalga(-1+i*2.6, 4.4, .34+.05*(i % 2), .6) for i in range(5)]; damla(.75, .5, -.4, 420, .3); yagmur(.8, .8, 10, .18, 500, 1300); kiz_sesi(olcu(0, 4), .9, Q, .15, -.25); eslik(.9, Q, 0, 4, .13, 0)
tc, tu, Ta = s_a.t_cift(), s_a.t_ucar(), s_a.T_a(); hisirti(tc-.05, .5, .22, .25); pat(tc+.45, .25, .25); W_ = [('G5', 0), ('B5', .5), ('D6', 1), ('B5', 1.5), ('G5', 2), ('D5', 2.5), ('E5', 3), ('G5', 3.5), ('C6', 4), ('B5', 4.5), ('A5', 5), ('F#5', 5.5), ('G5', 6)]
[cin(n, tc+.3+b*.40, .05, 1.6, .3) for n, b in W_ if tc+.3+b*.40 < tu+.2]; supur(tu-.05, 1.5, .55, 220, 3600, -1); hisirti(tu, 1.2, .26, .1, 1200, 9000, 120); sayfa_sesi(Ta)
# C01: iniş
a, b = Z['C01']; t0 = Ta+.9; dem(('E2', 'B2'), t0, b-t0+1.2, .09, .3, .3); IN = ['B5', 'G5', 'E5', 'D5', 'B4', 'A4', 'G4', 'E4', 'D4', 'B3', 'A3', 'G3', 'E3', 'D3', 'B2']; n = 30; u1 = Z['C01'][1]-1.3
for i in range(n): u = i/(n-1); tel_(IN[int(u*(len(IN)-1)*.98)] if i % 2 == 0 else IN[min(len(IN)-1, int(u*(len(IN)-1)*.98)+2)], t0+(u1-t0)*u, .17, .4*np.sin(i), 2.6)
akinti(t0+.2, u1-t0+1.2, .10, 220, 900); [pat(t0+.5+(u1-t0-1.2)*i/5, .26, -.2, 260-22*i) for i in range(6)]; balina_sesi(14.3, .06); [damla(t0+1+i*.83, .14, rg.uniform(-.7, .7), rg.uniform(500, 1200), .16) for i in range(9)]
akor(('E2', 'B2', 'G3', 'B3', 'E4'), u1+.5, .2, .09)
# C02: zincir açılır
a, b = Z['C02']; tz = s_c.t_zinc(); pat(tz+.1, .3, 0, 180); hisirti(tz+.3, 1.9, .24, 0, 1300, 9000, 100); [(cin(n_, tz+.55+i*.24, .05, 2.2, -.6+.24*i), tel_(n_, tz+.55+i*.24, .2, -.6+.24*i)) for i, n_ in enumerate(('G4', 'A4', 'B4', 'D5', 'E5', 'G5'))]; tk = s_c.t_kop(); eslik(tz+2.0, Q, 0, 3, .15); hisirti(tk, .35, .2, .6); supur(tk+.5, 1.6, .26, 300, 2200, 1); tel_('B4', tk+.1, .24, .5)
# C03: küçük kızın ezgisi, tek tel
a, b = Z['C03']; t = tk+1.9; e = ezgi_tel(t, .50, 0, 8, .24, .15); eslik(t, .50, 0, 8, .10, 0); tb = s_c.t_bah(); hisirti(tb, 1.0, .12, -.1); [pat(tb+.75+i*.075, .11, rg.uniform(-.4, .4), rg.uniform(500, 1100)) for i in range(28)]
th = s_c.t_hey(); dem(('C2', 'G2'), th-.3, 6.2, .12, .3, .35); [tel_(n_, th+.2+i*.55, .17, .1) for i, n_ in enumerate(('E5', 'D5', 'B4', 'A4', 'G4'))]; m_ = th+3.0; pat(m_, .5, 0, 110); cin('E3', m_+.02, .10, 4.); akinti(th, 3.2, .09, 180, 700)
# C04: ablalar çıkar, güneş merceğe döner; ışıklar, kuğular, buz
ty = s_c.t_yuk(); [[tel_(n_, ty+.42*i+j*.11, .13+.01*i, -.5+.25*i, 2.4) for j, n_ in enumerate(S_)] for i, S_ in enumerate((('E4', 'G4', 'B4'), ('G4', 'B4', 'D5'), ('A4', 'D5', 'E5'), ('B4', 'E5', 'G5'), ('D5', 'G5', 'B5')))]; [supur(ty+.42*i, 1.2, .16, 300, 2600, 1 if i % 2 else -1) for i in range(5)]
eslik(ty+1.9, .42, 1, 4, .13, 0); dem(('C3', 'G3'), ty+.4, s_c.t_mercek()-ty+.4, .07, .3, .3); tm, tk_, tb_, tyl = s_c.t_mercek(), s_c.t_kugu(), s_c.t_buz(), s_c.t_yel(); hisirti(tm, 1.1, .24, 0, 900, 8000, 120); akor(('C3', 'G3', 'E4', 'G4', 'B4'), tm+.35, .2, .06); dem(('C3', 'G3', 'E4'), tm+.2, tk_-tm+.6, .10, .25, .3); [cin(rg.choice(['E6', 'G6', 'B6', 'D6']), tm+.7+i*.17, .018, 1.4, rg.uniform(-.7, .7)) for i in range(14)]
akor(('D3', 'A3', 'F#4', 'A4', 'D5'), tk_+.15, .2, .05); [ef(bant(rg.normal(0, 1, int(.16*SR)), 200, 1400)*np.sin(np.pi*np.linspace(0, 1, int(.16*SR)))**1.5/2, tk_+.2+i*.17, .16, .3*np.sin(i), .2) for i in range(7)]; ney('D5', tk_+.3, 1.3, .09, .1, 'A4')
[cin(n_, tb_+.1+i*.13, .05, 4., -.4+.2*i) for i, n_ in enumerate(('E5', 'B5', 'F#6', 'B6', 'E6'))]; ruzgar(tb_, 2.6, .16, 700, 3000); supur(tyl-.75, 1.4, .34, 200, 2600)
# C05: beş ses; gemiye varınca rüzgâr
a, b = Z['C05']; ts = s_c.t_ses(); te = kel('C05', 'Denizciler')-.4; [dalga(tyl+.2+i*1.9, 3.6, .40+.05*i, 1.) for i in range(6)]; q5 = .50
[kiz_sesi([(n_, d) for n_, d in P], ts+.18*i, q5, .055, -.75+.375*i, .8, .04) for i, P in enumerate(([('E4', 3), ('G4', 3), ('F#4', 3), ('E4', 3)], [('G4', 3), ('E4', 3), ('A4', 3), ('G4', 3)], [('B4', 2), ('D5', 1), ('E5', 2), ('D5', 1), ('B4', 2), ('A4', 1), ('B4', 3)], [('E5', 3), ('G5', 3), ('D5', 3), ('E5', 3)], [('B4', 3), ('C5', 3), ('D5', 3), ('B4', 3)]))]
eslik(ts, q5, 8, 12, .15); ruzgar(te-.2, b-te+1.6, .52, 260, 1500); ruzgar(te+.3, b-te+1.0, .30, 900, 4200); [def_(te+.4+i*.5, .20+.02*i, 0, -.2) for i in range(int((b-te)/.5))]; dem(('E2', 'F2'), te, b-te+1.2, .13, .3, .15); akinti(te, b-te+1, .12, 1500, 7000)
# C06: sayfa döner, sessizlik
T6 = s_c.T_c6(); sayfa_sesi(T6); a, b = Z['C06']; dem(('C2', 'G2'), T6+1.0, 11.5, .10, .3, .3); t = a+.2
for n_, d in olcu(0, 6): tel_(n_, t, .20, -.15, 3.4, .36); t += d*.58
ta = kel('C06', 'gözyaşı')-.45; makas(ta+.1, .09, -.2); cin('B5', ta+.25, .035, 3.5); [tel_(n_, ta+1.9+i*.62, .16, .1, 3.4, .36) for i, n_ in enumerate(('E4', 'D4', 'B3', 'G3'))]
# D02: yükseliş; ezgi bütün sesiyle
t0 = s_d.T_d2(); tsu = s_d.t_su(); supur(t0-.05, 1.2, .4, 200, 3000); q6 = (tsu-t0-.9)/24.; kiz_sesi(olcu(8, 16), t0+.9, q6, .17, 0); eslik(t0+.9, q6, 8, 16, .20); ezgi_cin(t0+.9+12*q6, q6, 12, 16, .035); dem(('E2', 'B2', 'E3'), t0+.3, 4.2, .12, .35, .3); dem(('G2', 'D3', 'G3', 'B3'), t0+4.0, tsu-t0-3.2, .16, .4, .2)
for k, (x_, s_) in enumerate(s_d._inis(0.)): supur(x_, s_*1.1, .22+.015*k, 220+50*k, 1800+260*k, 1 if k % 2 else -1); hisirti(x_+.1, s_*.8, .13, .3*(-1)**k, 1100, 8000, 70)
akinti(t0+.6, tsu-t0-.8, .15, 300, 1600)
# yüzey
damla(tsu, .8, 0, 300, .4); yagmur(tsu+.02, .9, 22, .3, 500, 1700); ef(bant(rg.normal(0, 1, int(.8*SR)), 400, 6000)*np.exp(-np.linspace(0, 6, int(.8*SR))), tsu, .30, 0, .3); akor(('G2', 'D3', 'G3', 'B3', 'D4', 'G4', 'B4'), tsu+.02, .30, .035); [dalga(tsu+.2+i*2.7, 4.6, .30, .6) for i in range(6)]
# D03: gece, fenerler, şenlik
Tg = s_d.T_gece(); a, b = Z['D03']; eslik(tsu+1.3, Q, 0, 3, .13, 0); sayfa_sesi(Tg); tl = Tg+.45; r = 0; t = Tg+1.25
[cin(('G5', 'B5', 'D6', 'E6', 'G6', 'B6')[i % 6], tl+i*.085, .022, 1.5, .7*np.sin(i*1.3)) for i in range(26)]; q7 = .36; end = s_d.T_ad()+.7
while t < end: A = AK_[(8+r) % 16]; [tel_(n_, t+j*q7, .20*(1.2 if j == 0 else .75), -.3+.2*j, 2.2) for j, n_ in enumerate(A)]; def_(t, .16, 0); def_(t+q7, .07, 1, .2); def_(t+2*q7, .07, 1, .2); t += 3*q7; r += 1
ezgi_tel(Tg+1.25, q7, 8, 8+r, .20, .2, 0); ezgi_cin(Tg+1.25, q7, 8, 8+r, .022); t1 = kel('D03', 'Prensin')-.35; [fisek_sesi(t1+.1+(.42*i if i < 6 else 2.1+.4*(i-6)), .19, (-.5, .7, 0, .45, -.7, -.2)[i % 6]) for i in range(12)]
# ad
t = s_d.T_ad()+.75; [(pat(t+.07*i+.28, .20, -.5+.08*i, 300+25*i), hisirti(t+.07*i, .2, .08, -.5+.08*i)) for i in range(14)]; akor(('E3', 'B3', 'E4', 'G4', 'B4'), t+.2, .22, .07); kiz_sesi(olcu(0, 2)+[('B4', 2), ('A4', 1), ('B4', 4)], t+.7, .46, .15, 0); eslik(t+.7, .46, 0, 3, .12, 0); dem(('E2', 'B2', 'G3'), t+.2, T-t, .12, .2, .45); akor(('E2', 'B2', 'G3', 'B3', 'E4', 'G4'), t+.7+9*.46, .22, .08)
bitir(K+'/pilot.wav')
PR = dict(A01=["Küçük Deniz Kızı'nı|bildiğini sanıyorsun.", 'Çizgi filmde sonunda|evlenirler.'], C01=['Açıkta deniz çok derindir.', 'Dipten yukarı varmak için bir sürü|kuleyi üst üste dizmen gerekir.', 'Deniz halkı o dipte yaşar.'], C02=['Kralın altı kızı vardı,', 'onları büyükanneleri|büyütüyordu.'], C03=['En küçükleri az konuşur,|çok düşünürdü.', 'Bahçesini güneş gibi|yuvarlak yapmış,', 'içine kıpkırmızı|çiçekler dikmişti.', 'Ortasında, batık bir gemiden|düşmüş mermer bir oğlan dururdu.'],
 C04=['On beşine gelen|yüzeye çıkabilirdi.', 'Ablaları sırayla çıktı,|döndüklerinde anlattılar:', 'şehrin ışıkları,', 'kuğular,', 'buz dağları.'], C05=['Bazen fırtına çıkarken|gemilerin önünde şarkı söylerlerdi:', '"Korkmayın,|aşağısı çok güzel."', 'Denizciler sözleri anlamaz,|fırtına sanırdı.'], C06=['Küçük kız aşağıda kalır,|arkalarından bakardı.', 'Ağlamak isterdi,', 'ama deniz kızının|gözyaşı yoktur.', 'Andersen, "Bu yüzden|daha çok acı çeker," der.'], D02=['Sonra bir kabarcık gibi|yükseldi.'], D03=['Suyun üstünde üç direkli|bir gemi vardı,', 'yüzlerce renkli fener|yanıyordu.', 'Prensin doğum günüydü.'])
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
Style: A,EB Garamond Medium,94,&H00E6F4FB,&H00FFFFFF,&H00302510,&H60000000,0,0,0,0,100,100,0.6,0,1,5.2,0,2,120,120,36,1
Style: G,EB Garamond Medium,94,&H30302510,&H30302510,&H30302510,&HFF000000,0,0,0,0,100,100,0.6,0,1,24,0,2,120,120,36,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""+''.join(f"Dialogue: {j},{z_(a)},{z_(b)},{s_},,0,0,0,,{{\\fad(150,120){e}}}{m.replace('|', chr(92)+'N')}\n" for a, b, m in O for j, s_, e in ((0, 'G', chr(92)+'blur13'), (1, 'A', ''))))
print('tamam', round(T, 2), len(O), 'altyazı')

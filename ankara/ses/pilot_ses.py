"""Pilotun müziği, sesleri ve gömülü altyazısı: ANKARA_KAYIT=KAYIT_KLASORU python pilot_ses.py KLASOR → pilot.wav, pilot.ass"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film'))
from calgi import *; import pilot, s_a, s_c, s_d; from saat import Z, kel, SOZ, SON
from PIL import ImageFont
K = sys.argv[1]; T = SON['t']; kur(T); z = lambda i: Z[i][0]; Q = .235
# A01: tepe, iğneden mızraklar halka olur
dem(('A2', 'E3'), .1, 6.6, .10, .2, .2); ruzgar(0, 6.4, .16, 200, 1100); bez_s(.3, 2.2, .16, -.3); bez_s(3.0, 2.4, .16, .3); ney('E4', .5, 1.5, .08, .1, 'D4'); ney('D4', 2.05, .5, .07); ney('C4', 2.6, .5, .07); ney('B3-', 3.15, 1.2, .08); a, b = Z['A01']
for i in range(30): u = i/29; t = 1.5+(kel('A01', 'esir')-1.5)*u**.85; cirp(t, .10+.08*u, (-1)**i*(.8-.7*u)); (cin(('A5', 'B5-', 'D6', 'E6')[i % 4], t+.02, .012, .7, (-1)**i*.6) if i % 2 else None)
[(cirp(t, .34, p), supur(t-.06, .34, .16, 500, 5200, -1 if p > 0 else 1), davul(t+.02, .20, p, 62, .5)) for t, p in ((.52, .6), (.94, -.6), (1.24, .75), (1.44, -.75))]; davul(kel('A01', 'esir')-.02, .75); gumbur(kel('A01', 'esir')-.02, .35); kopuz('A2', kel('A01', 'esir'), .34, 0, 2.6)
# A02: yırtılır, düşer; karanlık otağ
T2 = s_a.T_a2(); [yirt_s(T2+.05+i*.30, .75, .30-.03*i, (-.6, .5, -.2, .7)[i]) for i in range(4)]; [yirt_s(kel('A02', 'toprakları')-.1+i*.35, .5, .16, .6*(-1)**i) for i in range(4)]; dem(('A1', 'E2', 'B2-'), T2, 4.2, .14, .2, .2)
to = kel('A02', 'Osmanlı')-.1; [(bez_s(to+.15*i, .9, .24, (-.7, .6, -.2, .3, 0)[i], 120, 1500), davul(to+.75+.16*i, .30, (-.6, .5, -.2, .3, 0)[i], 48)) for i in range(5)]; dem(('A2', 'E3', 'A3'), kel('A02', 'Geride')-.4, 3.8, .10, .3, .3)
[kopuz(n, kel('A02', 'kardeşler')-.2+.22*i, .2, -.6+.4*i, 2.2) for i, n in enumerate(('A3', 'C4', 'D4', 'E4'))]; kopuz('A2', kel('A02', 'tek'), .32, 0, 3.); cin('E5', kel('A02', 'tek')+.02, .05, 3.5); ney('E4', kel('A02', 'tek')+.3, 1.3, .07, .2, 'F#4')
# A03: otağ perde gibi iner, sabah; ezgi başlar
T3, T4 = s_a.T_a3(), s_a.T_a4(); bez_s(T3-.05, 1.3, .55, 0, 120, 2600); supur(T3, 1.1, .22, 300, 3000, 1); cirp(T3+.95, .3); davul(T3+.98, .5); t = T3+1.0; ezgi(t, Q, 0, 3, .24, .1); usul(t, Q, 3, .28); dem(('A2', 'E3'), t, 3.6, .10, .1, .2)
supur(T4+.1, 1.2, .3, 400, 5200); [cin(n, T4+.75+i*.07, .035, 2.4, -.4+.2*i) for i, n in enumerate(('A4', 'E5', 'A5', 'B5', 'E6'))]
# A04: dört kardeş, dört ayrı ses
a, b = Z['A04']; q = .26; [[kopuz(n, a+.5+(j*4+i)*q*1.25, .20, -.6+.4*j, 1.1, .8, False) for i, n in enumerate(P)] for j, P in enumerate((('A3', 'A3', 'E3'), ('E4', 'D4', 'E4'), ('C4', 'B3-', 'C4'), ('A4', 'G4', 'A4')))]; [def_(a+.5+i*q*2.5, .16, i % 2) for i in range(6)]
k = kel('A04', 'Kaça'); [kopuz(n, k+.55+i*.10, .24, 0, .6, .85, False) for i, n in enumerate(('E4', 'B3-', 'A3'))]; def_(k+.95, .34)
# A05: sayfa, iğne; ad
T5, TA = s_a.T_a5(), s_a.T_ad(); bez_s(T5, 1.6, .26, 0, 200, 3000); dem(('A2', 'E3'), T5+.4, 6.4, .07, .2, .3); t = T5+1.2; e = kel('A05', 'Tuhafına')
while t < e+.05: dikis_s(t, .11, -.4); t += .27
t = kel('A05', 'Tuhafına')+.45
while t < kel('A05', 'sor')+.35: dikis_s(t, .13, -.35); t += .13
ezgi(T5+1.0, .29, 3, 6, .15, .15, 0, 'ney' if False else 'kopuz')
[dikis_s(TA+i*.095, .11, -.3+.6*(i % 12)/12) for i in range(24)]; te = ezgi(TA+.05, .20, 0, 2, .30, .1); ezgi(TA+.05, .20, 0, 2, .030, -.2, 1, 'zurna'); usul(TA+.05, .20, 2, .42); davul(TA+.05, .6); davul(TA+1.05, .5)
# C01: fırtına
Tc, tk, ty = s_c.T_c1(), s_c.t_cak(), s_c.t_yak(); bez_s(Tc-.05, 1.3, .5, 0, 120, 2600); yagmur_s(Tc+.5, s_c.T_c2()-Tc+.2, .20); ruzgar(Tc+.3, 6.5, .30, 160, 900); supur(Tc+.6, 1.6, .20, 900, 6500, -1); gok_s(tk, 1.0); gumbur(tk+.02, .6); kopuz('A2', tk+.02, .36, 0, 2.4); nal(tk+.62, 1.0, .15, .16, .1, -.2); dem(('A1', 'E2', 'B2-'), tk, 3.0, .16, .05, .2); fil('soluk', tk+.12, .16, .1, 1.9)                               # atın soluğu: aynı kayıt, hızlandırılmış
gok_s(ty+.5, .30); [davul(ty+.25+i*.42, .30, 0, 46) for i in range(4)]; yu = s_c.t_yum(); ney('E4', yu+.1, 1.4, .10, .1, 'F#4'); kopuz('A3', yu+.25, .22); kopuz('E4', yu+.40, .20); dem(('A2', 'C#3', 'E3'), yu+.1, 2.4, .10, .2, .3)
# C02: otağ, öfke, kavuklar
T2_ = s_c.T_c2(); cirp(T2_+.55, .35); davul(T2_+.55, .4); ezgi(T2_+.6, .24, 0, 1, .18); ko = kel('C02', 'küçük')
[davul(ko+.1+i*.40-.013*i*i*.5, .16+.028*i, 0, 44) for i in range(9)]; dem(('A1', 'B1-'), ko, 5.6, .17, .3, .1); bez_s(kel('C02', 'bir sürü')-.3, 1.7, .20, .1, 700, 5200); cizik(kel('C02', 'bir sürü')+.4, .5, .10)
for i, j in enumerate((0, 1, 2, 3, 4)): t = kel('C02', 'korkudan')-.1+.16*j; [kopuz(n, t+.05*m, .13, .1+.18*j, .5, .85, False) for m, n in enumerate((('E4', 'C4', 'A3'), ('D4', 'B3-', 'G3'), ('F#4', 'D4', 'B3-'), ('C4', 'A3', 'F#3'), ('E4', 'C4', 'E3'))[j])]; cirp(t+.2, .16, .1+.18*j)
supur(kel('C02', 'Nedimini')-.15, .5, .14, 500, 3000, -1); V = s_c.vurus(0); [(davul(v, .50 if i != 2 else .72, .15, 66, .7), def_(v+.004, .3, 0, .15)) for i, v in enumerate(V)]
# C03: söz ve davul; hayal yürüyüşü
[kopuz(n, z('C03')+.9+i*.5, .10, -.3, .8, .7, False) for i, n in enumerate(('A2', 'A2', 'B2-', 'A2', 'C3', 'B2-'))]; Th, Ts = s_c.T_h(), s_c.T_hs(); bez_s(Th, .9, .4, 0, 150, 2600); q = .19; n_ = int((Ts-Th-.5)/(5*q))+1; usul(Th+.55, q, n_, .24, .4); ezgi(Th+.55, q, 0, n_, .032, .2, 1, 'zurna'); ezgi(Th+.55, q, 0, n_, .16); nal(Th+.4, Ts-Th, .19, .09, -.1, .2); dem(('A2', 'E3'), Th+.3, Ts-Th, .06); ruzgar(Th+.2, 3.4, .10, 300, 1600)
bez_s(Ts, .8, .35, 0, 150, 2600); g = s_c.t_guler(); [kopuz(n, g+.1+.11*i, .22, 0, .8) for i, n in enumerate(('A3', 'C4', 'E4', 'A4'))]; [cirp(g+.35+.09*j, .12, .1+.18*j) for j in range(5)]; def_(g+.6, .4)
# D03: örtünün altındaki koz
Tk, TH, TA_ = s_d.T_k(), s_d.T_hi(), s_d.T_ka(); bez_s(Tk, 1.1, .45, 0, 130, 2600); dem(('A1', 'E2'), Tk+.6, TH-Tk, .13, .3, .1); [fil('soluk', Tk+1.0+i*1.35, .22, .3, .62, .3, 50, 900) for i in range(2)]; [kopuz(n, Tk+1.2+i*.36, .16, .2, .5, .8, False) for i, n in enumerate(('A2', 'B2-', 'C3', 'B2-', 'E3'))]; fil('soluk', Tk+1.75, .10, -.1, 1.5)
bez_s(TH-.05, 1.2, .7, .1, 110, 3000); supur(TH, 1.0, .28, 250, 4200); t = TH+.85; q = .175; K_ = kel('D03', 'Atları')-.05; n_ = int((K_-t)/(5*q)); usul(t, q, n_, .30); ezgi(t, q, 3, 3+n_, .22, .1); ezgi(t, q, 3, 3+n_, .022, -.2, 1, 'zurna'); [gumbur(v, .42 if v < K_+.5 else .34) for v in s_d.adim_i(0)]; [davul(v, .22, .2, 50) for v in s_d.adim_i(0)]
fil('boru3', K_+.02, .30, .25); fil('soluk', K_+.18, .20, -.5, 2.1); fil('soluk', K_+.42, .16, -.7, 2.4); nal(K_+.55, 1.3, .11, .20, -.3, -.95); nal(K_+.65, 1.3, .12, .16, -.4, -.95)
O_, A_, R = kel('D03', 'O da')-.1, kel('D03', 'ateşe'), kel('D03', 'üstlerine')-.05; fil('deve', O_+.05, .16, -.6, 1.15); [cin('E6', O_+.1+i*.27, .010, .5, -.6+.06*i) for i in range(8)]; nal(O_, 1.2, .17, .09, -.9, -.3); od = kel('D03', 'odun')-.15; [(cirp(od+.38+.13*i, .3, -.5+.2*i), ef(bant(rg.normal(0, 1, 4800), 200, 1400)*np.exp(-np.arange(4800)/600.), od+.38+.13*i, .4, -.5+.2*i, .1)) for i in range(3)]
[supur(A_+.1*i, .6, .22, 200, 2600, 1) for i in range(3)]; catir(A_, TA_-A_+.6, .30); fil('deve', R-.05, .22, -.3, 1.5); nal(R, 1.3, .085, .24, -.6, .5); nal(R+.05, 1.3, .09, .20, -.7, .4); fil('boru2', R+.22, .32, .4, 1.08); fil('uzak2', R+.75, .20, .8); [gumbur(R+.5+.19*i, .34-.03*i) for i in range(5)]; [davul(R+.05+.0875*2*i, .24, 0, 60, .4) for i in range(7)]
# kafile, tasın kuşağı: ezgi ağırlaşır, tek çana iner
bez_s(TA_, .95, .4, 0, 150, 2600); Tg, T1 = s_d.T_ge(), s_d.T_ge1(); [davul(TA_+.6+.62*i, .22, 0, 50, .6) for i in range(5)]; [cin('A5' if i % 2 else 'E5', TA_+.75+.31*i, .022, 1.4, .5*np.sin(i)) for i in range(11)]; ezgi(TA_+.6, .31, 0, 1, .20, .1); ezgi(TA_+.6+5*.31, .31, 7, 8, .20, .1); dem(('A2', 'E3'), TA_+.4, 4.4, .09, .2, .4); cin('A4', Tg+1.0, .05, 4.5); ney('A4', Tg+.4, 1.6, .06, .1, 'B4')
# E03: su titrer
gm = s_d.gum(); [gumbur(v, (.50, .62, .78, .62, .55)[i]) for i, v in enumerate(gm)]; [[damla(v+.10+.16*j, .20-.04*j, .1*(-1)**j, 420+90*j, .3) for j in range(4)] for v in gm[:3]]; ruzgar(T1, 5., .12, 120, 500); D = s_d.t_dus(); supur(D, .5, .2, 1200, 300); [damla(D+.12+.05*i, .20, rg.uniform(-.5, .3), rg.uniform(500, 1300), .16) for i in range(14)]; ef(bant(rg.normal(0, 1, 9600), 300, 4000)*np.exp(-np.arange(9600)/1500.), D+.62, .5, -.4, .3); cin('F4', D+.63, .10, 1.4, -.4)
bez_s(D+.6, 1.6, .34, .4, 80, 900); fil('gurleme', D+.75, .20, .4, .85, .4, 40, 1500); dem(('A1', 'A2'), D+.3, 2.0, .15, .4, .05)
# E04: boru sözü bastırır; bütün bez şişer
B = s_d.t_boru(); fil('boru', B-.03, 1.25, .15, .97, .5); fil('boru', B-.01, .42, -.2, .80, .6); fil('gurleme', B, .42, .3, .8); gumbur(B, .8); bez_s(B, 1.8, .8, 0, 80, 1400); bez_s(B+.25, 1.6, .4, -.4, 600, 5200); fil('uzak', B+.55, .20, -.7); fil('uzak2', B+.95, .16, .8)
# E05: sayfa; beşer beşer
TS, AN = s_d.T_s(), s_d.fil_an(); bez_s(TS, 1.1, .6, 0, 150, 3200); cirp(TS+.72, .35)
t = TS+.75
while t < z('E05')+1.25: dikis_s(t, .13, .2); t += .13
G_ = ('A3', 'B3-', 'C4', 'D4', 'E4', 'F#4', 'G4', 'A4', 'B4-', 'C5', 'D5'); [(kopuz(G_[min(10, i//5+i % 5)], v+.06, .15, -.5+.1*(i % 10), .7, .82, False), cirp(v+.30, .08, -.5+.1*(i % 10))) for i, v in enumerate(AN[:30])]; [def_(AN[5*i]+.3, .26, 0) for i in range(6)]; [def_(AN[5*i]+.3+.22, .14, 1) for i in range(6)]
[(gumbur(v+.28, .5), davul(v+.28, .5, -.3+.2*i, 60), kopuz(('E3', 'A2')[i], v+.28, .34, 0, 2.4)) for i, v in enumerate(AN[30:])]; te = AN[31]+.62; ezgi(te, .20, 7, 8, .30); ezgi(te, .20, 7, 8, .030, .2, 1, 'zurna'); usul(te, .20, 1, .4); davul(te+1.0, .6); kopuz('A2', te+1.0, .34, 0, 3.); kopuz('A3', te+1.02, .24, .2, 3.); fil('uzak', te+1.5, .16, .5, 1.1, .7); dem(('A2', 'E3', 'A3'), te+.2, T-te, .09, .1, .5); [cirp(T-3.6+.045*i+.32, .035, -.5+.1*(i % 10)) for i in range(32)]
bitir(K+'/pilot.wav', hedef=-16.5)
PR = dict(A01=['1402 yazında,|Ankara önünde,', 'bir padişah esir düştü.'], A02=['Ordusu dağıldı,|toprakları bölündü.', 'Osmanlı bitti sanıldı.', 'Geride kardeşler|ve tek bir taht kaldı.'], A03=['Elli bir yıl sonra|aynı aile', "İstanbul'u aldı."], A04=['Arada ne oldu?', 'Yıkılan bir devlet|nasıl geri gelir?', 'Kaça patlar?'], A05=['Eski kroniklerin sözüyle|anlatacağım.', 'Tuhafına giden|bir şey olursa, sor.'],
 C01=["Bayezid'e Yıldırım derlerdi.", 'Çabuk öfkelenir,|çabuk yumuşardı.'], C02=['Bir gün, küçük bir suç için', 'bir sürü adamı|öldürtecekti.', 'Vezirler korkudan|ağzını açamadı.', 'Nedimini öne sürdüler.'], C03=['"Öldür hepsini,"|dedi nedim.', '"Bunlar neye gerek?', 'Timur geliyormuş.', 'Sen sancağı al,|ben davulu.', 'İkimiz yeteriz."', 'Bayezid vazgeçti.'],
 D03=["Timur'un yolda|bir kozu vardı.", "Birkaç yıl önce Hindistan'da", 'karşısına savaş filleri|çıkmıştı.', 'Atları ürktü.', 'O da develere odun yükledi,', 'ateşe verip|üstlerine sürdü.', 'Sonra filleri alıp götürdü.'], E03=['Öğleden sonra...'], E05=['Bunu hiçbir kronik yazmıyor.', 'Ama filler yazıyor.', 'Schiltberger oradaydı,', 'sayısını da vermiş:', 'otuz iki.'])
O = []
for i, P_ in PR.items():
    assert ' '.join(P_).replace('|', ' ') == SOZ[i], (i, SOZ[i]); B_ = [kel(i, p.replace('|', ' ')) for p in P_]+[Z[i][1]+.45]; O += [(B_[j], B_[j+1]-.05, p) for j, p in enumerate(P_)]
z_ = lambda t: f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"; bs = chr(92); F = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film', 'font', 'EBGaramond_500Medium.ttf'), 72); m = 'Adam fil getirmiş a'; w = F.getlength(m); x0 = 960-(w+150)/2; a, c = z('E04')-.02, B+1.25; EK = ''
for j, s_, e in ((0, 'G', bs+'blur13'), (1, 'A', '')): EK += f"Dialogue: {j},{z_(a)},{z_(c)},{s_},,0,0,0,,{{{bs}an1{bs}pos({x0:.0f},1040){bs}fad(150,120){e}}}{m}\n"
X, Y = x0+w-14, 962; dk = ''.join(f'm {u} {v} l {u+7} {v-16} {u+11} {v-14} {u+4} {v+2} ' for u, v in [(12+22*k, 10) for k in range(6)]+[(12+22*k, 72) for k in range(6)])
EK += f"Dialogue: 2,{z_(B)},{z_(c)},A,,0,0,0,,{{{bs}an7{bs}pos({X:.0f},{Y}){bs}1c&HCDE7F3&{bs}3c&H302510&{bs}bord3{bs}fscx40{bs}fscy40{bs}t(0,110,{bs}fscx108{bs}fscy108){bs}t(110,190,{bs}fscx100{bs}fscy100){bs}p1}}m 3 4 l 138 0 141 64 0 67{{{bs}p0}}\nDialogue: 3,{z_(B+.10)},{z_(c)},A,,0,0,0,,{{{bs}an7{bs}pos({X:.0f},{Y}){bs}1c&H30228C&{bs}bord0{bs}p1}}{dk}{{{bs}p0}}\n"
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
"""+''.join(f"Dialogue: {j},{z_(a)},{z_(b)},{s_},,0,0,0,,{{\\fad(150,120){e}}}{m.replace('|', chr(92)+'N')}\n" for a, b, m in O for j, s_, e in ((0, 'G', chr(92)+'blur13'), (1, 'A', '')))+EK)
print('tamam', round(T, 2), len(O), 'altyazı')

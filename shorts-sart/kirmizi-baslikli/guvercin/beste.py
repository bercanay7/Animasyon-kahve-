# Masal ninnisi; sayfa dönünce aynı ezgi eksik beşliyle bozulur; oyma yalnız kâğıt ve makas sesi.
d2 = S('D02')-.1; d8 = S('D08')-.05; d12 = S('D12')-.1; oy = W('D13', 'gözlerini')-.05; e = S('D15')-.1; tm = S('D02')+2.30; pr = W('D03', 'sonunda')-.12
kagit(tm, .25, .35); [zarfgur(tm+.05+.1*j, .06, 1500, 5000, .09) for j in range(6)]; kagit(pr, .5, .35); [zarfgur(W('D03', 'aradığı')-.5+.1*j, .06, 1500, 5000, .08) for j in range(8)]; [tahta(q, .30, 150) for q in (S('D09')-.02, W('D09', 'masal')-.02)]; kagit(W('D09', 'masal')-.35, .4, .35)
lute_arp_(0, S('D05')-.1, ['G2 D3 G3 B3 D4', 'C3 G3 C4 E4 G4', 'D3 A3 D4 F#4 A4', 'G2 D3 G3 B3 D4'], .40, .24, 1.6); [zarfgur(.05+.11*j, .06, 1500, 5000, .07) for j in range(6)]
kagit(d2, .5, .25); [pizz(S('D03')+.3+.13*j, ['G4', 'B4', 'D5'][j % 3], .14) for j in range(8)]; [vizz(W('D03', w)-.1, .4, .10) for w in ('akıl', 'sonunda')]; zarfgur(W('D03', 'sonunda'), .7, 1200, 4500, .12)
drone(['G2', 'C#3'], S('D04'), S('D05')-.05, .10); pizz(S('D05'), 'G2', .34); SUS.append((S('D05')+.3, d8-.1, .05))
kagit(d8, 1.1, .5); vizz(d8, 1.1, .22); [tahta(d8+.05+.138*j, .22, 160+10*j) for j in range(8)]; fdrum(d8+1.15, 'dum', .55)
lute_arp_(d8+1.2, d12, ['G2 D3 G3 A#3 D4', 'C3 G3 C4 D#4 G4', 'G2 C#3 G3 A#3 C#4'], .40, .22, 1.6); drone(['G1', 'D2'], d8+1.1, oy-.2, .12); [zarfgur(q+.1*j, .06, 1500, 5000, .08) for q in (S('D10')+.05, W('D11', 'sağına')-.35, W('D11', 'soluna')-.35) for j in range(5)]
[fdrum(q, 'dum' if i % 2 == 0 else 'tek', .36) for i, q in enumerate(np.arange(d12, S('D13')-.2, .36))]; riser(oy-.05, .9, .30)
SUS.append((oy-.10, oy-.01, .0)); [(kagit(q, .14, .55), snap(q+.03, .22)) for q in (oy, oy+.27, W('D13', 'oyuyor'), W('D13', 'oyuyor')+.27)]; growl(W('D13', 'oyuyor')+.3, 1.2, .16, 40)
kagit(e+.35, .7, .35); quill(e+1.4, e+2.0, .35); drone(['G1', 'D2', 'G2'], e, DUR, .13); [lute(e+.2+.55*j, n, .24) for j, n in enumerate(('G4', 'D4', 'A#3', 'C#4', 'D4'))]
KAZ[:] = [(0, 1.5), (S('D05'), 1.8), (d8, 1.4), (d12, 1.3), (e, 1.8), (DUR, 1.8)]

# Müzik kutusu ninnisi (kızın teması) hep yarım kesilir; makas müziği de keser. "Gelmiyor"dan önce gerçek sessizlik.
i = Se('A01')+.32
ninni(.0, i-.1, b=.40, v=.13); drone(['A1', 'E2'], 0, i, .12); growl(.25, 1.5, .10); growl(1.8, 1.2, .14)
pat(i, .85, 55); snap(i, .45); tahta(i+.01, .4, 120); growl(i+.15, 1.1, .16); ip_ger(i+.3, .10)
drone(['A1', 'E2'], S('A02')-.2, Se('A04')+.2, .15); nabiz(S('A03')-.1, Se('A04')+.25, .20); [pizz(t, 'A2', .22, t60=.4) for t in (S('A03')+.0, S('A03')+.55, S('A04')-.05, S('A04')+.5)]
gicir(Se('A04')+.32, .85, .13, f=170); zarfgur(Se('A04')+.4, 1.3, 200, 1800, .10); SUS.append((Se('A04')+1.0-.1, S('A05')-.02, .15))
pat(S('A05')+.02, .45, 50); vizz(S('A06')-.22, .55, .16); kagit(S('A06')+.3, .13)
arama(S('A06')+.55, S('A08')+.25, b=.40, v=.30); quill(Se('A08')-.75, Se('A08')-.2, .14)
drone(['A1'], S('A09')-.3, S('A10')+.4, .14); nabiz(S('A09')-.1, S('A10')+.2, .24); ninni(S('A09')-.1, S('A10')+.2, b=.44, v=.12, adet=5)
zarfgur(S('A10')+.25, .5, 2500, 9000, .10); pad(M('A2 E3 B3'), S('A10'), S('A11')-.25, gain=.10, att=.5, rel=.05, cutoff=900); makas(S('A11')-.24, .5); pat(S('A11')-.05, .85, 56); kagit(S('A11')+.05, .12)
arama(S('A11')+.2, S('A12')+.1, b=.36, v=.32)
a, b = W('A12', 'makasla')+.1, W('A12', 'kesip')+.2; [makas(t, .15) for t in np.arange(a+.12, b-.05, .19)]; makas(b, .36)
vizz(b+.1, 1.1, .20, .3); gicir(Se('A12')+.05, .3, .07); pat(Se('A12')+.30, .45, 80); tahta(Se('A12')+.42, .5); growl(Se('A12')+.45, .5, .14); [pat(Se('A12')+.5+q, .3, 90+20*j) for j, q in enumerate((0, .13, .24))]
k = S('A13')-.05; pad(M('A2 E3 A3 C#4 E4'), k, S('A14')-.15, gain=.17, att=.15, rel=.4, cutoff=2300); ninni(k, S('A14')-.2, b=.30, v=.17, bas=10, maj=True); tahta(k, .5, 200)
SUS.append((S('A14')-.22, S('A14')-.02, .2)); drone(['A1', 'F2'], S('A14')-.1, DUR, .15); [pizz(t, n, .24, t60=.5) for t, n in zip(np.arange(S('A14')+.1, S('A16')-.1, .62), ['A2', 'F2', 'E2', 'A2', 'F2', 'E2', 'D2'])]
makas(Se('A15')+.06, .34); nabiz(S('A16')-.2, DUR-.2, .26); ninni(S('A16')+.05, DUR-.1, b=.38, v=.13, adet=6); riser(DUR-.05, 1.0, .20)

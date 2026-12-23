# Sofra ezgisi neşeli başlar, deniz bastırır, "bir dakika"da her şey susar; mermerde tek yay, sonda soluk.
z = S('F12')-.1; b = S('F15')-.02; m = S('F17')-.1; s = S('F21')-.3
lute_arp_(0, z, ['A2 E3 A3 C4 E4', 'F2 C3 F3 A3 C4', 'D3 A3 D4 F4 A4', 'E2 B2 E3 G#3 B3'], .42, .24, 1.68)
t = 0; i = 0
while t < z: fdrum(t, 'dum' if i % 4 == 0 else 'tek', .30 if i % 4 == 0 else .12); t += .42; i += 1
[zarfgur(S('F09')+.9+.16*j, .12, 3000, 8000, .10) for j in range(5)]; tahta(W('F10', 'güzel')+.1, .35, 140)
growl(z, 1.6, .20, 40); zarfgur(z+.2, 1.9, 200, 1400, .34); zarfgur(z+.6, 1.4, 900, 4200, .18); drone(['A1', 'E2'], z, b, .15)
pad(M('A3 E4 A4 B4'), S('F13'), S('F14')-.1, gain=.11, att=.4, rel=.4, cutoff=3200); bell(S('F13')+.1, 'A5', .20); tahta(W('F13', 'yılana')+.1, .45, 110); [zarfgur(W('F13', 'yılana')+.3+.13*j, .1, 3000, 8000, .11) for j in range(4)]
bell(S('F14')+.18, 'E6', .28); bell(S('F14')+.24, 'B5', .20); lute_arp_(S('F14'), b, ['A2 E3 A3 C4 E4'], .42, .24, 1.68)
SUS.append((b, S('F16')-.35, .0)); tahta(S('F16')+.9, .4, 120)
drone(['A1', 'E2', 'A2'], S('F16')-.3, s, .15); pizz(S('F16'), 'A2', .3); pizz(S('F16')+1.2, 'G2', .3)
nabiz_ = np.arange(m, s, .86); [pat(q, .22, 62) for q in nabiz_]; [pizz(q, n, .26) for q, n in zip(nabiz_, ['A2', 'C3', 'D3', 'E3', 'F3', 'E3', 'D3', 'C3', 'A2', 'G#2'])]
growl(W('F18', 'başını'), 1.1, .14, 44); bell(S('F20')+.1, 'E6', .16)
SUS.append((s, s+.25, .1)); pad(M('A2 E3 A3 C4'), s+.2, DUR, gain=.14, att=.5, rel=.8, cutoff=1500); lute(W('F21', 'soran'), 'E4', .26); lute(Se('F21')+.1, 'A3', .24)
KAZ[:] = [(0, 1.5), (z, 1.2), (b, 1.), (S('F16'), 2.2), (DUR, 2.0)]

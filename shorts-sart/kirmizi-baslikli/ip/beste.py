# Fısıltı gibi başlar, köyde halk ezgisi; sözsüz bekleyişte yalnız ip, pizzicato ve kurt; koşuda davul.
k = Te('H07') if 'Te' in globals() else Se('H07')
drone(['A1', 'E2'], 0, k+.1, .13); growl(.05, 1.6, .11); [pizz(t, n, .26, t60=.4) for t, n in ((.02, 'A2'), (.5, 'E2'), (1.0, 'A2'), (1.5, 'E2'))]; zarfgur(1.72, .2, 1500, 6000, .12)
SUS.append((k+.04, k+.36, .0)); growl(k+.4, .8, .15, 40); pizz(k+.44, 'A3', .30); pizz(k+.62, 'G#3', .26)
h = S('H08')-.25; vizz(h-.1, .4, .14); lute_arp_(h, S('H11')-.3, ['A2 E3 A3 C4 E4', 'E2 B2 E3 G3 B3', 'F2 C3 F3 A3 C4', 'E2 B2 E3 G#3 B3'], .46, .20, 1.84); birds(h, S('H10')+.4, .07, .9)
gicir(W('H10', 'kurt')-.1, .6, .10); growl(S('H11')-.15, 1.3, .15); t = S('H11'); i = 0
while t < S('H13')-.2: pizz(t, ['A2', 'E3', 'F2', 'E3'][i % 4], .28); t += .42; i += 1
ip_ger(W('H12', 'yün'), .16); ip_ger(W('H12', 'bağlıyor')+.1, .24); vizz(S('H13')-.25, .4, .12); gicir(S('H13')-.1, .5, .12)
lute_arp_(S('H13'), S('H15')-.1, ['A2 E3 A3 C4 E4', 'F2 C3 F3 A3 C4'], .40, .20, 1.5); [adim(S('H13')+q, .18, -.2+.1*j) for j, q in enumerate((.1, .42, .74, 1.06))]
zarfgur(S('H14')+.2, .5, 1200, 5200, .14); zarfgur(S('H14')+.65, .3, 700, 3000, .14); pat(S('H14')+.95, .22, 140); ip_ger(W('H15', 'bağlıyor')+.1, .30); zarfgur(W('H15', 'bağlıyor')+.15, .8, 1800, 7000, .13)
e = Se('H15'); t = e+.2; i = 0
[adim(e+.35+q, .13, .3+.1*j) for j, q in enumerate((0, .2, .4, .6))]
while t < S('H16')-.75: pizz(t, 'A2' if i % 2 == 0 else 'E2', .24+.012*i, t60=.35); tick(t+.2, .10, .5); t += .40; i += 1
growl(e+1.35, 1.0, .15); ip_ger(e+1.60, .34); [(ip_ger(x, .26), zarfgur(x+.08, .5, 1800, 7000, .16)) for x in (e+2.5, e+3.2)]; growl(e+3.6, .8, .13, 38); SUS.append((S('H16')-.42, S('H16')-.14, .05))
r = S('H16')-.08; t = r; i = 0
while t < W('H18', 'kapatıyor'):
    fdrum(t, 'dum' if i % 4 == 0 else 'tek', .50 if i % 4 == 0 else .20); n_ = [('A4', 'C#5', 'E5', 'C#5'), ('D5', 'F#5', 'A5', 'F#5'), ('E5', 'G#5', 'B5', 'G#5')][(i//8) % 3][i % 4]; lute(t, n_, .28, pan=.2)
    if i % 2 == 0: pizz(t, ['A2', 'D3', 'E3'][(i//8) % 3], .34)
    t += .1525; i += 1
[adim(q, .22, 0) for q in np.arange(r+.05, Se('H16')+.6, .213)]; y = Se('H16')+.62; growl(y, 1.0, .26); ip_ger(y+.15, .4); snap(y+.38, .34); zarfgur(y+.40, .7, 1500, 7000, .18)
d = W('H18', 'kapatıyor')+.16; gicir(d-.45, .4, .12); tahta(d, 1.0, 105); pat(d, .85, 60); pad(M('A2 E3 A3 C#4'), d, DUR, gain=.12, att=.05, rel=.8, cutoff=1800); lute(d+.35, 'A4', .24); lute(d+.6, 'E4', .2)
KAZ[:] = [(0, 2.6), (S('H08'), 3.6), (S('H15'), 3.0), (S('H16')-.4, 2.2), (S('H16')-.08, 1.)]

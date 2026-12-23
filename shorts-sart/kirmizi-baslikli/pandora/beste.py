# Beklenti kurar, kutu boş çıkınca düşer; küpte halk ezgisi, dertlerde fırtına, umutta tek tel.
a = Se('C04')+.5; k = S('C06'); d = S('C08')+.25; ic = W('C08', 'içeride')-.1; e9 = S('C09'); t0 = S('C10'); u = S('C11')-.05
pad(M('D3 A3 D4 A4'), 0, a, gain=.12, att=.02, rel=.3, cutoff=2400); [bell(q, n, .15) for q, n in ((.02, 'A5'), (.55, 'D6'), (1.1, 'F6'), (1.65, 'A5'), (2.2, 'D6'))]
riser(a+.05, 1.3, .34); gicir(a, .8, .20); SUS.append((a+.98, a+1.25, .0)); kanat_ = a+1.35; [zarfgur(kanat_+.09*j, .05, 2500, 7000, .06) for j in range(8)]; pizz(Se('C05')+.35, 'D3', .3); pizz(Se('C05')+.6, 'C#3', .28)
[kagit(k+.35+.075*j, .12, .20) for j in range(9)]; lute_arp_(S('C07')-.1, d, ['D3 A3 D4 F4 A4', 'G2 D3 G3 A#3 D4'], .38, .24, 1.52); tahta(W('C07', 'kocaman')+.1, .5, 80); fdrum(S('C07'), 'dum', .4)
snap(d-.05, .34); growl(d+.1, 2.0, .34, 38); drone(['D2', 'A2', 'D#3'], d, ic, .20); [zarfgur(d+.15+.22*j, .4, 1200, 6500, .20) for j in range(9)]; [fdrum(q, 'dum', .44) for q in np.arange(d+.1, ic, .42)]
tahta(ic+.12, .8, 90); SUS.append((ic+.35, ic+.6, .1)); lute(W('C08', 'umut'), 'A4', .30); lute(W('C08', 'umut')+.45, 'D5', .26); pad(M('D3 A3 D4'), ic+.5, e9, gain=.11, att=.4, rel=.4, cutoff=1600)
lute_arp_(e9, W('C09', 'küp')-.2, ['G2 D3 G3 A#3 D4', 'D3 A3 D4 F4 A4'], .40, .22, 1.6); quill(W('C09', 'küp')-.1, W('C09', 'küp')+.35, .4); quill(W('C09', 'kutu')-.1, W('C09', 'kutu')+.4, .4); tahta(W('C09', 'kutu')+.42, .8, 110)
q = t0-.1; i = 0
while q < u-.1: tahta(q, .28, 130+12*(i % 5)); pizz(q, ['D3', 'F3', 'A3', 'D4'][i % 4], .24); q += max(.09, .30-.018*i); i += 1
SUS.append((u-.12, u+.12, .0)); pad(M('D3 A3 D4 F#4'), u+.1, DUR, gain=.15, att=.2, rel=.8, cutoff=2400); lute(u+.35, 'A4', .30); lute(u+.8, 'D5', .28); bell(u+1.2, 'A5', .16)
KAZ[:] = [(0, 1.4), (k, 1.6), (d, 1.1), (ic, 2.2), (t0, 1.5), (DUR, 1.5)]

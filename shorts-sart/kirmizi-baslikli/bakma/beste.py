# Hile seste: iki dünyanın altında aynı ayak sesi. İp çekilince adım da kesilir; Orfeus'ta sessizlik, İzanaki'de kapı; sonda adımlar geri gelir.
a0 = S('E03')-.12; son = S('E11')-.05; ck = W('E17', 'ekledim')-.15; ds = S('E20')+1.25
drone(['D2', 'A2'], 0, ck, .11); pad(M('D3 A3 D4 F4'), 0, a0, gain=.10, att=.02, rel=.5, cutoff=1500)
[pizz(q, n, .26) for q, n in ((.02, 'D3'), (.9, 'A2'), (1.8, 'D3'), (2.7, 'F3'))]; kagit(W('E02', 'iki')-.05, .6, .35)
def ayak(q, v): tahta(q, .62*v, 150); adim(q, .60*v, 0); pat(q, .34*v, 88)
[ayak(q, 1.) for q in np.arange(a0, son, .56)]
lute_arp_(S('E05')-.1, son, ['D3 A3 D4 F4 A4', 'A#2 F3 A#3 D4 F4', 'G2 D3 G3 A#3 D4', 'A2 E3 A3 C#4 E4'], .56, .16, 2.24)
bell(S('E08'), 'D5', .16); growl(S('E11'), 1.6, .16, 42); [zarfgur(S('E12')+.1+.35*j, .6, 900, 4600, .13) for j in range(2)]
pad(M('D3 A3 D4 F#4'), S('E13')-.1, S('E15')-.3, gain=.13, att=.3, rel=.4, cutoff=2200); lute(S('E13'), 'D4', .26); lute(S('E13')+.5, 'A4', .24); lute(S('E14'), 'F#4', .24)
SUS.append((S('E15')-.35, S('E16')+.70, .05)); [ayak(S('E16')+.75+.56*j, 1.25) for j in range(3)]
ip_ger(ck, .36); vizz(ck+.05, .7, .22)
SUS.append((ck+.95, S('E19')-.15, .0)); d = S('E19'); tahta(W('E19', 'kapının'), .55, 90); drone(['D2', 'G#2'], d, S('E20'), .12); gicir(d+.1, .7, .10)
ip_ger(S('E20')+.3, .22); [ayak(q, 1.1) for q in np.arange(ds, DUR-.1, .56)]; drone(['D2', 'A2'], S('E20'), DUR, .11)
KAZ[:] = [(0, 1.6), (DUR, 1.6)]

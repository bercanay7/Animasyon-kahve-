"""Bütün film için gömülü altyazı (.ass). python film_yazi.py cikti.ass   (dış izleyiciye ve kaba kopyaya; teslimde SRT ayrı)"""
import sys; from saat import *; from pilot_yazi import bol, an
if __name__ == '__main__':
    L = []
    for i in ID:
        m = SOZ[i]; q = 0; P = bol(m); T = lambda x: s0(i)+(s1(i)-s0(i))*x/len(m)
        K = KEL.get(i); kb = lambda x: max((w for w in K if w[0] <= x+1), key=lambda w: w[0])[1] if K else T(x); ks = lambda x: max((w for w in K if w[0] < x), key=lambda w: w[0])[2] if K else T(x)
        for j, c in enumerate(P): a = m.index(c[:12], q); q = a+len(c)-2; L.append([kb(a), ks(min(len(m), a+len(c)))+(.45 if j == len(P)-1 else 0), c])
    for x, y in zip(L, L[1:]): x[1] = min(x[1], y[0]-.04)
    B = '[Script Info]\nPlayResX: 1920\nPlayResY: 1080\nWrapStyle: 0\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV\nStyle: a,EB Garamond Medium,58,&H00F2FAFF,&H00140C0A,&H96000000,0,1,3.4,1.5,2,220,220,58\n[Events]\nFormat: Layer, Start, End, Style, Text\n'
    open(sys.argv[1], 'w').write(B+''.join(f'Dialogue: 0,{an(a)},{an(b)},a,{c}\n' for a, b, c in L)); print(len(L), 'parça')

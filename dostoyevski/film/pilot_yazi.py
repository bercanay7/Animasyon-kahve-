"""Pilot için gömülü altyazı (.ass): söz henüz yok, tahmini saatle. python pilot_yazi.py cikti.ass"""
import sys, re; from pilot import *
def bol(m, n=74):
    """Cümle ve virgülden böler; her parça en çok n harf."""
    o = []
    for c in re.split(r'(?<=[.?!:"])\s+(?=[A-ZÇĞİÖŞÜ"0-9])', m):
        while len(c) > n: k = max(c.rfind(', ', 0, n), c.rfind('; ', 0, n)); k = k+1 if k > 18 else c.rfind(' ', 0, n); o.append(c[:k].strip()); c = c[k:].strip()
        if o and len(o[-1])+len(c) < 34: o[-1] += ' '+c
        else: o.append(c)
    return o
def an(t): t = max(0, t); return f'{int(t//3600)}:{int(t//60)%60:02d}:{t%60:05.2f}'
if __name__ == '__main__':
    L = []
    for i in ID:
        if i != 'A01' and i[0] not in 'BC': continue
        o = O1 if i == 'A01' else O2; m = SOZ[i]; q = 0; P = bol(m)
        for j, c in enumerate(P): a = m.index(c[:12], q); q = a+len(c)-2; T = lambda x: s0(i)+(s1(i)-s0(i))*x/len(m); L.append((T(a)-o, T(min(len(m), a+len(c)))-o+(.45 if j == len(P)-1 else 0), c))
    B = '[Script Info]\nPlayResX: 1920\nPlayResY: 1080\nWrapStyle: 0\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV\nStyle: a,EB Garamond Medium,58,&H00F2FAFF,&H00140C0A,&H96000000,0,1,3.4,1.5,2,220,220,58\n[Events]\nFormat: Layer, Start, End, Style, Text\n'
    open(sys.argv[1], 'w').write(B+''.join(f'Dialogue: 0,{an(a)},{an(b)},a,{{\\fad(120,120)}}{c}\n' for a, b, c in L)); print(len(L), SURE)

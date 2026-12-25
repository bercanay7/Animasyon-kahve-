"""Seslendirme bölümleri: senaryo.md'den okunur. python bolumler.py -> metinler ve karakter sayısı.
Ton: meddah gibi sıcak, sakinleştiren, telaşsız; yalan söylerken daha neşeli. Fısıltı yok (aşağıdakiler duyar)."""
import re, os
Y = os.path.dirname(os.path.abspath(__file__))
SOZ = dict(re.findall(r'^- ([A-J]\d\db?) (.+)$', open(Y+'/../senaryo.md', encoding='utf-8').read(), re.M))
BOL = dict(s1=('A', '[calmly, reassuring]'), s2=('B', '[warmly]'), s3=('C01 C02 C03 C04 C05', '[softly]'), s4=('C06 C07 C08 C09 C10 C11', '[softly]'), s5=('D', '[warmly]'), s6=('E F', '[calmly]'), s7=('G', '[warmly]'), s8=('H', '[warmly]'), s9=('I J', '[calmly]'))
def idler(k): return [i for i in SOZ if any(i == u or (len(u) == 1 and i[0] == u) for u in BOL[k][0].split())]
def metin(k): return BOL[k][1]+' '+'\n\n'.join(SOZ[i] for i in idler(k))
if __name__ == '__main__':
    n = 0
    for k in BOL: m = metin(k); n += len(m); print('=====', k, len(m)); print(m)
    print('toplam', n, 'x 2 çekim =', 2*n)

#!/usr/bin/env python3
"""tts ile alt arasındaki anlam farkını yakalar (3 Aralık 2026; Sokrates K2 bulgusu).

Neden: Fable'ın Sokrates senaryosundaki beş engelleyicisinin üçü (yıl, zamir, kişi) `tts` ile `alt`
ayrı ayrı düzeltilirken birinin değişip ötekinin kalmasından doğdu. Seslendirme `tts`'yi, altyazı `alt`'ı okur;
ikisi ayrı şey söylerse izleyicinin %24–44'ü (altyazıyla izleyen) başka bir film görür.

Ne yapar: her segmentte iki metni karşılaştırır. Duygu etiketleri ([calmly]), noktalama, büyük-küçük harf ve
rakam ↔ yazıyla sayı farkı yok sayılır (tts sayıyı yazıyla, alt rakamla yazabilir; "1787" ↔ "bin yedi yüz seksen yedi").
Kalan sözcük farkı listelenir. Okunuş için yapılan bilinçli yazım farkları (ör. "Frankenştayn") da çıkar:
onlar elle "bilerek" diye geçilir.

Kullanım: python3 araclar/analiz/tts_alt_denetim.py PROJE/senaryo.json
"""
import json, re, sys, difflib

SAYI = set('sıfır bir iki üç dört beş altı yedi sekiz dokuz on yirmi otuz kırk elli altmış yetmiş seksen doksan yüz bin milyon milyar'.split())

def sozcukler(t):
    t = re.sub(r'\[[^\]]*\]', ' ', t).lower()
    t = re.sub(r"[^\wçğıöşüâîû'’ ]+", ' ', t)
    return [w.strip("'’") for w in t.split() if w.strip("'’")]

def sayi_mi(w):
    return w.isdigit() or re.fullmatch(r'\d+[\w]*', w) or w in SAYI or any(w.startswith(s) and len(w) - len(s) <= 4 for s in SAYI if len(s) > 2)

def segmentler(d):
    out = []
    def gez(x):
        if isinstance(x, dict):
            if 'tts' in x:
                out.append((x.get('id', '?'), x['tts'], x.get('alt', x['tts']))); return
            for v in x.values(): gez(v)
        elif isinstance(x, list):
            for v in x: gez(v)
    gez(d); return out

def main():
    d = json.load(open(sys.argv[1], encoding='utf-8'))
    n = 0
    for sid, tts, alt in segmentler(d):
        a, b = sozcukler(tts), sozcukler(alt)
        farklar = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == 'equal': continue
            sa, sb = a[i1:i2], b[j1:j2]
            if all(sayi_mi(w) for w in sa + sb): continue
            farklar.append(f"tts «{' '.join(sa)}» ↔ alt «{' '.join(sb)}»")
        if farklar:
            n += 1; print(f"{sid}: " + ' · '.join(farklar))
    print(f"\n{n} segmentte sözcük farkı (sayı yazımı hariç). Her biri ya düzeltilir ya da 'bilerek' (okunuş) diye geçilir.")

if __name__ == '__main__':
    main()

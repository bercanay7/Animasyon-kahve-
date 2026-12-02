#!/usr/bin/env python3
"""Talep kontrolü (CLAUDE.md, iş akışı 1a): YouTube Türkçe otomatik tamamlama + aramadaki ilk 10 videonun izlenmeleri.
  python3 araclar/talep/talep.py "sisifos" "dönüşüm kafka" ...
Not: ilk 10 içinde konu dışı videolar (şarkı, ürün, oyun) olabilir; öneri listesine bakarak yorumla. Ölçü kaba bir vekildir.

Doygunluk satırı (2 Aralık 2026; fikir: "yükselenlere değil, takılıp kalanlara bak" önerisi, `analiz/2026-12-02-hikaye-ve-kapak-formatlari.md`):
aramanın bütün sonuçlarından son 12 ayda yayımlananlar: sayı, izlenme medyanı ve 1.000'in altında kalanların sayısı.
Okuma: ilk 10 medyanı yüksek ama yeni videolar düşük kalıyorsa izleyici var, yer eski videolarda (doygun).
Yeni videolar da makul izleniyorsa sonradan girene yer var. Yeni video azsa ölçü sessiz kalır.
Kirlilik uyarısı (Sokrates K1 bulgusu): ilk 10'un 3 ya da fazlası aynı kanaldansa yazılır ("sokrates" = Socrates Dergi).
"""
import urllib.request, urllib.parse, json, sys, time, re
H={'User-Agent':'Mozilla/5.0','Accept-Language':'tr-TR,tr;q=0.9'}
def oner(q):
    u='https://suggestqueries-clients6.youtube.com/complete/search?client=youtube&ds=yt&hl=tr&gl=tr&q='+urllib.parse.quote(q)
    t=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=15).read().decode('utf-8','replace')
    m=re.search(r'\((.*)\)\s*$',t,re.S); d=json.loads(m.group(1))
    return [x[0] for x in d[1]]
def ara(q):
    u='https://www.youtube.com/results?hl=tr&gl=TR&search_query='+urllib.parse.quote(q)
    t=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=20).read().decode('utf-8','replace')
    m=re.search(r'var ytInitialData = (\{.*?\});</script>',t,re.S)
    if not m: return []
    d=json.loads(m.group(1)); out=[]
    def gez(o):
        if isinstance(o,dict):
            if 'videoRenderer' in o:
                v=o['videoRenderer']; vc=v.get('viewCountText',{}).get('simpleText','')
                n=re.sub(r'[^\d]','',vc); out.append((int(n) if n else 0, v.get('publishedTimeText',{}).get('simpleText',''), (v.get('ownerText',{}).get('runs') or [{}])[0].get('text','')))
            for x in o.values(): gez(x)
        elif isinstance(o,list):
            for x in o: gez(x)
    gez(d); return out
for q in sys.argv[1:]:
    try: s=oner(q)
    except Exception as e: s=['HATA '+str(e)[:40]]
    try: hep=ara(q)
    except Exception as e: hep=[]
    if not hep:  # sayfa boş döndü (YouTube bazen sonuçsuz sayfa veriyor): sıfır değil, ölçülemedi
        time.sleep(2)
        try: hep=ara(q)
        except Exception: hep=[]
    if not hep:
        print(f"{q:22s} öneri {len(s):2d} | arama ÖLÇÜLEMEDİ (sayfa boş döndü; tekrar çalıştır) | {' / '.join(s[:6])}"); time.sleep(0.6); continue
    v=sorted([x[0] for x in hep[:10]],reverse=True); med=v[len(v)//2] if v else 0
    yeni=sorted(n for n,t,_ in hep if re.search(r'(saniye|dakika|saat|gün|hafta|ay) önce',t))
    print(f"{q:22s} öneri {len(s):2d} | ilk10 en çok {v[0] if v else 0:>10,} medyan {med:>9,} | {' / '.join(s[:6])}")
    from collections import Counter
    kanal,adet=Counter(k for _,_,k in hep[:10]).most_common(1)[0]
    if adet>=3: print(f"{'':22s} DİKKAT: ilk 10'un {adet}'i aynı kanaldan ({kanal}); arama başka bir şeyle kirlenmiş olabilir")
    if yeni: print(f"{'':22s} son 12 ay: {len(yeni)} video, medyan {yeni[len(yeni)//2]:>9,}, 1.000 altı {sum(n<1000 for n in yeni)}")
    else: print(f"{'':22s} son 12 ay: yeni video yok")
    time.sleep(0.6)

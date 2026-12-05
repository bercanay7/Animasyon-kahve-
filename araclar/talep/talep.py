#!/usr/bin/env python3
"""Talep kontrolü (CLAUDE.md, iş akışı 1a): YouTube Türkçe otomatik tamamlama + aramadaki ilk 10 videonun izlenmeleri.
  python3 araclar/talep/talep.py "sisifos" "dönüşüm kafka" ...
Not: ilk 10 içinde konu dışı videolar (şarkı, ürün, oyun) olabilir; öneri listesine bakarak yorumla. Ölçü kaba bir vekildir.

Doygunluk satırı (2 Aralık 2026; fikir: "yükselenlere değil, takılıp kalanlara bak" önerisi, `analiz/2026-12-02-hikaye-ve-kapak-formatlari.md`):
aramanın bütün sonuçlarından son 12 ayda yayımlananlar: sayı, izlenme medyanı ve 1.000'in altında kalanların sayısı.
Okuma: ilk 10 medyanı yüksek ama yeni videolar düşük kalıyorsa izleyici var, yer eski videolarda (doygun).
Yeni videolar da makul izleniyorsa sonradan girene yer var. Yeni video azsa ölçü sessiz kalır.
Outlier satırı (5 Aralık 2026; [K6] "izlenme ÷ kanal ortancası", `analiz/2026-12-05-hook-kutuphanesi.md`):
ilk 10'daki her videonun izlenmesi, kanalının son ~30 uzun videosunun izlenme ortancasına bölünür.
Okuma: ortanca ≥ 3x ve küçük kanalda (< 100 B abone) ≥ 3x video varsa konu kanalı taşıyor; ilk 10 medyanı yüksek ama
ortanca ~1x ise izlenmeyi büyük kanallar getirmiş. Ölü kanalda (son videoları düşük) tek video binlerce kat çıkabilir: tek değere değil ortancaya bak.
İsteğe bağlı: yalnız --outlier verilirse çalışır (sorgu başına ~10 istek, ~5 sn). Dış bir fikirden gelen bilgi satırıdır; iş akışının ölçütü değil (kullanıcı, 5 Aralık).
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
                n=re.sub(r'[^\d]','',vc); r=(v.get('ownerText',{}).get('runs') or [{}])[0]
                out.append((int(n) if n else 0, v.get('publishedTimeText',{}).get('simpleText',''), r.get('text',''), r.get('navigationEndpoint',{}).get('browseEndpoint',{}).get('browseId','')))
            for x in o.values(): gez(x)
        elif isinstance(o,list):
            for x in o: gez(x)
    gez(d); return out
def sayi(t):
    """'3,8 B' -> 3800, '1,2 Mn' -> 1200000, '12.345 görüntüleme' -> 12345"""
    m=re.match(r'^([\d.,]+)\s*(B|bin|Mn|milyon|Mr|milyar)?\b',t.replace('\xa0',' ').strip())
    if not m: return None
    k={'B':1e3,'bin':1e3,'Mn':1e6,'milyon':1e6,'Mr':1e9,'milyar':1e9}.get(m.group(2))
    return int(float(m.group(1).replace('.','').replace(',','.'))*k) if k else int(m.group(1).replace('.','').replace(',',''))
_KANAL={}
def kanal_olcu(cid):
    """Kanalın son ~30 uzun videosunun izlenme ortancası ve abone sayısı (outlier puanının paydası)."""
    if not cid: return None
    if cid in _KANAL: return _KANAL[cid]
    sonuc=None
    try:
        u='https://www.youtube.com/channel/'+cid+'/videos?hl=tr&gl=TR'
        t=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=20).read().decode('utf-8','replace')
        d=json.loads(re.search(r'var ytInitialData = (\{.*?\});</script>',t,re.S).group(1))
        izl=[]
        def gez(o):
            if isinstance(o,dict):
                if 'lockupViewModel' in o:
                    for c in re.findall(r'"content": "([^"]{1,30})"',json.dumps(o['lockupViewModel'],ensure_ascii=False)):
                        if re.match(r'^[\d.,]+(\s*(B|Mn|Mr))?(\s*görüntüleme)?$',c.replace('\xa0',' ').strip()):
                            n=sayi(c)
                            if n is not None: izl.append(n); break
                    return
                if 'videoRenderer' in o:
                    n=sayi(o['videoRenderer'].get('viewCountText',{}).get('simpleText',''))
                    if n is not None: izl.append(n)
                    return
                for x in o.values(): gez(x)
            elif isinstance(o,list):
                for x in o: gez(x)
        gez(d.get('contents',{}))
        h=json.dumps(d.get('header',{}),ensure_ascii=False).replace('\\u00a0',' ').replace('\xa0',' ')
        m=re.search(r'([\d.,]+\s*(?:bin|milyon|milyar|B|Mn|Mr)?)\s*abone',h)
        abone=sayi(m.group(1)) if m else None
        if izl:
            izl.sort(); sonuc=(izl[len(izl)//2], len(izl), abone)
    except Exception: sonuc=None
    _KANAL[cid]=sonuc; time.sleep(0.3); return sonuc
def outlier_satiri(hep):
    """[K6] outlier puanı = video izlenmesi / kanalın son videolarının ortancası. Konu mu taşıyor, kanal mı?"""
    puan=[]
    for n,_,ad,cid in hep[:10]:
        k=kanal_olcu(cid)
        if k and k[0]>0 and k[1]>=5: puan.append((n/k[0],n,ad,k[0],k[2]))
    if not puan: return 'outlier: ölçülemedi'
    puan.sort(reverse=True)
    guclu=[p for p in puan if p[0]>=3]
    kucuk=[p for p in guclu if p[4] is not None and p[4]<100_000]
    ort=sorted(p[0] for p in puan)[len(puan)//2]
    en=(kucuk or puan)[0]; ab=f"{en[4]:,} abone" if en[4] else "abone ?"
    etiket='en güçlü küçük kanal' if kucuk else 'en güçlü'
    return (f"outlier (ilk 10, {len(puan)} ölçüldü): ortanca {ort:.1f}x | ≥3x {len(guclu)} video, "
            f"bunların küçük kanalda (<100 B abone) {len(kucuk)} | {etiket} {en[0]:.1f}x ({en[2][:24]}, {en[1]:,} izl., kanal ortancası {en[3]:,}, {ab})")
OUTLIER='--outlier' in sys.argv
for q in [a for a in sys.argv[1:] if a!='--outlier']:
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
    yeni=sorted(n for n,t,*_ in hep if re.search(r'(saniye|dakika|saat|gün|hafta|ay) önce',t))
    print(f"{q:22s} öneri {len(s):2d} | ilk10 en çok {v[0] if v else 0:>10,} medyan {med:>9,} | {' / '.join(s[:6])}")
    from collections import Counter
    kanal,adet=Counter(x[2] for x in hep[:10]).most_common(1)[0]
    if adet>=3: print(f"{'':22s} DİKKAT: ilk 10'un {adet}'i aynı kanaldan ({kanal}); arama başka bir şeyle kirlenmiş olabilir")
    if yeni: print(f"{'':22s} son 12 ay: {len(yeni)} video, medyan {yeni[len(yeni)//2]:>9,}, 1.000 altı {sum(n<1000 for n in yeni)}")
    else: print(f"{'':22s} son 12 ay: yeni video yok")
    if OUTLIER: print(f"{'':22s} {outlier_satiri(hep)}")
    time.sleep(0.6)

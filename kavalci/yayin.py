"""zaman.json'dan kavalci.tr.srt ve yayin.md üretir: python yayin.py"""
import json, re, os
K = os.path.dirname(os.path.abspath(__file__)); J = json.load(open('/tmp/claude-0/s/168265060195/scratchpad/kaval/veri/zaman.json')); Z, W, AN, B, SOZ, NOTA, SON = [J[k] for k in ('Z', 'W', 'AN', 'B', 'SOZ', 'NOTA', 'D')]
sa = lambda t: f'{int(t//60)}:{int(t%60):02d}'
def ts(t): q = int(round(max(0, t)*1000)); return f'{q//3600000:02d}:{q//60000 % 60:02d}:{q//1000 % 60:02d},{q % 1000:03d}'
BAGLI = set('ki da de için gibi kadar var yok eder etti edip oldu olur mi mı mu mü bile ile diye dedi'.split()); ACIK = set('bir ya en daha o bu şu her hiç çok iki üç dört ne ilk tek ve ama kendi bütün'.split())
def ikiye(x):
    if len(x) <= 42: return x
    def bedel(k): l, r = x[:k].split()[-1], x[k+1:].split()[0]; t = lambda w: w.strip('.,?!…:').lower(); return abs(k-len(x)/2)+(14 if t(r) in BAGLI else 0)+(12 if t(l) in ACIK else 0)-(8 if l[-1] in ',.:?!' else 0)+(200 if max(k, len(x)-k-1) > 42 else 0)
    k = min((q.start() for q in re.finditer(' ', x)), key=bedel); return x[:k]+'\n'+x[k+1:]
def yazili(w):
    """okunan söz -> yazılacak söz (sayılar rakamla)"""
    o = [list(q) for q in w]; m = ' '.join(q[0] for q in o)
    for oku, yaz in (('Bin iki yüz seksen dört', '1284'), ('Yirmi altı', '26')):
        n = len(oku.split())
        for i in range(len(o)-n+1):
            if ' '.join(q[0] for q in o[i:i+n]) == oku: o[i:i+n] = [[yaz, o[i][1], o[i+n-1][2]]]; break
    return o
def srt():
    L = [[NOTA['k1'][0], 2.2, '(Sağdan bir kaval sesi)']]
    for i, w in W.items():
        w = yazili(w); m = [q[0] for q in w]; b = 0
        for j, q in enumerate(m):
            u = len(' '.join(m[b:j+1])); kal = len(' '.join(m[j+1:]))
            if j == len(m)-1 or (q[-1] in '.?!' and u > 14 and kal > 10) or (q[-1] in ',:' and u > 34 and kal > 12) or (u > 62 and kal > 14): L.append([w[b][1], w[j][2], ' '.join(m[b:j+1])]); b = j+1
    L += [[NOTA['oyun2'][0], NOTA['oyun2'][0]+2.6, '(Kaval. Çocuk sesleri birer birer kesiliyor.)'], [AN['sus']+.6, AN['sus']+4., '(Sessizlik)'], [NOTA['k6'][0], NOTA['k6'][4]+1.2, '(Sağdan bir kaval sesi)']]; L.sort(); o = []
    for i, (a, b, x) in enumerate(L): n = L[i+1][0] if i+1 < len(L) else SON; b = min(max(b+.25, a+1., a+len(x)/16.), n-.04); o.append(f'{i+1}\n{ts(a)} --> {ts(b)}\n{ikiye(x)}\n')
    open(K+'/kavalci.tr.srt', 'w', encoding='utf-8').write('\n'.join(o)); return len(o)
BOL = [('A', 'Sağdan geliyor'), ('B', 'Bildiğimiz masal'), ('C', 'Fareler nereden çıktı?'), ('D', 'En eski metin'), ('E', 'Anneler'), ('F', 'O gün ne oldu?'), ('G', 'Fareler niye eklendi?'), ('H', 'Müzik çalınmayan sokak'), ('I', 'Son satır')]
if __name__ == '__main__':
    n = srt(); bol = '\n'.join(sa(B[i])+' '+a for i, a in BOL)
    open(K+'/yayin.md', 'w', encoding='utf-8').write(f'''# Fareli Köyün Kavalcısı: yayın paketi

> Spoiler: açıklamanın "Notlar" bölümü filmin sırrını söyler.

**Süre:** {sa(SON)} · **Altyazı:** `kavalci.tr.srt` ({n} satır)

## Başlık
- **Asıl:** Fareli Köyün Kavalcısı'nda Fare Yoktu
- **Yedek:** Fareli Köyün Kavalcısı: 130 Çocuk Nereye Gitti?
- **Yedek:** 130 Çocuk Bu Sesin Peşinden Gitti

## Açıklama
```
1284 yazında, Almanya'nın Hameln kasabasında 130 çocuğun bir kavalın peşinden gittiği yazılı.
Masalı biliyoruz: fareler, kaval, ödenmeyen para. Ama en eski metinde fare yok.
Kulaklığın varsa tak.

Bölümler
{bol}

Kaynaklar
Lüneburg yazması (Ratsbücherei Lüneburg, Theol. 2° 25), sona eklenmiş Latince not, yaklaşık 1430-1450. Ekrandaki Latince sözler bu nottan.
Heinrich Spanuth, Der Rattenfänger von Hameln. Vom Werden und Sinn einer alten Sage, 1951 (Vikipedi ve ikincil yayınlar üzerinden).
Froben Christoph von Zimmern, Zimmerische Chronik, yaklaşık 1559-1565 (Barack baskısı, cilt III, 1881): farelerin geçtiği ilk anlatım. Ekrandaki eski Almanca satır buradan.
Johann Weyer, De praestigiis daemonum, 1577 baskısı; aktaran Eliza Gutch, "The Pied Piper of Hamelin", Folk-Lore 3, 1892: müzik çalınmayan sokak.
Grimm Kardeşler, Deutsche Sagen, 245. anlatı: gelin alayı.
Jürgen Udolph, Niedersächsisches Jahrbuch für Landesgeschichte 69, 1997: göç açıklaması.
Augustin von Mörsperg'in 1592 çizimi: kavalcının kırmızı, beyaz, yeşil elbisesi.

Görüntüler
Film, 13. yüzyılın kurşunlu renkli camları gibi yapıldı. Bütün figürler bu film için çizildi; cam, kurşun ve ışık kodla hesaplandı. Müzik bu film için yazıldı. Anlatım ve bazı efektler yapay zekâ sesi (ElevenLabs).

Notlar (izledikten sonra oku)
En eski metin olaydan yaklaşık 150 yıl sonra yazılmış; o gün gerçekten ne olduğunu kimse bilmiyor.
Göç, bugün en çok kabul gören açıklama, ama kanıtlanmış değil.
"Bence" diye başlayan yer benim yorumum.
Dekan Johann von Lüde'nin annesinin yaşı, araştırmacı Spanuth'un tahmini (10-14). Kavalı duyup duymadığı yazmıyor.
Kız, filmin başından sonuna kadar solda. Dönüp bakabilirsin.
```

## Sabit yorum
```
Kızı ilk nerede fark ettin? Dakikasını yaz.
```

## Etiketler
fareli köyün kavalcısı, kavalcı masalı, hameln, 130 çocuk, masalların gerçek hikayesi, grimm masalları, orta çağ, gizemli olaylar, tarihin gizemleri, masal, mitoloji hikayeleri, zaman kuryesi

## Kapaklar
- Asıl: `kapak/kapak_A.jpg` · İkinci: `kapak/kapak_B.jpg`. İkisi YouTube'un "Test ve karşılaştır" aracına konabilir.

## Yükleme adımları
1. Studio → Oluştur → Video yükle: "Kavalci - YouTube (1080p)" dosyası. Başlığı ve açıklamayı yapıştır.
2. Küçük resim: "Test ve karşılaştır" ile iki kapağı koy; test istemezsen "kapak A".
3. Oynatma listesi: Mitoloji ve Felsefe. Kitle: çocuklara özel değil.
4. Daha fazla göster: "Yapay zeka kullanımı": **Hayır**. Gerçekçi görüntü yok, kimsenin sesi taklit edilmiyor; yapay ses açıklamada yazılı. Etiketleri yapıştır. Video dili Türkçe, kategori Eğitim.
5. Altyazı: Türkçe → Dosya yükle → Zamanlamalı → "Kavalci - altyazi.tr.srt". Otomatik altyazı gelirse silme.
6. **Bitiş ekranı koyma.** Son beş saniye filmin parçası: ekran karanlık, solda kız var.
7. Görünürlük: planla, gün ve saat senin. Yayınlanınca sabit yorumu yaz ve sabitle.
'''); print(n, 'altyazı', sa(SON)); print(bol)

# Katalog: eldeki levhalar, parçalar, işlevler

Koordinat: `levha('levha')` dünyası gerçek levhanın pikseli (resmin içi 700..3870 x 700..4075); baskılar (156v, 162v, 164v, 166r, 170r, 178r) 1x baskı pikseli (~1055x1412). Geniş plan için `cerceve.genis(ad, kam)`: aynı kam, uzaklaşınca çerçeveli hâli.

## levha: at ve karnı

**Zeminler**
- `ic (atın içi)`: Kendi dünyası 1920x1080 birim. Tahta karın, kapağın dört kenarından sızan ışık, dokuz adam (istenen yedi sekizdi; dokuzuncusu arkada, küçük). — Bütün kare kam=(960,540,1). Gözlerin ortası: suclu 1290,632 · asker 596,606 · usta 280,584 · reis 1672,560 · bitias 556,292 · genc 846,350 · basli 1150,322 · yarali 1452,312 · kaptan 1004,470. Kapak köşeleri 812,836 / 1098,828 / 1200,990 / 716,1002. Aralıktan dışarı çıkış: (965,832), z=26'ya kadar bakıldı. Kılıcın kabzası 1012,1022. Yüzlere en çok z=2'de baktım.
- `levha üstünde at`: Özgün levha + at(). Atın dışındaki mızrak sapı levhada boyalı kalır. — Bütün at (1890,3010,.57) · yüz (1720,2500,2.4) · iki göz tam ekran (1745,2370,8) · kapak (2010,3030,3.6) · sağrı ve mızrak (2260,2700,2.6). Bize bakarken yakın bebeğin ortası 1692.3,2361.7, uzak bebeğin 1810.1,2379.6; gözün içine girişin hedefi bu. Mızraksız ya da yer değiştirmiş at için levha_z gerekir; baktığımda piramidi henüz yoktu.

**Parçalar**
- `l_at`: Bütün at, 2x. Mızrak, karnına değen el ve şapkanın örttüğü sağrı silinip mine ve taramayla tamamlandı; kapak kapalı. — Mil 1800,3870 (ön ayakların arası). Gövde sola dönük, yüz üç çeyrek sağa. Kapladığı yer x 1356-2376, y 2131-3934. Gözler: yakın 1702,2365, uzak 1820,2380. Gövdeye en çok z=2,6'da baktım, çok ötesi yumuşar.
- `l_at_bas`: Baş ve kulaklar, 8x, özgün bakışlı gözler içinde — Mil ense 1612,2290. Tek başına koyma, at() ya da at_yuz() ile çiz.
- `l_at_govde`: Başsız at, 2x; boynun arkası tamamlanmış — Mil 1800,3870. Boyun yakınında üstüne l_at_boyun (4x, mil ense) gelir; at() bunu kendisi yapar.
- `l_at_ard`: Özgün levhada başın arkasındaki giysi ve toprak (uydurma dolgu) — Yalnız at(..., ard=True) içinden kullan; tek başına kenarı ve içi çirkin.
- `l_at_delik`: Kapağın yeri: simsiyah açıklık, kenarında tahta kalınlığı, 4x — Mil 2004,2937. Köşeler: 1908,2964 / 2102,2916 / 2097,3088 / 1844,3171.
- `l_kapak`: Kapalı kapak, iki halkasıyla, 8x — Mil 2004,2937. Açılırken yerine l_kapi (halkasız), l_halka ve l_kapak_ic (tahta iç yüz) girer; kapak() yönetir.
- `l_mizrak`: Bütün mızrak, 3x. DOSYA BENİM DEĞİL: portre_kes.py 21:06'da benimkinin üstüne yazdı. — Onunkini bıraktım, çünkü l_laokoon_kol ile aynı mızrak. Mili sapın ortasında (2570,2391). Uç 2134,2874, kök 3104,1800. Görevdeki 2200,2790 ucun gövdesi. Ucundan yerleştirmek için at_kapak.mizrak() kullan.
- `l_el`: Karna değen el, 8x — Mil bilek 2164,3184. İşaret parmağı sola, 2086,3193'e uzanır. l_at'ta bu el yok.
- `i_* (suclu, asker, bitias, yarali, reis, usta, genc, basli, kaptan) + i_b_* + i_pala + i_zemin`: Atın içindeki dokuz adamın gözsüz yüzleri, beş gövde, kılıç, tahta karın — Yalnız ic.ic() kullanır, elle koyma.

**İşlevler**
- Hepsi /tmp/claude-0/s/168265060195/scratchpad/truvawt/truva/film/ altında.
- at.py: from at import *; yer = at(K, kam, x, y, sc, rot, bakis=SOL, kirp=0, bas=-.1, ac=0, gozler=0). Atın tamamı tek çağrıda. bas: başın dönmesi, - yukarı, + aşağı, sınır ±.12. ÖZGÜN levhada at kendi yerindeyken bas oynuyorsa ard=True ver. yer((x,y)) atın üstündeki noktanın yeni dünya yerini verir.
- at_goz.py: at_yuz(K, kam, bakis=SAG|SOL|BIZ|(bx,by), kirp=0..1). bakis -1..1 (sağ +, aşağı +); özgün bakış SAG=(.6,.3). bebek(bakis,'a'|'b') bebeğin ortasını verir ('a' yakın göz).
- at_kapak.py: kapak(K, kam, ac=0..1, gozler=0..1, bakis=(-.6,.2)). Üstteki halkalardan yukarı açılır, açıklıkta dört çift göz belirir. mizrak(K, kam, ux, uy, rot): ucu (ux,uy)'ye oturur, rot uç çevresinde titreme.
- ic.py: F = ic.ic(t, olay=[(0,'dinle'),(ses+.10,'suclu'),(t2,'biz')], ses=1.62, isik=1, serit=1, aci=None, karanlik=0, salla=1, kam=(960,540,1)); BGR float döner, sonra bitir(F, i). ses: kılıcın kapağa çarptığı an (.20 sn önce düşmeye başlar). karanlik=1: yalnız göz akları. salla=0: at durunca. Hedef 'kapak', bir adamın adı ya da (x,y) de olabilir.
- Açılış önerisi: karanlik 1'den 0'a, ses gelmeden en çok .3'e insin; .8'de dönen gözler telefonda zayıf okunuyor, 0'da açık.
- Gözler ortak goz() ile değil ic.boya_goz ile çizildi: fırça çizgisi, kapak kıvrımı ve burun yönü için.
- Süre: ic karesi yaklaşık 1-2,5 sn işlemci. At gözü yakında, bakış değişen karede 0,3-1,3 sn; bakış aynıysa saklanır.
- Üretim: at_yap.py (maske, temiz, tara, bas8, bas, govde, kapak, el, ard), ic_buyut.py, ic_yuz.py, ic_beden.py, ic_zemin.py, at_firca.py.
- Ortak kes.py'deki tabaka() OpenCV 5'te yazı satırında düşüyor; yerine at_tabaka.py yazdım.

**Zayıf yerler (kadraja sokma ya da küçük tut)**
- Atın içi gerçek Limoges minesi gibi durmuyor: yüzlerin yumuşak gri ışığı dijital resme kaçıyor. Kompozisyon ve bakışlar çalışıyor, malzeme hissi hedefin altında. Klasörde ic2_boya.py ile yeni bir içerisi yapılıyor; s_A.py, ic2.py varsa onu, yoksa benimkini kullanıyor.
- Arkadaki adamların gövdesi karanlıkta kayboluyor. Üçüne yaka boyadım, yine de küçük boyda havada duran baş gibi okunabilir.
- İki adam sarıklı, kılıç kıvrık (pala). Levhalardan geliyor ama bunlar Akha askeri; HASSASIYET açısından merkez karar vermeli.
- Atın gözleri özgün çizgi izlenerek yeniden boyandı; özgününden daha koyu ve temiz. Çıplak levhadan at_yuz'a aynı planda geçilirse göz sıçrar: planın ilk karesinden başlayarak at() ya da at_yuz kullan.
- Sağrıda ve arka bacakta tamamlanan tarama özgününden seyrek ve düzenli; z=2,6'da dikkatli bakan görür.
- Göğüsteki birkaç siyah nokta levhanın kendi lekesi, silmedim.
- Bakmadıklarım: sasir, ASAGI ve YUKARI bakışları, tek göz kırpma, golge, isikla() ile birlikte görünüm. Hareketi yalnız duran karelerde ve 360p kare şeridinde gördüm, video olarak izlemedim.
- Çalışırken makinede bellek bitti ve bir süreç öldürüldü. Benim dosyalarım tam; başka birinin işi yarım kalmış olabilir.

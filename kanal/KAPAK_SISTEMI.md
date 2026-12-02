# Kapak sistemi (27 Kasım 2026)

Kullanıcı "tek bir kapak sistemimiz olsun" dedi ve tasarımı başkana bıraktı. Başkanın ilk önerisi (her kapağa köşe rozeti: kanal avatarı) kendi eleştirisinde ve bağımsız bir gözden geçiricide **reddedildi**:
- Akışta avatar zaten başlığın yanında görünüyor. Telefonda rozet 10–15 px'lik bir nokta; 579 aboneli kanalın logosunu kimse tanımıyor.
- Koyu kapaklarda altın daire ikinci parlak leke olur ve "tek odak" kuralını çiğner.
- Yazının yerine göre köşe değiştirmek zorunda kaldı; değişen rozet sistem değildir.
- Bazı kapaklarda yazıya ya da seri etiketine bindi (Mary A, Medici).

## Neden farklı kanallar gibi görünüyoruz?
Fark üsluptan değil, yazıdan ve yerleşimden geliyor. Gravür, vazo ve ağaç baskı gibi her videonun ayrı üslubu kanalın imzasıdır.
- Üç yazı ailesi var:
  - altın degrade serif: Sisifos, Prometheus, Medici, Şarlken;
  - kırmızı slab: Abdülhamid;
  - fildişi Bebas: Milton'dan bu yana.
- En aykırı kapak Orfeus: doygun mavi-turuncu, karikatür yüz, sarı yazı.
- Yazı kapakların yarısında solda, yarısında sağda; vurgu rengi her videoda başka.

## Kurallar (yeni kapaklarda zorunlu)
1. **Yazı solda ve üstte, figür sağda.** Sağ alt köşe süre rozetine kalır. Yazının kenarı değişmez.
2. **Yazı:** Bebas Neue, fildişi `#F3EAD7` (açık zeminde lacivert `#101B33`), en fazla 2 satır ve 2–4 kelime. Yalnız tek kelime vurgu renginde olur.
3. **Tek vurgu rengi:** yazının vurgusu, görüntüdeki tek renkli nesneyle aynı renktir (Mary'nin kırmızısı, Lale'nin lalesi, Çernobil'in çayı). Böyle bir nesne yoksa altın `#E2B04F` kullanılır.
4. **Kapak filmin üslubundan gelir; karenin en parlak noktası odaktaki nesnedir.** (3 Aralık'ta değişti; önceki metin: "Zemin bastırılmış: lacivert, sepya ya da gri. Doygun ya da karikatür palet kullanılmaz.")
   - Neden değişti: "doygun palet yok" maddesi veriden değil, Orfeus kapağının aykırılığından çıkmıştı. Orfeus'un asıl sorunu doygunluk değil, filmde olmayan karikatür yüz ve sarı yazıydı (kapak filmin üslubundan sapmıştı). Madde vazo üslubuyla da çelişiyordu: Narkissos kapağı turuncu vazo, doygunluğu %74. Sisifos (en çok tıklanan) bu kuraldan önce, doygun vazo üslubuyla yapılmıştı.
   - Kalan: zemin odaktan sönük olur (tek odak kuralı), vurgu rengi tek kalır (kural 3), kapakta filmde olmayan bir çizim dili kullanılmaz.
   - Doygun mu sakin mi sorusu artık bir **test sorusudur**: rakip akış testi (`araclar/kapak/rakip_akis.py`) aramadaki kapaklara göre hangisinin ayrıştığını gösterir. Mitoloji aramasında rakipler turuncu-sepya (sakin kapak ayrışır); Stanford aramasında rakipler doygun (bizimkiler en sakin).
5. **Yazı tek bir çelişki söyler ve cevabı saklar.** Açık kazanan iki test de bu kalıptaydı: "NEDEN GÜLÜYOR?" %62,5 ve "ANLADI. YİNE DE GİDEMEDİ." %61.
6. **Tekrar eden öğe logo değil, düzenin kendisidir:** aynı kenar, aynı yazı, tek renk. Rozet, çerçeve ya da şerit eklenmez.

## Yayımlanmış videolar
- Sisifos'a dokunulmaz: hâlâ havuz taşıyan tek video ve A/B testinin galibi.
- Testi süren kapaklara (Narkissos, Mary Stuart) test bitmeden dokunulmaz.
- Yeniden yapılabilecekler: önce Orfeus, sonra istenirse Abdülhamid. Şarlken ve Medici kendi seri düzenleriyle kalabilir. Toplam iş bir saati geçerse bırakılır; o emek yeni videonun paketine harcanır.

## Beklenti
Kapak sistemi gösterim sorununun küçük bir parçasıdır. Tıklama oranı zaten medyanın üstünde. Asıl kaldıraçlar şunlardır (`analiz/2026-11-27-marka-altyapi.md`):
- şerit ve dizi;
- videolar arası bağlantı;
- ana sayfa sekmesi;
- konu dışı Shorts üretmemek.

- **Test gözlemi (30 Kasım, iki video; kural değil):** eylem ya da bedel söyleyen yazı, yer gösteren yazıyı geçti: Narkissos "ANLADI. YİNE DE GİDEMEDİ." %61 / "O BENİM" %38; Dorian "BİRKAÇ CÜMLE YETTİ" %59 / "GERÇEK YÜZÜ BURADA" %40 (48. saat, testler sürüyor). Üçüncü videoda da görülürse kapak yazısı kuralına girer.

# Cem Sultan: üretim planı
- **Durum (23 Aralık):** kaynak dosyası, senaryo v7 ve seslendirme hazır (kör okuma 6,5 → 7,5 → 8; olgu denetimi yapıldı). Kaba dizilim 10:53. Seçilen çekimler `vo/secim.json`; ses kullanıcının onayını bekliyor.
- **Başlık:** Cem Sultan 13 Yıl Neden Esir Kaldı? · **Kapak yazısı:** ÇIKMASIN DİYE ÖDEDİ (kör okuma bekliyor).
- **Merak sorusu:** "Sebep ne?" (Cem'in kendi dizesi). Cevap olayla verilir: esirken herkese para getiriyor (5. bölüm), ölünce de (7. bölüm). Hüküm açık kalır: merhamet mi, yetişememek mi?
- **Kullanıcının gözüyle okuma tahmini (sormadan önce):** göz ağabey Bayezid'de ve parayı alanlarda, Cem'in dramında değil; bedel başkasına ödetiliyor (oğul Oğuz); rahatsız eden "kimse kötü değil, herkes işini yapıyor" (kurye de).
- **Riskler:** papa ve din sahnesi siyasi tutulur, karşılaştırma yok · çocuk ölümü gösterilmez, yalnız kâğıt · parmaklık önünde yüz ve sarıklı figür `HASSASIYET.md` ile taranır · Cem'in yüzü kendi modelimiz.

## Görüntü fikri (23 Aralık)
Film, Cem öldükten 20 ay sonra basılan kitabın (Caoursin, Ulm 1496) tahta baskı dünyasında geçer. Kitap bizim sahnelerimizi zaten resimlemiş: kaçış, gemi, Rodos'a varış, **sofra**, yazıcının kendisi. Dünya siyah çizgi ve kâğıttır; içinde iki renk vardır: **altın** (parmaklık, bizim üç boyutlu paralarımız) ve **mühür kırmızısı** (Oğuz'un kâğıdı). Kitabın susup resim vermediği yer (kule, Roma, Napoli) aynı elden çıkmış parçalarla kurulur; başka üslup girmez.
- Kurye çizilmez: gölgesi, eli, iki katırı görünür.
- Oğuz çizilmez: yalnız kâğıt ve boş yer.
- Bayezid haberi alırken arkadan görünür.

## Pilot (23 Aralık): ilk 70 saniye
- Motor `film/motor.py` + `film/pilot.py` (cv2/numpy; sayfa taramasından mürekkep ayrılır, kâğıda yeniden basılır), ses `film/ses.py`. Çizim 4 süreçle ≈ 5 dakika.
- Taze göz (yalnız durağan kareler): 6,5/10; "yüzler ve altın fikri 8, ara sahneler 5". Düzeltilen: kılıcın boğazda durması, kuryenin mızraklı gölgesi, katır ve mektupta tek kadraj, adsız kişiler, testere dişi yırtık. Merkezin yakaladığı: Selçuk Hatun'un başına inen duvar çizgisi asılı insan okunuyordu.
- **Bütün film için ders:** on dakika boyunca hep aynı bej ve yakın yüz yorar. Çözüm: Oğuz'un emri ve ölüm **ters baskı** (siyah zemin, beyaz çizgi); kule ve deniz geniş plan; bölüm başına bir farklı kâğıt tonu; hiçbir kadraj 5 saniyeyi geçmez.

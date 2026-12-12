[sahne.html](file:///tmp/claude-0/neon_cizim/calisma/sahne.html) dosyası tüm teknik sözleşme ve görsel üslup kurallarına uygun olarak tek dosya halinde oluşturuldu.

### Katman Yapısı (Arkadan Öne)
1. **Gök, Yıldızlar ve Ay (`drawSkyAndMoon`)**: Üstte koyu kahve/bordo (`#1B0A06`), ufka doğru sıcak kor/terrakota (`#7B2F18`) gradyanı; düşük paralakslı 95 tohumlu yıldız ve açılışta keten/kâğıt dokusuyla önbelleğe alınmış sağ üstteki büyük soluk fildişi ay diski.
2. **İki Kat Uzak Sıradağ (`drawDistantMountains`)**: Kamera yaklaşmasına (dolly-in) `0.26` ve `0.52` paralaks katsayılarıyla tepki veren iki koyu kızıl-kahve dağ silueti.
3. **Ön Plan Tepe (`drawMainHill`)**: Sonsuz türevlenebilir asimetrik S eğrisi (`hillY`), neredeyse siyah gövde dolgusu, tepe içine kırpılmış 9 eğrisel jeolojik tabaka (strata) çizgisi, yüzey çakılları ve sırt boyunca ince sıcak kenar ışığı çizgisi.
4. **Dev Kaya (`drawBoulder`)**: Fourier armonileriyle oluşturulmuş organik siluet, krem/fildişi tonlama, koyu kontur, kayayla birlikte dönen (`theta = theta0 + ilerleme / R`) çatlaklar/pürüzler/kil lekeleri ve ışık yönüne göre sol-alt gölge tarafında kalan kesikli paralel tarama çizgileri.
5. **Sisifos ve Toz Parçacıkları (`drawGreek*`, `drawDustAndGravel`)**: Arka bacak → arka kol → gövde/kısa pilili tunik/terrakota kemer → profilden sakallı/uzun saçlı baş → ön bacak → ön kol sırasıyla çizilen Antik Yunan siyah figürlü (`#160F0B`) siluet ve kil rengi (`#C8693D`) kazıma kas/kıvrım/göz/bilek halkası ayrıntıları; kayanın altından kopan tohumlu küçük kil/çakıl tozları.
6. **Doku ve Post-FX (`drawPostFX`)**: Açılışta tohumlu üretilmiş tekrarlı kâğıt/kil dokusu, 6 önbellekli karodan deterministik seçilen 16 fps film greni ve sıcak-karanlık vinyet.

### Figür İskeleti ve Kinematik
- **Yay Uzunluğu (Arc-Length) Referansı**: Tepe eğrisi açılışta 2400 noktada yay uzunluğuna göre indekslendi (`sampleHillAtS`). Kayanın ilerlemesi `u(t)` Simpson integrasyonuyla önceden hesaplanan deterministik hız profilinden alınır; saniye `5.68–6.52` aralığında hız sıfıra inerek zorlanma anını oluşturur (gövde hafifçe çömelip yüksek frekansla titrer, ardından tekrar ivmelenir).
- **2-Kemikli Ters Kinematik (`solve2BoneIK`)**: Kalça ve omuz konumları tepe normali ve itiş açısına göre yerleştirilir. Bacaklarda dizler öne/yokuş yukarı (`bendSign = -1`), kollarda dirsekler aşağıya/tepeye doğru (`bendSign = +1`) çözülür.
- **Kaya Temasları**: Organik kayanın dönen profili her karede örneklenerek hem zemine tam oturma yüksekliği (`boulderSupportHeight`) hem de iki elin kaya dış çeperine tam bastığı temas noktaları (`boulderRadiusAt`) hesaplanır.

### Ayak Kaymasını Önleme Yöntemi
- Ayak konumları kalçadan bağımsız olarak doğrudan **dünya yay-uzunluğu** (`sFoot`) cinsinden hesaplanır (`computeFootState`).
- Her adım döngüsünün `%62`’sinde (basış fazı) ayağın `sFoot` değeri ve taban açısı **sabit bir dünya noktasında kilitlenir** (`lift = 0`); yani basan ayak zeminde sıfır piksel kayar.
- Yalnız kalan `%38`’lik salınım fazında ayak tepe normali boyunca yerden yükselip bir sonraki sabit basış noktasına geçer. İki ayak yarım döngü faz farkıyla çalıştığı için her adımda çift-destek (double support) aralığı oluşur; saniye `6.0` zorlanma anı özellikle iki ayağın da zemine kilitli olduğu geniş çift-destek pozuna hizalanmıştır.

### Bilinçli Basitleştirmeler
- **Yakın plan kesmeleri yerine tek sürekli geniş plan**: Referansların `ref_6..ref_8` karelerindeki yakın plan anatomi ve gravür üslubu (badem göz, alın şeridi, göğüs noktaları, bilek halkası, gölge taraması) figüre aktarıldı; sahne kurgusu istenen geniş plan (`ref_1..ref_5`) ve yavaş dolly-in akışında tutuldu.
- **Topuk-parmak yuvarlanması**: Basış fazındaki ayak tabanı tek parça olarak tepe eğimine tam kilitlenir; parmak ucu eğilimi yalnızca salınım fazında yumuşak bir açısal pitch ile verilir.
- **Doku önbelleklemesi**: 1920×1080 çözünürlükte kare başına 200 ms sınırının çok altında kalmak için ay dokusu, kâğıt dokusu ve 6 film greni karosu açılışta bir kez tohumlu üretilip her karede piksel döngüsü olmadan çizilir.

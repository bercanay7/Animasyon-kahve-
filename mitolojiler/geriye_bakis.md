# Geriye bakış: "Kırmızı Başlıklı Kız'ı Kim Kurtardı?" (23 Aralık 2026)

**Ne işe yaradı**
- Metin bitmeden sahne çizilmedi; seslendirme gelince bütün planlar sözcük zamanına (`A('B12@gemi')`) bağlandı. Hiçbir plan elle zamanlanmadı.
- Tek imza hareket (makas filmin kendisini keser) dört kez kuruldu, yedinci bölümde aynı kareler geri çağrıldı: yeni çizim gerekmeden doruk oldu.
- Neon filmi dört parçada (854 px, 8 kare/sn, ≈5 MB) sesiyle izledi. Tek parça 9 dakika açılmıyor ("omitted: unavailable").

**Neon'un yakaladığı, benim kare duvarında kaçırdığım**
- Düz renkli "clipart" ağız gravür dünyasını bozuyordu. Çözüm: ağzı da gerçek eserden üretmek (`tools/agiz_gravur.py`, Canova'nın Medusa'sı).
- "İlk kez gülümsüyor" derken gülümseme görünmüyordu. Anlatıcının adını koyduğu duygu telefonda da görünmeli.
- Güvercinlerin sözü yerine prensin sözünün altı çizilmişti. Yabancı dilde altı çizilen her satır yeniden okunur, yanına Türkçe şerit konur (`ceviri`).
- Söz kesme makası çocuğun ağzından geçiyordu; Neon ve Carbon her turda bunu işaretledi. Çözüm yatay kesiği yumuşatmak değil, kesiği dikey yapıp yüzün önündeki boşluğa almaktı. Bir itiraz üç turda da geliyorsa süslenmez, fikir değiştirilir.
- Ellerini manşona sokmuş kız küçük boyda hamile okunuyordu; pelerin manşonsuz yeniden kesildi.
- Perde açılırken çıkan gürültü sifon sesi sanıldı; kumaş sesi alçak ve kısa tutulur.
- Kapının ardında kırmızı perde vardı: kız "eve" değil karna dönüyordu. Bir nesne filmde anlam kazandıysa (kırmızı perde = karın) başka yerde süs olarak kullanılmaz.

**Teknik tuzaklar**
- `destination-out` ile delik açarken `fillStyle` ve `globalAlpha` önceki çizimden kalır; yarı saydamsa delik tam açılmaz. İki kez yakalandı: önce `#000` ve 1.
- Kara dolu kadın silueti "örtülü kadın" okunuyor; boşluk altındaki malzemeyle (masa örtüsü) doldurulur.
- Göz kapağı düz kâğıt renginde bırakılınca göz akı sanılıyor; üstüne tarama gerekir.
- Son render `tools/son_render.sh` ile 10 saniyelik parçalara bölünür; değişen parça silinip komut yeniden koşulur.

# Odysseia: sesli animatik iskeleti (17 Aralık)

- `plan.json`: 74 plan (65 sesli, 9 sessiz). Her plan bir segment aralığına (`ilk`–`son`) ve bir sahne anahtarına bağlı. Zamanlar `vo/zaman.json` + sessiz planların kayması. Toplam 936 sn (anlatım 918 + sessiz 18).
- Sessiz planlar gerilim taşıyan yerlerde (merkezin tavsiyesi): kura (C07), kazık öncesi (E03), haykırıştan sonra (H11), "Poseidon duydu" (H20), liman sayacı (J10), Skylla (N08), "görünmez oldular" (R09), anlatan adam susar (S10), son soru (Z01). Bölüm aralarına eşit dağıtılmadı.
- Sayfa: `motor/deneme/animatik.html` (`?t=` saniye, `?etiket=0` etiketsiz). Plan verisi `motor/deneme/animatik_plan.js` (`plan.json`'dan üretilir). Hazır sahneler kendi deneme sayfalarının kaynağından çalışır (tek kaynak; sayfa düzelince animatik de düzelir).
- Render: `SAYFA=animatik.html SURE=936 FPS=12 WORKERS=4 MB=1 CRF=26 OLCEK=scale=1280:720 node seri-2/motor/deneme/render.js B cikti.mp4`; ses `tools/anlatim.py` sonra `tools/animatik_ses.py` ile (`cikti/animatik_ses.m4a`, depoya girmez).
- Kareler: `kareler/animatik_v1_0..2.jpg` (her planın %70 anı).

## Durum
- **Hazır sahneyle (60 plan):** kanca planları, mağara içi (L4, 15 anahtar), L3 kuruluş, L5/L5b ağız, haykırış, kör dev (dört kullanım), liman (üç pencere), Kirke, Sirenler, Skylla (iki pencere), fırtına, Helios diski, kıyı.
- **TASLAK etiketli yer tutucu (14 plan):** tulum, İthaka ateşleri, açılan tulum, kovulma, ada/yemin, açlık, kesim, deriler, dökülenler, tahta, sal, ocak (iki plan), ev (S22).
- **Kamera:** uzun planda ~6,5 sn'de bir geniş ↔ yakın kesme ve yavaş itiş (kaba; yakın planlar 1080p kareden büyütme, yumuşak).

## Bilinen eksikler (animasyon haftasına)
- 9–32. sn: sis üç kısa plan + tek gemi geçişi + L3 yürüyüş kuruldu; mağara ağzına giriş planı henüz L3'ün uzak kadrajı.
- Tek geçişli sahneler uzun süreye yayıldı (boğaz 35 sn → 2,6 sn'lik hareket; liman girişi 13 sn → 1,5 sn): neredeyse donuk. Bu planlar bölünmeli ya da yeni ara plan ister.
- Mağara: dev ayaktayken başı kadraj dışında (ölçek 8,6); koz ve kor ucu planlarında dev ayakta (kanca planı), yatan dev olmalı. Eşikte oturan dev yerine öne eğik gövde ve düz kol var (rükû / düz kol okuması): yeniden çizilecek.
- `ev` (S22): L7 levhası çağdaş oda (kitaplık, masa lambası); bu filmde kullanılmaz, saray sahnesi yazılacak.
- Beddua planı tek kadraj (20+ sn): el suda ve kayada, Poseidon dalgası için ayrı plan gerek.

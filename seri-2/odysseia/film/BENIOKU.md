# Odysseia: sesli animatik iskeleti (17 Aralık)

- `plan.json`: 74 plan (65 sesli, 9 sessiz). Her plan bir segment aralığına (`ilk`–`son`) ve bir sahne anahtarına bağlı. Zamanlar `vo/zaman.json` + sessiz planların kayması. Toplam 935,3 sn (anlatım 917,3 + sessiz 18).
- Sessiz planlar gerilim taşıyan yerlerde (merkezin tavsiyesi): kura (C07), kazık öncesi (E03), haykırıştan sonra (H11), "Poseidon duydu" (H20), liman sayacı (J10), Skylla (N08), "görünmez oldular" (R09), anlatan adam susar (S10), son soru (Z01). Bölüm aralarına eşit dağıtılmadı.
- Sayfa: `motor/deneme/animatik.html` (`?t=` saniye, `?etiket=0` etiketsiz). Plan verisi `motor/deneme/animatik_plan.js` (`plan.json`'dan üretilir). Hazır sahneler kendi deneme sayfalarının kaynağından çalışır (tek kaynak; sayfa düzelince animatik de düzelir).
- Render: `SAYFA=animatik.html SURE=936 (son kare 935,3) FPS=12 WORKERS=4 MB=1 CRF=26 OLCEK=scale=1280:720 node seri-2/motor/deneme/render.js B cikti.mp4`; ses `tools/anlatim.py` sonra `tools/animatik_ses.py` ile (`cikti/animatik_ses.m4a`, depoya girmez).
- Kareler: `kareler/animatik_v3_0..6.jpg` (her planın %70 anı).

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

## v2 (17 Aralık akşamı; merkezin Neon okumasından, `analiz/2026-12-17-odysseia-kanca/README.md` son bölüm)
- **Hassasiyet:** sinen adamlar artık dört ayrı pozda (çömelen, sırtını dönen ve kolunu başına siper eden, yarı çömelen, kollarını göğsüne çeken); aynı açı ve hiza yok (`kume` → `sin`). Eşikteki dev oturuyor (gövde dik, bacak bükük), kol bükük. Mağara dışındaki komşu devlerin gövde eğimi azaltıldı.
- **Ses kayması:** mp3 başlığındaki süre dosya başına ~0,04 sn uzundu; birleştirmede anlatım filmden 0,7 sn öne geçiyor, sessiz planlar kelimenin içine düşüyordu. `hizala.py` çözülmüş gerçek süreyi kullanıyor, `anlatim.py` çözülmüş örnekle birleştiriyor (`cikti/anlatim_kaba.wav`). `animatik_ses.py` her kesmenin sessizlikte olduğunu yazar: 9/9 sessizlikte; 196 segment sınırının hepsi sessizlikte (−35 dB). "Poseidon duydu."dan sonraki sınır elle (`vo/zaman_elle.json`).
- **Rig işareti:** `shN/elN` pozitif = öne. Animatikteki 34 kol açısı çevrildi; kollar artık muhataba uzanıyor. (Kanca planlarındaki `figure()` pozları ayrıca bakılacak.)
- Plan üretimi artık betikte: `tools/plan_kur.py` (P ve SESSIZ listeleri elle, zamanlar `zaman.json`'dan).
- Kazık sekansı sekiz plana bölündü (E01–E08: ateş, közde uç, yürek verme, taşıma, çevirme, buhar, haykırış, fırlatma; `kareler/kazik_v1.jpg`). Üslupla: kor uç, kıvılcım, buhar; yara yok. Eksik: eller sırığı kavramıyor.
- Beddua yedi plana bölündü (H15–H20c: dev yakın, Odysseus konuşur, geniş kıyı, dev seslenir, ses suyun üstünden gemiye, deniz kabarır, kürekteki yoldaşlar). Dev iki eli göğe kaldırmaz (dua simgesi); kaya göğsünde, ses yaylarla taşınır. Toplam 84 plan.
- Açık (sırayla): `acilan` planında devin gözü sağlam görünüyor (kanca planı, körlük okunmuyor); süreklilik (plan 30 gözü, liman sayacı 47→48, kaya atışı zamanı, ortadaki koç, sayılar); sorgu ve sırık hazırlığı; 14 taslak plan.
- Kazık v2 (merkezin bakışından sonra): haykırışta baş geride, ağız açık, bir el gözde (yumruk), öteki havayı yoklar, gövde sürekli sarsılır; taşıyanlar ayrışık, eller sırığın üstünde; dönme bantları; kaptan iki yana yüklenir.
- Sirenler ve boğaz 13 plana bölündü (M01–N05): ada sağdan girer (kaptan bağsız), anlatır, kürekçiler, bağlanır, şarkı (iki katlı friz), kaş işareti (çok yakın), ipler, ada geride kalır; boğazda susan kaptan, girdap ve boş oyuk, Kirke'nin sözü, bilmeden çeken kürekçiler, pruvadan bakış (Skylla görünmez: `skylla.html?gizli=1`). `sirenler.html` yeni seçenekler: `ada=`, `bag=0`. Toplam 94 plan.
- Çizilmemiş ayrıntılar: balmumu ve kulak tıkama eylemi, kemikli kıyı, bağlama eylemi (iki adam), zırh ve iki mızrak (N05).
- Göz sürekliliği: `dzKiklop` `kor: 1` iken gözde kırmızı verev yarık ve iki iz (`figure.js` `lk.korIz`, yakın plandaki `kordev.js` ile aynı dil); körlükten sonraki bütün mağara ve kıyı planlarında görünür (`kareler/goz_izi_v1.jpg`). Sırık haykırışta yere düşer; eller üç parmak çentikli.
- Süreklilik: liman sayacı tekdüze iner (yağmur 2,6–6,4; sessiz planda son gemi; sonra tek gemi çıkar); kaya atışı planın ilk üçte birinde; adam ortadaki koçun altında; mağarada tayfa sayısı metinle birlikte iner (12 → 10 → 8 → 6); Skylla'dan önce gemide altı kürekçi, sonra yalnız dümenci. Kirke yakın planı yüz yüze (`kirke.html?yuz=1`).

## v3 (merkezin ikinci Neon okuması, 17 Aralık gece; `analiz/2026-12-17-odysseia-kanca/README.md`, `neon_animatik_v3/`)
Kapandı (merkez): kelime ortası kesik yok; rükû, haç, selam okuması yok.
- **Doruk (yapıldı):** adını haykırma altı plana bölündü (H06 kürekçiler, H07 tayfa kolundan çeker, H08 yüz çok yakın, H09 haykırır, H10 üç ad sırayla suyun üstüne yazılır: ΟΔΥΣΣΕΥΣ, ΛΑΕΡΤΙΑΔΗΣ, ΙΘΑΚΗ, H11 üç kısa plan: ağız, dev, küçük gemi); H16 ayrı kadraj. 98 plan. `kareler/doruk_kavrar_v1.jpg`.
- **Kavrama (yapıldı, hassasiyet):** adam sarkık donmuyor; kavranır, çırpınır, kol iner, çarpma toz çizgileriyle (beden çizilmez), sonra devin başı eğik.
- **Açık, merkezin sırasıyla:**
  2. Sorgu 67–97. sn (31 sn donuk, konuşan kadrajda değil); sırık hazırlığı 142–163. sn (kesme, sivriltme, saklama, kura).
  3. Sıra hataları: şarap (tas devin ağzındayken ses "önüne çıktı"); eşik (ses "kaya hâlâ yerindeydi" derken kaya çekilmiş, dev oturmuş); koçlar bağlanırken dışarıda; liman devleri erken; Skylla sesten önce kapıyor; fırtınada şimşek "rüzgâr durdu" derken, direk kırılmıyor.
  4. Yanlış ya da eksik görüntü: büyük koç planında devin eli yok; adak planında ağlama yok; ikinci kaya birincinin tekrarı (metin "arkasına"); sessiz kor planında sırık sönük; "gözünden çekip fırlattı" derken kazık yerde; Kirke geniş planı arka arkaya; kıyıdaki adam giyinik (metin "çıplak"); yabancı gemi 16 sn donuk; plan 35'te göz izi tam boyda bakılacak.
  6. Mikse not: "Kimse beni öldürüyor" ve "Asılın!" tepeleri; arka arkaya iki "Ama" (ses çekildi, dokunulmaz).
  Ardından 14 taslak sahne.

## v4 (22 Aralık): taslak plan kalmadı
- 14 yer tutucunun hepsi sahneye çevrildi (`motor/deneme/animatik_sahne2.js`, 31 sahne anahtarı): Aiolos ve tulum, dokuz gün (ip elde, çentik sayımı), İthaka ateşleri ve uyuyakalma, tuluma eğilen adamlar ve boşanan rüzgârlar, örtünüp yatma, Aiolos'un sırt dönmesi; sığır adası, güvertede tartışma ve yemin, açlık (bir ay, sönen ateş), içeri yürüyüş ve uyku, Eurylokhos'un konuşması, kesim (kadraj dışı: sürü eksilir, duman), kokuyla uyanma, sürünen deriler, altı gün; batan güneş ve yıldırım simgesi (Zeus figürsüz), durgun deniz, kara bulut, kırılan direk, yıldırım, dökülenler ve görünmez olma, omurga ve direk, 12–1–tahta; yedi yıl, sal, yüzme, denizden çıkış (giysisiz, beli dalgada), saray (kral, ad yazısı, dinleyenler), başkasının gemisi, uyku, kuma bırakılma, sis ve tanımama, evdeki yabancılar.
- 127 plan, 935,3 sn. Kareler `kareler/animatik_v3_0..6.jpg`. Kaba: figürler rig pozu, mekânlar motor çizimi (levha yok); saray, Helios adası ve İthaka için Banana levhası düşünülebilir.
- Sıra hatalarından fırtına bu turda kapandı (R03 durgun, R04 bulut, R05 direk kırılır, R06 yıldırım: dört ayrı plan). Kıyıda çıplak adam ve yabancı gemi maddeleri de kapandı (S07, S18–S21 ayrı planlar).

## YARIM İŞ (22 Aralık, durduruldu)
Kullanıcının "her şeyi durdur" kararı merkez üzerinden geldi; iş burada kesildi.
- `tools/plan_kur.py`: çok cümleli 16 sahne cümle başına bölündü (`BOL`), plan 169'a çıktı; `G01` için `kayayerinde`, kor planının sessiz devamı için `kozyakin` anahtarı plana yazıldı ama **sahneleri henüz yok** (animatikte TASLAK yer tutucuya düşer).
- `animatik.html`: kamera kancası `KAM[k](q, p)` oldu. Sahneler henüz cümleye (`p.ilk`) göre ayrışmıyor: sorgu, sırık hazırlığı, şarap, eşik, koçlar, liman, Skylla, ikinci kaya ve Kirke geniş planı için tasarım konuşmada duruyor, kod yazılmadı.
- Son tam ve denetlenmiş durum: commit 14468350 (127 plan, taslak yok).

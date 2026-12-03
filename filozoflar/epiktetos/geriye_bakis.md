# Epiktetos: geriye bakış (Filozofların bedeli, 2. bölüm)

Bu dosya bu videonun derslerini topluyor. Birden çok videoda doğrulananı `CLAUDE.md`'ye taşımak merkezin kararı.

## Yöntem
- **Dört kapı ve iki Fable okuması bir günde bitti.** Gövdeyi üç set sahibi paralel çizdi; ses ayrı bir ajandaydı, kapaklar da ayrı bir ajandaydı. Ortak dosyalara (motor, `film.js`, plan listesi, `film.html`) yalnız başkan dokundu.
- **Plan numarası kayması:** Kılavuzda sahiplik aralıklarını elle yazdım (P001–P029 gibi). Gerçek dağılım planlar.json'da bölüm harfine göreydi (P001–P027, P028–P053, P054–P076). Set sahipleri doğru olanı, planlar.md'yi esas aldı. Fable ve ses brifindeki plan numaraları da kaymıştı. **Ders:** Brif ve kılavuzdaki plan numaraları elle yazılmaz, `planlar.json`'dan üretilir.
- **Kapı kodu filmde:**
  - `epk.js`'in kapıya özgü `post` ve `drawScene` adları film motorunu ezecekti (Sokrates dersi); yeniden adlandırıldı.
  - Kapı sahneleri (`sceneB`, `sceneC`, `sceneD`) filmde olmayan `ZAMAN`'a bağlıydı. Set sahipleri bunları kendi dosyalarında yeniden kurdu.
  - **Öneri:** Kapı sahneleri baştan `t0, t1` parametresiyle yazılsın.

## Kaynak
- **Eski kamu malı çeviriler metne söz ekleyebiliyor.** Long (1877) I.26.12'yi "as we slaves of Epaphroditus did" diye çeviriyor; Yunanca "ὡς ὑμεῖς", yani "sizin gibi". Okumanın bir dayanağı bu sahneydi ("biz köleler gülerdik"), kaynak denetiminde düştü. **Kural adayı:** Alıntı yapılan her cümle Yunanca ya da Latince anahtar sözle ya da ikinci bir çeviriyle sınanır.
- **"Hançeri iten el"** de kaynağa uymadı. Suetonius'ta hançeri Nero kendisi saplıyor, Epaphroditos yalnız yardım ediyor; son darbeyi Dio veriyor. **"Efendine söylerim"** diyen de Lateranus değil, adsız "biri". Brifteki "Simplikios: hastalık" yanlıştı: hastalık diyen Suda, Simplikios sebep söylemiyor.
- **Fable'ın en değerli bulgusu (senaryo):** Oldfather (1925) efendi anlatısını olası buluyor. Film başta yalnız şüphe tarafını gösteriyordu; "uzmanlar ikiye bölünüyor" cümlesi eklendi. Okuma dengesiz kalsaydı "belki hiç olmadı" bir iddiaya dönüşecekti.
- **Klinik terim tuzağı:** ῥεῦμα "romatizma" diye çevrilince bugünün tanısı olur. Ekranda "bir akıntı (hastalık) yüzünden" yazıyor.

## Seslendirme
- **İndirme engeli:** Video sohbetinin ortamı `elevenlabsusercontent.com`'dan indirmeyi reddetti. Merkez mp3'leri indirip ayrı bir dala koydu. Sonraki bölümlerde flow_id ve session_id'ler merkeze yazılır.
- **ElevenLabs kelime zamanları** iki bölümde (s05, s06) boş geldi; o ikisi `hizala_cumle.py` ile hizalandı.
- **Kredi:** tahmin etiketli karakterle yapıldı (7.368 × 2 + deneme); gerçek 14.927, tahmin ~14.890. Sokrates dersi tuttu.
- **"Ekranda" ölçüsü:** İlk timeline'da kelime son 20 saniyenin 5,4 sn dışındaydı. Bitiş kuyruğu 14 sn'ye indirildi, seslendirmeden hemen sonra ölçüldüğü için render'dan önce çözüldü. Sokrates'teki kesme yükü olmadı.

## Görüntü
- **Karanlık:** K3 tur 1'de vazo zemini yine koyuydu (parlaklık 34–40). Merkezin zorunlusuyla açık pişmiş toprak ve krem zemine geçildi (128–163). **Seri kararı:** Yunan dünyası açık zeminde vazo, Roma sarayı fresk.
- **Manken eklemi:** Motorun varsayılan figüründe diz ve dirsek ayrı parça olarak çiziliyordu. `lk.smooth` ile uzuv tek kontur oldu; asıl motora taşınması önerilir.
- **Simge taramasının asıl bulguları yine listede yoktu:**
  - pranga gibi okunan altın halka (kölenin ayak bileğinde);
  - fallik okunan uzun sandalet;
  - "direkte yumruk";
  - haç gibi duran ayaklı kandil;
  - el ele okunan yürüyüş;
  - en önemlisi P014: diz çöken adamın yüzünün ayaktaki adamın bel hizasına düşmesi (Fable yakaladı).

  **Kural adayı (Sokrates'in kalabalık iç mekân kuralının genişlemesi):** Diz çöken figürün başı ve elleri, ayaktaki figürün bel ve kasık hizasına düşmez; aralarında açık zemin kalır.
- **Kırmızı saç bantları** kan çizgisi gibi okunuyordu, kaldırıldı. Motor kadın başında `noBand`'e uymuyor (SAHİP-2 isteği).

## Kapak
- K3'te dört tur sürdü. A'nın "bacak" kısmı küçük boyda bir türlü okunmadı: kütük, sosis, timsah ağzı, sopa tutan el. **Ders:** Küçük boyda bacak gibi uzun ve ince bir uzuv okunmuyor. Kapakta beden parçası yerine yüz ve tek bir nesne (halka) yeterli. Vaat yazıyla taşınır.
- **Siyah sırlı ostrakon** tarihî olarak doğru ama küçük boyda kara tahta gibi duruyordu. Pişmiş toprak ve kırık çizgisi ("kırık simge") onu çözdü.
- **Kontrast:** Terrakotta zeminde terrakotta figür rakip medyanının altında kaldı (16–19'a karşı 26). Kontur kalınlığı kontrastı neredeyse hiç değiştirmiyor; zemin ile figür arasındaki ton farkı değiştiriyor.

## Ses
- **İki dünyanın müziği:** Yunan tarafında lir, Mi dronu ve okulda aksak 7/8; Roma tarafında çift aulos, çerçeve davul ve Fa Lidya. Org, koro, çan ve yaylı takımı kullanılmadı (dinî çağrışım).
- **Ölçümler:** Telefon bandında tonlu müzik saniyelerin %97–98'inde duyuluyor (Sokrates %90).
- **Kırılma anı:** Boğuk darbe seçildi. Darbesiz sessizlik 0:11'de telefonda hata gibi duyulabilirdi.

# Tempo tahminleri (yayından önce yazılır, 48. saatte sınanır)

**Neden:** eğri nerede düştüğünü gösterir, nedenini göstermez. Tahmin yayından önce yazılmazsa her düşüşe sonradan bir açıklama bulunur. Burada yazılan tahmin değiştirilmez; sonuç sütunu 48. saat ve 7. gün verisiyle doldurulur. Tutan tahmin ipucunu kurala çevirir, tutmayan kuralı zayıflatır.

**Araç:** `araclar/analiz/tempo_kontrol.py senaryo.json timeline.js --yazar "..."` (aday listesi; karar başkanın).
**Ölçüm:** `araclar/analiz/elde_tutma.py` (Studio ekran görüntüsünden eğri). Eğri ~100–400 izleyicilik; bir izleyici ≈ 1 puan. ±3 puanın altındaki fark "yok" sayılır.
**Gövde ortalaması:** 1:00 ile hikâyenin bittiği an arasındaki dakika başına kayıp (puan/dk). Bir bölümün "dik" sayılması için bunun en az 1,5 katı olmalı.

**Aracın Ran'da sınanması (geriye dönük, 20 Kasım):** iki "art arda soyut" dizisi Ran'ın en kötü iki yerine düştü (0:15–0:41 köprü; 2:20–2:32 Studio düşüşü). İkinci yarıdaki yeni adlar Tsurumaru ve Sue'yu buldu (gövdenin büyük düşüşü). En iyi tutan yapım bölümü yalnız "yazar anılıyor" (Y) işareti aldı, soyut sayılmadı. Yani araç geçmiş veride doğru yeri gösterdi; ileriye dönük değeri aşağıdaki tahminlerle sınanacak.

---

## Mary Stuart (20:49; yayın 20 Kasım 18:00; 48. saat 22 Kasım, 7. gün 27 Kasım)
| # | Tahmin | Nasıl sınanır | Sonuç |
|---|---|---|---|
| M1 | Kancadan sonra tek kaynak cümlesi (0:33 "Stefan Zweig'ın anlattığı bu hikâyede biri kalbiyle yaşar, öteki aklıyla") ve kişisel soru ("Sen hangisisin?"), hikâye 0:40'ta. Köprü kaybı Ran'dakinden (9 puan) küçük: 0:31–0:42 arasında ≤5 puan. | 0:31 ve 0:42 değerleri | **Tuttu** (45. saat): 0:31 %70 → 0:42 %67, 3 puan. 0:10 %88, 0:30 %70: kanalın en iyi açılışı. **7. gün:** 0:31 %69 → 0:42 %64, 5 puan; sınırda tuttu. |
| M2 | 4:19–4:44 "Zweig'a göre…" art arda iki yorum cümlesi (D14–D15): bu 25 sn'de yerel düşüş (≥3 puan) ya da Studio "Düşüş" işareti. | eğri + Studio işaretleri | **Tutmadı:** 4:19–4:44 %48 → %51 → %49, düşüş yok; Studio düşüşü 12:35–12:47 (sayvandaki söz). Yazarın somut bir seçim hakkındaki yargısı tutuyor; "göre" kendi başına işaret değil. **7. gün:** yine tutmadı (%46 → %49 → %50,5). |
| M3 | İki kuralın çatıştığı yer: ikinci yarıda yeni kişiler (Walsingham 13:21, Babington 14:06) ama anlatım somut (fıçılarda mektup, şifre, kopya). Başkanın tahmini: **somut olay ağır basar**, 13:20–14:40 dik değil. Tutmazsa "yeni ad" ipucu kurala yaklaşır. | 13:20–14:40 dakika başına kayıp / gövde ortalaması | **Tuttu:** 0 puan/dk (gövde 1,5); bölüm boyunca %43 dümdüz. Somut olay yeni adlara ağır bastı. **7. gün:** yine 0 puan/dk (gövde 1,6). |

## Narkissos (8:52; yayın 24 Kasım 18:00 (kullanıcı, 23 Kasım); 48. saat 26 Kasım, 7. gün 1 Aralık)
| # | Tahmin | Nasıl sınanır | Sonuç |
|---|---|---|---|
| N1 | Köprü yok (kanca sorusu A05'ten sonra ilk cümle hikâye, 0:33). 0:20–0:45'te Ran'daki "düşüp geri çıkma" görülmez; 0:30 (48. saat) ≥ %65. | 0:20–0:45 eğrisi, 0:30 | **Tuttu.** 0:32 %67 (Studio "0:30'da %67,3"); 0:21 %70 → 0:48 %66, düşüp geri çıkma yok (Ran'da 0:31–0:40 −10). |
| N2 | Hikâye 6:23'te bitiyor; ardından 2 dakikalık kavram tarihi (1646 öğüt kitabı, 1898 hekim, 1899 psikiyatr, Freud). Filmin büyük gövde düşüşü burada, en dik yer F06–F07 (7:19–7:40, "Freud'a göre… Ona göre…", aracın tek soyut dizisi). 6:23–7:50 dik (≥1,5 × gövde ortalaması). | dakika başına kayıp | **Tuttu.** 6:21 %47 → 7:52 %38: 5,9 puan/dk; gövde (1:00–6:21) 2,8 puan/dk → **2,1 ×**. En dik 6:32–6:59 (−4) ve 7:20–7:52 (−3). Studio işareti yok. |
| N3 | 0:49 Delfi öğüdü (tek bağlam cümlesi, hikâyenin içinde): küçük, ≤3 puan. | 0:45–1:00 | **Sınırda tutmadı.** 0:48 %66 → 0:59 %62 (−4; ±3 gürültü eşiğinin hemen üstü). **7. gün: tuttu** (0:48 %64 → 0:59 %62, −2). N1 7. gün 0:30 %66,5; N2 7. gün 4,7 puan/dk (2,4 ×). |

## Dorian Gray (8:16; yayın 28 Kasım 18:00 (kullanıcı, 23 Kasım); 48. saat 30 Kasım, 7. gün 5 Aralık)
| # | Tahmin | Nasıl sınanır | Sonuç |
|---|---|---|---|
| D1 | Kanca kurala uygun: kimlik tek cümle (A02 Wilde, 1890) + somut söz (A03 "Bu örtünün altını yıllarca kimse görmedi. Biz göreceğiz."), hikâye 0:24. Köprü kaybı yok; 0:17–0:30 düz ya da yükselen (Kafka'daki söz gibi). 0:30 (48. saat) ≥ %65. | 0:17–0:30, 0:30 | **Tutmadı:** 0:30 %53 (Studio da %53, "standart değerin altında"); 0:10 %83 → 0:17 %66 (kimlik cümlesinde 7 sn'de −17) → 0:30 %53. Ayırt edilemeyen: cümle, ilgisiz önerilen trafiği, kapak B'nin geç vaadi; kapak testi ve 7. gün 0:30 ile yeniden okunur (`2026-11-30-dorian-48saat.md`). **7. gün: yine tutmadı** (0:30 %56; kimlik cümlesi kaybı −17'den −9'a indi, Türkiye payı %28 → %68: kaybın yarısı ilgisiz trafiktendi). |
| D2 | 1:15 B07 dergi/kitap karşılaştırması: tek soyut cümle; küçük düşüş olabilir, ≤4 puan. | 1:12–1:25 | **Tuttu:** 1:12 %42 → 1:15 %41 → 1:19 %44; düşüş yok. **7. gün:** yine tuttu (%47,7 → %47,4 → %47,4). |
| D3 | **Doğal deney (N2 ile karşılaştırma):** hikâye 6:43'te bitiyor; ardından gelen bölüm somut bir anekdot (1895 mahkemesi, avukat romandan sayfa okur, Wilde hapse girer). Tahmin: 6:45–7:35 dik değil (< 1,5 × gövde ortalaması) ve Narkissos'un 6:23–7:50'sinden yatık. İki video da hikâye bittikten sonra gerçek dünyaya geçiyor; biri somut, biri soyut. | iki videonun aynı bölümü yan yana | **Tuttu:** 6:45–7:36 %31'de dümdüz, 0 puan/dk (gövde 1:00–6:41: 2,8). Narkissos kuyruğu 5,9 puan/dk (2,1 ×). Sahneyle kurulan kuyruk tutuyor, kavram tarihi düşürüyor (kalan ~50 kişi; küçük örneklem). **7. gün:** tuttu, 0,8 puan/dk (0,37 × gövde 2,1). |

## Lale Çılgınlığı (10:02; **yayın 4 Ocak 2027 pazartesi 18:00 (4 Aralık); 48. saat 6 Ocak, 7. gün 11 Ocak**; önce 31 Aralık; eski: 10 Aralık 2026 18:00 (27 Kasım: şerit denemesi için Frankenstein'la yer değiştirdi; önce 6, 2 ve 11 Aralık); 48. saat = 12 Aralık 18:00, 7. gün = 17 Aralık)
Yazıldı: 22 Kasım 2026, senaryo rev2 (seslendirmeden önce). Zamanlar seslendirmeden sonra cümle kimliğinden eklendi; tahminin içeriği değişmedi.
**Zamanlar:** B01 0:44,6 (ilk 20 sn: 0:44,6–1:04,6); F08 5:18,4 – F11 sonu 5:51,0; G01 5:53,0 (+30 sn: 6:23); I03 8:01,3 – I07 sonu 8:45,9.
**Not (Fable son okuması, 22 Kasım, yayından önce):** üç izleyici kişiliği de ilk düşüşü 0:44–1:33'te gördü ("önce seksen yıl geriye" ile üçüncü zaman sıçraması, adsız elçi ve botanikçi, Latince mektup). L1 bu tahmine karşı çıkan bir okuma; yayından önce görüntüyle karşılandı (B01'in ilk 4,8 sn'sinde 1554 · 1637 · 1730 zaman çizgisi; B04'te çarşıda akçeyle çiçek; B05'te soğan sandığı). L1 bu hâliyle sınanır; tutmazsa düşüş görüntünün değil anlatımın sorunudur (seslendirme sabit kaldı).
| # | Tahmin | Nasıl sınanır | Sonuç |
|---|---|---|---|
| L1 | Kanca uzun (~44 sn: Alkmaar mezadı + İstanbul ikizi + "Lale Devri adını kim koydu?") ve ardından zaman sıçraması ("Önce seksen yıl geriye: 1554"). Sıçrama somut bir sahneyle (elçiye çiçek sunuluyor) açıldığı için köprü kaybı yok: B01'in ilk 20 sn'sinde ≤ 4 puan; 0:30 (48. saat) ≥ %65. | B01 ± 20 sn, 0:30 | |
| L2 | **Doğal deney (Mary Stuart M2 ile aynı soru):** efsanenin çürütülmesi (F08–F11, Goldgar) bir yorum değil, olay olarak kuruldu (arşive dönüş, "bulamıyor", "tutulmayan sözler"). Tahmin: F08–F11 dik değil (< 1,5 × gövde ortalaması). Tutmazsa: izleyici çürütmeyi olay değil açıklama sayıyor. | F08 başı – F11 sonu, dakika başına kayıp / gövde | |
| L3 | **Türk izleyicinin kapısı:** İstanbul bölümü (G01) yeni bir "ikinci hikâye" açar; doruk kişileri kancada ekildiği ve "Lale Devri" okuldan tanıdık olduğu için G01'den sonraki 30 sn'de düşüş yok (≤ 2 puan) ya da yükseliş; "Ad" bölümü (A07'nin merakının cevabı, I03–I07) Studio'da "Önemli an" ya da yerel yükseliş. | G01 + 30 sn; I03–I07 eğri ve Studio işaretleri | |

## Gılgamış (11:17; yayın 2 Aralık 2026 18:00 (kullanıcı, 23 Kasım: Lale'den önce; önce 6 Aralık); 48. saat = 4 Aralık 18:00, 7. gün = 9 Aralık; 23 Kasım yazıldı, seslendirmeden önce; zamanlar seslendirmeden sonra eklenir, tahmin değişmez)
**Zamanlar (seslendirmeden sonra, 23 Kasım; tahminler değişmedi):** A05 0:32,1, B01 0:42,3 (hikâye başı), B03 sonu 1:05,0; D04 3:38,7 – D13 sonu 4:51,8; E09 6:23,2; H04 sonu 10:01,0; H05 10:02,5 – H10 sonu 10:51,1.
| # | Tahmin | Nasıl sınanır | Sonuç |
|---|---|---|---|
| G1 | Kanca kurala uygun: kanca sorusundan (A05) sonraki ilk cümle hikâye (B01), kimlik kancanın içinde. Kancanın kendisi iki somut sahne (bitki/yılan, ölü dost) ve bir alıntı (surlar). 0:30 (48. saat) ≥ %65 ve kanca sonu → B03 arasında ≥ 3 puanlık düşüş yok. | 0:30; A05–B03 aralığı | **Tutmadı.** 0:30 %57 (Studio %59, standart altı). Köprü tuttu (0:36 %55 → 0:51 %60); kayıp kancanın içinde, 0:19–0:28 alıntı ve bilmece (66 → 58). **7. gün (9 Ara):** Studio 0:30 %65 "standart" (araç %62), köprü düşüşsüz: eşikte geçiyor; hüküm 48. saatte verildi, değişmez. Kanca yine en dik yer (0:14 %80 → 0:28 %63). |
| G2 | Yatağın başı (D04–D13: Şamaş'ın sözü, kalbin durması, gelin gibi örtme, "burnundan kurt düşene kadar") filmin en iyi tutan bölümü: ya Studio "Önemli an" bu aralıkta ya da bölümde dakika başına kayıp gövde ortalamasının yarısından az. | Studio işaretleri; dakika başına kayıp | **Yarım.** Önemli an ~4:06'da (kalbin durması) başlıyor ve eğri oradan düz; ama Şamaş'ın konuşması 3:38–4:18 −6 (gövde 1,3 puan/dk). **7. gün (9 Ara): tuttu.** Önemli an 3:17–10:09, yatağın başını içine alıyor; 3:38–4:49 −2, 4:00–5:00 0,6 puan/dk (gövde 2,5). Şamaş'ın −6'sı büyük örnekte −2. |
| G3 | Hikâye H04'te (surun içi) bitiyor; ardından ~50 sn kuyruk (destanın açılışı, sandık ve tablet, Hattuşa, "yabancı sensin", soru). Kuyruk somut nesne ve olaylarla kurulduğu için dik değil: H05–H10 dakika başına kayıp < 1,5 × gövde ortalaması (Narkissos N2'deki soyut kuyruğun tersi). İkinci yarıda ilk kez adı geçen Urşanabi (E09; rolü kancada ekildi) düşüş getirmez (≤ 3 puan). | H05–H10 ve E09 çevresi | **Tuttu.** Kuyruk 10:02–10:50 %45'te düz; düşüş yalnız bitiş ekranında. Urşanabi çevresi −3 (sınırda). **7. gün (9 Ara): tuttu.** Kuyruk 10:02–10:50 ~2,5 puan/dk = 1,0 × gövde; Urşanabi −3 (sınırda). |

## Frankenstein (11:04; yayın 6 Aralık 2026 18:00 (kullanıcı, 27 Kasım: şerit denemesi için Lale'yle yer değiştirdi); 48. saat = 8 Aralık 18:00, 7. gün = 13 Aralık; 23 Kasım yazıldı, render'dan önce)
**Zamanlar (seslendirmeden sonra):** A05 0:34,3, B01 0:44,6 (hikâye başı); kör adam E02–E04 6:02–6:22; F03 7:18; G02 8:33 (halka); H01 9:10 – H10 sonu 10:37.
| # | Tahmin | Nasıl sınanır | Sonuç |
|---|---|---|---|
| F1 | Kanca iki kapak vaadini ilk cümlede karşılıyor (el ve "18 yaşında"); hikâye 0:44,6'da başlıyor. 0:30 (48. saat) ≥ %65 ve A05 → B03 (0:34–1:08) arasında ≥ 3 puanlık düşüş yok. 1816 bölümü (B, 0:44–2:56) ilk iki dakikanın soyutluk riskini taşıyor (Tambora, yarış): B07 (1:34–1:48) çevresinde düşüş kanca sonrası ortalamayı aşmaz. | 0:30; 0:34–1:08; 1:34–1:48 | **Tutmadı (48. saat, 8 Ara).** 0:30 %48 (Studio %46; kanalın en düşüğü). Köprü tuttu (0:34–1:08 −3, eşikte), B07 düz. Kayıp kancada: 0:10–0:25 somut sahnede −18. **7. gün (13 Ara): kesin tutmadı.** 0:30 %51; köprü de bozuldu (0:34–1:08 −7) |
| F2 | Yaratığın birinci tekil anlatısı (D01–F05, 4:05–7:45) filmin en iyi tutan bölümü: ya Studio "Önemli an" bu aralıkta (özellikle kör adam, 6:02–6:30) ya da bu aralıkta dakika başına kayıp gövde ortalamasının yarısından az. | Studio işaretleri; dakika başına kayıp | **Tutmadı.** D01–F05 1,4 puan/dk = gövde (1,5). Önemli an bütün gövde (~0:52–10:39), aralığa özgü değil; Studio "Düşüş" 5:55–6:09, kör adamın başı (−5, ~3 kişi). **7. gün: kesin tutmadı** (2,2 puan/dk, gövde 1,8) |
| F3 | Hikâye G05'te (9:07) bitiyor; ardından ~90 sn Mary bölümü (adsız kitap, afiş, 1831 önsözü, 1815 günlüğü, "çirkin evladım"). Kapak B'nin ve peşinden gidilen sorunun cevabı burada olduğu için kuyruk dik değil: H01–H10 dakika başına kayıp < 1,5 × gövde ortalaması. Tutmazsa kanal dersi güçlenir: yazarın hikâyesi bile, yaratığın hikâyesi bitince "ek" sayılıyor. | H01–H10 | **Tuttu.** H01–H10 %29 → %32 (kayıp yok, hafif yükseliş). Somut kuyruk tutar: dördüncü video. **7. gün: tuttu** (%30 → %27, 1,2 × gövde) |


## Çernobil'in çayı (tarih belirsiz, tampon; 24 Kasım'da, seslendirmeden önce yazıldı)
Zamanlar tahmini (seslendirmeden sonra `cernobil/timeline.js` ile güncellenir).
| # | Tahmin | Ölçü | Sonuç |
|---|---|---|---|
| Ç1 | Kapı kanalın en büyüğü ("çernobil" medyanı Sisifos'un 8 katı): gösterim ilk 48 saatte kanalın uzun video medyanını iki katından fazla aşar; TO ≥ %2,5 (başlıkta "sen" ve kapakta bilinen sahne). | 48. saat gösterim, TO | |
| Ç2 | Kanca (0:00-0:30) iki bilinen olguyla (bardak ↔ 56 bin ton) açılıyor, köprü yok: 0:30'da kalan ≥ %65 (kanal medyanı %61). | elde tutma 0:30 | |
| Ç3 | "Depo" bölümü (vadi, valiler, fırın, kırık seralar, çürüme, fabrika bahçeleri, köylülerin sorusu) somut olay dizisi: dakika başına kayıp gövde ortalamasından düşük; "Ölçülmeyen" (bilimin cevabı yok) bölümü ise ortalamanın üstünde kaybettirir. Tersi çıkarsa ders: belirsizlik dürüstlüğü izleyiciyi tutuyor. | bölüm bölüm dakika başına kayıp | |

---

## Stanford Hapishane Deneyi (yayın 31 Aralık 2026 perşembe 18:00 (4 Aralık); 48. saat 2 Ocak, 7. gün 7 Ocak; 25 Kasım'da, seslendirmeden önce yazıldı)
Yeni değişken: senaryodan önce kanca araştırması (`stanford/arastirma/`). Araştırmanın getirdiği tek yeni şey sorudan hemen sonra ikinci kanca (bant); ST1 onu sınar. (S1–S3 adları Narkissos Shorts tahminiyle çakıştığı için 25 Kasım'da ST1–ST3 oldu.)

| # | Tahmin | Ölçü | Sonuç |
|---|---|---|---|
| ~~S1~~ ST1 | **İkinci kanca** (bant, ilk 5 sn'de teyp ayrıntısı + ≈0:15'te bant ve "ondan bir şey istiyor").<br>(a) **Şekil:** 0:10'dan 0:30'a kayıp ≤ 6 puan (Kafka −9, Ran −13, Mary −18); ≈0:17–0:30 arasında eğri ≥ −2.<br>(b) **Mutlak:** 48. saatte 0:30 ≥ %72 (aynı yaştaki 6 videonun 0:30 medyanı 67: Mary 70, Prometheus 70, Milton 68, Ran 66, Kafka 64, İkaros ~48; ön okuma), 7. günde ≥ %66 (karar).<br>Tutmazsa ders: kancaya ikinci vaat eklemek kanalda tek soru kadar etkili değil. (25 Kasım: S1 → ST1, çıta kanal dersleri §15'e göre yeniden yazıldı; sayılar 18 Aralık'tan önce Studio verisiyle kilitlenir.) | elde tutma 0:10, 0:30 (48. saat ve 7. gün) | |
| ~~S2~~ ST2 | III. bölüm (bant: müdür ↔ Mark, zaman damgalı sözler) filmin en düz bölümü olur: dakika başına kayıp gövde ortalamasının altında; bölüm başı yükselişinin en büyüğü "III. Bant"ta. Tersi çıkarsa ders: iki kişinin dökümü, soyut olmasa da, uzun alıntı dizisi olarak düşürüyor. (rev2: bölüm sonundaki iddia–karşı iddia kuyruğu tek cümleye indi.) | bölüm bölüm dakika başına kayıp; bölüm başı yükselişleri | |
| ~~S3~~ ST3 | Son 60 sn ("Peki." ve soru), Mary Stuart'taki doruk sonrası kaybın (45 sn'de −7) yarısından az kaybettirir; izleyicinin kendi cevabını yazdığı yorumların oranı kanalın önceki videolarından yüksek olur. | son dakika eğrisi; yorum sayısı ve içeriği | |

**Stanford, yayından önce eklenen not (26 Kasım, rev3 ve Fable'ın üç izleyici okumasından sonra):** üç izleyicinin ortak düşüş yerleri 2:30–2:46, 3:46–4:20, 6:04–6:17 ve 6:36–7:22. Sonuncusu (bant bölümünden sonra dört kaynak) üçünün de en olası bırakma anı. 48. saatte bu dört aralığın dakika başına kaybı gövde ortalamasıyla karşılaştırılır; ST2 (bant bölümü düz) 4:21–6:36 için geçerli. Film rev3'te 11:11'den 11:53'e uzadı: son bölüm müdürün notuyla (F03b) bitiyor; ST3'teki "son 60 sn" 10:53–11:53 olarak okunur.

## Dağıtım sınaması: kanal sorunu mu, havuz mu? (23 Kasım 2026, Narkissos yayından önce yazıldı)
**Soru (kullanıcı, 23 Kasım):** Elizabeth Shorts'u ~400 izlendi (kanalın en düşük Shorts'u); 12 Kasım'dan beri altı uzun video büyük göz atma testi almadı. Algoritmayla bir sorun mu var?
**İki açıklama ve neyi öngördükleri:**
- **Kanal düzeyinde kısıtlama** (ceza, politika, "yapay/özgün olmayan içerik" damgası): yeni videonun gösterimi konudan bağımsız düşük kalır; TO ve tutma iyi olsa bile.
- **Havuz** (Sisifos'un getirdiği izleyici söndü, yeni video önce küçük bir kitleye gösteriliyor): gösterim konunun kendi talebine bağlıdır; Türk izleyicinin aradığı bir konu havuzun dışına taşar.
**Ölçüt (Narkissos 48. saat, 26 Kasım):** "narsisizm" kanalın şimdiye kadarki en geniş arama kapısı.
- Gösterim **≥ 8 B** ya da 2. gün tek günde ≥ 5 B → havuz açıklaması güçlenir, kanal cezası zayıflar.
- Gösterim **< 3 B** ve TO ≥ %2, 0:30 ≥ %65 → beşinci kez aynı tablo; o zaman kanal düzeyine bakılır: Studio → Kanal Analytics → Erişim (son 90 gün gösterim eğrisi ve kaynakları), Studio'daki kısıtlama/politika bildirimleri, videolardaki "değiştirilmiş ya da sentetik içerik" ayarı ve aynı tarihte yayımlanan Shorts'ların "izlemeye devam eden" oranı.
- Arası (3–8 B): karar 7. güne kalır.
**Sonuç (26 Kasım, 46. saat; `2026-11-26-narkissos-48saat.md`):** gösterim **2,4 B**, TO %2,8, ortalama izleme %47,6 (kanalın en iyisi); 0:30 eğri gelmediği için bekliyor. Ölçüte göre kanal düzeyine bakılır (beşinci kez aynı tablo). Not: trafik karışımı farklı (önerilen %24,7, kanal sayfası %16, göz atma %41); ceza beklentisini zayıflatıyor ama ölçüt denetimi istiyor.
**Kanal denetimi (26 Kasım gecesi, Studio salt okuma raporu; `2026-11-26-narkissos-48saat.md`):** ceza yok (ihtar, kısıtlama, özgün olmayan içerik uyarısı yok; kitle "çocuklara özel değil"). "Değiştirilmiş içerik" Evet olan (Ran, Mary Stuart, Kafka) ve Hayır olan (Narkissos, Milton) videolar aynı gösterimde: ayar dağıtımı açıklamıyor. Kanalın haftalık gösterimi 1–7 Kas 158,5 B → 64,2 B → 33,7 B → 22–25 Kas 14,5 B (4 gün): her hafta yarıya yakın. **Hüküm: kanal cezası yok; havuz sönüyor.** "Narsisizm" arama kapısı 48 saatte 5 görüntüleme getirdi; önerilen kaynakları narsisizmle ilgisiz genel Türkçe videolar (YouTube videoyu geniş kitlede küçük örneklerle deniyor).
**Shorts notu:** tek bir Shorts'un 400 izlenmesi tek başına sinyal değil; Shorts dağıtımı ilk saatlerde "izlemeye devam eden / kaydıran" oranına bakar. Ölçüt: izlemeye devam eden ≥ %60 ise içerik değil dağıtım, < %50 ise ilk saniyeler sorunlu.
**Shorts sonucu (23 Kasım, kullanıcı):** Elizabeth Shorts'u ("Elizabeth Onu İdam Ettirdi. Taht Kime Kaldı?") izlemeye devam eden **%27**: akışta gösterilen ~1.500 kişinin ~%73'ü kaydırdı, YouTube göstermeyi bıraktı. Ceza değil, ilk saniyeler. Kanalın öteki ölçülen Shorts'u da aynı bantta (Milton %32–38). Ortak yanları: yatay filmden kırpılmış kareler (dikeyde küçük figür, düşük kontrast), üstte başlık bandı, ilk saniyede hareket yok.

## Şerit denemesi (27 Kasım 2026, kullanıcı onayladı; Gılgamış yayından önce yazıldı)
- **Soru:** gösterim neden her videoda 48 saatte 2–3 B'de duruyor? Kanal cezası elendi (26 Kasım denetimi). Kalan iki aday: (1) videolar birbirini beslemiyor (90 günde bitiş ekranı payı %0,1, oynatma listesi %0,4; Narkissos'un önerilen kaynaklarında kendi videomuz yok); (2) kanalın kitle kimliği dağınık (önerilen kaynakları narsisizmle ilgisiz genel videolar; son iki haftada film, Kafka, İngiliz tarihi, mit, Osmanlı art arda).
- **Düzen:** aynı şeritte dört video art arda: Narkissos (24 Kas) → Dorian Gray (28 Kas) → Gılgamış (2 Ara) → Frankenstein (6 Ara); Lale 10 Aralık'a kaydı. Her birinin bitiş ekranında anlatımın adını verdiği video kalır, ikinci öğe şeritteki bir önceki ya da sonraki video olur; Sisifos ve Prometheus'un bitiş ekranları Narkissos'a bağlanır.
- **Tahmin Ş1:** Gılgamış ve Frankenstein 48 saatte **≥ 4 B** gösterim alır (son dört videoda 2,2–2,8 B) ve Gelişmiş mod → Önerilen videolar listesinde şeritteki kendi videolarımızdan en az biri ilk 5'te çıkar.
- **Ara işaret (Dorian, 48. saat, 30 Kasım):** 3,9 B gösterim (son dört videonun en yükseği), ama önerilen kaynaklarının ilk beşinde kanalın videosu yok (ilgisiz eğlence videoları); ek gösterim ana sayfadan (%64), TO %1,5. Şeridin izi henüz yok; Ş1'in sınavı Gılgamış ve Frankenstein.
- **Gılgamış, 48. saat (4 Aralık): Ş1 tutmadı.** 1,8 B (son videoların en düşüğü), TO %3,0; önerilen kaynaklarında Narkissos/Dorian yok (ilk kez konuya yakın yabancı videolar: Drakula, Nurbanu Sultan). Sınavın ikinci yarısı Frankenstein.
- **Dorian, 7. gün (5 Aralık):** 5,1 B gösterim, TO %2,0, 365 görüntüleme; önerilen kaynakları 48. saatle aynı (ilgisiz), Narkissos/Gılgamış yok; ek gösterim göz atmadan (%78). Şeridin izi 7. günde de yok.
- **Gılgamış, 7. gün (9 Aralık):** 3,2 B gösterim (3. günde gecikmiş göz atma dalgası, Frankenstein'dan önce), TO %3,2; önerilen kaynaklarında Narkissos/Dorian/Frankenstein yok (Drakula, Beşiktaş transfer, Nurbanu, İtalyanca belgesel, Monella); önerilen trafiği %23,9 → %8,3, göz atma %82. Çürüyen Ş1'i doğruluyor. Kapak testi eşit bitti (A kalır). Ayrıntı `analiz/2026-12-04-gilgamis-48saat.md` → 7. gün.
- **Frankenstein, 48. saat (8 Aralık): Ş1 tutmadı.** 3,5 B (≥ 4 B değil; ama 48. saat medyanının 1,6 katı), TO %1,4; önerilen kaynakları ilgisiz Türkçe eğlence, kendi videomuz yok, önerilen trafiği %13. **Ş1'in hükmü: çürüdü.** Şeritteki dört videonun hiçbirinde önerilen kaynaklarının ilk beşinde şeritten video çıkmadı; art arda aynı tür + bitiş ekranı zinciri öneri ağında videolarımızı bağlamadı. Gösterim göz atmadan geliyor (%62–78). "Tutmazsa" satırı geçerli: şüpheli paketin ana sayfadaki rekabeti (Gılgamış: TO var, gösterim yok; Frankenstein: gösterim var, TO yok). Ayrıntı `analiz/2026-12-08-frankenstein-48saat.md`.
- **Tahmin Ş2:** kanal genelinde bitiş ekranı payı (son 28 gün) 13 Aralık'ta %0,1'in üstünde, ≥ %0,5.
- **Kanalın haftalık gösterimi (90 gün, Studio):** 25 Eki 124,5 B · 1 Kas 158,5 B · 8 Kas 64,2 B · 15 Kas 33,7 B · 22 Kas 19,1 B · 29 Kas **10,7 B** (dip) · 6 Ara **18,0 B** (TO %1,9; Frankenstein, Dune, Ölümsüzlük). Altı haftalık sönüş ilk kez döndü; şeridin değil, yeni videoların göz atma testlerinin etkisi (önerilen kaynaklarında kendi videomuz yok).
- **Ş2 sonucu (13 Aralık; Studio Gelişmiş mod, 15 Kas – 12 Ara, tarayıcı ajanı salt okuma): tutmadı.** Kanal geneli (Shorts dahil) bitiş ekranı **%0,3** (43 görüntüleme / 17.065; ölçüt ≥ %0,5). Yön doğru: 27 Kasım öncesi 90 günlük %0,1'in üç katı; yalnız uzun videolarda %0,7 (43 / 6.507; ama eski %0,1 bu tabana göre değildi, karşılaştırma kanal geneliyle yapılır). Oynatma listeleri %0,3 (videolarda %0,8; eski %0,4). Mutlak ölçek: bitiş ekranı + oynatma listesi 28 günde 98 görüntüleme (günde ~3,5); uzun video trafiğinin %1,5'i.
- **Şerit denemesinin bütün hükmü (13 Aralık):** Ş1 çürüdü (dört videoda önerilen kaynaklarında şeritten video yok), Ş2 tutmadı (bitiş ekranı %0,3; arttı ama önemsiz ölçekte). **Videolar arası bağ (bitiş ekranı, liste, art arda aynı tür) kanalın gösterim darboğazını açmıyor; deneme kapandı.** Bitiş ekranları kalır (ucuz, zararsız, küçük ama sıfır olmayan katkı), yeni emek konmaz. Uzun videolarda trafiğin %65'i göz atma (TO %3,4), %17'si önerilen (TO %1,5). **Önerilen, gösterimin en büyük kaynağı (48,7 B / 77,2 B = %63) ve en düşük TO'lu yüzey:** ilgisiz videoların yanında küçük kapakla yarışıyoruz. 90 günde de aynı: önerilen gösterimin %64'ü, TO %1,5, ama izlenme süresinin en büyük kaynağı (görüntüleme başına ~5 dk, göz atma ~0,9 dk). Sıradaki şüpheli: **paketin rekabeti, özellikle önerilen panelinde küçük boyda okunurluk** (kapak yazısı ve figür küçük boyda; başlığın ilk kelimeleri). Destek zayıf: Frankenstein'da başlık değişikliğinden sonraki günlerin TO'su %1,9–2,0 (önceki üç gün %1,5); yön doğru, etki küçük ve gösterim o sırada sönüyordu.
- **Tutmazsa:** ana şüpheli yapı değil, kapak ve başlığın ana sayfadaki rekabeti (marka analizi, `2026-11-27-marka-analizi-prompt.md`). Lale (şerit dışı, 10 Ara) karşılaştırma için kullanılır.
- **Takvim değişikliği (3 Aralık):** Lale tampona alındı; 10 Aralık'ta Sokrates çıkıyor. Sokrates mit şeridinin dışında ama yeni bir şeridin (filozoflar) ilk bölümü; karşılaştırma ölçüsü olarak Lale'nin yerini o alır. Ş1 ve Ş2 değişmez. Aynı gün seri içinde üç günlük aralığa geçildi (Epiktetos 13, Seneca 16, Marcus 19, Aristoteles 22 Aralık): bölümlerin 7. gün pencereleri birbirine biner, kanal medyanıyla karşılaştırmada not edilir.

## Dikey Shorts deneyi (Narkissos; 23 Kasım yazıldı, yayından önce)
- **Ne değişti:** yatay filmden kırpma yerine plan başına dikey mercekle yeniden çizim (figür kadrajı dolduruyor, keskin); ilk karede yazılı ve sesli kişisel soru + telefon camında hareket; üstte künye bandı yok; altyazı ortada, sağ sütun boş; 24,5 sn.
- **Tahmin S1:** izlemeye devam eden **≥ %60** (Elizabeth %27, Milton %32–38). Tutarsa: kırpma biçimi bırakılır, Shorts dikey merceğe geçer. %40–60: biçim yardımcı ama ilk saniye hâlâ zayıf. **< %40:** sorun kadraj değil, kanalın Shorts'taki konusu ya da ilk cümle; Shorts bir süre bırakılır.
- **Ölçüm:** Shorts'un 48. saati (Studio → Shorts → "izlemeye devam eden" ve görüntüleme).
- **Ara okuma (≈20. saat, 25 Kasım, kullanıcının ekran görüntüleri):** izlemeye devam eden **%43,2** (kaydıran %56,8); görüntüleme ≈ 1,35 B, eğri ~4. saatte düzleşti (YouTube ilk deneme grubundan sonra göstermeyi bıraktı); kaynak %95,8 Shorts akışı; izlenme süresinin %97,3'ü abone olmayanlardan. **S1 bandı %40–60: biçim yardımcı oldu (Elizabeth %27, Milton %32–38'den +5–16 puan), ilk saniye hâlâ zayıf.** 48. saat değeri gelince kesinleşir.
  - **2. gün (Studio salt okuma raporu, 26 Kasım gecesi):** izlemeye devam eden %43,2, 1.331 görüntüleme, ortalama 0:13 (değişmedi). S1: **kısmen** (%40–60). Aynı tabloda: Sisifos şart Shorts'u (26 Kas) %35,9 · 1.228; Elizabeth %28,3; Kafka %33,7; İkaros %19,1. Narkissos şart Shorts'u (25 Kas) son 15 içerik listesinde görünmüyor.
  - Sonuç olarak yapılan: yayımlanmamış Narkissos şart Shorts'unun ilk 3,5 sn'si sıkılaştırıldı ("Kâhinin cevabı tek bir şarttır:" girişi atıldı; ses "Oğlum uzun yaşayacak mı?" → "Kendini tanımazsa." ile açılıyor, şart 4,1 sn yerine 3,2 sn'de bitiyor ve ilk duyulan söz içeriksiz bir giriş değil, ölüm-kalım sorusu). S2 bu sürümle ölçülür.
  - Not: soru Shorts'u planlanan 26 Kasım yerine uzun videoyla aynı gün yayına girmiş görünüyor (20. saat verisi 25 Kasım öğleden sonra). Narkissos uzun videosunun 48. saat okumasında Shorts'tan gelen izleyici ayrı tutulmalı (Studio → trafik kaynağı "Shorts" satırı).

## Şart Shorts'ları (23 Kasım yazıldı, yayından önce; `shorts-sart/`)
- **Ne değişti:** ilk cümle kişisel soru değil, mitin içindeki tek cümlelik şart (yazılı ilk karede, sesli ≤ 1,5 sn'de); görüntüde şartı çiğnemek üzere olan figür; şart ile çiğnendiği an arası ≤ 15 sn; son kare ilk kareye döner.
- **Tahmin S2 (açılış karşılaştırması):** Narkissos şart Shorts'unda (26 Kasım 20:00; 25 Kasım'da 30 Kasım'dan öne alındı) izlemeye devam eden, aynı mitin soru Shorts'undan (%43,2, 20. saat) **en az 10 puan yüksek**, yani ≥ %53. İkisi de aynı çizim hattı ve aynı sahneler; fark yalnız açılış. Tutmazsa: "şart" kalıbı kanal için ayırt edici değil, 703 binlik İkarus örneği kanalın değil konunun ya da hesabın başarısı.
- **Tahmin S3:** Gılgamış şart Shorts'unda (4 Aralık) izlemeye devam eden **≥ %60** ve görüntüleme Narkissos şart Shorts'unun 48. saatinden yüksek (Gılgamış adı Türkçe aramada daha çok tanınıyor: `talep.py` öneri 14, Narkissos 9).
  - **Sonuç (6 Aralık, 3 gün 21 saat; kullanıcının ekranları): TUTTU.** "Gılgamış'ın Başucundaki Yedi Ekmek" (2 Aralık'ta yayına girmiş): **izlemeye devam eden %60,5** (kanalın ilk ≥ %60 Shorts'u; önceki en iyi dikey Narkissos %43,2), **1,7 B görüntüleme** (Studio sıralaması 1/10; öteki Shorts ~1,2 B), aktif izlenme 851, ortalama izleme %74,6 (döngü yok), 8 beğeni, **2 abone**. Eğri ilk günde doydu, sonra düz: açılış tutmayı çözdü, dağıtım tavanı (~1–2 B) yerinde. Eşikte tek ölçüm: kalıp sayılmadan önce bir kez daha yinelenir (README: 'ilk iki üç Shorts okunmadan kalıp kural sayılmaz'). Ne farklıydı: dikey için yeniden çizilmiş kil kabartma planları, ilk saniyede en güçlü kare (küflenmiş ekmek sırası), şart cümlesi, tanınan ad.
- **Tahmin S6 (Sokrates Shorts'u, 15 Aralık 20:00; yazıldı 6 Aralık, Sokrates sohbeti):** izlemeye devam eden **≥ %55**, 20. ve 48. saatte. Gılgamış kalıbının yinelemesi (yeniden çizim, ilk saniyede en güçlü kare, tanınan ad); farklar açılış (şart yerine bedel: "KAÇABİLİRDİ. KAÇMADI.") ve süre (34,5 → 38,4 sn). Tutarsa kalıp her filmde varsayılan; tutmazsa Gılgamış'ın %60,5'i ya şart yapısından ya tek ölçümden geliyordu, sonraki Shorts şartla açılıp yeniden sınanır. Kaynak `filozoflar/sokrates/RAPOR.md`.
- **Tahmin S7 (Frankenstein Shorts'u, 11 Aralık cuma 20:00; yazıldı 8 Aralık, Frankenstein sohbeti):** izlemeye devam eden **≥ %55**, 20. ve 48. saatte. Açılış ihlalle ("Victor odadan kaçtı…"), yapı tutan kıssanın 7 adımı (sayılı tırmanma: taş, sopa, kurşun; kıvrım "Elimi kaldırmadım."). %55 altı: ihlal açılışı şart ve sonuçtan zayıf. %60 üstü: 7 adımın açılıştan fazla taşıdığına ilk veri. Kaynak `shorts-sart/frankenstein/RAPOR.md`.
- **Marcus Shorts'u ("Marcus Aurelius Bunu Hiç Söylemedi"; 23 Aralık, kullanıcının bildirdiği): 2.300 görüntüleme, kanalın en çok izlenen Shorts'u** (önceki en iyi Gılgamış 1,7 B). "İzlemeye devam eden" yüzdesi henüz bilinmiyor, bu yüzden neden tuttuğu kesin değil. Merkezin okuması: sahte alıntıyla açılıp ikinci cümlede yalanlıyor; planlar dikey için çizildi. Sınama: Kırmızı Başlıklı Kız Shorts'ları, her birinde ayrı açılış yöntemi (`shorts-sart/kirmizi-baslikli/BRIEF.md`).
- **Ölçüm:** her Shorts'un 48. saati (Studio → Shorts → "izlemeye devam eden" ve görüntüleme).
- **Narkissos şart Shorts'u (eski açılışlı 23 Kasım dosyası) yanlışlıkla 25 Kasım'da yayına girdi:** 5. saatte **4 görüntüleme** (kullanıcı). Soru Shorts'u aynı yaşta yüzlerdeydi; bu, akışın ilk deneme grubuna bile girmemek demek. Olası nedenler (sınanacak, kesin değil): aynı filmden, aynı sahnelerle (yüz ve yansıma) bir gün arayla ikinci Shorts, tekrarlayan içerik gibi bastırılmış olabilir; ya da ilk gösterim gecikmeli gelir (Shorts'ta 24–48 saat sonra açılan dalga görülür). Silinmez, 48. saatte yeniden bakılır. **Ders adayı:** aynı filmden iki Shorts arasında en az bir hafta ve farklı sahneler.
- **Tahmin S4 (günlük seri, 26–30 Kasım, 25 Kasım yazıldı):** beş Shorts'tan en az birinde 20. saatte izlemeye devam eden ≥ %55. En yükseği şart ilk sözcükte açılanlardan biri olur (Prometheus ya da İkaros), çünkü soru Shorts'unda kayıp ilk saniyedeydi. Tutmazsa sorun açılış cümlesinde değil, ilk karede ya da Shorts'ta kanalın konusunda aranır.
  - **Ara okuma: Prometheus/Pandora (28 Kasım, 5. saat; kullanıcının ekran görüntüleri):** 1,0 B görüntüleme, izlemeye devam eden **%38,7** (kaydıran %61,3), ortalama izleme yüzdesi %92, 3 beğeni; Studio sıralaması 10'da 9. Şart ilk sözcükte (0,1 sn) olmasına rağmen soru açılışlı Narkissos'un (%43,2) altında, Sisifos şartının (%35,9) üstünde. Kalan izleyici videoyu sonuna kadar izliyor (%92): içerik tutuyor, kayıp ilk saniyede. 20. saat değeri gelince S4 kesinleşir; şimdilik ≥ %55 görünmüyor.

## Kapak biçimi: kanıt nesnesi mi, eylem mi? (2 Aralık 2026, üç videonun yayınından önce yazıldı)
Kaynak: `analiz/2026-12-02-hikaye-ve-kapak-formatlari.md`. İki açıklama karşı karşıya:
- **İç gözlem** (`kanal/KAPAK_SISTEMI.md`, iki video): eylem ya da bedel söyleyen yazı kazanır (Narkissos %61, Dorian %59).
- **Dış iddia** (Tuan Le, 1of10): kanıt gibi görünen nesne ve tek bir yetki işareti kazandırır.
Kapaklara dokunulmadı; testler zaten kurulu. Ölçü: "Test ve karşılaştır" sonucu (izlenme süresi payı). ≥ %55 kazanır; arası berabere.

| # | Tahmin | Nasıl sınanır | Sonuç |
|---|---|---|---|
| K1 | **Çernobil:** A "BAKAN İÇTİ" (eylem, figür) B "58 BİN TON NEREYE?"yi (nesne, sayı) geçer. Dış iddia B'yi söyler. Rakip akış testinde de A ayrışıyor, B renk olarak en yakın rakibe 16 birim | test sonucu, 14 Aralık'tan sonra | |
| K2 | **Stanford:** A "RASTGELE SEÇİLDİ" (kişi, eylem) B "BANTTA NE İSTENDİ?"yi (kanıt nesnesi, soru) geçer. Dış iddianın en temiz sınandığı test: B tam bir kanıt kapağı | test sonucu, 18 Aralık'tan sonra | |
| K3 | **Frankenstein:** B "18 YAŞINDA YAZDI" (yetki işareti: yazarın yaşı) A "ELİNİ UZATTI"yı geçmez. Burada iki açıklama da eylem içeriyor; dış iddia B'yi söyler | test sonucu, 6 Aralık'tan sonra | 48. saat: A %61, B %38, sonuçlanmadı; TO < %2 kuralıyla test durduruldu, A kaldı. **7. gün: "tümü iyi", A %54 / B %45, berabere;** yön tahminle aynı, kesin değil |
| K4 | **Sıcak ışık odağı** (14 Aralık; Studio asistanının kapak değerlendirmesinden, `analiz/2026-12-14-studio-asistani-kapak.md`): odakta tek sıcak ışık kaynağı (alev, kandil, ışık düşen nesne) olan kapak, aynı videonun böyle bir odağı olmayan kapağını "Test ve karşılaştır"da geçer. İlk sınama: sıradaki kapak hunisinde (seri-2 ilk bölüm) bir sıcak odaklı, bir odaksız aday aynı yazıyla teste girer | ilk test sonucu, 7 Ocak sonrası | |
| K5 | **Önerilende tanıdık ad** (15 Aralık; Studio asistanı: önerilen TO %1,58, göz atma %3,54; `analiz/2026-12-15-studio-asistani-yeni-izleyici.md`): başlığında tanıdık ad (Odysseus, Kiklop) bulunan video, son 5 uzun videonun önerilen TO medyanını geçer. Sınama: seri-2 1. bölüm, 7. gün trafik kaynağı kırılımında önerilen TO | 14 Ocak | |
| K6 | **Tek sözcük, tek odak, açılışla örtüşen vaat** (15 Aralık; Theodora kapak C "KAÇMADI"): (16 Aralık son hâli: test M mozaik yüz / K yüzsüz, yazı aynı) **yüzlü M, yüzsüz K'yı izlenme süresi payında ≥ %55 ile geçer** (yüz etkisi); Theodora 7. gün TO ≥ son 5 çizgisi (%2,4) | 11 Ocak (Theodora 7. gün) | |

Hüküm: üçünden ikisi dış iddia yönünde çıkarsa "kanıt nesnesi" kapak sistemine bir seçenek olarak girer ve iç gözlem kural olmaz. İkisi iç gözlem yönünde çıkarsa iç gözlem kapak yazısı kuralına girer (üçüncü video koşulu karşılanır).

## Sokrates (Filozofların bedeli 1; yayın 13 Aralık 2026 pazar 18:00 (3 Aralık: önce 10; seri üç gün kaydı, önüne Dune); 48. saat 15 Aralık, 7. gün 20 Aralık; 3 Aralık yazıldı, seslendirmeden önce)
| # | Tahmin | Ölçü | Neden | Tutmazsa ne öğreniriz |
|---|---|---|---|---|
| SK1 | 0:30'da kalan izleyici **≥ %63** (kanal medyanı %61) | Studio elde tutma, `araclar/analiz/elde_tutma.py` | Kanca kapak A'nın vaadini ~0:05'te (kâse, "kaçmadı"), kapak B'ninkini ~0:13'te (tablo, ayak ucundaki Platon) karşılıyor; köprü sıfır, kimlik cümlesi kâseye gömülü (Dorian dersi); hikâye ~0:33'te başlıyor (B01). Gerçek timeline (B05 çıktıktan sonra): A vaadi 0:00.6–0:05.6, B ~0:12, hikâye 0:41, **mahkeme 1:57** (merkezin hedefi 1:45; 48. saatte 0:41–1:57 eğimi ayrıca okunur), kâse E17 8:07, film 12:35 | İki vaatli kanca ağır geliyor; sonraki bölümde tek vaat |
| SK2 | Eğrinin en yüksek "yeniden izleme" ya da en düz bölgesi **son gün bölümünde** (E15–E25, kâseden son söze), ikinci yarının ortalamasından ≥ 3 puan yukarıda | Studio "Önemli anlar" ve eğri | Dram ölçüsüyle verilen bedel anı, kanalın imzası; Narkissos'ta "Önemli an" kapağın vaadiydi | Bedel anı tek başına tutmuyor; doruk Platon bölümündeyse "okuyucu sahnesi" asıl çekici |
| SK3 | Kapak testinde **A "KAÇABİLİRDİ. KAÇMADI."**, B "BU ADAM ORADA YOKTU"yu izlenme süresi payında **≥ %55** ile geçer | YouTube "Test ve karşılaştır" | İç gözlem (Narkissos, Dorian): eylem ya da bedel söyleyen yazı kazandı. B "kanıt + ok" biçimi; tahmin K1–K3 ile aynı soruyu sınar | B kazanırsa: kanıt + tanınan tablo + ok, eylem yazısını geçebiliyor (dış iddia kanalda ilk kez tutar) |

**48. saat (15 Aralık, ~53. saat; `analiz/2026-12-15-sokrates-48saat.md`):** SK1 **tuttu** (0:30 %65 Studio / %64,3 araç; 0:41–1:57 eğimi −6,4 puan/dk, dikliğin hemen hepsi 0:41–1:20'deki tanıtım sahnelerinde, Otuzlar düz). SK2 **tutmadı** (son gün bölümü ikinci yarının yalnız +1 puan üstünde; en büyük kabarma 9:42 Platon bölümünde +3, gürültü sınırında; 7. günde yeniden). SK3 bekliyor (16 Aralık: test sonuçlanmadı; 7. günde). Studio "Düşüş" 10:46–11:08 (−5): Fable'ın art arda çekince bulgusu doğrulandı. Son 25 sn −17,7 puan (abone çağrısı yok, "ekranda" var; 11 videonun medyanı 15,9): İV5 için çağrılı karşılaştırma noktası. Paylaşım sayısı bekliyor.

Ek kayıt (tahmin değil): 48. saatte paylaşım sayısı. Paylaşım cümlesi: "Sokrates hiç kitap yazmamış; bildiğimiz her şeyi, öldüğü gün odada bile olmayan Platon yazmış."

## Epiktetos (Filozofların bedeli 2; yayın 16 Aralık 2026 çarşamba 18:00 (3 Aralık: önce 13); 48. saat 18 Aralık, 7. gün 23 Aralık; 2 Aralık yazıldı, seslendirmeden önce)
| # | Tahmin | Ölçü | Neden | Tutmazsa ne öğreniriz |
|---|---|---|---|---|
| EP1 | 0:30'da kalan izleyici **≥ %62** (kanal medyanı %61; Sokrates SK1 %63) | Studio elde tutma, `araclar/analiz/elde_tutma.py` | Kanca bir olayla açılıyor (bacak, "kıracaksın"), iki kapağın vaadi ilk ~15 sn'de (A 0:00–0:05, B ~0:12), köprü yok, kimlik cümlesi tek (Pamukkale). Hikâye B01'de, ~0:30'da | Tanıdık kapı küçük (13 B): kancanın gücü düşük talebi taşımıyor; seri izleyicisi (bitiş ekranı) ayrıca okunur |
| EP2 | Kapak testinde **A "ACIYA GÜLÜMSEDİ"**, B "BELKİ HİÇ OLMADI"yı izlenme süresi payında **≥ %55** ile geçer | YouTube "Test ve karşılaştır" | Eylem söyleyen yazı (Narkissos, Dorian; Sokrates SK3 sürüyor). B şüphe söyleyen yazı, yırtık yüzey biçimi ilk kez | B kazanırsa: "bildiğin hikâye yanlış olabilir" vaadi eylem yazısını geçebiliyor; şüphe kapakları seri boyunca denenir |
| EP3 | Eğrinin en düz bölgesi ya da "Önemli an" **"Peki bacak?" bölümünde** (G01–G15), ikinci yarının ortalamasından ≥ 3 puan yukarıda | Studio "Önemli anlar" ve eğri | Başlığın sorusu orada cevaplanıyor (olgu cümlesi G09 ve Epiktetos'un kendi cümlesi G12) | İzleyici cevabı başta bekliyor ya da kaynak karşılaştırması soyut kalıyor; sonraki bölümde cevap sahneyle (görüntüyle) verilir |

Ek kayıt (tahmin değil): 48. saatte paylaşım sayısı. Paylaşım cümlesi: "Herkesin anlattığı 'kıracaksın' hikâyesini Epiktetos'un kendisi hiç anlatmamış; ilk anlatan, ölümünden yarım yüzyıl sonra yazan biri."

## Seneca (Filozofların bedeli 3; yayın 19 Aralık 2026 cumartesi 18:00 (3 Aralık: önce 16); 48. saat 21 Aralık, 7. gün 26 Aralık; 2 Aralık yazıldı, seslendirmeden önce)
| # | Tahmin | Ölçü | Neden | Tutmazsa ne öğreniriz |
|---|---|---|---|---|
| SE1 | 0:30'da kalan izleyici **≥ %62** (kanal medyanı %61) | Studio elde tutma, `araclar/analiz/elde_tutma.py` | Kanca iki olayla açılıyor (derslik → 16 yıl sonra ölüm emri), iki kapağın vaadi ilk ~15 sn'de (A 0:00–0:08, B ~0:10), köprü yok. Çerçeve: izleyici sonu baştan biliyor, merak "neden" ve "nasıl"da | Çerçeve (sonu baştan söylemek) merakı tüketiyor; sonraki bölümlerde bedel anı kancada yalnız ima edilir |
| SE2 | Kapak testinde **B "YOKSULLUĞU ÖĞÜTLEDİ"**, A "ZORBAYI O YETİŞTİRDİ"yi izlenme süresi payında **≥ %55** ile geçer | YouTube "Test ve karşılaştır" | "seneca" aramasının izleyicisi Seneca'yı öğüt rafından tanıyor; öğütçünün çelişkisi (servet) ona doğrudan dokunuyor. A'nın vaadi (Neron) "seneca" arayan için ikincil | A kazanırsa: tanıdık kötü adam (Neron) tanıdık filozoftan güçlü kapı; Marcus'ta kapakta "tanınan karşıt" denenir |
| SE3 | Eğrinin ikinci yarısında en düz bölge ya da "Önemli an" **son gece (F01–F19)**; ikinci yarının ortalamasından ≥ 3 puan yukarıda. Ölümden (F18) sonraki ~60 sn'de (G, H) düşüş ≥ 5 puan | Studio "Önemli anlar" ve eğri | Bedel anı Tacitus'un ayrıntısıyla (dram ölçüsü); ölümden sonra söylenti, kayıp metin ve raf: hikâye bitince izleyici gider kuralı | Düşüş 5 puandan küçükse raf sahnesi (H04–H06) hikâyenin parçası gibi okunuyor: kanalın "iksir" sahneleri için örnek |
| SE4 | (16 Aralık, yayından önce; başlık "Neron Hocasına Ölmesini Emretti" oldu) 48. saatte TO **≥ %2,0** (48. saat çizgisi %1,5; Sokrates %1,7) | Studio, 48. saat | İfade başlığı: tanıdık ad (Neron) + olmuş olay, sorusuz. Serinin önceki iki bölümü soru başlığıyla çıktı; aynı seri, aynı kapak dili, değişen başlık kalıbı | İfade başlığı bizde soru başlığını geçmiyor; "Ad: sen-sorusu?" ve soru kalıbı varsayılan kalır (Studio'nun iyi dediği üç kapak da o kalıpta). Uyarı: tek video; başlıkta "Seneca" adı da yok, fark addan da gelebilir |

Ek kayıt (tahmin değil): 48. saatte paylaşım sayısı. Paylaşım cümlesi: "Seneca öldüğü gece yazıcılarına uzun uzun yazdırmış; Tacitus 'zaten herkes okuyabiliyor' diye aktarmamış. Bugün o metin yok."

## Marcus Aurelius (Filozofların bedeli 4; yayın 22 Aralık 2026 salı 18:00 (3 Aralık'ta önce 19); 48. saat 24 Aralık, 7. gün 29 Aralık; 2 Aralık yazıldı, seslendirmeden önce)
| # | Tahmin | Ölçü | Neden | Tutmazsa ne öğreniriz |
|---|---|---|---|---|
| MA1 | 0:30'da kalan izleyici **≥ %62** (kanal medyanı %61) | Studio elde tutma, `araclar/analiz/elde_tutma.py` | İki kapağın vaadi ilk ~15 sn'de (A 0:00 defter, B ~0:12 okunmadan yok edilen mektuplar), kimlik tek cümle, köprü yok; kanca bir ayna kuruyor (okunan defter / okunmayan mektuplar) | Kanca olay değil fikir gibi okunuyor: "defter" vaadi sahne olmadan tutmuyor; sonraki bölümde kanca tek olayla açılır |
| MA2 | Kapak testinde **B "ADLARINI BİLMEK İSTEMEDİ"**, A "KENDİNE YAZDI"yı izlenme süresi payında **≥ %55** ile geçer | YouTube "Test ve karşılaştır" | B bir eylem ve reddedilen bilgi (çelişki); A kitabı bilen rafın diline yakın ("Kendime Düşünceler"), ayrışması zayıf olabilir | A kazanırsa: tanıdık kitap adı çelişkiden güçlü; "Kendime Düşünceler" kapısı kapakta da taşınır |
| MA3 | Eğrinin en düz bölgesi ya da "Önemli an" **"Okunmayan mektuplar" bölümünde** (E01–E11), ikinci yarının ortalamasından ≥ 3 puan yukarıda | Studio "Önemli anlar" ve eğri | Kapak B'nin ve D2 merakının cevabı orada (ödülün alınması, okunmadan yok edilen mektuplar, iki anlatı) | Doruk sahne değil anlatı olarak geçiyor; bedel anı görüntüde daha güçlü kurulmalı |

Ek kayıt (tahmin değil): 48. saatte paylaşım sayısı. Paylaşım cümlesi: "Marcus Aurelius kendisine ihanet edenlerin mektuplarını okumadan yok ettirmiş, adlarını öğrenip nefret etmek zorunda kalmamak için. Biz ise onun kimseye yazmadığı defterini yüzyıllardır okuyoruz (DOGRULAMA 16: "1.800 yıl" abartı)."

## Kapak hunisi (3 Aralık 2026, Aristoteles'in kapağından önce yazıldı)
Sapma: iki taslak yerine 8–10 kapak, ucuz eleme, üç kapaklı test (`kanal/KAPAK_SISTEMI.md` → Kapak hunisi). Küçük örneklem: tek video karar vermez, Stanford ya da Lale'de tekrarlanırsa okunur.

| # | Tahmin | Ölçü | Sonuç |
|---|---|---|---|
| KH1 | Huniden çıkan Aristoteles kapakları (a) 48. saatte TO ≥ %2,0 getirir (kanal medyanı %1,8, Dorian %1,5) ve (b) üçlü testte kazanan kapak ≥ %45 pay alır (üç kapakta eşit dağılım %33; belirgin galip, elemenin gerçek bir fark seçtiğini gösterir). İkisi de tutmazsa huninin maliyeti boşa gitmiştir, iki taslağa dönülür. | Aristoteles 48. saat TO; kapak testi payları (test bitiminde) | |

## Otorite yüzü (4 Aralık 2026; Sokrates 13 Aralık ve Marcus 22 Aralık kapak testleri; `analiz/2026-12-04-otorite-yuzu.md`)
| # | Tahmin | Ölçüm | Sonuç |
|---|---|---|---|
| OY1 | Gönderinin iddiası doğruysa büst kapağı C, aynı yazılı A'dan yüksek izlenme süresi payı alır. Başkanın beklentisi: Sokrates'te C > A (yüz tanınıyor); Marcus'ta fark ±5 puan içinde (yüz yarı tanınıyor, rakip akış zaten büst dolu). İkisinde de C ≤ A ise "tanınan yüz" kapak tavsiyesine girmez; ikisinde de C > A ise ikinci seride bir videoda daha sınanır; ayrışırsa tanınırlık ayrımı (Sokrates ↔ Marcus) not edilir. *4 Aralık: Marcus C önce iptal edildi (fotoğraf alınamadı), aynı gün fotoğraf alınınca üretildi. Derleme sohbeti de kullanıcının önerisiyle bir C yaptı (beş portre yan yana; DR4): deneme üç videoda, ama derleme C'si tek yüz değil dizi olduğu için ayrı okunur. 5 Aralık: Lale'ye de C (gerçek 1635–45 lale kitabı sayfası; yüz değil dönem nesnesi): "gerçek görsel" sorusunun yüzsüz sınaması.* | YouTube "Test ve karşılaştır" payları (test bitiminde) | |
|  | *8 Aralık:* Sokrates'te C yerine C2 test ediliyor (aynı yazı ve büst; zemin David'in duvarı, tek odak). OY1 sorusu (büst ve tanınan yüz vs. vazo figürü) değişmez; C2'nin zemini ve kurgusu da kazanırsa ayrılamaz, not düşülür. | | | |

## Sonuçlar
(48. saat ve 7. gün verisi geldikçe doldurulur. Üç tahminden ikisi tutmazsa araç ve kurallar gözden geçirilir.)
- **Mary Stuart (45. saat, 22 Kasım):** M1 ve M3 tuttu, M2 tutmadı. Tempo aracının M işareti inceltilir: "göre" sözcüğü değil, olaydan kopuk açıklama kaybettiriyor (1:12–1:36 arma ve meşruiyet: 24 sn'de −11; 17:38–18:03 "Neden kırmızı?" yorumu: −7). Ayrıntı `2026-11-22-mary-stuart-45saat.md`.
- **Mary Stuart (7. gün, 27 Kasım):** M1 sınırda tuttu (5 puan), M2 tutmadı, M3 tuttu. Hüküm değişmedi. Kapak testi berabere (%57/%42). 3,0 B gösterim, dalga yok.

## Aristoteles (yayın 25 Aralık 18:00; 48. saat 27 Aralık, 7. gün 1 Ocak; kaynak `filozoflar/aristoteles/tahminler.md`)

| # | Tahmin | Gerekçe | Ölçüm (48. saat) | Sonuç |
|---|---|---|---|---|
| AR1 | 0:30'da elde tutma ≥ seri medyanı (Sokrates–Marcus'un 0:30 değerlerinin medyanı); kanca sondan açılıyor ve ilk 15 sn'de iki kapağın vaadi (vasiyet, kâse) görünüyor | önceki dört kanca şimdiki zamanda sahneyle açıldı; sondan açılış bu bölümde ilk kez | Studio elde tutma, `araclar/analiz/elde_tutma.py` | |
| AR2 | Ortalama izleme yüzdesi seri medyanının ≥ 5 puan üstünde; film 6:14,8 (seride en kısa; tahmin yazılırken 6:26) | "uzunluk tutmayı bozmaz" kuralına karşı sınama: kısalık tek başına yüzdeyi yükseltir mi, yoksa yüzde süreye bağlı değil mi? Yüzde yükselip izlenme süresi düşerse kısalık kazanç değil | Studio ortalama izleme %, ortalama izlenme süresi | |
| AR3 | Bitiş ekranındaki Sokrates öğesine tıklama, serinin önceki bölümlerindeki "sıradaki bölüm" öğelerinin medyanının üstünde | son bölüm başa dönüyor; başlık Sokrates'i adıyla anıyor | Studio bitiş ekranı öğe tıklama oranı | |

## Dune Mesihi (yayın 9 Aralık 18:00; 48. saat 11 Aralık, 7. gün 16 Aralık; film vizyonu 18 Aralık sonrası ek ölçüm; kaynak `dune-mesihi/tahminler.md`)

- **DM1 (film dalgası, arama):** 7. günde arama trafiği payı kanal medyanının (~%5–8, eski videolarda 7 günde aramadan 5–11 görüntüleme) üstünde olur: **≥ %15**. Gerekçe: "dune mesihi özet" niyeti tam bizim anlatımımız ve film öncesi ilgi artıyor. 18–25 Aralık arası arama payı 7. günün de üstüne çıkar (ikinci ölçüm).
- **DM2 (tutma, kanca):** 0:30'da kalan ≥ %65 (medyan %61). Gerekçe: ilk iki cümle iki kapağın vaadini 5 sn içinde karşılıyor, kimlik + sürpriz uyarısı tek cümle, hikâye ~0:25'te başlıyor.
- **DM3 (somut olay):** en büyük içerik kaybı (eğride ±3 puanı aşan ilk düşüş) "İki okur" bölümünde (I01–I03, Campbell ve Herbert), hikâye bitip yorum başlayınca olur; C bölümündeki sayılar (altmış bir milyar) ise düz ya da yükselen kalır. Tutmazsa: okuyucu sahnesi mektup nesnesiyle olay gibi tutuyor demektir. *Ek (4 Aralık):* başlığın soru haritası (`analiz/2026-12-04-senaryo-cercevesi.md`) da aynı yeri, I bölümünü (5:05–5:38, başlığın sorusu değil) gösteriyor; DM3 tutarsa harita yöntemine bir kanıt.
- **48. saat sonuçları (11 Aralık; `analiz/2026-12-11-dune-48saat.md`):** DM2 **tutmadı**: 0:30 %57 (Studio %57); 0:10 %70, ilk 6 sn'de −25. DM3 **tutmadı**: "İki okur" bölümü yükseldi (+4; okuyucu sahnesi nesneyle tutar, tahminin "tutmazsa" satırı). Sayılar (C) düz, o yarı tuttu. Asıl kayıp 0:30–1:16'daki tanıtım listesinde (−21). DM1 için ara değer: arama %3,7 (≈ 6 görüntüleme), terim verisi yok; hüküm 16 Aralık'ta ve 18–25 Aralık'ta. AÇ1 için Dune'un 48. saat 0:30'u %57.
- **7. gün sonuçları (16 Aralık; `analiz/2026-12-16-dune-7gun.md`):** DM2 **tutmadı**: 0:30 %60,8 (48. saatte %57). DM3 değişmedi: en büyük kayıp tanıtım listesinde (−13; 48. saatte −21), "İki okur" düz. DM1 **bekliyor** (Dune'un trafik kaynağı tablosu gelmedi); önerilende Dune videolarından 11 görüntüleme var. AÇ1 için Dune'un 7. gün 0:30'u %60,8. Eğri 7. günde iyileşti (0:10 77, 2:00 47, 5:00 38); gövde eğimi 1,7 → 2,8 puan/dk.
- **DM4 (kaynak bloğu, gözlem; tahmin değil):** açıklamadaki "doğruladıklarımız ve düzelttiklerimiz" bloğu. 7. günde: kaynak, doğruluk ya da düzeltme sözü geçen yorum sayısı ve izleyicinin bildirdiği yanlış (varsa). Karşılaştırma yok, kayıt.

## Derleme: Filozofların bedeli (yayın 28 Aralık 2026 18:00 (4 Aralık; önce 4 Ocak); 48. saat 30 Aralık, 7. gün 4 Ocak; kaynak `filozoflar/derleme/tahminler.md`)

| # | Tahmin | Ölçü | Tutarsa | Tutmazsa |
|---|---|---|---|---|
| DR1 (DERLEME kural 10) | Derlemenin **TV payı**, beş bölümün TV paylarının ortalamasından yüksek | 7. gün, izlenme süresi içinde TV yüzdesi | uzun ve sakin derleme TV oturumuna gidiyor (Mary Stuart %32 bulgusu ikinci kez); her seri sonunda derleme varsayılan olur | TV payı uzunluktan değil konudan geliyor; derleme tek başına TV'yi çekmiyor |
| DR2 (DERLEME kural 10) | Derlemenin **gösterim başına izlenme süresi** (TO × ortalama izleme süresi), serinin en iyi bölümününkinden yüksek | 7. gün; TO ve ortalama izleme süresi (dakika) | 43 dakikalık süre, düşük ortalama izleme yüzdesine rağmen gösterim başına daha çok dakika getiriyor | derleme bölümleri emiyor ama gösterim havuzuna katkısı bölümlerden fazla değil |
| DR3 (kapak) | Kapak A ("BİRİ KALDI. BİRİ KAÇTI.", insanlı) B'yi ("İLKİ ZEHİRDİ", yalnız nesne) izlenme süresi payında ≥ %55 ile geçer | "Test ve karşılaştır" sonucu | insanlı kapak + seçim çatışması; Marcus MA2 ile birlikte "insansız nesne kapağı zayıf" dersi | nesne kapağı en az eşit: kanıt nesnesi kalıbı güçlenir |
| DR4 (kapak C, 4 Aralık) | Üçlü testte C (beş gerçek portre, A ile aynı yazı) A'dan yüksek izlenme süresi payı alır mı? Başkanın beklentisi: C ≤ A. "Filozofların hayatı" aramasında rakiplerin ikisi aynı biçimde (yan yana büstler), C renkte ayrışmıyor (en yakın rakibe 16 birim); ama ana sayfa trafiğinde (%80) tanınan yüzler ve "beş" vaadi işe yarayabilir | "Test ve karşılaştır" payları | merkezin OY1 denemesiyle birlikte okunur: üç videoda C > A ise gerçek portre kapak varsayılan aday olur | portre dizisi derlemede de film figürünü geçemiyor |

## İkinci seri, film sürümü (5 Aralık, merkez; "tek film" ölçüsü; seri Odysseia seçilirse geçerli, seçim 19 Aralık)

| # | Tahmin | Ölçü | Tutarsa | Tutmazsa |
|---|---|---|---|---|
| F1 | Baştan film olarak kurulan ikinci seri sürümünün **ortalama izleme yüzdesi**, Filozoflar derlemesininkinden **en az 3 puan** yüksek | 7. gün, ortalama izleme %; derlemenin 7. gün değeriyle | tek kahraman + perde yapısı uzun videoda tutmayı taşır; "derleme değil film" varsayılan olur, yalnız-uzun video yeniden tartılır | fark yapı değil uzunluktan; film sürümü derleme gibi düşük maliyetli ek olarak kalır |

## Açılış: ilk cümle (8 Aralık, merkez; `analiz/2026-12-08-acilis-karsilastirmasi.md`)

| # | Tahmin | Ölçü | Tutarsa | Tutmazsa |
|---|---|---|---|---|
| AÇ1 | İlk cümlesi ≤ 8 kelime olan Dune, Sokrates, Epiktetos, Seneca ve Marcus'un 7. gün 0:30 medyanı **≥ %60** | her birinin 7. gün eğrisi (`elde_tutma.py`) | kısa ilk cümle kanca kuralı olur (CLAUDE.md açılış tavsiyesine) | ilk cümle ayırmıyor; düşüşün nedeni trafik ya da konu, 0:30 analizi trafik kaynağına döner |

## Ölümsüzlük (salyangoz / Makropulos; yazıldı 9 Aralık, yayın tarihi merkezde; kaynak `olumsuzluk/tahminler.md`)

| Kod | Tahmin | Gerekçe | Ölçüm | Sonuç |
|---|---|---|---|---|
| ÖL1 | 7. gün 0:30 elde tutma ≥ %60 | İlk cümle 4 kelime ("Bir salyangoz seni kovalıyor."), kural + istisna ikinci cümlede; aranan kapıyla açılış (AÇ1 ile aynı yön) | 7. gün eğrisi | |
| ÖL2 | 7. günde YouTube arama trafiği payı ≥ %10 ve en çok arama terimi "ölümsüz salyangoz" ailesinden | Niyet uyumu: arayan tam bu düşünce deneyinin anlamını arıyor; son 12 ayda 3 video (boş). Önceki iki videoda tanıdık ad aramadan 7–11 görüntüleme getirdi; burada niyet de uyuyor | Studio → trafik kaynakları → YouTube araması | |
| ÖL3 | Gövdedeki en büyük düşüş H bölümünün başında (Williams, "1972, Berkeley"): bölüm başına göre ≥ 3 puan | Hikâye G13–G14'te kapanıyor; "hikâye bitince izleyici gider" (3 video). Okuyucu sahnesi kısa (8 cümle) tutuldu ama yine de kuyruk | 7. gün eğrisi, H01 saniyesi seslendirmeden sonra yazılır | |
- **48. saat ara değerleri (13 Aralık; `analiz/2026-12-13-olumsuzluk-48saat.md`):** ÖL1 yolunda (0:30 %69, abone payı %74,8 şişirebilir). ÖL2 şimdilik tutmuyor (arama %3,0, 7 görüntüleme, terim verisi yok). ÖL3 sınırda (H başında −3, gürültü içinde); gövdenin asıl düşüşü Janek'in intiharı haberinde (2:28–2:41, −9). AÇ1 için Ölümsüzlük 48. saat 0:30 %69. Hüküm 18 Aralık (7. gün).

## Theodora (biyografi 1; yazıldı 13 Aralık, yayından önce; yayın tarihi kullanıcıda)
Başlık "532'de Ayasofya Yandı. Gemiye Biner miydin?"; ilk cümle "Şehir beş gündür yanıyor." (4 kelime); 10:44; kapak testi A/B. Çizgiler: 48. saat (13 Aralık) TO %1,5, gösterim 3,5 B, görüntüleme 161, 0:30 %57; 7. gün 0:30 %63.
| Kod | Tahmin | Gerekçe | Ölçüm | Sonuç |
|---|---|---|---|---|
| TH1 | 48. saatte görüntüleme ≥ 161 **ve** TO ≥ %1,8 | "Ayasofya" tanıdık kapı (ilk 10 medyanı 429 B) + filmin kendi sorusu; Ölümsüzlük (237, %1,8) çizgisi | Studio genel bakış, erişim | |
| TH2 | 7. gün 0:30 ≥ %63 | İlk cümle 4 kelime, tek görüntü; ikinci cümle de kısa (kanca tavsiyesi, 5 videoda kısa medyan %66,5) | 7. gün eğrisi (`elde_tutma.py`) | |
| TH3 | 7:34 (olayın bitişi) ile 9:05 arası kayıp, 3:00–7:30 gövde eğiminin (puan/dk) ≥ 1,5 katı | Fable son okuması: iki izleyici 8:04–9:02'de ayrılıyor (olay bitti, kaynak eleştirisi başlıyor); görüntü düzeltildi ama yapı aynı | 7. gün eğrisi | |
| TH4 (kapak) | Kapak testinde kazanan kol ≥ %55 izlenme süresi payı | İki ayrı vaat (A: söz/iktidar, B: bedel); kanal dersi: aynı fikrin iki yazılışı berabere biter | Test ve karşılaştır | |
| TH5 (yeniden kurgu; 16 Aralık, yayından önce) | 7. gün 0:30→3:00 kaybı, son 5 uzun videonun aynı aralıktaki medyanından ≥ 3 puan küçük | İsyan öne alındı: Neon'a göre hikâye 3:04 yerine 0:35'te başlıyor, konuşma 5:07 yerine 3:42'de (`biyografi/theodora/yapim_turlari/23-animatik-neon-*.md`). Tutmazsa: sıra değil konu/kapı | 7. gün eğrisi | |
| TH6 (geri dönüş) | 7. gün eğrisinde 2:45–3:40 (otuz yıl geriye) eğimi, 0:35–2:45 eğiminin ≤ 1,5 katı | Geri dönüş 53 sn ve "bu kim?" anında; Neon orada ilgi 2/5 verdi. Aşarsa: geri dönüş sonraki işte ≤ 30 sn ya da hiç | 7. gün eğrisi | |
| TH7 (kapak, 16 Aralık; TH4'ün yerine) | Üç kapaklı testte (1: "BİR GÜNDE / 30.000+" askerler, 2: "KAÇMAYI / REDDETTİ" yüz, 3: "BİRİ / KAÇACAKTI" iki figür) kazanan 1 olur ve payı ≥ %40; 48. saat TO ≥ %2,0 | Üç uzak vaat (olay, yüz, ikilem); Neon ve Carbon ikisi de 1'i birinci koydu. Berabere biterse (hiçbiri ≥ %40): bu kanalda TO'yu kapak biçimi değil konu belirliyor hükmü güçlenir | Test ve karşılaştır; Studio erişim | |

## Kurgu temposu (14 Aralık 2026; `analiz/2026-12-14-kurgu-temposu.md`, yayından önce yazıldı)
| # | Tahmin | Ne zaman | Sonuç |
|---|---|---|---|
| KT1 | **Theodora:** 30–60 sn ASL 6,3 sn (0–30'un iki katı). 7. gün 0:30→1:00 kaybı kanal medyanından (−9) ≥ 3 puan büyük çıkmaz. Çıkarsa, sonraki videoda 30–60 sn ASL ≤ 4,5 sn ve tanıtım cümlesi yok | 11 Ocak (7. gün) | |
| KT2 | **Kesme nötr:** ilk cümlesi ≤ 8 kelime olan iki sonraki videoda 0–30 sn kesme sayısı 5'ten 8'e çıksa bile 7. gün 0:30 farkı ±3 puan içinde kalır (0:30'u 0:10 belirler) | seri-2 ilk iki bölüm | |
| KT3 | **Düşüş içerikte:** sonraki üç videoda Studio'nun her "Düşüş" aralığı, kesme sıklığından bağımsız, tanıtım/ad listesi, soyut açıklama ya da bağlamsız alıntı cümlesine denk gelir | üç video sonra | |
| İV1 | **Ölümsüzlük 7. gün eğrisi:** Janek haberi (2:28–2:41) ≥ 5 puanlık düşüş olarak kalır; 48. saatte ≤ 4 puanlık öteki gövde kıpırtıları (0:56 −6 hariç, H05 7:02 dahil) ±3 içine iner. Tutmazsa 48. saat tek anları da güvenilir sayılır | 18 Aralık | |
| İV2 | **Sokrates 7. gün:** 0:30–2:00 arasındaki en dik 12 sn düşüş, ≥ 2 yeni ad içeren (ya da tempo_kontrol A bayraklı) cümleye denk gelir. Tutmazsa "tanıtım listesi kaybettirir" dersi konum (erken düşüş) etkisi olabilir | 20 Aralık | |
| İV3 | **Abone çağrısı sonda:** bundan sonraki her videoda (7. gün ya da ömür boyu kart eğrisi) hikâye sonundan sonraki kaybın ≥ %70'i abone çağrısının başından bitişe dek; kavram/okuyucu bloğunun eğimi hikâye sonundan önceki 2 dk'dan en çok 2 puan/dk daha dik. Çağrısı sondan çıkarılan ilk videoda son 30 sn kaybı 11 videonun medyanından küçük | ilk çağrısız video | |
| İV4 | **İlk perde:** 0:30–3:00'te soyut/tanıtım penceresi taşıyan sonraki videoda bu pencereler olay pencerelerinden ≥ 2 puan/dk daha dik; bu aralıkta hiç soyut/tanıtım taşımayan bir videonun 0:30 → 3:00 kaybı 11 videonun medyanından (18,2 puan) az | seri-2 ilk iki bölüm | |
| İV5 | **Çağrısız son** (15 Aralık; seri-2 çağrı kararı): abone ya da "ekranda" çağrısı olmayan ve son olay cümlesi süre − 20 sn'den önce başlamayan seri-2 bölümünde, son 25 sn'deki kayıp 11 videonun hikâye sonrası kaybının (CTA'dan sona) medyanından az | Odysseia (tek video, 7 Ocak), 7. gün. Not (16 Ara): Sokrates abone çağrısız ama "ekranda"lı sonda −17,7 (medyan 15,9); kuyruk kaybı çağrıdan çok hikâyenin bittiğinin hissedilmesinden | |


## 17 Aralık 2026: 48. saat ölçümü kalktı (kullanıcının kararı), bekleyen tahminler 7. güne taşındı
Takvim iki günde bire çekildi; yalnız 7. gün ölçülüyor. Henüz yayına girmemiş videoların 48. saate bağlı tahminleri 7. günde hükme bağlanır. Eşikler, 48. saat çizgisiyle (TO %1,5, görüntüleme 161) aradaki fark korunarak 7. gün çizgisine (TO %2,4, görüntüleme 225) çevrildi; hepsi yayından önce yazıldı.

| Tahmin | Eski (48. saat) | Yeni (7. gün) |
|---|---|---|
| SE4 (Seneca, yeni başlık) | TO ≥ %2,0 | TO ≥ %2,9 |
| KH1a (Aristoteles kapak hunisi) | TO ≥ %2,0 | TO ≥ %2,9 |
| TH1 (Theodora) | görüntüleme ≥ 161 ve TO ≥ %1,8 | görüntüleme ≥ 225 ve TO ≥ %2,7 |
| TH7 (Theodora üç kapak) | 48. saat TO ≥ %2,0 | 7. gün TO ≥ %2,9; kapak payı koşulu aynı |

- Marcus, Aristoteles ve derleme tablolarındaki "Ölçüm (48. saat)" sütunları 7. günde okunur; elde tutma ve 0:30 eşikleri yaşa bağlı olmadığı için aynen kalır. Gösterim ve TO eşiği olan satırlar 7. gün ölçüm sohbetinde 7. gün çizgisiyle karşılaştırılır ve çevrim orada yazılır.
- Shorts tahminleri (S6, S7 ve sonrası) Shorts'un kendi 48 saatine bağlı; uzun video ölçümünden ayrı, değişmedi.
- Uyarı: iki günde bir yayında 7 günlük pencereler üst üste biner (bir videonun 7 gününde üç yeni video çıkar); kanal çizgisi dört günde bir yayınla kuruldu. İlk üç videonun 7. günü gelince çizginin hâlâ geçerli olup olmadığına bakılır.
- Ş1 (şerit): 48 saatlik gösterim yerine 7 günlük gösterimle okunur; karar 25 Aralık.

## Kırmızı Başlıklı Kız'dan altı Shorts (yayın günlerini kullanıcı seçer; yazıldı 23 Aralık 2026, yayından önce)
Aynı film, aynı ses, aynı üslup; değişen yalnız açılış yöntemi ve konu. Ölçü: "İzlemeye devam eden" (48. saat). Karşılaştırma: Gılgamış "Yedi Ekmek" %60,5; Marcus (yanlış alıntı) kullanıcının sözüyle 2300 görüntüleme, kanalın en çok izlenen Shorts'u. Konu da değiştiği için tek fark yöntem değildir; yalnız sıralama ipucu sayılır.
| # | Tahmin | Nasıl sınanır | Sonuç |
|---|---|---|---|
| KB1 | **Avcı yoktu** (bilinen sonu bozmak): %62. Marcus'la aynı yapı: herkesin bildiği şey yanlış. Altısının birincisi ya da ikincisi. | izlemeye devam eden | |
| KB2 | **Medusa** (çocuk sorusu): %60. Ad çok tanınıyor, ilk karede yılanlar. Cevap 13. saniyede geldiği için ortalama izleme yüzdesi KB1'den düşük olabilir. | izlemeye devam eden; ortalama izleme % | |
| KB3 | **Bu videoda hile var** (oyun): %55; ama tekrar izleme en yüksek burada, ortalama izleme yüzdesi altısının en yükseği. Risk: sesi kapalı izleyen kaydırır. | izlemeye devam eden; ortalama izleme % | |
| KB4 | **Tuvaletim geldi** (beklenmedik söz): %58. Söz ilk iki saniyede; yorum/izlenme oranı altısının en yükseği. | izlemeye devam eden; yorum sayısı | |
| KB5 | **Umut nerede** (emin olunan cevap): %54. İlk kare güzel ama durgun, kutu 5. saniyede açılıyor. | izlemeye devam eden | |
| KB6 | **Gözleri kim oydu** (iki baskı): %56. Kanca sert, ama ardından gelen 1812 sayfası Almanca yazı: 3–9. saniye arasında düşüş. | izlemeye devam eden; 3–9. sn eğrisi | |
| KB6v2 | **Gözleri kim oydu, yeni kurgu** (23 Aralık, yayından önce; KB6 eski sürüm içindi ve yayımlanmadı): %58. Almanca sayfa tek başına 4,3 saniyeye indi, anlatılan iş ekranda oluyor; 3–9. saniyede KB6'nın beklediği düşüş görülmez. | izlemeye devam eden; 3–9. sn eğrisi | |

## Truva Atı (yazıldı 24 Aralık 2026, yayından önce; ayrıntı `analiz/2026-12-24-truva-kanca-tahmini.md`)
Başlık "Truva Atı'ndan Ses Geldi. Neden Durmadılar?", kapak "DÖRT KEZ DUYDULAR", 8:52. Kullanıcı 0:23–0:27'deki Vergilius cümlesini kesmeyi görüştü, "böyle kalsın bakalım" dedi. Ölçüm 7. gün.
| # | Tahmin | Nasıl sınanır | Tutmazsa |
|---|---|---|---|
| TR1 | 0:30'da kalan **%64** (aralık 57–71; ≥ %65 olasılığı ~%40, ≥ %70 ~%17). Kanal ortancası %63 | `kanal/VIDEO_OLCUM_TAKIBI.md`, 7. gün | 57'nin altı: açılışın kendisi; 71'in üstü: tanık anlatıcı ve sesle açılış bir daha denenir |
| TR2 | 0:23 → 0:34 kaybı **7 puan** (5–10). Truva'da burası Vergilius, Latince sayfa ve üç isim. Eski 11 videoda aynı aralık 3,4–10,8, ortanca 5,6; en kötüsü Ran (film adı, yıl ve Shakespeare üst üste) | eğri, `elde_tutma.py` | ≥ 8: yedi kör denetmen haklıydı, üst üste etiket kancanın hemen ardına konmaz · ≤ 5,6: itiraz haksızdı, boş üçüncü isim merakı taşımış · arası: hüküm yok |
| TR3 | 7 günde **240** görüntüleme (150–430), 450'yi geçme olasılığı ~%10; 48. saatte ~150 (100–250). TO %2 (1–3), ortalama izleme 3:25 (3:00–4:00). *Aynı akşam, yayından önce düzeltildi: ilk yazılan 250–300 (150–450) idi, `kanal/VIDEO_OLCUM_TAKIBI.md` okununca indi* | arşivin 48. saat ve 7. gün satırı | 5 Kasım'dan beri 14 uzun videonun hepsi 188–465 aldı; üstü ana sayfa dalgası, altı 22 Aralık'ta başlayan düşük dağıtım |

## Thor (yazıldı 25 Aralık 2026, yapım sırasında; ayrıntı `analiz/2026-12-25-thor-kor-denetim.md`)
| # | Tahmin | Nasıl sınanır | Tutmazsa |
|---|---|---|---|
| TH1 | 0:30'da kalan **%66** (57-74). Kanal ortancası %63; olayla başlayan, 20 saniyede biten kanca için +3 | arşiv, 7. gün | 57'nin altı: gülünç ton bu izleyiciye uymadı |
| TH2 | TO **%2,8** (1,6-4,2), son beşin ortancasının üstünde: tanıdık ad + beklenmedik eylem | arşiv, 7. gün | %1,9'un altı: Thor adı tek başına tıklatmıyor, Loki yapılmaz |
| TH3 | 7 günde 270 görüntüleme (150-600), 1.000'i geçme ~%7 | arşiv, 7. gün | düzeni konu değil dağıtım belirliyor |

## 27 Aralık 2026: ilk pazar okuması (`analiz/2026-12-27-pazar.md`)
- **SE1 tutmadı:** Neron/Seneca 0:30 %54,4 (7. gün civarı anlık; beklenen ≥ %62). **SE4 tutmadı:** 7. gün TO %0,8 (beklenen ≥ %2,9), 16.980 gösterim.
- **KB4 tutmadı:** "Kırmızı Başlıklı Kız Kurttan Nasıl Kaçtı?" izlemeye devam eden %47,1 (beklenen %58), 48. saatte 1.647 görüntüleme.
- **Okunamadı (arşivde alan yok):** SK2, SK3, EP1–EP3, SE2, SE3, ÖL1–ÖL3, İV1, İV2.

| # | Tahmin (27 Aralık, yazıldığında önerinin uygulanıp uygulanmayacağı belli değil) | Nasıl sınanır | Tutmazsa |
|---|---|---|---|
| PZ1 | Bir önceki uzun videodan en az üç gün sonra çıkan ilk uzun video 48. saatte **≥ 2.000** gösterim alır (19–24 Aralık'taki üç video 646–1.100) | arşivin 48. saat satırı | Sıkışma açıklaması zayıflar; aday 2 (önceki videoların düşük tıklanması) ve konu öne geçer |

## 1 Ocak 2027: kanal analizi (`analiz/2027-01-01-kanal-analizi-ve-konu.md`)
| # | Tahmin | Nasıl sınanır | Tutmazsa |
|---|---|---|---|
| KS1 | Başlığı izleyicinin kendi hayatına soru soran Stanford (2 Ocak) ve Lale'nin (12 Ocak) 7. gün TO'su, aynı dönemde olay başlığıyla çıkan Şehrazat, Arakne ve Don Kişot'un ortancasından en az **0,5 puan** yüksek | arşivin 7. gün satırları; gösterim 2.500'ün altındaysa dönen izleyici oranı şişirir, yeni izleyicinin TO'suna da bakılır; Studio'daki başlık önce doğrulanır | Kasım'daki fark başlıktan değil dönemden; başlık kalıbı önerilmez, konu seçimi yine "yaşayan tek kişi ve soru" ile yapılır |

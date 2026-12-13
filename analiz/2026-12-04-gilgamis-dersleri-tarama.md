# Gılgamış'tan çıkanlar ve sıradaki videolarda benzerleri (4 Aralık 2026)

Kaynak: `analiz/2026-12-04-gilgamis-48saat.md` (48. saat, ~125 izleyici; tek video, küçük örnek). Kullanıcı istedi: "diğer videoların senaryolarında benzer ne var, çıkardıklarını kaydet."

## Gılgamış'tan çıkan üç ders
1. **Kancada bağlamsız alıntı ve üst üste sorular kaybettiriyor (tek video; aday kural).** 0:14–0:28 arasında %75 → %58. Bu 14 saniyede: "eli boş döndü" → kimliği belirsiz birine söylenen alıntı ("Çık şu surlara… tuğlalarına bak") → bilmece ("Her şeyini kaybetmiş bir adam neden övünür?") → ikinci soru ("Bunu bile bile nasıl yaşanır?"). Kahramanın adı ancak 0:36'da. İzleyici kimin kime ne dediğini bilmeden iki alıntı ve iki soru taşıyor.
   - Karşı örnek: kancanın ilk iki cümlesi (bitki, yılan, ölen dost) somut sahne; orada kayıp kanal medyanında.
2. **Tanrının ya da bilgenin uzun öğüt konuşması gövdede düşürüyor.** Şamaş'ın konuşması (3:38–4:18) −6, Siduri'nin öğüdü (6:08–6:38) −6; gövde ortalaması 1,3 puan/dk. Aynı videoda olay sahneleri (kalbin durması, ekmekler, yılan) düz ya da yükselişte. "Somut olay tutar, soyut açıklama düşürür" kuralının bir türü: soyut olan açıklama değil, uzun alıntılanmış söz.
3. **Hikâyeden sonra somut sahneyle kurulan kuyruk tutuyor (üç videoda doğrulandı).** Gılgamış (surun içi, sandık ve tablet: 0 puan/dk), Dorian (mahkeme sahnesi: 0 puan/dk), Narkissos'un tersi (kavram tarihi: gövdenin 2,4 katı). → `CLAUDE.md` "Hikâye bitince izleyici gider" maddesine eklendi.

## Sıradaki videoların açılışları (ilk 45 sn, SRT'den)
Ölçü: kimlik (kim, nerede) gelmeden bağlamsız alıntı ya da üst üste ikiden çok soru var mı?

| Video (yayın) | Açılış | Gılgamış benzerliği | Risk |
|---|---|---|---|
| **Marcus Aurelius** (seri) | Çadır, kandil, "Sakın Sezarlaşma. O boyaya boyanma." (0:05) → kimlik 0:10 | **En benzeri:** kimlikten önce bağlamsız ve kapalı bir alıntı ("Sezarlaşmak", "boya" = imparatorluk moru; izleyici bilmiyor) | **Yüksek.** Öneri: alıntıdan önce tek cümle kimlik ya da alıntıya yarım cümle açıklama ("imparator moruna boyanma") |
| **Frankenstein** (6 Aralık) | Somut sahne (yaratık, uzanan el) → ad 0:20 → Mary Shelley'ye sorulan soru (0:25) → söz (0:34) → ikinci soru (0:38) | Sahne güçlü; ama 0:25–0:43 arası iki ayrı merak döngüsü üst üste (yazarın kaynağı, canavar doğulur mu) | **Orta.** Yayın yarın; değişiklik yok. F tahminlerinde 0:25–0:45 aralığı ayrıca okunur |
| **Stanford** (28 Aralık) | Sahne + soru (0:09) → tarih 0:14 → ses bandı vaadi (0:17–0:30) → ikinci soru | İki soru üst üste; ama vaat somut bir nesne (bant) | **Orta-düşük.** 48. saatte 0:15–0:35 aralığına bakılır |
| **Lale Çılgınlığı** (31 Aralık) | Soru → somut sahne (meyhane, soğan) → 0:26–0:41 İstanbul, Damat İbrahim, Patrona Halil, Lale Devri | Alıntı yok; ama kancada üç yeni ad ve 90 yıllık sıçrama | **Orta (farklı tür: yeni ad yoğunluğu)** |
| **Aristoteles** (seri) | Kaçış, vasiyet, Politika, Sokrates, Khalkis → alıntı 0:20 (bağlamlı) → "Ben" 0:32 | Alıntı bağlamlı; ama ilk 30 sn'de beş ad | **Orta-düşük** |
| **Seneca** (seri) | Tarih, öğrenci Neron, sahne → alıntı (0:32, bağlamlı) → "Hangi görüntü?" | Bilmece var, ama sahnenin içinde | Düşük |
| **Epiktetos** (seri) | Bacak büken efendi sahnesi, diyaloglu → kimlik 0:26 | Kimlik geç, ama alıntılar sahnenin kendisi (görülen olay) | Düşük |
| **Sokrates / derleme** | Zehir kâsesi → Platon → alıntı (0:18, bağlamlı) | Yok | Düşük |
| **Dune Mesihi** (9 Aralık) | "Bu adam kör. Ama hâlâ görüyor" (kısa bilmece) → kimlik 0:11 | Bilmece kısa ve görsel; alıntı yok | Düşük |
| **Çernobil** (tampon) | Bakan çay içiyor (somut) → soru 0:19 | Yok | Düşük |

## Karar (başkan)
- **Tek videodan kural çıkmaz.** Ders 1 aday kural olarak `gilgamis/geriye_bakis.md` ve `kanal/DERSLER.md`'ye yazıldı. Frankenstein, Dune ya da Stanford'un 48. saatinde aynı desen (kimlikten önce alıntı veya üst üste sorular) 0:10–0:30 arasında ≥ 10 puan kaybettirirse senaryo kurallarına girer.
- **Marcus kancası düzeltilmeli** (yayına henüz girmedi; seri 13–25 Aralık). Öneri filozoflar serisinin sahibi sohbete iletilir: alıntıdan önce kimlik ya da "boya"nın ne olduğu. Ses yaması `mary-stuart/tools/yama_vo.py` ile tek cümle; kredi onayı gerekir.
- Frankenstein yarın çıkıyor; dokunulmaz. 48. saatte (8 Aralık) 0:25–0:45 aralığı ayrıca okunur.
- Ders 2 (uzun öğüt konuşması) için filozof bölümleri riskli: Stoacı sözler çok. Her bölümün 48. saatinde uzun alıntıların çevresi ayrıca okunur.

## 7. gün notu (9 Aralık)
- Ders 1 (kancada bağlamsız alıntı) duruyor: 7. günde de kancanın en dik yeri alıntı ve bilmece (0:14 %80 → 0:28 %63).
- Ders 2 (uzun öğüt konuşması) zayıfladı: büyük örnekte Şamaş −6 → −2, Siduri −4. Aday listesinden düşer; ikinci bir videoda görülmeden yeniden açılmaz.
- 48. saatteki 7:39–9:00 "nesne sahnesi yükselişi" gürültüymüş (7. günde düz).

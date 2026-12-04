# "Tanınan yüz konuyu satar" denemesi (4 Aralık 2026)

Kaynak: kullanıcının getirdiği bir X gönderisi ("authoritative face" kapakları: Napolyon, Stan Lee, Nietzsche; büyük yüz, gravür ya da baskı dokusu, tek doygun zemin, kısa yazı).

## Tartım
- **Bizde zaten olan:** tanınan yüz varsa ¾ kullanılır, yoksa tanınan bir dönem nesnesi (Mary Stuart'ta madalya). Tek odak, tek vurgu rengi.
- **Yeni olan:** yüzün karenin %40–50'sini kaplaması ve kapağın filmin çizim dilinden değil, gerçek portreden gelmesi. Filozof kapaklarımızda figür küçük ve vazo üslubunda; satışı yazı yapıyor.
- **Şüphe:**
  - Gönderi yalnız kazananları gösteriyor; payda yok.
  - Örnekler İngilizce büyük kanallar.
  - Yüz ancak tanınıyorsa satar. Sokrates Türkiye'de tanınır; Marcus belki *Gladyatör*'den; Seneca ve Aristoteles zayıf.
- **Kapak sistemiyle gerilim:** "kapak filmin üslubundan gelir" tavsiyesinden sapma. Kapak vaat ettiği kişiyi gösterdiği için izleyiciyi yanıltmaz; bedeli olursa izlenme süresi payında görünür.
- **Marcus rakip akışı (3 Aralık):** "Marcus Aurelius" aramasındaki rakip kapakların hepsi mermer büst. Büst kapak aramada ayrışmaz; trafiğin ~%80'i ana sayfa olduğu için bu belirleyici değil, ama Marcus'ta zemin doygun kırmızıyla ayrıştırıldı.

## Doğru bilgi (hangi yüz)
| Filozof | Yüz | Karar |
|---|---|---|
| Sokrates | Louvre Ma 59, Roma kopyası (Lysippos tipi) | kullanıldı |
| Marcus | Glyptothek München büstü | kullanıldı |
| Aristoteles | Lysippos tipi büst | kapak adaylarından birinde (B_azat) zaten arka planda |
| Seneca | En çok dolaşan "Seneca" (Napoli bronzu, "Pseudo-Seneca") büyük olasılıkla Seneca değil; güvenilir olan Berlin'deki adı yazılı Sokrates–Seneca ikili hermesi | bu denemede yok |
| Epiktetos | Antik portresi yok; dolaşan yüzler sonradan tasavvur | yüzsüz |

## Deney düzeni
- C kapağı, A'nın yazısını aynen taşır; A ile C arasındaki tek fark görüntüdür (filmin figürü ↔ büst). B olduğu gibi kalır. Üçlü "Test ve karşılaştır".
- Bedel: gösterim üçe bölünür, test daha geç ayrışır.
- Araç: `filozoflar/buste_kapak.py` (iki ton + tohumlu gren, tek renk zemin, Bebas yazı).
- Kaynak fotoğraflar kamu malı (Commons; `araclar/ASSETS.md`).
- Tahmin: `analiz/tahminler.md` OY1.
- **Marcus C (4 Aralık):** önce iptal edildi (Commons "robot policy" 429, Smithsonian istek sınırı; Met, Art Institute ve Cleveland'da sakallı olgun Marcus büstü yok). Kullanıcı büstün görselini gönderince Commons aynı gün yanıt verdi; C üretildi (`filozoflar/marcus/kapak/C.jpg`, foto Bibi Saint-Pol 2007, kamu malı). Fon mozaik olduğu için eşik yerine GrabCut maskesi kullanıldı. Deneme iki videoda: Sokrates (yüz tanınır) ve Marcus (yarı tanınır).

- **Kullanıcının gözü (4 Aralık):** "gerçek kapaklar çok daha klas ve güzel oldu." Kayıt: zevk verisi, test sonucunun yerine geçmez. OY1 iki videoda C > A derse büst kapak ikinci serinin varsayılan adayı olur (yüzü belgeli kişilerde); ayrışırsa tanınırlık ayrımı uygulanır.

# Kurgu temposu ve elde tutma (14 Aralık 2026)

Soru (kullanıcı): kurguya hiç yoğunlaşmadık. Plan/kesme sıklığı (ASL) 0:30–1:00 kaybını açıklıyor mu? Alt ajan, salt okuma; plan başlangıçları her projenin film.html betikleri çizimsiz yüklenerek çıkarıldı (Narkissos 98/98, Sokrates 100/100 planlar.json ile birebir). Merkez Theodora (6,3 sn) ve açılış tablosundaki 0:10/0:30 sayılarını kaynakta doğruladı.

Sınır: "plan" kesmedir; plan içi kamera ve eylem ölçülmedi. Yaşlar karışık (48. saat, 7. gün, ömür boyu).

| Video | Plan | ASL / medyan | 0–30 ASL (kesme) | 30–60 ASL (kesme) | 0:10 | 0:30 | 1:00 | 0:30→1:00 |
|---|---|---|---|---|---|---|---|---|
| Narkissos | 98 | 5,4 / 5,0 | 4,8 (6) | 5,3 (6) | 79 | 66,5 | 62 | −5 |
| Dorian | 94 | 5,3 / 4,8 | 4,7 (7) | 3,9 (7) | 78 | 56 | 47 | −9 |
| Gılgamış | 99 | 6,8 / 6,1 | 6,3 (5) | 6,8 (5) | 85 | 62 | 57 | −5 |
| Frankenstein | 100 | 6,6 / 6,2 | 6,8 (5) | 7,2 (4) | 69 | 53 | 44 | −9 |
| Dune Mesihi | 44 | 8,8 / 8,2 | 7,5 (5) | 10,1 (3) | 70 | 57 | 44 | −13 |
| Ölümsüzlük | 76 | 6,8 / 6,4 | 6,2 (5) | 5,3 (5) | 84,5 | 69 | 66 | −3 |
| Mary Stuart | 220 | 5,7 / 5,5 | 6,2 (4) | 3,9 (8) | 87 | 70 | 60 | −10 |
| Ran | 63 | 7,7 / 7,5 | 7,5 (4) | 7,2 (5) | 81 | 66 | 61 | −5 |
| Sisifos | 75 | 5,7 / 5,0 | 4,0 (8) | 5,4 (7) | 79 | 61 | 47 | −14 |
| Prometheus | 145 | 9,9 / 7,2 | 6,0 (5) | 10,6 (5) | 84 | 72 | 62 | −10 |
| İkaros | 52 | 6,8 / 6,3 | 5,3 (6) | 5,7 (5) | 66 | 52,5 | 44 | −9 |
| Theodora (yayında değil) | 132 | 4,8 / 4,7 | 3,1 (9) | 6,3 (5) | – | – | – | – |

Kaynaklar: `analiz/2026-12-08-acilis-karsilastirmasi.md`, video video 48. saat raporları, `analiz/2026-11-17-studio-verileri.md` (Sisifos, Prometheus, İkaros ömür boyu).

## Bulgular
1. **Kesme sıklığı 0:30'u açıklamıyor.** 0–30 sn ASL ile 0:30: ρ = 0,03. **0:10 ile 0:30: ρ = 0,84.** 0:30'u ilk 10 saniye (ilk cümle, kanca) belirliyor; mevcut ilk cümle kuralını güçlendiriyor.
2. **Düşüş anlarında plan sistemli olarak uzamıyor.** Düşüşü içerik açıklıyor: tanıtım/ad listesi, soyut açıklama, bağlamsız alıntı (raporlardaki teşhisle aynı). Uzun plan + düşüş birlikte görülenler: Mary 1:12–1:36 (8,2 sn), Frankenstein kancası (7,6), Dune tanıtımı (9,3). Uzun planla dümdüz giden bölümler de var (Dune 1:16–1:58, 8,5 sn).
3. **0:30'dan sonra yavaşlama + tanıtım birlikte kötü:** Dune (7,5 → 10,1), Prometheus (6,0 → 10,6), Sisifos (4,0 → 5,4) en büyük 0:30→1:00 kayıpları. Yavaşlama oranıyla kayıp ρ ≈ 0,42 (zayıf); karşı örnek Mary (en hızlı 30–60, yine −10).

**Güven düşük** (11 video, karışık yaş, konu etkisi baskın). **Merkezin kararı:** kesme sıklığı için kural yok; teslim denetimine eklenmez. Kurgunun kaldıracı kesmeyi sıklaştırmak değil, ilk 10 saniye ve 0:30 sonrası içeriği. Theodora'nın 30–60 sn yavaşlaması tahminle izlenir (KT1).

## Video içi pilot (14 Aralık; kullanıcının itirazı: rakip kurgusu ile kitle hazırlığı ayrılamaz, kendi verimizle bakalım)
Yöntem: aynı video içinde izleyici sabit; eğrinin 2 sn'lik eğimi o anki kurgu olayıyla karşılaştırıldı (kesme, ölçek, sessizlik, ekran yazısı, cümle türü: olay/soyut/ad/soru), ilk 30 sn ayrı, permütasyon testi. Veri: Ölümsüzlük 48 sa, Dorian 48 sa ve 7. gün, Dune 48 sa (okumalar Studio'nun 0:30 cümlesini tuttu). Betik `araclar/analiz/video_ici.py`, okunan eğriler `analiz/ekran/pilot/`.
- **Sonuç: bu izleyici sayısında (80–365) tek tek kurgu olaylarının etkisi okunamıyor.** 2 sn eğim gürültüsü 12–23 puan/dk, sınıf farkları 2–5; kesme başına etki < 1 izleyici. Dorian'ın iki okuması arasında sınıf yönleri ters dönüyor. Kesme ile cümle başı ayrılamıyor (158 cümle başının 155'inde kesme).
- **Okunan tek tutarlı şey: ilk perdedeki ad/tanıtım bloğu** (Dune −21, Dorian −9/−12, Ölümsüzlük −6); Dorian'da iki okumada da. Güven orta-düşük (doğal erken düşüşle karışık).
- Sessizlik ve 6 sn üstü plan zararlı görünmüyor ("etki yok", güven düşük). 48. saat eğrisinin ±5'lik kıpırtıları 7. günde kayboluyor: video içi analiz 48. saat eğrisiyle yapılmaz.
- **Merkezin kararı:** kurgu için yeni kural yok; mevcut ders ("tanıtım ve ad listesi ilk dakikalarda en pahalı kayıp") güçlendi. Genişletme: 10–11 videonun güncel ömür boyu eğrisi (kesme başına 0,3 puanlık etki ancak birleşik örneklemde ayırt edilir). Tahminler İV1–İV2.

## Ömür boyu eğrilerle sınama (14 Aralık akşam; kullanıcının tarayıcı sohbetinden 11 video, `analiz/ekran/omur_boyu_2026-12-14/`)
- 0:30→1:00 kaybı ile 30–60 sn plan süresi (ASL) arasında sıra korelasyonu ρ ≈ 0,1: **kesme hızı 30. saniyeden sonraki kaybı açıklamıyor** (en hızlı kurgulu Mary Stuart ve Dorian en büyük kayıplardan). 48. saat sonucuyla aynı; bulgu daha büyük örneklemle (ömür boyu) tekrarlandı.
- En az kaybeden Narkissos (−2,1), en çok Mary Stuart ve Sisifos (−13). İçerik teşhisi raporlarda: Mary'de 1:12–1:36 soyut siyaset, Sisifos'ta Camus tanıtımı.
- Son dakika düşüşü (hikâye bitince ayrılış): Sisifos 36,8 → 16,8, Ran 30,1 → 15,4, Frankenstein 31,6 → 18,4.
- Saniye ölçeğinde video içi analiz için kart ve eğri görüntüleri gerekli; kullanıcının Duet proje klasöründe.

## 11 videoda video içi analiz (ömür boyu kart eğrileri, 14 Aralık gece)
Eğriler kartlardan okundu (`analiz/ekran/omur_boyu_2026-12-14/egriler/`; 9 videoda 0:30 kartla ±2 tutuyor, Gılgamış ve Mary'de dik bölgede 3 puan sapma). Pencere = süre/100, 973 pencere, her pencere o videonun gövde ortalamasından farkla; permütasyon testi (dairesel kaydırma).
- **Gövde boyunca cümle sınıfı (soyut, tanıtım, soru) ve kesme yoğunluğu: okunabilir etki yok** (ρ kesme ≈ 0,04; sınıf farkı < 1 puan/dk). Üç ayrı ölçümde de aynı.
- **İlk perde (0:30–3:00):** soyut/tanıtım ağırlıklı pencereler olaydan ~3–4 puan/dk daha dik (11 videonun 7'sinde aynı yön; Sisifos hariç p ≈ 0,04–0,10; alt grup sonradan seçildi, güven düşük-orta). En dik anlar teşhislerle örtüşüyor: Ran 0:30 Shakespeare açıklaması, Prometheus 0:30 Azra Erhat tanıtımı, Dorian 0:44 Lord Henry "Ona göre", Mary 1:19 arma.
- **En güçlü bulgu, hikâye sonrası:** hikâye bittikten sonraki kaybın %72–100'ü **abone çağrısının başından bitişe kadarki son ~25 sn'de** (−10 ile −27 puan); istisna Prometheus. Kavram/okuyucu bloklarının bedeli yalnız ~1–3 puan.
- **Merkezin kararları:** (1) kesme ve tempo için kural yok; (2) ilk perde dersi yerinde kalır; (3) **abone çağrısı videonun sonundan çıkar:** son cümle hikâyenin/okuyucunun son anı olur, bitiş ekranı o anın içinde açılır; çağrı gerekiyorsa açıklamaya, sabit yoruma ya da hikâyenin ortasındaki tek kısa cümleye taşınır. Tahminler İV3–İV4.

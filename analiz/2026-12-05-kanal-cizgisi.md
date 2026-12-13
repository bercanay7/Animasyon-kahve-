# Kanal çizgisi: kayan medyan (5 Aralık 2026)

Kullanıcının isteği (5 Aralık): "Kapakta hep kanal medyanı %1,8 alıyoruz, onu güncelleyelim; sana sürekli atıyorum."

## Neden değişti
Eski çizgi (`2026-11-17-kanal-ortalamasi.md`: TO %1,8, ort. %39,8, 0:30 %61) 17 Kasım'daki dokuz videonun **ömür boyu** değerlerinden. İki sorunu var:
- Sisifos dalgası, talep kontrolünden önceki videolar ve ömür boyu ile ilk hafta karışık. Bugünkü videolar başka bir havuzda yayına giriyor (haftalık gösterim 158 B → ~25 B).
- Talep kontrolünden beri beş videonun beşi de TO'da %1,8'in üstünde: eski çizgi her videoyu "iyi" gösteriyor, ayırt etmiyor.

## Yeni kural (merkezin kararı)
**Kanal çizgisi = son 5 uzun videonun 7. gün değerlerinin medyanı.** Her 7. gün ölçümünde ölçüm sohbeti tabloya yeni satırı ekler, en eski satır çıkar, medyan yeniden yazılır. Karşılaştırma aynı yaşla yapılır: 48. saat değeri 48. saat sütunuyla, 7. gün 7. günle. Studio'nun kendi "aynı yaştakilere göre" rengi (yeşil/gri) ikinci gösterge olarak notta kalır.

## Tablo (7. gün; Gılgamış 9 Aralık'ta 7. gün değeriyle güncellendi)
| Video | Yayın | Gösterim | TO | Ort. % | 0:30 | Görüntüleme |
|---|---|---|---|---|---|---|
| Ran | 17 Kas | 3,9 B | %2,8 | %37,8 | %63 | 466 |
| Mary Stuart | 20 Kas | 3,0 B | %2,4 | %36,6 | %70 | 225 |
| Narkissos | 24 Kas | 3,1 B | %2,9 | %48,8 | %66,5 | ~186 |
| Dorian Gray | 28 Kas | 5,1 B | %2,0 | %37,4 | %56 | 365 |
| Gılgamış | 2 Ara | 3,2 B | %3,2 | %40,5 | %62 (Studio %65) | ~121 (aktif izlenme) |
| **Medyan** | | **3,2 B** | **%2,8** | **%37,8** | **%63** | |

## 48. saat çizgisi (aynı beş video)
TO: Ran %3,0 · Mary %2,3 · Narkissos %2,8 · Dorian %1,5 · Gılgamış %3,0 → **medyan %2,8**. Gösterim: 2,2 / 2,2 / 2,4 / 3,9 / 1,8 B → **2,2 B**.

## Okuma
- Kapak/başlık artık **%2,8'e** göre okunur: %2,8 altı "kanalın şu anki düzeyinin altı", üstü "üstü". Dorian'ın %2,0'ı eski çizgiyle "iyi", yeni çizgiyle "zayıf" çıkar; doğrusu bu.
- Gösterimin medyanı 3,1 B: darboğaz hâlâ gösterim, TO değil (CLAUDE.md teşhisi).
- Uyarı: beş video küçük örneklem; ±0,3 puanlık TO farkı gürültü sayılır.

## Genel çizgi (kullanıcının sorusu üzerine, 5 Aralık)
Bütün uzun videolar, **aynı yaşta** (7. gün; Milton 5., İkaros 3. gün, Kafka 48. saat): İkaros %0,8 · Orfeus %1,0 · Abdülhamid %1,5 · Milton %1,6 · Medici %1,7 · Prometheus %1,9 · Kafka %1,9 · Dorian %2,0 · Sisifos %2,2 · Mary %2,4 · Ran %2,8 · Narkissos %2,9 · Gılgamış %3,2 (9 Aralık'ta 7. gün değeri) → **TO medyanı %1,9** (13 video; Şarlken ve Cumhuriyet'in 7. gün verisi yok).
- Eski %1,8'in asıl kusuru pencere değil, ömür boyu ile ilk haftanın karışmasıydı; aynı yaşa çekilince bütün kanal %1,9 veriyor.
- İki çizgi birlikte yazılır: **genel %1,9** ("kanalın tarihinde nerede?") ve **son 5 %2,8** ("şu anki düzeyimize göre nerede?"). Paketleme kararı son 5'le verilir; genel çizgi uzun vadeli ilerlemeyi gösterir (genel ile son 5 arasındaki fark, talep kontrolünden beri paketin ne kadar iyileştiği).

## Güncelleme (9 Aralık, Gılgamış 7. gün)
Gılgamış satırı 48. saat değerinden 7. gün değerine çevrildi (1,8 B → 3,2 B; TO %3,0 → %3,2). Medyan: gösterim **3,1 → 3,2 B**; TO %2,8, ortalama %37,8, 0:30 %63 değişmedi. Pencere aynı beş video: Frankenstein'ın 7. günü (13 Aralık) gelince Ran çıkar. Genel çizgi %1,9 değişmedi.

## Güncelleme (13 Aralık, 48. saat çizgisi; kullanıcının isteği: "verilerimizi ve ortalamayı güncelleyelim")
48. saat çizgisi de son 5 videoya kaydırıldı. Ran, Mary Stuart ve Narkissos çıktı; Frankenstein, Dune ve Ölümsüzlük girdi.

| Video (48. saat) | Yayın | Gösterim | TO | Ort. % | 0:30 | Görüntüleme | Gösterim başına izlenme (TO × ort. dk) |
|---|---|---|---|---|---|---|---|
| Dorian Gray | 28 Kas | 3,9 B | %1,5 | %33,8 | %53 | 161 | 0,042 dk |
| Gılgamış | 2 Ara | 1,8 B | %3,0 | %40,3 | %57 | 125 | 0,137 dk |
| Frankenstein | 6 Ara | 3,5 B | %1,4 | %30,4 | %48 | 192 | 0,047 dk |
| Dune Mesihi | 9 Ara | 5,4 B | %1,4 | %39,8 | %57 | 161 | 0,036 dk |
| Ölümsüzlük | 11 Ara | 2,8 B | %1,8 | %36,7 | %69 | 237 | 0,056 dk |
| **Medyan** | | **3,5 B** | **%1,5** | **%36,7** | **%57** | **161** | **0,047 dk** |
| *Önceki 48. saat çizgisi (Ran, Mary, Narkissos, Dorian, Gılgamış)* | | *2,2 B* | *%2,8* | | | *~150* | |

**7. gün çizgisi değişmedi** (TO %2,8, ort. %37,8, 0:30 %63, gösterim 3,2 B): yeni videoların 7. gün değeri henüz yok. Frankenstein'ın 7. günü bugün (13 Aralık), Dune'unki 16, Ölümsüzlük'ünki 18 Aralık; her biri gelince en eski satır (Ran, Mary, Narkissos) çıkar. 48. saat ile 7. gün çizgisi artık ayrı pencerelerde; geçiş 18 Aralık'ta tamamlanır.

### Okuma
- **Gösterim ile TO yer değiştirdi:** 48. saat gösterim medyanı 2,2 → 3,5 B (+%60), TO medyanı %2,8 → %1,5 (yarıya yakın). Görüntüleme ise yerinde: ~150 → 161. YouTube yeni videolara daha geniş bir ana sayfa denemesi veriyor; genişleyen kitle daha az tıklıyor; sonuç aynı sayıda izleyici. Beşte dört video (Gılgamış hariç) bu örüntüde.
- **Bu yüzden 48. saatte TO tek başına yanıltıcı.** Kanal çizgisi %2,8 ile okununca son dört video "zayıf" çıkıyor, oysa görüntülemeleri önceki dönemden fazla. Paket kararı için üç gösterge birlikte okunur: TO (çizgiye göre), görüntüleme (medyan 161) ve gösterim başına izlenme (medyan 0,047 dk). Paketleme yenileme eşiği (TO ≤ %1,5) değişmiyor; Dune ve Frankenstein bu eşikteydi.
- **Gılgamış tersi:** yüksek TO, dar gösterim, en yüksek gösterim başına izlenme (0,137 dk). Tanıdık ad + kısa sorulu başlık dar kitlede çok tıklatıyor; geniş kitleye açılmıyor.
- Genel çizgi (bütün videolar, 7. gün TO medyanı %1,9) değişmedi.

## Güncelleme (13 Aralık, Frankenstein 7. gün)
7. gün çizgisinde Ran çıktı, Frankenstein girdi.

| Video (7. gün) | Yayın | Gösterim | TO | Ort. % | 0:30 | Görüntüleme |
|---|---|---|---|---|---|---|
| Mary Stuart | 20 Kas | 3,0 B | %2,4 | %36,6 | %70 | 225 |
| Narkissos | 24 Kas | 3,1 B | %2,9 | %48,8 | %66,5 | ~186 |
| Dorian Gray | 28 Kas | 5,1 B | %2,0 | %37,4 | %56 | 365 |
| Gılgamış | 2 Ara | 3,2 B | %3,2 | %40,5 | %62 | ~121 |
| Frankenstein | 6 Ara | 4,9 B | %1,6 | %33,7 | %51 (Studio) | 410 |
| **Medyan** | | **3,2 B** | **%2,4** | **%37,4** | **%62** | **225** |
| *Önceki (Ran'lı)* | | *3,2 B* | *%2,8* | *%37,8* | *%63* | |

- TO çizgisi %2,8 → **%2,4**: gösterimi geniş videolar (Dorian, Frankenstein) girdikçe düşüyor; 48. saatteki "gösterim ile TO yer değiştirdi" örüntüsü 7. güne de geçiyor. Dune (16 Ara) ve Ölümsüzlük (18 Ara) girince 7. gün çizgisi de yeni dönemi gösterecek.
- Frankenstein 7. günde görüntülemede pencerenin en yükseği (410), TO'da en düşüğü (%1,6): TO tek başına okunmaz, görüntüleme ve gösterim başına izlenme (0,060 dk) yanında okunur.
- Genel çizgi (bütün videolar, 7. gün TO medyanı): Frankenstein %1,6 eklendi, 14 videoda medyan **%1,9** (değişmedi).

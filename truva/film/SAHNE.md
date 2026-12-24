# Sahne yapma rehberi

Önce `REHBER.md` (dünya, renk dili, motor), sonra `../senaryo.md`, `../cekim_plani.md`, sonra örnek sahne `s_B.py`. Kullanılacak parçaların listesi: `KATALOG.md`. Sahnenin vuruşları ve imza anı: `SAHNELER.md`. Hazır küçük hareketler (nefes, eğilme, hazırlıklı geçiş, halat, toz, ses halkası, sarsıntı): `oyun.py`.

## Dosya
- Her sahne `s_X.py`; tek zorunlu işlev `kare(t, don=None)` → 1080p uint8 BGR kare (motor BOY ortam değişkeniyle küçük çizer, koda sabit piksel yazma; `S`, `W`, `H` kullan, ekran konumlarını 1080p birimiyle ver).
- `t` hikâye zamanıdır. **Bütün anlar söze bağlanır:** `A('E05@yalan')`, `A('E05$')`, `A('F07@Benim',-.1)`. Elle saniye yazma: gerçek seslendirme gelince zamanlar kayacak. Söz aralarını `A(..)+.4` gibi küçük eklerle kullan; bir sonraki sözün önüne taşma ihtimalini `min()` ile kapat.
- `don`: görüntü donmuşken 0..1. Donmada `t` sabittir, yani kare kendiliğinden donar; el salınımı, toz, ışık, film greni dahil HİÇBİR ŞEY oynamaz (bitir()'in ikinci sayısı da `int(t*30)` olduğu için durur). İki istisna, ikisi de genç adamda: (1) `don is not None` olduğu ilk kareden itibaren gözü BİZE dönüktür; (2) donmanın ortasında bir kez, çabucak göz kırpar: `kirp = max(0, 1-abs(don-.55)/.09)`. Bütün dünya donmuşken yalnız o yaşıyordur. İzleyici ilk seferde fark etmez; M sahnesi bu kareleri büyütüp gösterecek.
- Donma yapan sahne (E, F, H, K) modülünde `DON_YUZ = (x, y, en)` verir: donmuş karede genç adamın yüz merkezinin 1080p ekran yeri ve yüz genişliği. Yüz en az 60 px geniş, gözleri seçilir, kadrajın dış dörtte birinde ya da kalabalığın içinde olsun; ışıkla ya da renkle gösterilmesin. Kare 3240 satırda (`BOY=3240`) da doğru çizilmeli, çünkü M onu üç kat büyütür.
- Kare hızlı çizilsin: 1080p'de tek iş parçacığında en çok 1,3 sn. Büyük şeyleri `functools.lru_cache` ile bir kez hazırla. Rastgelelik tohumlu olsun: aynı t her zaman aynı kare.
- Deneme: `BOY=540 python film.py kareler 45.2 46 47.5 -o x.jpg` (video zamanı), `BOY=540 python film.py serit A 45 47 16` hareket denetimi, `BOY=540 python film.py parca 45 55 x.mp4`.

## Dil
- **Kamera bir göz.** `yol()` ile: sıçrama 0,35-0,55 sn (`git`), yerleşme uzun ve yavaş (`io`), hiç tam durma (`el`). Hızlı harekette `yolbul()` bulanıklık verir. Kesme yok; bir yerden ötekine sıçrama, savrulma, karanlık ya da `eri()`.
- **Her sözde bir olay.** Duran resmin üstünde yavaş yakınlaşma tek başına yetmez: en geç iki saniyede bir şey olur (baş döner, göz kayar, ip gerilir, ışık değişir). Olay söylenen sözcükle aynı karede olur.
- **Oyunculuk:** kesikler tahta gibi kaymaz. `kukla` ile omurgadan eğilir, nefes alır, omuz verir; hareketin önünde küçük hazırlık, sonunda taşma ve oturma vardır. Kalabalıkta herkes ayrı zamanda ve ayrı oynar; hepsi aynı anda yalnız bir kez, vurgulu yerde döner.
- **Gözler** konuşur: `goz()` ya da portre işlevleri. Kimin nereye baktığı her karede bilinir.
- **Derinlik:** önde bulanık ve koyu bir şey (omuz, saz, ip), ortada olay, arkada levha. Gölgeyi `koy(..., golge=)` ile düşür; ışık `isikla`, `parla`, yakın planda `odak`.
- **Beyaz** (at, yüzler) karenin en parlak yeridir; parlaklık patlamasın, yüzde çizgi kaybolmasın.
- **Telefon:** önemli olan şey kare yüksekliğinin en az beşte biri. Ekranda yazı yalnız ad şeritleri.
- Altyazı videoya yakılmaz; alt yüzde 12'ye önemli şey koyma.

## Sahne sınırları (iki komşu aynı kareyi görür)
| Sınır | Önceki sahne nasıl biter | Sonraki nasıl başlar |
|---|---|---|
| A→B | Atın göz bebeğine girilir: tam siyah | Siyahtan, önce yalnız altın parlar (yapıldı) |
| B→C | Levhanın denizine hızla girilir (lavanta zemin, siyah dalga çizgileri dolu kare) | Aynı görünüş: 156v denizinin çizgileri içinden hızla geri çekilme |
| C→D | Gerçek levhada atın kapağının yakın planı: kam (1990,3010,4.0) | Aynı kare; kamera oradan yukarı savrulup kaleye çıkar |
| D→E | Kamera sola savrulur (son 0,25 sn çok hızlı) | Sağdan gelen savrulma yavaşlar, bağlı ellere yerleşir |
| E→F | Donmadan sonra dünya kararır: koyu lacivert mine üstünde yalnız genç adamın portresi, `sinon(K, 620, 600, 900)` | Aynı portre, aynı yer; dudağından altın iplik |
| F→G | Yerdeki ip atın boynuna uzanır, kare atın bembeyaz derisiyle dolar | Beyazdan geri çekilme: kral ata bakıyor |
| G→H | Altın iplikle bağlanmış boyunlar | `eri()` ile önceki sahnenin son karesinden 162v'ye (`modul('G').kare(sınır-.001)`, önbellekle) |
| H→I | Donmadan sonra kalabalık | `eri()` ile 164v'ye |
| I→J | Sola hızlı savrulma | Aynı levhada (164v) savrulmanın devamı |
| J→K | Çelenklerin üstüne gece iner, kare neredeyse siyah | Siyahtan, sönen pencereler |
| K→L | Genç adamın portresi bize bakar: `sinon(K, 960, 600, 980, bakis=bize)`, koyu gece zemini | Aynı portre; geri çekilince gerçek levhadaki yerine oturur (yüz 1218,1949) |
| L→M | Atın gözü (at_yuz yakın planı) | Aynı göz bize kayar |
| M→N | Aralık kapak, içerisi simsiyah | Kapak açılır |

## Bitti demek için
Kaba sürüm → bak → en kötüyü düzelt → yeniden bak, en az üç tur. Her sözün üstündeki kareyi tam boyda gör, hareketli yerlere `serit` ile bak, donma karesini ayrıca gör. Kontrol: figür kenarı, titreme, bir karelik sıçrama, boş kalan yer, yanlış okunabilecek simge (haç, selam, darağacı), telefon boyu. Kendi sahnenin mp4'ünü 540p üretip kare kare gez.

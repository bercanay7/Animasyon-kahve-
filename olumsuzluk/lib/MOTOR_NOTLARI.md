# Sessiz film motoru: Ölümsüzlük yükseltmesi (9 Aralık 2026)

Merkezin kararı, kullanıcı onayladı: motor `olumsuzluk/lib/` kopyasında yükseltildi. Ortak `mary-stuart/lib/` değişmedi. Merkez birleştirirken bu notu okur; neyin geri taşınacağına o karar verir.

## Değişen dosyalar (mary-stuart/lib karşısında)
| Dosya | Değişiklik |
|---|---|
| `boya.js` | Tek renk kırmızı `rgb(176,22,30)` → kehribar `rgb(205,128,38)` (3 yer). Başka değişiklik yok. |
| `film.js` | (1) LemoLab FilmPost çiziği kapalı (`scratches: 0`); kütüphanenin çiziği birkaç kare yaşıyordu. (2) **Kare kayması (gate weave):** `dev` kapıya film karesi başına tohumlu ±1,2 px yatay, ±1,6 px dikey kaymayla çizilir (`look.weave` çarpan). (3) **Tek karelik çizik:** her film karesinde (15 kare/sn) tohumlu zar `look.cizik` (varsayılan %16); çizik yalnız o karede, açık (%70) ya da koyu, ince eğri. Hepsi belirlenimci (`sin`-hash; işçiler arası aynı kare). |
| `kostum.js` (yeni) | **Figür kurucusu = gövde + kostüm parçaları.** Gövde kutu değil (omuz, bel, kalça); kollar ayrı yol (üst kol + ön kol + el); bacaklar ayrı. Parçalar: kısa dalgalı saç + taç bandı, kurdele, yana taranmış saç, kel, fötr, uzun palto, gözlük (koyu ince çerçeve; beyaz göz okunmasın), baston, kulakta kalem, dosya, kürk etol (omuz kavsi + sarkan uç), opera eldiveni (çıplak açık üst kol + koyu ön kol), gece elbisesi (V yaka, etekte genişler, parıltı kıvrımları), erkek takımında gömlek V'si ve kravat. **Kişiler** (`kim`): elina, kristina, prus, gregor, janek, hauk, avukat, katip, adam; her planda aynı siluet. **Tek kaynaklı gölge:** `golge: {tip: 'zemin' | 'duvar', isik}`: figürün bütün yollarının eğik/uzun kopyası. **Sert ışık:** `sertIsik(G, x, y, r)`: çarpma kipinde tek kaynaklı ışık düşüşü (+ isteğe bağlı koni). |
| `sahneler.js` | `kadin()` / `adam()` artık `KOSTUM.figur`'a bağlı (eski kol açıları eşlendi). Set başına tek ışık (`ISIK`): figürlere zemin gölgesi. **Yarı ton dekor:** `duvarKagidi()` (desen + tavan gölgesi), `buro()` (ahşap kaplama, lambri, raf derinliği, döşeme perspektifi, kapı kasası, kapıdan düşen ışık, sert ışık), `ayna()` (duvar kâğıdı, oymalı çerçeve, ayna degrade, masa ve şişeler, lamba sert ışığı, duvarda Elina'nın büyük gölgesi, isteğe bağlı Prus'un kapıdan gelen gölgesi `prusGolge`), `etol()` tek parça tüylü şerit. |

## Tur bulguları (başkan, yakalanıp düzeltildi)
- Etolün ilk hâli yan yana yuvarlaklar: **tespih/boncuk dizisi** okunuyordu (dinî simge riski) → tek parça tüylü şerit.
- Duvardaki baş gölgesi başın tam arkasına düşüyordu: **hale** riski → gölge sola, ayrı siluet.
- Gözlüğün açık halkası koyu yüzde **beyaz göz** (karikatür) okunuyordu → koyu ince çerçeve + sap.
- Kollar gövdenin içinde kalınca gövde kutu okunuyordu → omuz kenarına, bel daraltıldı.
- Etolün zikzak kenarı diken/zırh okunuyordu → yumuşak kenar.

## Ölçüm
Kare başı ~630 ms (yükseltme öncesi ~600 ms): film 15 kare/sn güncellendiği için 8:34 ≈ 7.700 benzersiz kare; 4 işçiyle ~35–45 dk.

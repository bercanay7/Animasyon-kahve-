# Araçlar: her adım için karşılaştırma ve seçim (12 Aralık)

Bu çalışmada kredi harcayan hiçbir araç çalıştırılmadı. Ses modelleri yalnız depodaki belgelerden ve geçmiş videolardaki gözlemden tartıldı; Antigravity/Gemini çalıştırılmadı (API anahtarı yok).

## 1. Seslendirme (ElevenLabs, "Emrullah")
| Model | Depodaki gözlem | Artı | Eksi / bilinmeyen |
|---|---|---|---|
| **eleven_v4** | Kanalın bütün videoları (Sisifos'tan Ölümsüzlük'e; ör. `olumsuzluk/RAPOR.md`, `dorian-gray/uretim_plani.md`, `narkissos/uretim_plani.md`). Ses etiketleri (`[calmly]`, `[intense]`, `[whispers]`…) uygulanıyor; özel adlar okunuş yazımıyla doğru (`prometheus/vo/test/okunus.md`: Prometeus, Hefaistos, Frankenştayn, Openhaymır…). Kredi ≈ karakter başına 1 (Dorian 9 bölüm × 2 çekim = 12.906). | Kanıtlanmış; Whisper hizalamasında kelime hatası yok (Milton); etiketle duygu. | `[intense]` belirgin yüksek (−15,7 dB tepe), `[whispers]` ~12 dB alçak: miks ayarı ister. |
| eleven_v3 | Yalnız cinecode betiğinin belgesinde (`.claude/skills/cinecode/scripts/tts.py`: 70+ dil, ses etiketleri). Kanalda hiç kullanılmadı. | Etiket desteği var. | Türkçe vurgu, özel ad okunuşu ve Emrullah'ın tınısı bu modelde bilinmiyor; v4'ün öncülü, üstünlük beklenmez. |
| eleven_multilingual_v2 | Yalnız aynı belgede ("steady multilingual"). Kanalda kullanılmadı. | Sabit, öngörülebilir okuma (belgeye göre). | Ses etiketi yok: kanalın `[calmly]`/`[intense]` dili kaybolur. |

**Seçim: eleven_v4 kalır.** Biyografi için yeni bir şey gerektirmiyor; değişiklik riskli ve kanalın sesi (Emrullah + etiketler) v4'te kanıtlı.
**Açık (kredi ister, kullanıcı onayı gerekir):** kör karşılaştırma: aynı ~500 karakterlik biyografi paragrafı (iki özel ad, bir yıl, bir alıntı) × 3 model × 2 çekim ≈ 3.000 kredi (v4 oranıyla; v3/v2 oranı ayrıca görülmeli). Ölçüt: Whisper kelime doğruluğu, özel ad okunuşu, etiket etkisi, kulakla tını. Gerekçe zayıf olduğu için önerim: yapılmasın, ancak kullanıcı ses değişimini düşünürse (bekleyen öneri: kendi sesini klonlama) o denemeyle birlikte yapılsın.

## 2. Görsel dil ve motor
| Seçenek | Ölçüm (36 sn, 1920×1080) | Seçim |
|---|---|---|
| **Kolaj ressamı** (`lib/motor_kolaj.js`, yeni, Canvas 2B) | 867 → ≈200 ms/kare; 15–19 MB; 480'de en yüksek vurgu alanı | **seçildi** (`KARAR.md`) |
| Sessiz film (`olumsuzluk/lib/sessiz.bundle.js` içe aktarma) | 760 ms/kare; 77 MB | aday B; 4:3, gri figür |
| Gazete baskısı (`cernobil/lib/baski.js` içe aktarma) | 376 ms/kare; 117 MB | aday C; 480'de hare |
| 3B manken + çizim (`kanal/motorlar/manken-cizim.md`) | denenmedi | yalnız el/kalabalık tıkanırsa, ayrı karar |

## 3. Karakter ve hareket
- **`lib/kisi.js`** (yeni, motor bağımsız rig) + **`araclar/hareket/hareket.js`** (yürüyüş/koşu çözücüsü, ayak kaymaz). Seçim gerekçesi: mevcut figür kurucuları (`kostum.js`, `boya.figur`, `stanford/figur.js`, `fresk/figure.js`) tek dönem ve tek yaş; biyografi yaş ve dönem parametresi ister.

## 4. Görsel denetim
| Araç | Ne ölçer | Ne zaman |
|---|---|---|
| `tools/planlar.js` | her plandan tam kare + 480 kopya, eylem anı kareleri | her render'dan önce/sonra |
| `tools/senkron.js` | **piksel senkronu**: eylem bölgesinde görünür başlangıç − sözcük zamanı (ölçüm kipi: gren yok, kamera eylem anında sabit) | her tur; ±0,2 sn hedef |
| `tools/olc.py` | donma, eylemsiz en uzun süre, ölçek sırası, 480'de vurgu alanı (`--vurgu=r,g,b`), gri kontrast | her render |
| `tools/hiz.js` | kare çizim süresi (ms) | motor değişikliğinden sonra |
| `kit.html` | karakter kiti sayfaları | kit değişikliğinden sonra |
| Gözle sert eleştiri + `kanal/HASSASIYET.md` | simge taraması, sessiz okuma | her tur, tam boy ve 480 |
| `lale-cilginligi/tools/alt_bant.js` | alt bantta yazı (y > 880) | bölüm üretiminde (bu turlarda yazılar y ≤ 880 tasarlandı, araçla ölçülmedi) |

**Ölçümün sınırı (Tur 6'da yakalandı):** bölge yanlış yerdeyse "görünmedi" çıkar; ölçüm bulgusu iddiadır, karede doğrulanır.

## 5. Antigravity / Gemini (`/tmp/claude-0/s/802911584391/scratchpad/agy_bin/agy`; anahtar yok, çalıştırılmadı)
Ne zaman değer katar:
- **Sessiz okuma testi:** plan listesini görmemiş bir model 480'lik yazısız kareleri tarif eder; bizim "ne okunuyor" iddiamızı bağımsız sınar (bu çalışmada en büyük boşluk; Fable'ın izleyici okumasıyla aynı işi daha ucuza yapabilir).
- **Simge taraması ikinci göz:** küçük boyda yanlış okumaları (selam, hale, sanduka, tespih) farklı bir modelin görmesi; bu turlarda yakalananların çoğu (düşen beden, sanduka, direkte baş) ilk bakışta kaçmıştı.
- **Video izleme günlüğü:** render'ı zamanlı izleyip "burada ne oldu belli değil" anlarını işaretlemek (piksel senkronunun ölçemediği anlam düzeyi).
Değer katmaz: çizim kodu yazmak ya da ölçüm (bunlar burada belirlenimci ve ucuz).

## 6. Render ve ses kesimi
- `tools/render.js` (olumsuzluk render'ından uyarlama): 4 işçi, 6 sn parça, H.264 CRF 18 + AAC, BT.709, ses dili `tur`; parçalar karalama klasöründe ve iş bitince silinir.
- `tools/ses_kes.py`: projenin kendi `build_vo.py`'si karalama kopyasında çalışır, zaman çizelgesi depodakiyle bayt bayt karşılaştırılır, aralık kesilir; kredi yok.

## 7. Kitaplık seçenekleri (simge tuzakları; Theodora yapım turu 04, 12 Aralık)
- **Kalabalık, kubbe altında ya da iç mekânda:** `KALABALIK.serit(R, { …, dagink: true })` kullanılır (dağınık öbekler, düzensiz boşluk). Düz şerit aynı yöne dönük baş-omuz sırası kurar; iç mekânda saf ya da cemaat okunur. Varsayılan bilerek değişmedi (dış mekân, isyan, tribün).
- **Konstantin sütunu:** `BIZ.sehir` artık kalın gövdeli (`o.sutunW`, varsayılan 124 px) ve iki halkalı. İnce gövde ve tepede heykel minare ya da baca okunuyordu. Gerekirse tepe kadraj dışında kırpılır.
- **`R.kisi` taç taşı (motor_kolaj v7; merkez kararı, 13 Aralık):** `sapka: 'tac532'` taşı yalnız figürde `vurgu: true` varsa VURGU rengiyle boyanır; yoksa koyu taş. Vurgu rengi bölümün kahramanına aittir; her bölümde yalnız kahraman `vurgu: true` taşır (Theodora'da `THEO`). Eski prototipler (`sahne_tur13`, `sahne_tur3a`) bayrağı aldı.
- **Kesim payı ve diadem (motor_kolaj v8, kisi.js; merkez kararı, 13 Aralık; Theodora tur 15):**
  - Kâğıt kesim payı ince (en çok 7 px) ve sıcak gri (206,192,168; saydamlık ≤ .82); parlak fildişi değil. Koyu zemin önünde kalın beyaz kontur baş çevresinde hale okunuyordu. Baş çevresinde kontur kalınlaşmaz.
  - `tac532` diademi başın içinde, alın hattında ayrı bir okre bant (`R.okre`); taş bandın üstünde, yalnız `vurgu: true` figürde VURGU.

# Odysseia: senaryo notları (K1, 17 Aralık 2026)

Kaynak dosya `tools/senaryo_kaynak.txt` (ID|oyun|kaynak|metin); `python3 tools/kur.py` iki dosya üretir:
- `senaryo.json` **sürüm A**: gerçek ad ilk kez haykırışta (H09); öncesinde "kaptan", sonrasında "Odysseus".
- `senaryo_B.json` **sürüm B**: ad A02'de bir kez ("kaptanları Odysseus"), sonra hep "Odysseus".
İlk taslak `tools/taslak1.txt`. Kaynak denetimi `kaynak/DOGRULAMA.md`. Paket `paket.md`.

## Durum (taslak 2)
- 206 cümle, 1.811 kelime, **12.706 karakter**. Seneca ölçüsüyle (14,5 karakter/sn) ~14,6 dk; sessiz planlar ve geçişlerle **~16–17 dk** beklenir. Hedef ~20 dk'ydı; on beş oyunun hepsi yerinde, dolgu eklenmedi (ilke 7).
- İki çekim ~25.400 kredi (+ okunuş denemesi ~250).
- `tts_alt_denetim.py`: 0 fark. `tempo_kontrol.py`: art arda soyut yok; ilk iki dakikada tek işaret A08 (olaya bağlı: kaptanın kendi sözü, çerçeveyi kurar).
- İlk cümle 4 kelime (~1,3 sn), ikincisi 2 kelime: denetim geçer.

## Sert eleştiri (taze gözlü ajan) ve yapılanlar
| Bulgu | Yapılan |
|---|---|
| Gövde ince; doruk oyunlar çok hızlı | Kaynaktan somut anlar eklendi: şarabın sunuluşu, yürek verme, alay sözü, kâhinin sözü, dağ gibi kadın, ölülerin kimliği, zırh ve pruva, dipteki kum, Odysseus'un tanrılara sitemi, Helios'un tehdidi, Poseidon'un sözü |
| C01, C09 rapor cümlesi | Sahneye çevrildi (ateş, sağım, uzanan el) |
| Kopuk bağlar (şarap, Kirke, Helios → yıldırım, "ama ölmedi") | D01, L01–L02, R01–R02, S01 |
| İki "on iki", iki "dev", iki "efendi", iki "kürekçi", "kimse" çakışmaları | C10 yeniden; Laistrygonlar "devlere benziyorlardı"; "sahibinin gözü"; "kürekçiler" gövdeye girdi, S20 "yabancı kürekçiler"; "kimse" sözcüğü yalnız ad olarak geçiyor |
| Kapanış teraziyi bozuyor; okuyucu sahnesi soruyu cevaplamıyor; kıyı anı bölünüyor | Sıra: kıyı → kral adını sorar → "uyuduğunu da, sustuğunu da, yoldaşlarına yandığını da o anlattı" → soru → okuyucu → Phaiak gemisi → uyanış. Yas cümleleri eklendi (H20, J14: 9.565–566, 10.133–134). "Hiçbiri eve dönmedi" ve "geç döndü, kötü döndü" özetleri çıktı |
| K04 "bedelini": zamir boşta, cevabı K02 veriyor | "Peki küreği çekenler?" (aşağıda adaylar) |
| Z01 mecaz ve suçlayıcı | "Sen bu gemide hangisisin: direkteki mi, kürekteki mi?" (aşağıda adaylar) |
| Kaynağı aşan üç ifade | düzeltildi (`kaynak/DOGRULAMA.md`) |

## Taslak 3 (17 Aralık; kullanıcının okuması ve merkezin seçimleri)
- 211 cümle, **13.121 karakter**, ~15,1 dk; sessiz planlarla ~16–17 dk. İki çekim ~26.200 kredi.
- **Ad:** sürüm A (merkez). B dosyası duruyor.
- **Doruk açıldı:** tayfanın yalvarışı iki cümle (9.493–499); ad, baba, ev üçlemesi; kâhinin sözü ve "ufak tefek bir adam" (9.507–516); devin çağrısı ve Odysseus'un ikinci sözü, "o gözü Poseidon bile iyileştiremez" (9.517–525); sonra beddua.
- **Dev ile koç** (9.446–461): dört cümle; kör devin tek insani anı, "kurban dev" ters köşesine kaymadan (koça söylediği son söz de öç).
- **Okuyucu bloğu iki cümle** (S12–S13) ve S14. Adorno–Horkheimer'in sayfa atfı doğrulanmadan seslendirilmez (merkez); doğrulanamazsa blok çıkar, künye açıklamaya gider.
- **"Anlatan da hayatta kalan"** tek cümle, sonda (S10).
- **Son cümle (karar verene):**
  - (a) "Senin kararının bedelini kim ödüyor?" (taslakta; görüntü: boş kürek sıraları)
  - (b) "Senin geminde kaç kürek boş?"
  - (c) "Sen eve vardığında yanında kim kalmış olacak?"
- **Kanca:** K-B′ (merkez, 17 Aralık; altı aday, iki Neon turu, `kanca_adaylari.md`): "On iki gemiyle gitti. Yalnız döndü. Bir cümle yüzünden. Hangi cümle? Peki bedelini neden kürektekiler ödedi?" K-G ses kapısında ikinci çekim.
- **İlk hikâye cümlesi** gerilimle: "Gece. Ay yok; sis gemileri sarmış. On iki gemi, kimse karayı görmeden kuma oturdu." (9.143–148). Sayılar: 213 cümle.
- **Süre:** Aiolos ve Ölüler ülkesi çıkarılabilir blok.

## Taslak 4 (17 Aralık; Fable senaryo okuması işlendi)
- 204 cümle, **12.549 karakter**, ~14,4 dk; sessiz planlarla ~15,5–16 dk. İki çekim ~25.100 kredi.
- Okuma ve hükümler: `fable_senaryo_okuma.md`. Önceki taslak: `tools/taslak3.txt`.
- Omurga netleşti: haykırış (H09–H10) → beddua (H18–H19) → "tek ad onunki, ödeyecek olanlar yoldaşları" (H20c) → "On iki gemi hâlâ tamdı" (H26) → maddeler tek tek düşer (J13, N10, R11, S18, S22) → kanca yankısı (Z00) → Z01.
- Açık: "kaptan" tekrarlarının kulakla seyreltilmesi; ad okunuşları; Adorno sayfa atfı.

## Kullanıcının okuması
`seri-2/OKUMA_TAHMINLERI.md` "Tek video okuması": hüküm "borcunu ödemeden döndü" (anlatıcı söylemez; sayım ve görüntü taşır); son soru karar verene; en güçlü an haykırış; tayfanın payı sıfırlanmaz, liderinki daha ağır.

## Hassasiyet (metin)
- Kör etme E04–E06: üslupla; görüntüde yara yakın planı yok.
- B10 "Zeus'a yakardı", H12–H15 beddua, L03–L06 kurban ve kan, P08, R01–R02 tanrı konuşmaları: mitin içinde, kitabın sözüyle; dinî karşılaştırma yok; tanrı figürle değil ışıkla.
- Yamyamlık (B09, C01, C09, D03): kaynak anlatıyor, yumuşatılmadı; yöntem tarifi yok.

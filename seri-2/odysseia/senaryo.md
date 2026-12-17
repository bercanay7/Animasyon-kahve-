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

## Merkezin seçeceği yerler
1. **Ad:** sürüm A (haykırışta) ya da B. A'da "kaptan" 8 oyun boyunca sürüyor; görüntüde pilos başlık onu taşır.
2. **Kancanın ikinci sorusu (K04, S11'de yinelenir):**
   - (a) "Peki küreği çekenler?" (taslakta; somut, okuyucu sahnesine bağlanır)
   - (b) "Ve bedelini kim ödedi?" (başlık 2 seçilirse başlığı yineler)
   - (c) "Ötekilerin hikâyesini kim anlattı?"
3. **Son cümle (Z01):**
   - (a) "Sen bu gemide hangisisin: direkteki mi, kürekteki mi?" (taslakta)
   - (b) "Senin hikâyeni kim anlatacak: sen mi, kürekçilerin mi?"
   - (c) "Eve tek başına dönen birine kahraman der misin?"
4. **Süre:** on beş oyun ~16–17 dk. Aiolos (64 sn) ve Ölüler ülkesi (57 sn) bağımsız blok; çıkarılırsa ~14–15 dk. J01 "Bu yüzden" ve L01 bağları buna göre yeniden yazılır.

## Kullanıcının okuması (bekleniyor)
3 Aralık'taki seçimler işlendi (göz: adını haykıran Odysseus; rahatsız eden: bedeli yanındakiler öder). Tek video için dört kısa soru soruldu; cevap gelince kanca (K04) ve son cümle (Z01) ona göre yazılır, fark merkeze tek satırla bildirilir ve `seri-2/OKUMA_TAHMINLERI.md`'ye işlenir.

## Hassasiyet (metin)
- Kör etme E04–E06: üslupla; görüntüde yara yakın planı yok.
- B10 "Zeus'a yakardı", H12–H15 beddua, L03–L06 kurban ve kan, P08, R01–R02 tanrı konuşmaları: mitin içinde, kitabın sözüyle; dinî karşılaştırma yok; tanrı figürle değil ışıkla.
- Yamyamlık (B09, C01, C09, D03): kaynak anlatıyor, yumuşatılmadı; yöntem tarifi yok.

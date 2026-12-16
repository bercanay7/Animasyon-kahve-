# Uyku derlemesi: "Uyku İçin Mitoloji" (taslak; tek seferlik deneme)

Kaynak taslak: "Zaman Kuryesi: uzman analizi ve uyku derlemesi taslağı" (kullanıcının dokümanı, 10 Aralık, bölüm 6). Altı video, kendi sesleriyle: Sisifos 7:05 → İkaros 5:55 → Narkissos 8:52 → Orfeus 4:48 → Gılgamış 11:18 → Prometheus 23:56; araya Emrullah'la yavaş okunan 7 geçiş. Toplam ~66 dk.

## Seslendirme (10 Aralık, kullanıcının onayı: geçişler, ~1.100 kredi)
- Emrullah (`DpEiQMnL9WxMsymCsjPY`, `creative_list_voices` ile), eleven_v4, `[softly]` etiketi; akış `bVpxfzW6GsOoI11v2ZqU`.
- Metin: `gecisler.json` (1.130 karakter). Dosyalar `vo/G0–G6.mp3`; art arda dinleme `gecisler_dinleme.mp3` (aralarda 2 sn sessizlik, 1:36).
- **Harcanan: 563 kredi** (101 + 89 + 76 + 74 + 93 + 84 + 46). Her çağrı bir kez.
- Ham düzey −24,8 ile −27,9 LUFS arası; miksde eşitlenir.

## Tavsiyeden sapmalar (neden)
- **Tek çekim (iki değil):** onay ~1.100 kredi içindi. Tahmin karakter başına ~0,5 kredi gösterdi, ama Ölümsüzlük'te gerçek maliyet ~1/karakterdi. İki çekim onayı aşabilirdi. Kulakta kötü çıkan geçiş tek tek, yeni onayla yeniden okunur (~45–100 kredi).
- **Whisper denetimi yapılmadı:** kapta Whisper yok, Scribe kredili. Okunuş kulakla dinlenir (aşağıdaki liste).

## Taslaktan metin düzeltmeleri (başkan)
- G1: "Sisifos kayasını tepede bıraktı" → "Sisifos'un kayası yine aşağı yuvarlandı … bırakalım orada dursun." Mitte kaya tepede kalmaz (doğru bilgi).
- G2: "Su durulunca biri eğilip ona baktı" → "Başka bir yerde, durgun bir pınarın başında, bir genç suya eğildi." "Ona" belirsizdi; İkaros'un denizi Narkissos'un pınarı değil.
- G3: "tam tersini yapamayan birini" → "bakmaması gereken bir adama geçiyoruz". İlk duyuşta anlaşılmıyordu.
- G4: "yol karardı" → "Evridiki karanlıkta kayboldu" (Orfeus videosundaki yazım).
- G6: "ama artık seni beklemiyor" → "Sen uyuyabilirsin." Açılıştaki "hikâyeler seni bekler" ile çelişiyordu.

## Kulakla dinlenecekler
- "Evridiki", "Narkissos", "Gılgamış", "balmumundan" okunuşu.
- `[softly]` her geçişte aynı tonda mı; G2 ve G6 öbürlerinden ~3 dB kısık (miksde eşitlenir).

## Sıradaki (karar bekliyor)
- Montaj: kancalar, abone çağrıları, bitiş ekranları çıkarılır; müzik bir kademe kısılır; Prometheus'un son dakikalarında ateş tek ışık; −14 LUFS yerine uyku için daha düşük hedef tartılır (TV ve kulaklık).
- Telif: Camus ve Azra Erhat alıntıları künyesiyle açıklamaya.
- Yayın: dokümanın önerisi gibi tek video olarak ölçülür, ikinci serinin ilk iki bölümünden sonra (10 Ocak sonrası), gece saatinde. Tarih 19 Aralık seri-2 kararında verilir. Risk: uyku izleyicisi kanalın kitle sinyalini başka yöne çekebilir.

## Animasyon ve montaj altyapısı (10 Aralık)
Ayrıntı: `RAPOR.md`. Geçişler `gecis.html` + `lib/` (sade gece siluet motoru), sesler `tools/ses.py`, montaj `tools/montaj.py` + `kesim.json` (taslak, kaynak mp4 gelince doğrulanır).
- Sapma: G0'da figür kayayı itmiyor, yokuştan inip elini kayaya koyuyor (yukarı itmek için kayanın öbür yanına ani dönüş gerekirdi; iniş Camus'nün "dönüş yolu").
- Sapma: Kapak B yazısı "TEK SINAV: UYUMAMAK" ("UYUMAMASI GEREKİYORDU" figürle aynı karede %18 harf yüksekliğine sığmıyordu).
- Sapma: geçiş figürleri çoğunlukla geniş planda küçük (uyku için sakin plan); ardışık plan ölçeği kuralı geçişlerde aranmadı.

## Merkez düzeltmeleri (11 Aralık)
- İkaros kaynağı kullanıcıda yoktu: depodaki hattan yeniden kuruldu (build_vo → score.py → mix_ffmpeg → render); süre 354,61 sn ve −14,30 LUFS yayımlanan sürümle aynı. Dosya depoya girmez.
- G1: kanatlı figürler küçük boyda kuş okunuyordu → büyütüldü, kadraja alındı.
- Kapak B: yatan figür küçük boyda koyu yığın/ceset okunuyordu → oturduğu yerde uyuklayan figür; ekmekler yanında.
- Kesimler doğrulandı: kararma kesimde biter, 1,2 sn önce başlar; bitişler son cümleye binmesin diye kaydırıldı (`kesim.json` not). Narkissos nergisle biter (kavram tarihi çıktı). Orfeus'un altyazısı videoya gömülü, birleşik SRT'de o bölüm boş.

# Yapım turu 20: yeni kısa cümleler (16 Aralık; merkezin ses kapısı kararı)

Merkez v2a'yı onayladı. Neon iki kırpık eklemi doğal bulmadı (C07 "Jüstinyen'le tanışıyor", D07 "Ve yasa değişiyor"); kırpma yerine yeni cümle yazılıyor. Kredi onayı merkezde, ElevenLabs çağrısı yok. Karakter sayısı Python `len()`; süre kanalın bu filmdeki ölçülü hızıyla (medyan 14,9 karakter/sn).

Sıra: `vo/sira_v3.json`. Yeni cümlelerin yerinde sessizlik var; süre 9:06,8.
- E01 0:32,2.
- Geri dönüş B01 → Y3 53,3 sn; hedef ≤ 55.
- A09 → E01 arası 0,97 sn (≥ 0,9).

| Yer | Seçenek | Metin | Kar. | ≈ sn | Kaynak denetimi |
|---|---|---|---|---|---|
| **Y1** A06–A07 | **a (kabul)** | O günden kalan bir söz bugün hâlâ onun adıyla paylaşılıyor. Peki gerçekten onun mu? | 83 | 5,6 | Kaynak K13 (söz Dionysios'a da verilmiş), K15 (Prokopios odada değil). Soru cevabı ele vermiyor. "Onun adıyla paylaşılıyor" senaryodaki K01 cümlesinin iddiası. |
| | b | Onun diye bilinen bir söz bugün hâlâ paylaşılıyor. Peki gerçekten onun mu? | 74 | 5,0 | Aynı. Daha kısa; "o gün" bağı yok. |
| **Y2** C07+D05+D07 yerine | **a (öneri)** | Kız büyüyüp sahneye çıkıyor. İmparatorun yeğeni Jüstinyen'le tanışıyor. Ama yasaya göre bir senatör, sahne kadınıyla evlenemez. Yasa değişiyor. | 143 | 9,6 | K17 (SH 9: kız kardeşiyle sahneye çıkar), K58 notu (Justinus'un yeğeni), K19 (CJ 5.4.23: senatör rütbesindeki erkek eski aktrisle evlenebilir hâle gelir). Yer yok. Kimin isteğiyle olduğu yok. C02'nin işini görüyor, C02 çıkar. |
| | b | Yıllar sonra imparatorun yeğeni Jüstinyen'le tanışıyor. Yasaya göre bir senatör sahne kadınıyla evlenemez. Yasa değişiyor. | 122 | 8,2 | Aynı. C02 kalır; geri dönüş ≈ 57 sn olur. Ya da C02 ile birlikte B06–B07 gider (≈ 47 sn); o zaman Maviler bağı kaybolur. |
| **Y3** D10–G03 | **a (öneri)** | Yeniden 532. Geçidin öbür ucundaki oda. | 39 | 2,6 | K35 (loca saraya özel bir geçitle bağlı), K08 (konsey sarayda). G01'in "Locayla aralarında yalnızca bir geçit var" sözüne dönüyor. G04'teki "o odada"yı da yere bağlıyor. |
| | b | 18 Ocak 532. Aynı saray. | 24 | 1,6 | K07, K08. Daha kısa. "Oda" kurulmuyor. |

**Toplam (a seçenekleri):** 83 + 143 + 39 = **265 karakter**; × 2 çekim = **530 karakter**. Etiket eklenirse ([calmly]) her cümleye +8.

**Seslendirme notları:**
- Üçü de tek çekim oturumunda, `[calmly]`. Y3 bir duraklamayla okunur: "Yeniden 532." [kısa durak] "Geçidin öbür ucundaki oda."
- Okunuşlar (`tts`): "Jüstinyen" aynen. Y1'deki "hâlâ" `tts`'te "hâlâ".
- Çekim gelince cümleler `senaryo.json`'a (id Y1, Y2, Y3; `alt` = `tts` = metin; `kaynak` alanı yukarıdaki numaralar) ve `vo/bolumler.json`'a girer. `sira_v3.json`'daki `yeni` alanı silinir.

**Kredisiz düzeltmeler:**
- A09 → E01 boşluğu 0,97 sn.
- G04 → G05 düzey sıçraması: G05 ([firmly]) sesli RMS −19,1 dB; G04 −22,6, G06 −22,5. Sıçrama +3,5 dB, tepe farkı +1,2 dB. Miks turunda G05 −2 dB civarına çekilir; tırnak açılışının vurgusu kalsın diye tamamı değil. Not.

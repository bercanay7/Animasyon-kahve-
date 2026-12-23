# Kırmızı Başlıklı Kız filminden Shorts'lar: iş tarifi (merkez, 23 Aralık 2026)

**Kullanıcının isteği:** "Şu kırmızı başlıklı kız videosu için kaç tane short çıkabiliyorsa short çıkartır mısın? Onları atak bakalım, birkaç farklı yöntem deneyelim." Marcus Shorts'u 2.300 izlenmeyle kanalın en çok izlenen Shorts'u oldu; istek bunun üstüne geldi.

## Hedef
Filmden (`mitolojiler/`, "Kırmızı Başlıklı Kız'ı Kim Kurtardı?", 9:01) tek başına ayakta duran kaç Shorts çıkıyorsa o kadar. Sayı hedef değil: filmi görmemiş birine bir şey anlatmayan parça elenir, nedeni tek satır yazılır. Her Shorts **ayrı bir açılış yöntemini** dener ki hangisinin tuttuğunu öğrenelim.

## Marcus neden tuttu (merkezin okuması, kanıt değil)
Herkesin bildiğini sandığı bir şeyle açılıyor ve ikinci cümlede "bunu hiç söylemedi" diyor. İlk karede yazı tam okunuyor, her plan dikey için çizildi, 43 saniye, son kare ilk kareye dönüyor. Ayrıntı: `shorts-sart/marcus/RAPOR.md` ve `yayin.md`. Karşı örnek: yatay filmden kırpılan Elizabeth Shorts'unu izleyenlerin yalnız %27'si izlemeye devam etti.

## Adaylar (başlangıç; daha iyisi varsa değiştir)
| Aday | Yöntem | Filmdeki yer |
|---|---|---|
| Masalda avcı yoktu (Perrault 1697, Grimm 1812) | bilinen sonu bozmak | A |
| Pandora'nın kutusu kutu değildi (küp; Erasmus) | yanlış bilgi, Marcus kalıbı | C |
| Külkedisi'nin güvercinleri: 1812 ile 1819 arasında ne değişti | iki baskıyı yan yana koymak | D |
| "Bakma": Orfeus ile İzanaki | yasak; izleyiciye kurulan numara ve itiraf | E, G |
| Medusa'ya soran olmamış | cevapsız soru | F |
| Kız avcısız kaçıyor: "Tuvaletim geldi", ip, erik ağacı | beklenmedik söz, kaçış | H |
| Gemiden salınan kırlangıç (Gılgamış) | sayım: gitti, döndü | B |

Uyarılar:
- **B:** Filmdeki "Bu Nuh değil" cümlesi Shorts'a girmez; din karşılaştırması filmin bağlamı olmadan yanlış okunur. Onsuz ayakta durmuyorsa aday elenir.
- **D:** Göz oyma gösterilmez, sesle ve imayla geçer. **F:** Saldırı gösterilmez.
- **H:** Kız çocuktur. Yalnız ip, ağaç ve koşu; köy anlatımının soyunma ve yatak kısmına hiç girilmez.
- Kurdun karnındaki konuşmalar bizim uydurmamız; Shorts'ta geçerse açıklamada yazılır.
- "Onu sonra söyleyeceğim", "kızın yanına dönüyorum" gibi filme bağlı cümleler kesilir.

## Görüntü
Dikey 1080×1920, 30 fps, en çok 60 sn (25–45 sn iyi). **Kırpma yok:** filmin varlıkları, kuklaları ve gravür dünyası kullanılır ama her plan dikey kadraj için yeniden kurulur. Filmin üslubu bozulmaz; kullanıcı bu üslubu çok sevdi, sıradan "AI" görüntüsünü geri çevirdi. İlk saniyede en güçlü kare ve okunur yazı, içeriksiz giriş sözü yok, altyazı yakılı, son kare ilk kareye bağlanır, "abone ol" yok. Güvenli alan ve hat: `shorts-sart/README.md`.

## Ses
Anlatım filmin kaydından kesilir. Ham ses depoda yok; bağlantılar sohbetin ilk mesajında. Kurulum (merkez 23 Aralık'ta sıfırdan denedi, filmin sesiyle farkı −49 dB):
```bash
cd mitolojiler; cp vo/zamanlar/*.json VO/          # sözcük zamanları
python3 tools/karakter.py VO                        # kız ve İzanami'nin sesi (numpy)
mkdir VO/out; python3 tools/zaman.py VO VO/out      # vo.wav, 540,77 sn; zaman.js aynı kalmalı
git checkout -- zaman.js                            # yalnız ağız verisi yuvarlanıyor
```
`zaman.js` içindeki `CUES` ve `WORDS` filmin zamanlarıdır; kesitler bunlardan alınır. Müzik ve efekt her Shorts için yeniden dizilir (`mitolojiler/audio/`). Hedef −14 LUFS, gerçek tepe ≤ −1 dB.

**Kredi harcanmaz.** Bir Shorts yalnız yeni bir açılış cümlesiyle kurtuluyorsa önce elde olan sesle sürümü yapılır; istenen cümleler, karakter sayısı ve tahmini kredi tek listede sonda kullanıcıya sorulur.

## Sıra
1. Oku: `CLAUDE.md`, `mitolojiler/geriye_bakis.md`, `shorts-sart/README.md`, `shorts-sart/geriye_bakis.md`, `shorts-sart/marcus/RAPOR.md`, `kanal/HASSASIYET.md`, `kanal/HUKUK.md`, `mitolojiler/OLGU_DENETIMI.md`.
2. Adayların metnini filmin cümlelerinden kur; filmi görmemiş iki okuyucuya okut, anlaşılmayanı ele.
3. **En güçlü adayı önce bitir** ve kullanıcıya gönder; beklemeden ötekilere geç, gelen yorumu hepsine uygula.
4. Her Shorts'ta `film-turu` döngüsü: kaba sürüm, en kötü yeri düzelt, plan listesini görmemiş bir göz, son tur. Simge taraması tam boyda ve küçük boyda, yazısız karelerle.
5. Neon ve Carbon'un kotası 29 Aralık'a kadar dolu. Sesi dinleyen olmadıysa bunu açıkça söyle.

## Teslim
- Her Shorts mp4 olarak `SendUserFile` ile kullanıcıya; depoya mp4, wav ve mp3 girmez.
- Tek `yayin.md`: her Shorts için başlık (Türkçe, tanınan ad başta), açıklama, kapak karesi, "İlgili video" = film; ayrıca yayın sırası ve aralığı. Aynı filmden iki Shorts art arda günlerde çıkınca ikincisi hiç gösterilmemişti (neden kesin değil; `analiz/tahminler.md`), aralarına en az iki gün ya da başka konu konur. Günleri kullanıcı seçer, hatırlatıcı kurulmaz.
- `analiz/tahminler.md`'ye her Shorts için yayından önce bir tahmin: yöntem, beklenen "izlemeye devam eden" yüzdesi, neden.
- `geriye_bakis.md` ve `kanal/DURUM.md` satırı.
- Dal `shorts/kirmizi-baslikli`; her parçadan sonra commit ve push. main'e birleştirme kullanıcının onayıyla.

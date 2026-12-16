# Sisifos videosunun gerçek kodu: özet (Canvas 2D, ~4800 satır JS)

## Çekim sistemi
- Her plan `shot(baslangic, cizFn, {tr, post, mb})` ile tanımlanır. Başlangıç anlatımın cümlesine ya da kelimesine bağlıdır: `S('A03')` cümle başı, `Wd('F04','kaydı')` kelimenin zamanı (Whisper kelime zamanlarından üretilen timeline.js). Ses değişince plan kendiliğinden kayar.
- Geçişler: 'cut', 'fade', 'black', 'white', 'clay' (gürültü maskeli kil geçişi).
- Post: her planın kendi `post:{tex, vig, grain}` değerleri: kil dokusu (multiply), vinyet (önceden çizilmiş radyal gradyan), grain (6 önceden üretilmiş 512px gürültü karosu, overlay, 24 Hz değişir).
- Hareket bulanıklığı: 180° obtüratör, kare başına 4 alt kare ortalaması; hızlı planlarda `mb:12–14` alt kare. Alt kareler kesmeyi aşmaz.
- Belirlenimci: `rng(seed)`, `hash`, `noise1`, `fbm1`; Math.random yok.

## Kamera
- `cam(ctx, c, k)`: c={x,y,z,sx,sy,r} dünya noktası ekran ortasına; k paralaks derinliği (gök 0.1, ay 0.15, uzak dağ 0.3, yakın dağ 0.55, tepe ve figür 1).
- Hareket: `lerp(a,b,E.sine(p))` gibi plan içi ilerleme; `shake(t,t0,amp,dec)` üstel sönümlü gürültü sarsıntısı (kaya düşünce, kayma anında).

## Tartaros dünyası
- `hillY(x)`: dünya koordinatında tepe eğrisi; smoothstep^0.92 ile yükselen yamaç, zirve sonrası parabolik iniş. `hillN`, `hillAng` normal ve eğim.
- `tartarosBG`: gök dikey gradyanı (#120A09 → #3B1A12 → #8A3A1F → #B4552C), ay diski (#E9D9B4 + hale), yıldızlar, iki fbm sıradağ katmanı (#5A2617, #33160E).
- `tartarosHill`: siyah dolgu (#0E0907) + kenar ışığı (rgba 214,130,80) + hash ile serpilmiş elips çakıllar + 8 adet fbm ile dalgalanan tabaka çizgisi + zamanla derinleşen "yol izi" (groove).

## Kaya
- `boulder(ctx,x,y,R,ang)`: tohumlu 14 noktalı spline şekil; doku bir kez 700px'lik tuvale çizilir (krem astar #E4D3AE, fırça lekeleri, kazıma kavisleri, dallanan çatlaklar) ve döndürülerek basılır. Gölge tarafı yatay çizgi taramasıyla (vazo üslubu), ışık açısı sabit.
- Dönüş açısı = xr / R (gerçek yuvarlanma).

## Figür (figure.js, ~500 satır)
- Profil "siyah figür" rigi: 100 birim boy, köken leğen. Kemik uzunlukları sabit (gövde 30, uyluk 23, baldır 22, üst kol 16, ön kol 14).
- Uzuvlar kalınlık profilli poligon (baldırda kas şişkinliği), gövde 18 noktalı poligon; kafa, sakal, saç, giysi ayrı yollar.
- İki geçişli çizim: önce siluet (kazıma rengiyle bir tık büyük), sonra figür; parçalar arasına `destination-out` ile ince "kesik" açılır, kazıma çizgileri de `destination-out` ile kil rengini açığa çıkarır (gerçek vazo tekniği gibi).
- Kollar ve bacaklar iki kemikli analitik ters kinematik (`ik2`): eller kaya yüzeyindeki iki noktaya (`onR(açı)`), ayaklar zemine kilitlenir.
- Boşta canlılık: her figür nefes, baş oynaması, tohumlu göz kırpma.

## Kaya itme (`pushScene`)
- Kayanın temas noktası xr tepe üstünde; eller kayanın sol-alt yüzeyinde; omuz ellerden "kol boyu" geride; leğen omuzdan gövde açısıyla geri hesaplanır.
- Ayaklar `gait(d, S2, h, faz)`: mesafe tabanlı adım üreteci. Basan ayak dünya koordinatında sabit; adımın son %40'ında ayak E.sine ile öne taşınır, topuk kalkar. Ayağın x'i kayanın kat ettiği yola (d) bağlı olduğu için kayma yok.
- Bacak boyunu aşan hedef ayak yamaç üstünde ikili aramayla ulaşılabilir noktaya çekilir.
- Zorlanma: `strain`, `slip` (ayak 20*s geri kayar), `jitter` (kas titremesi), gövde açısında 7 Hz titreşim + 1.9 Hz yüklenme döngüsü.
- Kaya kaçışı `rockOver`: yere kapanma (prone), kollarla başı koruma (cover), kayanın gövdenin üstünden sekmesi, sönümlü sekmeler, dört ayak üstünde doğrulma (anticip).

## Kelimeye bağlı eylem örnekleri
- A01 "zincire": zincirler kenarlardan bileklere uçar, +0.32 sn'de vuruş, ekran parlaması, sarsıntı.
- A02 "bir"/"iki": iki vazo panosu outBack ile açılır.
- A04 "geri": kaya geri kaçar; "aşağı": iniş planına kesme; "yeniden": yeniden itme planı.
- A05 "Sisifos": başlık harf harf yükselir.
- F04 "itti" kaya ilerler, "kaydı" ayak kayar + toz + sarsıntı, "titredi" titreme, "zirveye" kamera geniş plana açılır.
- F05 "gürleyerek": kamera geniş plana açılır; kaya sekerek dibe iner, her sekmede toz ve sarsıntı.
- F07 "ondan", "yüz", "bin": "2. GÜN / 100. YIL / 1000. YIL" sayaç plan değişimleri.

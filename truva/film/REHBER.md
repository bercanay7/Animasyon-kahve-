# Truva filmi: yapım rehberi (varlık ve sahne yapan herkes için)

**Film:** Truva atının karnından dört kez ses gelir, yine de içeri çekerler. Anlatan, sonunda atı içeri aldıran yalancı Sinon'un kendisi çıkar. Metin: `../senaryo.md`.

**Dünya:** Her şey renkli minenin içinde geçer. Çekirdek, Limoges'da 1530-40'ta yapılmış gerçek bir levha (Cleveland 1974.40, CC0). Ustası 1502 Strasbourg baskısı Vergilius'un ahşap resimlerini kopyalayıp mineye boyamıştı. Biz aynı kitabın öteki resimlerini aynı biçimde boyuyoruz: `156v` kumsal, `162v` yılanlar, `164v` atın çekilmesi ve Kassandra, `166r` gece, `178r` Priamos'un gövdesi, `170r` yanan şehir. (Heidelberg UB, Public Domain Mark.)

**Renk dili:** Beyaz at ve yüzler karedeki en parlak şey. Gerçek olan siyah çizgi, beyaz ve renkli mine. **Uydurulan hikâye altın çizgi, koyu lacivert üstünde.** Şehir patlıcan moru üstüne altın çizgi, toprak koyu yeşil üstüne altın çizgi, deniz lavanta beyazı üstüne siyah çizgi, gök lacivertten turkuaza.

**Not (altın masal seti):** `m_*` parçaları ve `masal.py` ayrı bir ekipte yapılıyor. Bu iş sana verildiyse yeniden başlatma: önce `masal.py`'ye ve `../parca/m_*` dosyalarına bak, yalnız eksik ya da zayıf olanı tamamla ve raporla.

## Ortam
- Python: `/root/.venv-buyut/bin/python3` (cv2, numpy, scipy, skimage, PIL, torch, spandrel). Bu klasörden çalıştır: `/tmp/claude-0/s/168265060195/scratchpad/truvawt/truva/film`.
- Büyük dosyalar `/tmp/claude-0/s/168265060195/scratchpad/truva/` altında (aşağıda VERI). Depoya yalnız kod ve `boya/*.json` girer; `parca/` (yaklaşık 1 GB) ve VERI girmez, üretim betikleriyle yeniden kurulur. **Commit ve push yapma**, merkez yapar. `motor.py`, `boya.py`, `cevir.py`, `kes.py` ortak: değiştirme; eksik gördüğünü kendi dosyana yaz ve raporda söyle.
- Dört çekirdeği herkes paylaşıyor: tek iş parçacığı kullan, bir komut bir dakikayı geçmesin, bakmak için `hizli` kipini kullan. Yalnız kendi başlattığın süreci durdur.

## Ahşap baskıyı mineye boyama (`boya.py`)
1. `python boya.py onizle 164v 0 600 500 1000` ızgaralı yakın bakış verir (`VERI/on_164v.jpg`); koordinat 1x baskı pikselidir (baskı yaklaşık 1060x1410).
2. `../boya/164v.json`: `[{"ad","sinif","cokgen":[[x,y]..],"figur"}]`. Çokgen kaba olabilir, sınır siyah çizgiye kendisi oturur. Sonraki öncekinin üstüne biner. `"kati":true` çokgeni aynen bırakır (ad şeritlerinde kullan). `"ton":[b,g,r]` bölgenin rengini çarpar. Sınıflar: beyaz ten lacivert kahve bordo turkuaz koyu zeytin (kumaş) · yesil tugla cati tas (altın çizgili) · gok bulut deniz ates altin sac serit kara.
3. `python boya.py hizli 164v` → `VERI/hz_164v.jpg` (2x). Bak, düzelt. İyiyse bir kez `python boya.py boya 164v` (4x, piramit; adı `164v`, `levha('164v')` ile çizilir).
4. Figürsüz zemin: `../boya/164v_temiz.json` = `{"sil":["figur"...],"bolge":[açılan yer için bölgeler],"yama":[{"k":[x0,y0,x1,y1],"h":[x,y],"ayna":0}]}`. Yama, resmin başka yerinden çizgi (tarama, dalga, tuğla) kopyalar. `python boya.py temizhizli 164v`, sonra `temiz 164v` → piramit `164v_z`.
5. Kesik: `python boya.py parca 164v FIGUR MILX MILY` → `../parca/FIGUR.png/.json`. Mil: dönme noktası (boyun, omuz, ayak).

Boyama ölçüsü: **her yüz `ten`, her saç `sac`, her el `ten`**, giysiler yan yana aynı renk düşmeyecek biçimde dağıtılır (lacivert, turkuaz, bordo, kahve, zeytin, koyu), taç ve takı `altin`. Zemine karışmış yüz ya da el kalmaz. Yüzün içindeki göz ve ağız çizgileri zaten baskıdan gelir.

## Gerçek levhadan kesme (`kes.py`)
`python bak.py levha X0 Y0 X1 Y1 CIKTI.jpg 1200` ızgaralı bakış (dünya birimi: Cleveland tam boyu, resmin içi 700..3870 x 700..4075). `kes('l_sinon','levha',[[x,y]..],olcek=4,mil=(x,y))` kesiği yazar, `tabaka([...],'cikti.jpg')` düz mor zeminde kenar denetimi yapar. Yakın plan büyütmeleri (8x): `VERI/yakin/{sinon,priamos,at_yuz,kapak,laokoon,s_svnon,s_priamvs,s_troia,bilek}.png`, yerleri `VERI/yakin/yer.json`.

## Motor (`motor.py`)
`K=levha('164v').ciz(kam)`; `koy(K,'parca',x,y,kam,sc,rot,...,kukla=([iğneler],[gittikleri yer]))`; `goz(K,x,y,en,bakis,kirp,...)`; `iplik`, `cizgi`, `serit`, `isikla`, `parla`, `odak`, `dalga`, `gece`, `eri`, `bitir`. İşlevlerin açıklaması dosyada.

## Kesik ölçütü
- Kenarda zeminden kalan parça, delik, tırtık yok; siyah dış çizgi kesiğin içinde kalır.
- Oynayacak yer ayrı parça: baş, vuran ya da uzanan kol, tekerlek, kapak, meşale, yılan. Arkasında açılan yer tamamlanmış olur (kolun arkasındaki gövde gibi).
- Mor zeminde (tabaka) ve gerçek levhanın üstünde tam boyda bakılır; bakmadan "bitti" denmez.
- Ad: levha parçaları `l_`, 156v `k_`, 162v `y_`, 164v `c_`, 166r `g_`, 178r ve 170r `s_`, altın masal `m_` ile başlar.

## Sınırlar
Olgu uydurma. Dışarıdan alınan her görsel CC0 ya da kamu malı olacak, kaynağı raporda. Isırma, kan, kesik baş yakın plan yok. Haç, iki kolunu yana açmış figür, düz uzanmış tek kol gibi yanlış okunan biçimlere dikkat (`kanal/HASSASIYET.md`). Hiçbir varlıkta "SİNON" adı yazılmaz; levhadaki SVNON şeridi silinmez de, yalnız kadrajla dışarıda bırakılır.

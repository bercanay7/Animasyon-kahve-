# Küçük Deniz Kızı: üretim planı

> Spoiler içerir.

- **Oyun ve dünya:** `senaryo.md` başında. Kaynaklar `KAYNAK_DOSYASI.md`.
- **Üslup:** kesilmiş kâğıt, tek motor (`film/kagit.py`). Neden: Andersen masal anlatırken kâğıt keserdi; masaldaki her bedel de bir kesiktir (ses, kuyruk, ablaların saçı). Don Kişot'un karton sahnesinden farkı: burada sahne yok, düz yapraklar üst üste durur, derinlik kat sayısıdır.
- **Tek fizik:** yaprağın yüksekliği. Esinti değen kâğıt kalkar, gölgesi uzaklaşır ve yumuşar. Her sayfa dönüşü esintidir.
- **Kare hızı:** 60.

## Kör okur ve olgu denetimi (28 Aralık)
- Hiç bilmeyen okur oyunu yakaladı: "ben de prens gibi fark etmedim… tüylerimi ürpertti." Takıldıkları düzeldi: 2137 hesabı sayfa cümlesinden öncesine alındı, "Havanın Kızları" mektubu filmden çıktı, prensesin kıyıdaki kız olduğu açıkça söylendi, ilk soruyu frenleyen "benim sorum başka" silindi.
- Danca aslıyla karşılaştırma bir engel buldu: üç yüz yıl masalda sabit değil. L02 ve "belki" eklendi. On iki küçük düzeltme işlendi (yayımladı, evlenirse, direk, ablalar, güneşin sırası, prensin köpüğe bilir gibi bakması).

## Pilot (28 Aralık)
- 1:43, A01, C01–C06, D02, D03 ve ad. Anlatım altyazıda; müzik, kızın sesi ve kâğıt sesleri hesapla üretildi, dış varlık yok, kredi harcanmadı.
- **Ezgi:** kızın kendi ezgisi (16 ölçülük ninni). Yalnız o söylediğinde "ses" ile, onu dinlemediğimiz yerde tek telle çalınır. Tam filmde ses kesilince ezgi de tellere iner; sonda yeniden duyulur.
- Bakınca düzelenler: buz dağları denizden önce geliyor, altı havada kalıyordu (deniz öne alındı); yekpare yelkenler bir karede bölünüyordu (direğinde dönerek değişiyor); şarkı şeritleri denizcilerin yüzünden geçiyordu; dönen sayfada saç teli bir çizgi vardı; "kuğular" bir solukta geçiyordu, söz listelerinde nefes payı kondu (`saat.tahmin(soluk=…)`). Seslendirmede de o liste arasına boşluk konur.
- Pilotun son çekimi 102,9 sn, 1080p60. Bütün film sıçrama taramasında tek olay çıktı (yüzeye çıkışta gemi ve damlalar tek karede beliriyordu); gemi alttan, damlalar başından girince 0 olay. Ses −15,3 LUFS, tepe −0,9 dB. Kulakla dinlenmedi, Neon izlemedi.
- Seslendirme onayı pilotla birlikte istendi: 6.684 karakter × iki çekim ≈ 6.950 kredi, tavan 7.800. Kalan kredi buradan okunamıyor.

## Film (28 Aralık)
- Seslendirme: 15 blok × iki çekim, yaklaşık 6.674 kredi (onay tavanı 7.800). Kalan yalnız bu filmin söz düzeltmesine.
- Saat `film/zaman.json`; sahneler anlarını sözden alır (`kel`). Toplam 11:21,6.
- **Kaba filmin taraması** (960×540, 30 kare; `don-kisot/film/fark.py`): otuz iki olay, on dokuzu gerçek sıçramaydı. Kesmeler dönüşüme çevrildi: bıçak ablanın elinde döner, büyür ve sahne olur; çadırın perdesi kapanıp açılır, son kapanışta kararıp fon olur; bıçaktaki güneş büyüyüp gerçek ufuk olur; kumsalın denizi alçalıp yakın planın denizi olur. Poz değiştiren figürler tek karede değil, ince kâğıt gibi ekseninde dönerek değişir (`dunya.don_`).
- **60 kare** ve **sonda öne çıkan ezgi** bilerek sapma (`denetim.json`).
- **İki taze göz** (biri masalı hiç bilmeyen izleyici, biri yalnız simge ve hassasiyet) kaba filmi izledi. Hiç bilmeyen izleyici oyunu kendi yakaladı. Düzelenler:
  - Söz ve görüntü çelişiyordu: "denizkızları ağlayamaz" denirken yanakta damla duruyordu. Damla artık kesik çizgili boş bir yer; dolu damla yalnız ilk gözyaşında çiziliyor.
  - "Oturdu" denirken ayaktaydı; şişe ağzına değmiyordu; ses şeridi boyundan çıkıyordu. Üçü de sözle eşlendi.
  - Çadırdaki gelinin saçı ve kumdaki yüzün gölgesi başkasına benziyordu; ikisi de aynı kişiye çevrildi.
  - İkiye ayrılma anındaki dikey ışık sahneyi köşeden köşeye geçen tek çizgi oldu.
  - Düz yukarı kalkan kollar bükülü; parçalanan figürlerde baş ve gövde birlikte dağılıyor; elbise ten renginden ayrıldı; kâğıt bebeklere gülümseme ve kolye verildi.
  - Büyükannenin odası 30 saniye tek plandı; göz artık sözün gittiği yere süzülüyor.

## Son çekim (28 Aralık)
- 1080p60, 170 parça; altyazılı izleme sayfalarında baştan sona bakıldı. Açılıştaki kâğıt gelin kızın hayali olduğu için sarı saçlı yapıldı.
- Tam boy sıçrama taraması on olay buldu; altı yer düzeldi (makaslı el, 0:39 kamera, 4:20 yosun, geri akışta her sayfada birden silinen figür). Kalanlar olayın kendisi: gemi çatlıyor, perde kapanıyor.
- Teslim denetimi YouTube kopyasıyla: **GEÇTİ** (13 geçti, 3 uyarı, 2 sapma). 380 MB, 60 kare, −14,0 LUFS, tepe −1,2 dB, süre 11:21,6. "Donuk" uyarılarına bakıldı: saç, dalga ve kâğıt oynuyor; 0:48–0:51 boş oda bilerek duruyor (kimse yokken köşe kalkacak).
- Bakılmayan: kulakla dinleme, Neon ve Carbon (kota 29 Aralık'a kadar dolu).

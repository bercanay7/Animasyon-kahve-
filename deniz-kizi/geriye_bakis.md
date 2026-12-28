# Küçük Deniz Kızı: geriye bakış (28 Aralık 2026)

> Filmin oyununu açık eder.

## Ne işe yaradı
- **Üslup yazarın elinden çıktı.** Andersen masal anlatırken kâğıt keserdi; masaldaki her bedel de bir kesiktir (ses, kuyruk, ablaların saçı). Malzeme, olay ve masalcı tek fikirde buluşunca her sahnenin nasıl çizileceği kendiliğinden belli oldu.
- **Oyun, izleyicinin her filmde gördüğü bir şeyin içine saklandı.** Sayfa dönüşleri filmin geçişi sanılıyor; sonda bir sahibi olduğu anlaşılıyor. Geri akış yalnız önceki sahneleri yeniden kullanır, ayrı çizim istemez.
- **Tek renk, tek anlam.** Mercan yalnız kızın sesinde, üstünde ve bedelinde. İzleyici "ses" sözünü duymadan şeridi tanıyor.
- **Ezgi yarıda kesildi, sonda tamamlandı.** Ses satıldığı anda ezgi de kesilir; film bitene kadar kimse onu tam duymaz.

## Ne zaman yaktı
- **Kesme gibi duran dört yer vardı, hepsi sahnenin içinde bir nesneyle bağlandı.** Ablanın uzattığı bıçak büyüyüp sahne oldu, çadırın perdesi kapanıp açıldı, bıçaktaki güneş gerçek ufuk oldu. Kural: iki sahnede ortak bir nesne varsa kesme yerine o nesne taşınır; yoksa sayfa döner.
- **Dönen sayfanın ön yüzü bir karede yeni sahneye atlıyordu.** Sahne dağıtan işlev (`kare_i`) saat gelince kendisi de yeni sahneyi çiziyor, dönen sayfa boşa dönüyordu. Sayfa dönüşünde eski yüz olarak dağıtıcı değil, sahnenin kendi işlevi verilir.
- **Figür tek karede poz değiştiriyordu** (yandan öne, oturandan ayağa). Kâğıt figür kendi ekseninde bir kez döner, poz ince kaldığı anda değişir (`dunya.don_`).
- **Bıçağı atmak için kaldırınca bıçak yüzün önünden geçiyordu.** Kendine zarar gibi okunur; kol geriye ve aşağı açılır, bıçak gövdeden uzağa bakar.

## Motor yeniden kullanılacaksa
- `kagit.py`: tek fizik yaprağın yüksekliğidir (`h`); gölge ondan çıkar. Işık sayfanın sol üstünden, esinti hep sağ alttan gelir.
- `dunya.sayfa` sayfa dönüşü, `dunya.don_` figür dönüşü, `s_j.perde` çizgili perde. Eğik perspektif için kanvas eğilmez (gölge bozulur); önce resme çizilir, resim eğilir.
- Yıldızla içe aktarma alt çizgiyle başlayan adları almaz; `_d`, `_pen` açıkça yazılır.
- Saat `film/zaman.json`; ses `ses/film_ses.py` aynı saatten üretir, sayfa sesleri `film.DON` listesinden gelir.

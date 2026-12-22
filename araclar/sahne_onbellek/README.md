# E1 ve E3 • Işık ve sahne önbelleği

Depo kökünden `python3 -B araclar/sahne_onbellek/test_sahne.py` çalıştır. Python 3.12.16 ve NumPy 2.3.5 ile sınandı. Test internet, FFmpeg, özel dosya veya kullanıcı hesabı istemez. Çıktısı standart çıktıya yazılan JSON’dur. Başarısız denetim sıfırdan farklı çıkış kodu üretir. Geçici dosyalar otomatik temizlenir.

## Kullanım

`light(frame, x, y, radius, ambient, power)` üç kanallı uint8 kareyi değiştirmeden yeni bir kare verir. x ve y soldan ve üstten 0–1 arasında ölçülür. Yarıçap görüntü yüksekliğine göredir. Örneğin `light(frame, 0.6, 0.4, 0.32, 0.22, 0.69)` merkezin dışındaki alanı karartır. Katsayı 1’de kırpılır. Parlak alanları geri getirmez. Bu 2B bir ışık maskesidir. Pilotun base.py içindeki rig ve mult işlevlerinin NumPy uyarlamasıdır. Izgara boyutu ve oranı doğrudan kareden hesaplandığı için piksel eşitliği beklenmez.

`cached(root, scene_id, params, inputs, render, suffix=".bin")` yerel dosya yolunu, HIT veya RENDER durumunu ve çıktı SHA-256 özetini döndürür. Örnek çağrı test_sahne.py içindeki batch işlevindedir. render(path) tek dosyayı tamamlayınca dönmeli, hata durumunda istisna üretmelidir. FFmpeg çağrısında check=True kullan. MP4 için suffix=".mp4" ver.

- params içine kare aralığı, fps, çözünürlük, ışık ayarları, rastgelelik tohumu, yazılım sürümleri ve kodlama seçeneklerini ekle. JSON nesnelerinde dize anahtar kullan.
- inputs sözlüğünde çizici kodu, kullandığı yardımcılar ve gerçekten etkili varlıkları rol adıyla bildir. Otomatik bağımlılık keşfi yok. Modül kendi dosyasını da özetler. Ortak girdiyi değiştirmek birden fazla sahneyi geçersiz kılabilir.
- Çalışma dizinini depo dışında tut. Önbellek tek yazarlı ve yereldir. Çıktı ve yan özet ayrı ayrı atomik değiştirilir. Bozuk dosya tekrar üretilir. Doğrulama dosya bütünlüğünü ölçer, görüntü veya ses kalitesini ölçmez.
- Genel ses, altyazı ve son renk geçişini ayrı aşamada uygula. Bir kareyi değiştirmek bile son kodlamayı yeniden gerektirebilir.

## Deney kaydı

Pilotun özgün mod.py ve build.py kodu ayrı bir çalışma kopyasında çalıştırıldı. Yalnız önceki on ara çıktı önceden yerleştirildi. İlk geçiş 10 HIT ve 0,1095 sn. Yedinci parçanın ışık değeri 0,69’dan 1,60’a alınca 9 HIT ve 1 RENDER elde edildi. 360 kare 7,8635 sn, on parçalık işlem 7,9689 sn sürdü. Diğer 2.940 karenin dokuz dosyasında SHA-256 aynı kaldı. Bu bir sıcak önbellek testidir.

Son H.264 kodlaması ayrıca 46,8388 sn sürdü. 3.300 kare, 1080p, 30 fps, ses kopyalama, altyazı, vinyet, doku ve kapanış dahil. FFmpeg null çıkışı kullanıldığı için MP4 paketleme, disk ve yükleme maliyetleri hariç. Yeni film dosyası üretilmedi.

Bağımsız test sıfırdan on sentetik parça oluşturur. 160 × 90, parça başına 30 ham kare. İki ayrı ışık yolu kullanır. Sırasıyla 10 üretim, 9 isabet ve 1 üretim, 10 isabet, kasıtlı bozulan tek dosyanın onarımı beklenir. Süreler donanıma bağlıdır. Sentetik testin ölçümleri uzun film tahmini değildir. kanit.json, pilot ve bağımsız testin ayrı sonuçlarını içerir.

## Main dosyaları

- `sahne.py` — iki yardımcı işlev
- `test_sahne.py` — çevrimdışı kabul testi
- `kanit.json` — ölçümler ve çıktı özetleri
- `README.md` — kullanım ve sınırlar

Mevcut render-sahne.js, proje dosyaları ve .gitignore değişmeden kaldı. Pakette medya, üçüncü taraf kodu, kaynak varlık, hesap bilgisi ve önbellek yok. Bu yardımcılar yaratıcı bir zorunluluk değil; ileride sahneye fayda sağladığı ölçüde kullanılabilir.

### Bağımsız tekrar (22 Aralık 2026)

Koordinatörün ikinci çevrimdışı çalıştırması: ilk üretim 0,104459 sn, değişiklik 0,022659 sn, sıcak önbellek 0,013565 sn; 9 değişmeyen, 1 yeniden üretilen, 10 sıcak isabet ve kasıtlı bozuk dosya onarımı PASS. Bu süreler sadece sentetik test içindir.

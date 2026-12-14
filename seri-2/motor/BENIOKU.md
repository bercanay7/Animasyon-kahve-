# Seri 2 motoru (K0, 14 Aralık 2026)

`lib/`: Aristoteles kapısının vazo motorunun kopyası (`filozoflar/aristoteles/kapi/vazo/lib`, ilk serinin en yeni hâli). Bölümler bu motoru okur, kopyalamaz (`seri-2/YONETIM_FARKLARI.md` §2).

## Üslup denemesi (`deneme/`; `seri-2/USLUP.md`)
15 sn, fırtına → ada, kredisiz ve sessiz. İki sürüm:
- `?v=a`: yalnız vazo dili. Tek düzlem, bütün kareye aynı yavaş itme; geçiş kil rengine 1,2 sn'lik kısa daralma.
- `?v=b`: vazo + sahneleme katmanı:
  - 3 katman paralaks ve ön plan bulanık dalga ya da kaya;
  - ön plan dalga silmesi: dev dalga alttan yükselir, sonra perde gibi kalkar;
  - tek ışık vurgusu: şimşeğin düştüğü yerde hale, adada güneş halesi;
  - ostrakon kaynak kartı.

Komutlar (depo kökünden):
- Video: `node seri-2/motor/deneme/render.js a <çıktı.mp4>` ve `... b <çıktı.mp4>`. Ortam değişkenleri `WORKERS=4 MB=4`; süre 45 sn (a) ve 104 sn (b).
- Tek kare: `node seri-2/motor/deneme/kare.js b 7.4 <çıktı.jpg>`.

Bilinen eksikler (deneme için kabul):
- Ada planı 6,8 sn boyunca yalnız itme ve deniz hareketiyle duruyor. Gerçek bölümde sözcüğe bağlı eylem gerekir.
- Ada kayası düz bir yığın gibi duruyor.
- Figür ayakta; destanda Odysseus kıyıya bitkin vurur.

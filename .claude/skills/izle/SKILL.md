---
name: izle
description: Bir videoyu (render, animatik, teslim kopyası) Gemini 4 Neon'a Antigravity CLI üzerinden görüntü ve sesiyle birlikte izletip render kontrolü ya da izleyici okuması almak. Render sonrası denetimde, sesli animatik okumasında, Fable okumasının yanında ikinci göz olarak kullan. Video, ses ve görsel denetimlerinde her kapıda kullan; yalnız Neon ya da Carbon.
---

# izle (12 Aralık)

**Kural (kullanıcının isteği, 12 Aralık):** video, ses ve görsel işlerinin her denetim kapısında Antigravity'den destek alınır: sessiz ve sesli animatik, her render, son teslim kopyası, kapak, müzik ve miks. Yalnız **Gemini 4 Neon** ya da **Gemini 4 Carbon** kullanılır; ücretsiz Flash kullanılmaz (kalibrasyonda üç hatanın üçünü de kaçırdı). Ara adımlarda (tek kare, kod denemesi) zorunlu değil, çünkü bir okuma dakikalar sürüyor.

Ayrıntı ve kalibrasyon: `araclar/izle/README.md`.

1. Giriş kontrolü: `HOME=/tmp/claude-0/agy/agy_home /tmp/claude-0/agy/agy_bin/agy login --status`. Yoksa README "Kurulum". Giriş kodu kullanıcıdan gelir; şifre ya da kalıcı anahtar sohbete yazdırılmaz.
2. İstem dosyası seçilir ya da yazılır (render için `araclar/izle/istem_render.txt`).
3. Çalıştır (uzun sürer; arka planda): `araclar/izle/izle.sh VIDEO.mp4 ISTEM.txt CIKTI.md`
4. Çıktıdaki her bulgu doğrulanır: kare (`ffmpeg -ss T -i V -frames:v 1`) ya da ses. Bulgu iddiadır.
5. Doğrulanan bulgu üretim listesine; yeni simge `kanal/HASSASIYET.md`'ye; Neon'un isabeti ve kaçırdığı `araclar/izle/README.md` tablosuna.

Sınırlar:
- Normal hızda saniye altı kaymayı göremez (1 kare/sn). Senkron için kesit 4 kat yavaşlatılır: `araclar/izle/yavas.sh` + `istem_kayma.txt` (0,6 sn kaymayı 0,56–0,58 diye ölçtü).
- YouTube bağlantısını izleyemez.
- Kredi harcamaz (kullanıcının Pro aboneliği), ama yavaştır: 43 sn ≈ 3 dk.
- Neon'un bulgusu Fable'ınki gibi iddiadır; onun yerine değil yanına konur.

# Neon/Carbon eval seti (13 Aralık 2026)

Okuyucunun (Gemini 4 Neon ya da Carbon) bulguları iddiadır. Bu set, cevabı merkezin karede ya da ölçümle doğruladığı kısa kliplerle okuyucunun isabetini ölçer. Model, istem ya da `izle.sh` değişince koşulur; sonuç `sonuclar.md`'ye bir satır olarak eklenir.

## İçerik
- `vakalar.json`: 10 vaka. Her biri kaynak dosya + kesim (başlangıç, süre), evet/hayır sorusu, beklenen cevap, doğrulamanın kaydı (`dayanak`).
  - **yanlış iddia** (beklenen HAYIR): Theodora P125 "başsız gövde" (4 kez iddia edildi, 5 fps'te hep yanlış), `hükümdarlık` ve `1623` alt bant iddiaları (y 836 ve ≤ 850), takım flamalarında simge; Marcus Yunancasında "eksik A".
  - **doğru bulgu** (beklenen EVET): Theodora 6:30 "Hipatios'a" bulanık okunuşu.
  - **konulan hata** (beklenen EVET + zaman): Marcus Shorts'a ffmpeg ile konan 20–23 sn donma ve 30–32,5 sn sessizlik (README kalibrasyonunun aynısı).
  - **kontrol**: ilk cümlenin aynen duyulması; altyazıda noktasız I.
- `eval.py`: `durum` (hangi kaynak eksik), `hazirla` (klip kesme + istem), `calistir` (`../izle.sh`), `puanla` (isabet, yanlış alarm, kaçan).

## Koşmak
```
export EVAL_THEODORA=/yol/nika-isyani-ayasofya-532-theodora.mp4
export EVAL_MARCUS_SHORTS=/yol/marcus_shorts.mp4
D=<scratchpad>/eval_$(date +%m%d)
python3 araclar/izle/eval/eval.py durum
python3 araclar/izle/eval/eval.py hazirla --dizin $D
python3 araclar/izle/eval/eval.py calistir --dizin $D                     # Neon
python3 araclar/izle/eval/eval.py calistir --dizin $D --model "Gemini 4 Carbon (High)"
python3 araclar/izle/eval/eval.py puanla --dizin $D
```
Klipler ve cevaplar depoya girmez. Carbon ile Neon'u karşılaştırmak için ayrı dizin kullanılır.

## Kaynak dosyaların durumu (13 Aralık)
- **Eksik:** ikisi de bu bulut konteynerinde yok (teslim mp4'leri depoya girmez). Theodora YouTube kopyası kullanıcının Drive'ında ("Zaman Kuryesi / teslim"); Marcus Shorts kopyası kullanıcıda ya da Marcus Shorts oturumunda. Set ilk kez bu dosyalar bir oturuma geldiğinde koşulur.
- Kesme ve bozma komutları yapay bir kaynakla sınandı: donma 20,0–23,0 sn (`freezedetect`), sessizlik 30,0–32,5 sn (`silencedetect`) tam yerinde; puanlama kalıbı (CEVAP/ZAMAN satırları) çalışıyor.

## Vaka eklemek
Okuyucu aynı yanlış iddiayı ikinci kez getirdiğinde ya da merkezin ölçümle çürüttüğü/doğruladığı bir bulgu olduğunda: kaynak, kesim (±3–5 sn pay), tek anlamlı evet/hayır sorusu, beklenen cevap ve `dayanak` (doğrulamanın yazıldığı dosya). Cevabı tartışmalı olan vaka girmez.

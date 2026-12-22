# Levha büyütme (Real-ESRGAN)

Banana levhaları 1344×756 geliyor; yakın planda yumuşuyor. Bu araç çizim tarzı levhayı 4 kat büyütüp keskinleştirir. L3'te çizgiler belirgin biçimde netleşti, kâğıt dokusu kayboldu; `--doku` onu özgün levhadan geri katar.

```bash
python3 -m venv /root/.venv-buyut && /root/.venv-buyut/bin/pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu && /root/.venv-buyut/bin/pip install spandrel pillow numpy
mkdir -p /root/.modeller && curl -L -o /root/.modeller/RealESRGAN_x4plus_anime_6B.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth
/root/.venv-buyut/bin/python3 araclar/buyut/buyut.py LEVHA.jpg LEVHA_4k.png --gen 3840      # levha başına ~1 dk
```
Model sha256: `f872d837d3c90ed2e05227bed711af5671a6fd1c9f7d7e91c911a61f155e99da`. Kod ve model BSD-3. Yalnız çizim ve levhada; fotoğraf, yüz ve müze görselinde kullanılmaz, ayrıntı uydurur.

"""Çizim tarzı levhayı 4 kat büyütüp keskinleştirir (Real-ESRGAN anime 6B, BSD-3), sonra istenen genişliğe indirir.

python araclar/buyut/buyut.py GIRDI.jpg CIKTI.png [--gen 3840] [--doku 0.6]
Kurulum ve ölçüler: araclar/buyut/README.md. --doku: kaybolan kâğıt dokusunun özgün levhadan geri katılma payı (0 = kapalı).
"""
import argparse, os, time, numpy as np, torch
from PIL import Image, ImageFilter
from spandrel import ModelLoader
a = argparse.ArgumentParser(); a.add_argument('girdi'); a.add_argument('cikti'); a.add_argument('--gen', type=int, default=3840); a.add_argument('--doku', type=float, default=.6)
a.add_argument('--model', default=os.environ.get('BUYUT_MODEL', '/root/.modeller/RealESRGAN_x4plus_anime_6B.pth')); A = a.parse_args()
torch.set_num_threads(os.cpu_count()); m = ModelLoader().load_from_file(A.model).eval()
im = Image.open(A.girdi).convert('RGB'); W, H = im.size; x = torch.from_numpy(np.asarray(im)/255.).permute(2, 0, 1)[None].float()
K, P, t0 = 320, 16, time.time(); out = np.zeros((H*4, W*4, 3), np.uint8)          # parça parça: bellek sabit, 16 px bindirme dikişi gizler
with torch.no_grad():
    for y in range(0, H, K):
        for u in range(0, W, K):
            y0, u0, y1, u1 = max(y-P, 0), max(u-P, 0), min(y+K+P, H), min(u+K+P, W)
            r = m(x[:, :, y0:y1, u0:u1]).clamp(0, 1)[0].permute(1, 2, 0).numpy(); h, w = min(K, H-y), min(K, W-u)
            out[y*4:(y+h)*4, u*4:(u+w)*4] = (r[(y-y0)*4:(y-y0+h)*4, (u-u0)*4:(u-u0+w)*4]*255).round()
b = Image.fromarray(out)
if A.doku > 0:                                                                       # düz alanlardaki kâğıt dokusu; kenarlara dokunmaz
    f = np.asarray(im).astype(np.float32); d = f-np.asarray(im.filter(ImageFilter.GaussianBlur(3))).astype(np.float32); d[np.abs(d).max(2) > 14] = 0
    d = np.stack([np.asarray(Image.fromarray(d[..., i]).resize(b.size, Image.BICUBIC)) for i in range(3)], 2); b = Image.fromarray(np.clip(np.asarray(b)+A.doku*d, 0, 255).astype(np.uint8))
b.resize((A.gen, round(H*A.gen/W)), Image.LANCZOS).save(A.cikti); print(f'{W}x{H} -> {A.gen} px, {time.time()-t0:.0f} sn')

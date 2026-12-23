"""H sahnesinin yılanı için gravür kesitlerini 4 kat büyütür (kaynaklar: Goltzius 1588 AIC 102164 CC0, Baudous y.1589 Met 398703 CC0, Wellcome V0022454 PDM). python s_H_buyut.py AD.. -> VERI/sahne_H/ham/AD.png"""
import sys, time, numpy as np, cv2, torch
from spandrel import ModelLoader
V = '/tmp/claude-0/s/168265060195/scratchpad/truva'; D = f'{V}/kaynak/yilan/'
K = dict(on=('kadmos_ejder_goltzius_aic102164', 600, 460, 1130, 960), kanat=('kadmos_ejder_goltzius_aic102164', 1690, 215, 2300, 765), yan=('python_baudous_398703', 870, 395, 1290, 720), dis=('yilan_wel_V0022454', 260, 540, 1220, 1200))
if __name__ == '__main__':
    torch.set_num_threads(1); m = ModelLoader().load_from_file('/root/.modeller/RealESRGAN_x4plus_anime_6B.pth').eval()
    for ad in sys.argv[1:] or K:
        f, x0, y0, x1, y1 = K[ad]; t = time.time(); im = cv2.imread(D+f+'.jpg')[y0:y1, x0:x1]
        if ad == 'dis': im = cv2.bilateralFilter(im, 5, 30, 1.4)
        H, W = im.shape[:2]; o = np.zeros((H*4, W*4), np.uint8); x = torch.from_numpy(im[:, :, ::-1].copy()).permute(2, 0, 1)[None].float()/255; T, p = 160, 10
        with torch.inference_mode():
            for y in range(0, H, T):
                for u in range(0, W, T):
                    a, b, c, d = max(0, y-p), max(0, u-p), min(H, y+T+p), min(W, u+T+p); r = (m.model(x[:, :, a:c, b:d])[0].mean(0).clamp(0, 1).numpy()*255+.5).astype(np.uint8); e, g = min(T, H-y), min(T, W-u); o[y*4:(y+e)*4, u*4:(u+g)*4] = r[(y-a)*4:(y-a+e)*4, (u-b)*4:(u-b+g)*4]
                print(ad, y, round(time.time()-t), flush=True)
        cv2.imwrite(f'{V}/sahne_H/ham/{ad}.png', o, [1, 3]); print(ad, o.shape, round(time.time()-t), 'sn', flush=True)

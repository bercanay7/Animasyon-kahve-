"""Met levhalarından figür parçalarını 4 kat büyütür: python kal_xbuyut.py AD ... -> VERI/kal/x_AD.png (BGR 4x) + json (kaynak yeri)"""
import sys, os, json, time, numpy as np, cv2, torch
from spandrel import ModelLoader
VERI = os.environ.get('TRUVA_VERI', '/tmp/claude-0/s/168265060195/scratchpad/truva'); CIK = f'{VERI}/kal'; D = f'{VERI}/kaynak/mine/'
K = dict(rahip=('met_195297_kartaca_ayrilis', 965, 325, 1265, 815), anki=('met_199612_aineias_kacis', 735, 565, 985, 900), cocuk=('met_199612_aineias_kacis', 200, 945, 570, 1530), kreusa=('met_199612_aineias_kacis', 940, 630, 1480, 1360), tasiyan=('met_199612_aineias_kacis', 460, 560, 980, 1420), dido=('met_195297_kartaca_ayrilis', 760, 790, 1210, 1400), anna=('met_195297_kartaca_ayrilis', 1085, 790, 1505, 1330), yuklu=('met_195297_kartaca_ayrilis', 455, 500, 720, 900), sandik=('met_195297_kartaca_ayrilis', 160, 345, 470, 810), cekic=('met_195297_kartaca_ayrilis', 350, 310, 625, 700), kayik=('met_195297_kartaca_ayrilis', 380, 1090, 660, 1400), surA=('met_199614_surlarda_kalabalik_beyaz_at', 760, 415, 990, 680), surB=('met_199614_surlarda_kalabalik_beyaz_at', 1020, 395, 1270, 660), surC=('met_199614_surlarda_kalabalik_beyaz_at', 230, 190, 710, 600))
if __name__ == '__main__':
    torch.set_num_threads(1); m = ModelLoader().load_from_file('/root/.modeller/RealESRGAN_x4plus_anime_6B.pth').eval()
    for ad in sys.argv[1:] or K:
        f, x0, y0, x1, y1 = K[ad]; t = time.time(); im = cv2.imread(D+f+'.jpg')[y0:y1, x0:x1]
        if '1996' in f: im = cv2.bilateralFilter(im, 5, 14, 1.6)      # tarama greni
        H, W = im.shape[:2]; o = np.zeros((H*4, W*4, 3), np.uint8); x = torch.from_numpy(im[:, :, ::-1].copy()).permute(2, 0, 1)[None].float()/255; T, p = 200, 12
        with torch.inference_mode():
            for y in range(0, H, T):
                for u in range(0, W, T):
                    a, b, c, d = max(0, y-p), max(0, u-p), min(H, y+T+p), min(W, u+T+p); r = (m.model(x[:, :, a:c, b:d])[0].permute(1, 2, 0).clamp(0, 1).numpy()[:, :, ::-1]*255+.5).astype(np.uint8); e, g = min(T, H-y), min(T, W-u); o[y*4:(y+e)*4, u*4:(u+g)*4] = r[(y-a)*4:(y-a+e)*4, (u-b)*4:(u-b+g)*4]
        cv2.imwrite(f'{CIK}/x_{ad}.png', o, [1, 3]); json.dump(dict(kaynak=f, x0=x0, y0=y0), open(f'{CIK}/x_{ad}.json', 'w')); print(ad, o.shape, round(time.time()-t), 'sn', flush=True)

"""166r'nin figür kırpımlarını 4x çizgiden 16x'e büyütür (Real-ESRGAN anime), sonra istenen ölçeğe indirir.
python g166_hd.py AD x0 y0 x1 y1  -> VERI/g166/hd_AD.png (16x gri)"""
import sys, time, numpy as np, torch, cv2, os
from spandrel import ModelLoader
V = '/tmp/claude-0/s/168265060195/scratchpad/truva'
def buyut(im, K=256, P=12):
    torch.set_num_threads(1); m = ModelLoader().load_from_file('/root/.modeller/RealESRGAN_x4plus_anime_6B.pth').eval(); H, W = im.shape; x = torch.from_numpy(np.repeat(im[..., None], 3, 2)/255.).permute(2, 0, 1)[None].float(); out = np.zeros((H*4, W*4), np.uint8); t0 = time.time()
    with torch.inference_mode():
        for y in range(0, H, K):
            for u in range(0, W, K):
                y0, u0, y1, u1 = max(y-P, 0), max(u-P, 0), min(y+K+P, H), min(u+K+P, W); r = m(x[:, :, y0:y1, u0:u1]).clamp(0, 1)[0].mean(0).numpy(); h, w = min(K, H-y), min(K, W-u); out[y*4:(y+h)*4, u*4:(u+w)*4] = (r[(y-y0)*4:(y-y0+h)*4, (u-u0)*4:(u-u0+w)*4]*255).round()
            print(y, f'{time.time()-t0:.0f}', flush=True)
    return out
if __name__ == '__main__':
    ad = sys.argv[1]; x0, y0, x1, y1 = map(int, sys.argv[2:6]); L = cv2.imread(f'{V}/tahta/166r_4x.png', 0)[y0*4:y1*4, x0*4:x1*4]; o = buyut(L); cv2.imwrite(f'{V}/g166/hd_{ad}.png', o); print(o.shape)

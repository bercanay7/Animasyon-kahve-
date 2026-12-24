"""C sahnesinin yakın plan kesikleri: 4x k_ parçasının bir penceresini anime modeliyle 4 kat daha büyütür -> ../parca/sC_*.png (16x). python s_C_buyut.py YENI ESKI x0 y0 x1 y1 [kat]   (dünya birimi; mil ve goz bilgisi aynen kalır)"""
import sys, json, os, time, numpy as np, cv2, torch
from spandrel import ModelLoader
torch.set_num_threads(1); P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parca')+'/'
yeni, eski = sys.argv[1:3]; x0, y0, x1, y1 = map(float, sys.argv[3:7]); kat = int(sys.argv[7]) if len(sys.argv) > 7 else 4
j = json.load(open(P+eski+'.json')); im = cv2.imread(P+eski+'.png', -1); k = j['olcek']; a, b, c, d = [int(round(v)) for v in ((x0-j['x0'])*k, (y0-j['y0'])*k, (x1-j['x0'])*k, (y1-j['y0'])*k)]; a, b = max(0, a), max(0, b); im = im[b:d, a:c]; x0, y0 = j['x0']+a/k, j['y0']+b/k; t = time.time()
al = im[..., 3:].astype(np.float32)/255; rgb = im[..., :3].astype(np.float32); dolu = cv2.inpaint(im[..., :3], (im[..., 3] < 128).astype(np.uint8), 3, cv2.INPAINT_TELEA) if (im[..., 3] < 128).any() else im[..., :3]      # kesiğin dışı kenar rengiyle dolsun ki model koyu hale üretmesin
m = ModelLoader().load_from_file('/root/.modeller/RealESRGAN_x4plus_anime_6B.pth').model.eval(); f = lambda q: torch.from_numpy(q[:, :, ::-1].copy()).permute(2, 0, 1)[None].float()/255
H, W = dolu.shape[:2]; o = np.zeros((H*4, W*4, 3), np.uint8); K_, pay = 160, 12
with torch.inference_mode():
    for y in range(0, H, K_):
        for x in range(0, W, K_):
            ya, xa, yb, xb = max(y-pay, 0), max(x-pay, 0), min(y+K_+pay, H), min(x+K_+pay, W); r = (m(f(dolu[ya:yb, xa:xb]))[0].permute(1, 2, 0).clamp(0, 1).numpy()[:, :, ::-1]*255+.5).astype(np.uint8); h, w = min(K_, H-y), min(K_, W-x); o[y*4:(y+h)*4, x*4:(x+w)*4] = r[(y-ya)*4:(y-ya+h)*4, (x-xa)*4:(x-xa+w)*4]
        print(yeni, y, H, round(time.time()-t), 'sn', flush=True)
A = cv2.GaussianBlur(cv2.resize(im[..., 3], (W*4, H*4), interpolation=cv2.INTER_CUBIC), (0, 0), 1.6).astype(np.float32); A = np.clip((A-96)*255/(200-96), 0, 255).astype(np.uint8)
if kat < 4: o = cv2.resize(o, None, fx=kat/4, fy=kat/4, interpolation=cv2.INTER_AREA); A = cv2.resize(A, (o.shape[1], o.shape[0]), interpolation=cv2.INTER_AREA)
cv2.imwrite(P+yeni+'.png', np.dstack([o, A]), [cv2.IMWRITE_PNG_COMPRESSION, 6]); j.update(olcek=k*kat, x0=x0, y0=y0); json.dump(j, open(P+yeni+'.json', 'w'), ensure_ascii=False); print(yeni, o.shape, j['mil'], round(time.time()-t), 'sn')

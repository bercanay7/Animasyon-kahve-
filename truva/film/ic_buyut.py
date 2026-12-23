"""Atın içindeki adamların yüzleri: gerçek mine levhalardan (Met Open Access, CC0) kırpılır, 4 kat büyütülür.
python ic_buyut.py AD [AD..]  -> VERI/at_is/yuz/AD_4x.png (kırpık yeri: K)"""
import sys, os, re, time
os.environ['OMP_NUM_THREADS'] = '1'
import numpy as np, cv2, torch
V = '/tmp/claude-0/s/168265060195/scratchpad/truva'
K = dict(agir=('met_195300_filo_gemiler', 1750, 2240, 2090, 2620), genc=('met_195300_filo_gemiler', 970, 2070, 1260, 2350), gul=('met_195300_filo_gemiler', 2140, 2280, 2420, 2600), sarisin=('met_195300_filo_gemiler', 690, 2030, 960, 2310),
  bitias=('met_199613_kale_onunde_savas', 640, 730, 800, 920), yarali=('met_199613_kale_onunde_savas', 1265, 960, 1435, 1150), asker=('met_199613_kale_onunde_savas', 45, 385, 225, 515), genc2=('met_199613_kale_onunde_savas', 240, 780, 460, 940), sakalli=('met_199613_kale_onunde_savas', 140, 770, 275, 925),
  dares=('met_199638_dares_entellus', 670, 410, 860, 600), acestes=('met_199638_dares_entellus', 140, 420, 290, 580), eneas3=('met_199612_aineias_kacis', 630, 645, 820, 860), anchises3=('met_199612_aineias_kacis', 780, 560, 930, 730), askanius=('met_199612_aineias_kacis', 325, 955, 495, 1130),
  gemi=('met_195297_kartaca_ayrilis', 425, 1095, 635, 1270), kayik=('met_187154_kirke_kayik', 2340, 2140, 2640, 2450), kaieta=('met_187154_kirke_kayik', 2590, 280, 2870, 570), basli=('met_199613_kale_onunde_savas', 335, 740, 475, 950), pala1=('met_199613_kale_onunde_savas', 545, 1280, 765, 1510), pala2=('met_199638_dares_entellus', 460, 600, 700, 830))
if __name__ == '__main__':
    from spandrel import ModelLoader
    torch.set_num_threads(1); m = ModelLoader().load_from_file('/root/.modeller/RealESRGAN_x4plus_anime_6B.pth').model.eval()
    for ad in sys.argv[1:]:
        k, x0, y0, x1, y1 = K[ad]; t = time.time(); im = cv2.imread(f'{V}/kaynak/mine/{k}.jpg')[y0:y1, x0:x1]; f = 1.
        if max(im.shape[:2]) > 300: im = cv2.resize(im, None, fx=.75, fy=.75, interpolation=cv2.INTER_AREA)
        x = torch.from_numpy(im[:, :, ::-1].copy()).permute(2, 0, 1)[None].float()/255
        with torch.inference_mode(): y = m(x)
        o = (y[0].permute(1, 2, 0).clamp(0, 1).numpy()[:, :, ::-1]*255+.5).astype(np.uint8); cv2.imwrite(f'{V}/at_is/yuz/{ad}_4x.png', o); print(ad, im.shape, o.shape, round(time.time()-t), 'sn', flush=True)

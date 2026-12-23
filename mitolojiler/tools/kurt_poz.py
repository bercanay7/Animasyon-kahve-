"""Kurt pozlarını sahneye hazırlar: ağzın içi gerçek damask olur, kesik kâğıt payı eklenir. python kurt_poz.py KLASOR CIKTI/ DAMASK.webp BOY   (klasörde g_XX gravür, n_XX maske) → kXX (tam), oXX (ağzın önünde kalan)"""
import cv2, numpy as np, sys, glob
A, C, DM, B = sys.argv[1:5]; B = int(B); EK = 24; dm = cv2.imread(DM).astype(np.float32)/255
W = lambda f, im: cv2.imwrite(f'{C}/{f}.webp', (im.clip(0, 1)*255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 91]); kag = np.array([.80, .90, .94])
POL = np.array([[-10, -10], [1310, -10], [1310, 1120], [1215, 1075], [1120, 1050], [1010, 1012], [905, 985], [860, 990], [800, 1060], [735, 1130], [690, 1210], [-10, 1310]])
for f in sorted(glob.glob(f'{A}/g_*.png')):
    i = f[-6:-4]; im = cv2.resize(cv2.imread(f, -1), (B, B), interpolation=cv2.INTER_AREA).astype(np.float32)/255; s = B/1300; a = im[..., 3]; n = np.zeros((B, B), np.uint8); cv2.fillPoly(n, [(POL*s).astype(np.int32)], 255)
    k = cv2.GaussianBlur((a > .35).astype(np.float32)*(n/255.), (0, 0), 4.5*s); k = np.clip((k-.5)*5*s+.5, 0, 1).astype(np.float32); _, et, ist, _ = cv2.connectedComponentsWithStats((k > .5).astype(np.uint8)); k *= cv2.dilate((et == 1+ist[1:, 4].argmax()).astype(np.uint8), np.ones((3, 3)))
    M = cv2.resize(cv2.imread(f.replace('g_', 'n_'), -1)[..., :3].astype(np.float32)/255, (B, B)); ag = np.clip((M[..., 1]-M[..., 0]-M[..., 2])*2, 0, 1); ag[:int(B*.335)] = 0; ag = cv2.GaussianBlur(ag, (0, 0), 1.2*s)
    ham = cv2.resize(cv2.imread(f.replace('g_', 'a_'), -1)[..., :3].astype(np.float32)/255, (B, B)); isik = cv2.GaussianBlur(ham[..., 2], (0, 0), 5*s); isik = np.clip(.30+1.25*isik, .22, 1.25)      # 3B sahnenin kendi ışığı kumaşa düşer
    cr = im[..., 2]; cizgi = np.clip(.42+.75*(cr/(cv2.GaussianBlur(cr, (0, 0), 9*s)+.05)), .3, 1.08); T = cv2.resize(dm, None, fx=B*1.05/dm.shape[0], fy=B*1.05/dm.shape[0], interpolation=cv2.INTER_AREA); T = np.tile(T, (2, 4, 1))[60:60+B, 40:40+B]*1.35
    b = (im[..., :3]*a[..., None]+np.array([.055, .05, .055])*(1-a[..., None])); d = T*isik[..., None]*cizgi[..., None]; b = (b*(1-ag[..., None])+d*ag[..., None]).astype(np.float32)
    b2, k2 = np.pad(b, ((EK, EK), (EK, EK), (0, 0))), np.pad(k, EK); q = cv2.GaussianBlur(cv2.dilate(k2, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*round(8*s)+1,)*2)), (0, 0), .9); W(f'k{i}', np.dstack([b2*k2[..., None]+kag*(1-k2[..., None]), q])); on = 1-np.pad(ag, EK); yk = (slice(EK+int(.50*B), EK+int(.775*B)), slice(EK+int(.33*B), EK+int(.475*B)))
    if ag[int(B*.6):int(B*.7), int(B*.42):int(B*.52)].mean() > .5: on[yk] = 0; on[EK+int(.46*B):EK+int(.60*B), EK+int(.585*B):EK+int(.665*B)] *= (im[EK*0:, :, 3][int(.46*B):int(.60*B), int(.585*B):int(.665*B)] < 0)          # ağız açıkken karşı yanağın dişleri kızın arkasında kalır
    W(f'o{i}', np.dstack([b2, k2*on]))

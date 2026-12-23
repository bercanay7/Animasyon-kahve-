"""Kukla karelenmesini giderir. Neden: koy(kukla=) kaba ızgarayı cv2.warpAffine ile büyütüyor; OpenCV ara değeri 1/32 hücre adımıyla okuyor. Hücre ~180 px olunca
yaklaşık 6 px'lik mozaik çıkıyor (yakın planda altınlar piksel piksel görünür). Çare: aynı ızgarayı kayan noktayla 24 kat inceltmek.
Kullanım (sahnenin en başında bir kez):  import kukla_ince   -> motor.kaba_harita değişir, başka hiçbir şey değişmez."""
import numpy as np, motor
_kaba = getattr(motor, '_kaba_ozgun', None) or motor.kaba_harita; motor._kaba_ozgun = _kaba
def ince_harita(h, w, p, q, ek, *a, kat=24, **k):
    g, (gh, gw), (ax, ay) = _kaba(h, w, p, q, ek, *a, **k)
    def en(v, n, eks): t = np.linspace(0, n-1, (n-1)*kat+1); i = np.minimum(t.astype(int), n-2); f = (t-i).astype(np.float32); f = f[:, None, None] if eks == 0 else f[None, :, None]; return np.take(v, i, eks)*(1-f)+np.take(v, i+1, eks)*f
    r = en(en(g, gh, 0), gw, 1).astype(np.float32); return r, r.shape[:2], (ax/kat, ay/kat)
motor.kaba_harita = ince_harita

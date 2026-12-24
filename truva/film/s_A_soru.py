"""Açılışın ("Truvalılar aptal mıydı?") ve geri sarmanın ("Aptal mıydın?") ortak üç yüzü: levhanın kendi insanlarından iki kişi, sonra kral. Üçü de bize bakar, düz kesmeyle.
  soru(i, t, a, b, kirp=0., bas=0., bakis=(0., 0.)) -> F    i: 0 ak başlıklı kadın, 1 sarışın genç adam, 2 kral; a, b: planın başı ve sonu (hikâye)
Neden: 164v'nin yüzleri dokuz kat büyüyünce düz kâğıt maske okunuyordu; levhanın ve portrenin yüzleri yakın plan ölçüsünde boyalı."""
from motor import *
import s_I_yakin as YK, portre, oyun as O
KISI = [dict(ad='k3', X=0., H=644, ay=0, kam=((30, 14, 3.70), (24, 10, 3.95)), ark=(2700, 2900, 2.6)),        # kam: başın ortasına göre
        dict(ad='04', X=0., H=644, ay=0, kam=((-26, 12, 3.35), (-20, 8, 3.58)), ark=(1500, 3150, 2.6))]
KAFA = [(-49.5, -640.2), (16.4, -646.8)]          # başın dünya yeri (Yer(...).HX, HY)
def soru(i, t, a, b, kirp=0., bas=0., bakis=(0., 0.)):
    u = kis((t-a)/(b-a)); q = KISI[min(i, 1)]; K = levha('levha_z').ciz(q['ark'] if i < 2 else (3000, 2350, 2.4), kenar=cv2.BORDER_REPLICATE); F, G = K; F[:] = cv2.GaussianBlur(F, (0, 0), 6*S)*np.array((.62, .56, .56), f32); G[..., 0] *= .2; F *= (1-.45*np.clip(np.hypot(uu*.8, vv)-.25, 0, 1))[..., None]; e1, e2 = el(t, 2., 9+i); kp = kirp
    if i < 2:
        E = YK.E_(); (x0, y0, z0), (x1, y1, z1) = q['kam']; z = z0+(z1-z0)*u; w = E.Yer(q['ad'], q['X'], 0, t, q['H'], ayna=bool(q['ay']), bas=.018*math.sin(t*1.7+i)); k0 = (q['X']+x0+(x1-x0)*u+e1/z+KAFA[i][0], KAFA[i][1]+y0+(y1-y0)*u+e2/z, z); f = {**E.Y.DUZ, 'ac': .98*(1-kp), 'kas': .50, 'ic': .20, 'ag': .05, 'bx': bakis[0]*(-1 if w.ba else 1), 'by': bakis[1]}; YK.kisi(K, k0, w, t, f, None, .98, 1.05)
    else: b_ = 1230*(1+.05*u); portre.priamos(K, 905+e1, 640+e2+30*u, b_, bakis=bakis, kirp=kp, bas=bas+.02*math.sin(t*1.3), nefes=.5+.5*math.sin(t*2.2), golge=.35)
    isikla(K, t, (-.35, .35, -.2)[i], -.45, guc=.95, altin=1., cam=.6); return parla(K[0], .84, 16, .34)

import sys, time
from motor import *
import portre as PO
from s_G_goz import *
import s_G as G, s_G_altin as AL
O='/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/t2/'
def goz(t, k, b, kirp, altin, ad, eg=.3):
    t0=time.time(); K=kara(); 
    if k[2] < 62: PO.priamos(K, kam=k, bakis=b, bas=eg, nefes=.5)
    kral_goz(K, k, b, kirp, (lambda p: AL.altin(p, t)) if altin else (lambda p: G.ic_at(p, t)), AL.kam3(t) if altin else (1866,3010,.92), bas=eg, nefes=.5); goz_cizgi(K, k, b[1], kirp, 0, eg, .5, altin, t); isikla(K, t, -.2, -.5, guc=.6, cam=.3); cv2.imwrite(O+ad+'.jpg', bitir(parla(K[0], .84, 14, .30), 0), [1, 92]); print(ad, round(time.time()-t0, 2))
x,y=bebek_dunya((1.,0.),.3,.5); goz(244.4,(x-4.2,y+.9,46.),(1.,0.),0.,1.,'goz_altin')
b=(.42,-.62); x,y=bebek_dunya(b,.1,.5); goz(213.9,(x+3.,y+.9,80.),b,0.,0.,'goz_at',.1)

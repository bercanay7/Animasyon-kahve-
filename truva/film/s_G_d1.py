from motor import *
import masal as MS, portre as PO, time
from at import at
import at_goz, at_kapak
O='/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/'
T=[]
def ek(ad, F): q=bitir(F,0); cv2.putText(q,ad,(8,22),0,.6,(0,255,255),1,cv2.LINE_AA); T.append(q)
t0=time.time()
k=MS.KAM['olcu']; K=MS.zemin(k,3.); MS.adak(K,k,3.); isikla(K,3.); ek('adak',parla(K[0])); print('adak',time.time()-t0); t0=time.time()
K=MS.zemin(k,3.); MS.sehir(K,k,3.,1.,0,1.); isikla(K,3.); ek('sehir tac',parla(K[0])); print(time.time()-t0); t0=time.time()
K=MS.zemin(k,3.); MS.sehir(K,k,3.,1.,.4,0.); isikla(K,3.); ek('sehir yik .4',parla(K[0])); print(time.time()-t0); t0=time.time()
K=MS.zemin(k,3.); MS.olcu(K,k,3.,1.,1.,1.); isikla(K,3.); ek('olcu',parla(K[0])); print(time.time()-t0); t0=time.time()
k=MS.KAM['yelken']; K=MS.zemin(k,3.); MS.yelken(K,k,3.); isikla(K,3.); ek('yelken',parla(K[0])); print(time.time()-t0); t0=time.time()
k=MS.KAM['firtina']; K=MS.zemin(k,3.); MS.firtina(K,k,3.); isikla(K,3.); ek('firtina',parla(K[0])); print(time.time()-t0); t0=time.time()
K=kara(); K[0][:]=(.10,.045,.03); PO.priamos(K,700,560,980,bakis=(1,-.6),agiz=.5,nefes=0); PO.sinon(K,1500,600,900,bakis=(-1,0)); isikla(K,3.); ek('portreler',parla(K[0])); print(time.time()-t0); t0=time.time()
K=kara(); K[0][:]=(.10,.045,.03); koy(K,'l_el_goge',1010,1250,(960,540,1.),sc=3.3); isikla(K,3.); ek('el',parla(K[0]))
kam=(1700,2700,.62); K=levha('levha_z').ciz(kam); at(K,kam,bakis=at_goz.SOL,ac=.12); at_kapak.mizrak(K,kam); koy(K,'l_priamos',kam=kam,golge=.4); koy(K,'l_sinon',kam=kam,golge=.4); isikla(K,3.); ek('levha_z+at',parla(K[0]))
cv2.imwrite(O+'d1.jpg', np.vstack([np.hstack(T[i:i+3]) for i in range(0,9,3)]),[1,88])

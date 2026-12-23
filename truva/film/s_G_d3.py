from motor import *
import portre as PO, time, masal as MS
from s_G_goz import *
from at import at
import at_goz
O='/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/'
T=[]
def ek(ad, F): q=bitir(F,0); cv2.putText(q,ad,(8,22),0,.6,(0,255,255),1,cv2.LINE_AA); T.append(q)
def ic_at(kp):
    K=kara(); K[0][:]=(.055,.028,.022); at(K,kp,bakis=(-.2,-.8),ac=0); isikla(K,3.); return K
def ic_al(kp):
    K=MS.zemin(kp,3.); MS.sehir(K,kp,3.,1.,0,1.); isikla(K,3.); parla(K[0]); return K
b=(.35,-.45); bx,by=bebek_dunya(b)
for z,ic,ic0 in ((9,ic_at,(1850,3030,.60)),(20,ic_at,(1850,3030,.60)),(75,ic_at,(1850,3030,.60)),(150,ic_at,(1850,3030,.60)),(234,ic_at,(1850,3030,.60)),(75,ic_al,MS.KAM['olcu'])):
    kam=(bx+(3 if z<100 else 0),by+(1.2 if z<100 else 0),z)
    t0=time.time(); K=kara(); K[0][:]=(.10,.045,.03); 
    if z<60: PO.priamos(K,kam=kam,bakis=b)
    kral_goz(K,kam,b,0.,ic,ic0,cam=float(1-sg(z,120,230))); isikla(K,3.,guc=.6); ek(f'z{z}',parla(K[0],.86,14,.3)); print(z,time.time()-t0)
cv2.imwrite(O+'d3.jpg', np.vstack([np.hstack(T[i:i+3]) for i in range(0,6,3)]),[1,90])

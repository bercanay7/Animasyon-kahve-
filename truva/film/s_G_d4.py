from motor import *
import portre as PO, time
from s_G_set import *; from s_G_goz import *
from at import at
import at_goz, sys
O='/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/'
T=[]
def ek(ad, F): q=bitir(F,0); cv2.putText(q,ad,(8,22),0,.6,(0,255,255),1,cv2.LINE_AA); T.append(q)
def set_(c, od, t=3., kb=(1,-.3), sb=(-1,0), ab=at_goz.SOL):
    K=levha('levha_z').ciz(ARKA.kam(c), kenar=cv2.BORDER_REFLECT_101); K[0][:]*=.72; buzla(K,coc(c,ARKA.Z,od)); 
    at(K,AT.kam(c),bakis=ab); buzla(K,coc(c,AT.Z,od))
    PO.priamos(K,kam=KRAL.kam(c),bakis=kb,bul=coc(c,0,od),golge=.35); PO.sinon(K,kam=SIN.kam(c),bakis=sb,bul=coc(c,0,od),golge=.35)
    isikla(K,t,guc=.8); return K
for ad,c,od in (('uclu',(1080,540,-1000),0),('ucludar',(1000,540,-900),0),('kral',(700,540,-900),0),('sinon',(1500,540,-900),0),('sinon odak kapi',(1600,520,-900),3000),('genis',(1500,500,-1700),0)):
    t0=time.time(); K=set_(c,od); ek(ad,parla(K[0],.86,14,.3)); print(ad,time.time()-t0)
cv2.imwrite(O+'d4.jpg', np.vstack([np.hstack(T[i:i+3]) for i in range(0,6,3)]),[1,90])

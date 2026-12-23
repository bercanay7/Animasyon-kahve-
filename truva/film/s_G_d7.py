from motor import *
import time
from s_G_goz import *
O_='/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/'
K=kara(); K[0][:]=(.10,.09,.06); k0=(960.,540.,1.)
t0=time.time()
for i,ad in enumerate(KISI):
    for j,(b,kp) in enumerate((((-1,.1),0),((.9,-.5),0),((.5,.5),.6))): kisi_bas(K,ad,150+235*i,250+350*j,k0,sc=1.75,bakis=b,kirp=kp)
print(time.time()-t0); isikla(K,2.,guc=.7); cv2.imwrite(O_+'d7.jpg', bitir(K[0]),[1,92])

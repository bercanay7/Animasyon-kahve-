from motor import *
import portre as PO, time
O='/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/'
T=[]
def ek(ad, F): q=bitir(F,0); cv2.putText(q,ad,(8,22),0,.6,(0,255,255),1,cv2.LINE_AA); T.append(q)
for z in (4,8,16,32,60,110):
    t0=time.time(); K=kara(); K[0][:]=(.10,.045,.03); PO.priamos(K,kam=(927.8,1897.7,z),bakis=(.4,-.5),yansi=1.); isikla(K,3.); ek(f'z{z}',parla(K[0])); print(z,time.time()-t0)
cv2.imwrite(O+'d2.jpg', np.vstack([np.hstack(T[i:i+3]) for i in range(0,6,3)]),[1,90])

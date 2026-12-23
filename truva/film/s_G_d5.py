from motor import *
from s_G_el import *
O='/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/'
import time
T=[]
def ek(ad, F): q=bitir(F,0); cv2.putText(q,ad,(8,22),0,.6,(0,255,255),1,cv2.LINE_AA); T.append(q)
for g,yen,kap in ((0,0,0),(.6,.0,.1),(1,.5,.1),(1,1,.2),(1,1,.7),(1,1,1.)):
    t0=time.time(); K=gok((1210,880,2.95),g); el(K,960,560,3.5,.04,yen,kap,1.); isikla(K,3.,guc=.8,altin=.8); F=K[0]
    for i,(a,b,s) in enumerate(YILDIZ): x,y=__import__('s_G_el')._yer((a,b),960,560,3.5,.04); yildiz(F,x,y,13*s,g,.2,1.)
    ek(f'gece{g} yen{yen} kapan{kap}',parla(F,.8,16,.4)); print(time.time()-t0)
cv2.imwrite(O+'d5.jpg', np.vstack([np.hstack(T[i:i+3]) for i in range(0,6,3)]),[1,90])

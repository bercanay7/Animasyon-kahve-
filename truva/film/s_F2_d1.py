from s_F2_bak import *
from masal import *
def isk(K,t=1.): F=isikla(K,t,-.2,-.6,guc=.6,altin=.8,cam=.8)[0]; return bitir(parla(F,.72,16,.42),int(t*30))
if __name__ == '__main__':
    p=resim('sF2_el'); print(p.en,p.boy,p.mil,p.j)
    k=(p.x0+p.en/2,p.y0+p.boy/2-60,1.); K=zemin(k,1); ciz(K,'sF2_el',k,1.,ortu=1); cv2.imwrite(O_+'el.jpg',isk(K),[1,90])

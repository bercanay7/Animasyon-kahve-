from s_F2_bak import *
import s_F2_ip as IP, portre_el as PE, oyun as O
from at import at
def izg(F,k,ad=20):
    q=bitir(F.copy(),3); X,Y,z=k; x0,x1=X-960/z,X+960/z; y0,y1=Y-540/z,Y+540/z; s=W/1920
    for x in np.arange(math.ceil(x0/ad)*ad,x1,ad): cv2.line(q,(int(((x-X)*z+960)*s),0),(int(((x-X)*z+960)*s),H),(0,220,220) if x%100==0 else (0,120,120),1); cv2.putText(q,str(int(x)),(int(((x-X)*z+962)*s),14),0,.42,(0,255,255),1)
    for y in np.arange(math.ceil(y0/ad)*ad,y1,ad): cv2.line(q,(0,int(((y-Y)*z+540)*s)),(W,int(((y-Y)*z+540)*s)),(0,220,220) if y%100==0 else (0,120,120),1); cv2.putText(q,str(int(y)),(2,int(((y-Y)*z+538)*s)),0,.42,(0,255,255),1)
    return q
if __name__ == '__main__':
    L=[]
    k=(1262,2266,6.4); K=levha('levha').ciz(k); koy(K,'l_sinon_eller_bos',kam=k); t0=time.time()
    for a in ('sol','sag'):
        for q in PE.IPLER[a]: IP.ip(K,k,q,PE.IPK[a],golge=.3)
    IP.ip(K,k,PE.IPLER['uc'][0],3.9); [IP.ip(K,k,q,5.4) for q in PE.IPLER['bog']]; IP.ip(K,k,PE.IPLER['uc'][1],3.9); IP.ip(K,k,PE.IPLER['dugum'][0],5.2); print('ip',round(time.time()-t0,2)); L.append(('benim ip',bitir(K[0],3)))
    k=(1700,3100,.62); K=levha('levha_zg').ciz(k); at(K,k); L.append(('at',izg(K[0],k,100)))
    k=(1760,3600,1.5); K=levha('levha_zg').ciz(k); at(K,k); L.append(('at bacak',izg(K[0],k,50)))
    k=(1700,2650,1.5); K=levha('levha_zg').ciz(k); at(K,k); L.append(('at boyun',izg(K[0],k,50)))
    yaz(L,O_+'ip_at.jpg',2,1280)

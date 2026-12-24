from s_F2_d3 import *
import s_F2 as F2
k=(1935,2010,6.); K=levha('levha_zg').ciz(k); koy(K,'l_kisi_03',kam=k); q=izg(K[0],k,20)
k2=(1000,2200,5.); K=levha('levha_zg').ciz(k2); koy(K,'l_priamos',kam=k2); q2=izg(K[0],k2,20)
a=F2.kare(196.2); yaz([('03',q),('priamos el',q2),('damla',a),('196.6',F2.kare(196.6))],O_+'el03.jpg',2,1280)

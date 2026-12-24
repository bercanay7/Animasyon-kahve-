"""tam boy kare(ler): BOY=1080 python s_C_kare.py CIKTI_ONEK t1 t2 ...  (hikâye zamanı) her kareyi ayrı jpg yazar, süresini ölçer"""
import sys, time, cv2, s_C
for v in sys.argv[2:]: a = time.time(); k = s_C.kare(float(v)); b = time.time()-a; cv2.imwrite(f'{sys.argv[1]}_{v}.jpg', k, [1, 93]); print(v, round(b, 2), 'sn')

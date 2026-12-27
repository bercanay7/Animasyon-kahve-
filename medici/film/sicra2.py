import sys,os; F='/home/user/Animasyon-kahve-/medici/film'; os.chdir(F); sys.path.insert(0,F); A=sys.argv[1:]; sys.argv=['film.py']
import film,plan,cv2,numpy as np
K=np.load(A[0]); Q=[q['t0'] for q in plan.SAHNE[1:]]; R=[]
for x in A[2:]:
    son=x[0]=='s'; t=float(x[1:]); i=min(range(len(Q)),key=lambda i:abs(Q[i]-t)); k=K[i,3:] if son else K[i,:3]; d=(np.abs(k[2].astype(int)-k[1] if son else k[2].astype(int)-k[0]).max(-1)>30).astype(np.uint8)*255
    r=[c.copy() for c in k]+[cv2.cvtColor(d,cv2.COLOR_GRAY2BGR)]; cv2.putText(r[0],x,(5,20),0,.6,(80,255,255),2); R.append(np.hstack(r))
cv2.imwrite(A[1],np.vstack(R),[1,88])

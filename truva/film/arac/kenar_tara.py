"""python kenar_tara.py a b adim: levhanın dışına taşan kadraj yüzünden en kaba düzeye düşen çizimleri bulur"""
import os,sys; os.environ['BOY']='216'; F=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,F); os.chdir(F)
import motor; LOG=[]; o=motor.Levha.sec
def sec(s,z,x0,y0,x1,y1):
    ic=[q for q in s.d if q[1]<=x0+.5 and q[2]<=y0+.5 and x1-.5<=q[1]+q[3].shape[1]/q[0] and y1-.5<=q[2]+q[3].shape[0]/q[0]]
    if not ic:
        q=max(s.d,key=lambda q:q[3].shape[0]*q[3].shape[1]); X0,Y0,X1,Y1=q[1],q[2],q[1]+q[3].shape[1]/q[0],q[2]+q[3].shape[0]/q[0]; LOG.append((s.ad,round(z/motor.S,2),s.d[-1][0],round(max(X0-x0,0)),round(max(Y0-y0,0)),round(max(x1-X1,0)),round(max(y1-Y1,0))))
    return o(s,z,x0,y0,x1,y1)
motor.Levha.sec=sec; import film
a,b,d=map(float,sys.argv[1:4]); v=a
while v<b:
    LOG.clear()
    try: film.kare(v)
    except Exception as e: print(f'{v:.2f} HATA {e}',flush=True)
    g=[q for q in LOG if q[1]>q[2]*1.3]
    if g: print(f'{v:.2f}',sorted(set(g))[:4],flush=True)
    v+=d
print('bitti',a,b)

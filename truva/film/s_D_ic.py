import os, sys
os.environ.setdefault('BOY', '1080')
from motor import *
import ic2, time
t=time.time(); F = ic2.ic(1.0, olay=[(0,'dinle')], ses=None, salla=0, isik=1.4, kam=(960,540,1.)); print(time.time()-t); cv2.imwrite(sys.argv[1], bitir(F, 0))

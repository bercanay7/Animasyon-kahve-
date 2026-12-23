#!/bin/bash
# bak.sh CIKTI.jpg t1 t2 … : seçili kareler yarım boyda, ikişerli
O=$1; shift; D=$(mktemp -d); P=/root/.venv-buyut/bin/python3; n=0; for t in "$@"; do $P film.py KARE $D $t 2>&1 | grep -v ^yok | tail -3 & n=$((n+1)); [ $((n%4)) = 0 ] && wait; done; wait
$P - "$D" "$O" <<'Q'
import cv2,sys,glob,numpy as np
f=sorted(glob.glob(sys.argv[1]+'/*.jpg')); I=[cv2.resize(cv2.imread(q),(960,540),interpolation=cv2.INTER_AREA) for q in f]
for i,q in zip(I,f): cv2.putText(i,q[-9:-4],(6,534),0,.5,(0,0,255),1)
if len(I)%2: I.append(I[0]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[k:k+2]) for k in range(0,len(I),2)]),[1,88])
Q

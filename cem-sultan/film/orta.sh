#!/bin/bash
# orta.sh KLASOR t0 t1 : her planın birkaç anı, 4 süreçle; sonunda duvar
D=$1; rm -rf $D; mkdir -p $D; P=/root/.venv-buyut/bin/python3; for i in 0 1 2 3; do a=$($P -c "print($2+($3-$2)*$i/4)"); b=$($P -c "print($2+($3-$2)*($i+1)/4)"); $P film.py ORTA $D $a $b & done; wait; $P duvar.py $D $D.jpg ${4:-5}
